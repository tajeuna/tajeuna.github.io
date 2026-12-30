#!/usr/bin/env python3
"""Checks the built site in _site/ (run `scripts/serve.sh build` first).

Fails (exit 1) on:
  - broken internal links or missing #anchors
  - missing/duplicate <title>, meta description or canonical; accidental noindex
  - images without alt text; pages without exactly one <h1>
  - invalid sitemap.xml, or sitemap not matching the indexable pages
  - robots.txt missing or not pointing to the sitemap
  - invalid JSON-LD
  - private files in the build, or personal contact data in any page
  - an established route that no longer exists

With --external, also checks external links and sorts them into:
  working · failing (confirmed HTTP 404/410/5xx) · blocked/unverifiable
  (401/403/429/999, bot walls, timeouts). External results never fail the run.

Standard library only, so it runs the same locally and in GitHub Actions.
"""
import html.parser, json, os, re, sys, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_site")
BASE = "https://tajeuna.github.io"
ROUTES = ["/", "/research/", "/publications/", "/teaching/", "/students/",
          "/projects/", "/cv/", "/contact/", "/assets/cv/Etienne_Tajeuna_CV.pdf"]
PRIVATE_FILES = re.compile(r"(Dossier|MyProfile|CV_Etienne\.pdf|academic-presence|^private/|^docs/|^scripts/|Gemfile|\.mcp\.json)", re.I)
PERSONAL = [re.compile(p) for p in (r"[\w.+-]+@gmail\.com", r"\b819[\s.-]?\d{3}[\s.-]?\d{4}\b",
                                     r"\+1[\s.-]?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}")]

errors, warnings = [], []

class Page(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self.ids, self.imgs_no_alt, self.h1 = [], set(), 0, 0
        self.title, self.meta, self.canonical, self.ld = None, {}, None, []
        self._in_title = self._in_ld = False
        self._buf = ""
    def handle_starttag(self, tag, a):
        a = dict(a)
        if "id" in a: self.ids.add(a["id"])
        if tag == "a" and a.get("name"): self.ids.add(a["name"])
        if tag in ("a", "link") and a.get("href") and tag == "a": self.links.append(a["href"])
        if tag == "img":
            self.links.append(a.get("src", ""))
            if not (a.get("alt") or "").strip(): self.imgs_no_alt += 1
        if tag == "h1": self.h1 += 1
        if tag == "title": self._in_title, self._buf = True, ""
        if tag == "meta" and a.get("name"): self.meta[a["name"]] = a.get("content", "")
        if tag == "link" and a.get("rel") == "canonical": self.canonical = a.get("href")
        if tag == "script" and a.get("type") == "application/ld+json": self._in_ld, self._buf = True, ""
    def handle_endtag(self, tag):
        if tag == "title" and self._in_title: self.title, self._in_title = self._buf.strip(), False
        if tag == "script" and self._in_ld: self.ld.append(self._buf); self._in_ld = False
    def handle_data(self, d):
        if self._in_title or self._in_ld: self._buf += d

def url_to_file(path):
    path = urllib.parse.unquote(path.split("#")[0].split("?")[0])
    f = os.path.join(SITE, path.lstrip("/"))
    if path.endswith("/"): f = os.path.join(f, "index.html")
    if os.path.isdir(f): f = os.path.join(f, "index.html")
    return f if os.path.isfile(f) else None

def main(external=False):
    if not os.path.isdir(SITE): sys.exit("No _site/ — run scripts/serve.sh build first.")
    files = []
    for root, _, fs in os.walk(SITE):
        for f in fs:
            rel = os.path.relpath(os.path.join(root, f), SITE).replace(os.sep, "/")
            files.append(rel)
            if PRIVATE_FILES.search(rel): errors.append(f"private file in build: {rel}")
    pages, ext = {}, set()
    for rel in files:
        if not rel.endswith(".html"): continue
        url = "/" + rel[:-len("index.html")] if rel.endswith("index.html") else "/" + rel
        text = open(os.path.join(SITE, rel), encoding="utf-8").read()
        for rx in PERSONAL:
            for m in rx.findall(text): errors.append(f"{url}: personal contact data '{m}'")
        p = Page(); p.feed(text); pages[url] = p
    # Per-page checks
    for url, p in pages.items():
        noindex = "noindex" in p.meta.get("robots", "")
        if not p.title: errors.append(f"{url}: missing <title>")
        if not p.meta.get("description"): errors.append(f"{url}: missing meta description")
        if p.h1 != 1: errors.append(f"{url}: {p.h1} <h1> elements")
        if p.imgs_no_alt: errors.append(f"{url}: {p.imgs_no_alt} image(s) without alt")
        if noindex and url != "/404.html": errors.append(f"{url}: unexpected noindex")
        if not noindex:
            if p.canonical != BASE + url: errors.append(f"{url}: canonical is {p.canonical!r}")
            if not p.ld: errors.append(f"{url}: no JSON-LD")
        for block in p.ld:
            try: json.loads(block)
            except ValueError as e: errors.append(f"{url}: invalid JSON-LD ({e})")
        for href in p.links:
            if not href or href.startswith(("mailto:", "tel:", "javascript:", "data:")): continue
            full = urllib.parse.urljoin(BASE + url, href)
            if not full.startswith(BASE):
                if full.startswith("http"): ext.add(full)
                continue
            path = full[len(BASE):] or "/"
            target = url_to_file(path)
            if not target: errors.append(f"{url}: broken link {href}"); continue
            frag = urllib.parse.urlparse(full).fragment
            if frag and target.endswith(".html"):
                turl = path.split("#")[0] or "/"
                tp = pages.get(turl)
                if tp is None:
                    tp = Page(); tp.feed(open(target, encoding="utf-8").read())
                if frag not in tp.ids: errors.append(f"{url}: missing anchor {href}")
    # Uniqueness among indexable pages
    idx = {u: p for u, p in pages.items() if "noindex" not in p.meta.get("robots", "")}
    for field, get in (("title", lambda p: p.title), ("description", lambda p: p.meta.get("description")),
                       ("canonical", lambda p: p.canonical)):
        seen = {}
        for u, p in idx.items(): seen.setdefault(get(p), []).append(u)
        for v, us in seen.items():
            if v and len(us) > 1: errors.append(f"duplicate {field} on {', '.join(sorted(us))}")
    # Sitemap and robots
    try:
        ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        locs = {e.text.strip() for e in ET.parse(os.path.join(SITE, "sitemap.xml")).findall(".//s:loc", ns)}
        expected = {BASE + u for u in idx}
        for missing in sorted(expected - locs): errors.append(f"sitemap.xml lacks {missing}")
        for extra in sorted(locs - expected):
            if not url_to_file(extra[len(BASE):]): errors.append(f"sitemap.xml lists missing page {extra}")
    except (OSError, ET.ParseError) as e:
        errors.append(f"sitemap.xml invalid or missing: {e}")
    try:
        robots = open(os.path.join(SITE, "robots.txt"), encoding="utf-8").read()
        if f"Sitemap: {BASE}/sitemap.xml" not in robots: errors.append("robots.txt does not reference the sitemap")
        if re.search(r"^Disallow:\s*/\s*$", robots, re.M): errors.append("robots.txt blocks the whole site")
    except OSError: errors.append("robots.txt missing")
    for r in ROUTES:
        if not url_to_file(r): errors.append(f"established route missing: {r}")
    print(f"Checked {len(pages)} pages, {len(files)} files, {len(ext)} external links.")
    if external: check_external(sorted(ext))
    for w in warnings: print("WARN ", w)
    for e in errors: print("ERROR", e)
    print("OK" if not errors else f"{len(errors)} error(s)")
    return 1 if errors else 0

def probe(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (site link check)"})
    for method in ("HEAD", "GET"):
        req.method = method
        try:
            with urllib.request.urlopen(req, timeout=20) as r: return url, r.status
        except urllib.error.HTTPError as e:
            if method == "HEAD" and e.code in (403, 405, 404, 400, 429, 999): continue
            return url, e.code
        except Exception as e:
            return url, type(e).__name__
    return url, "?"

def check_external(urls):
    with ThreadPoolExecutor(8) as ex: results = list(ex.map(probe, urls))
    groups = {"working": [], "failing (confirmed)": [], "blocked / unverifiable": []}
    for u, s in results:
        if isinstance(s, int) and s < 400: groups["working"].append((u, s))
        elif s in (404, 410) or (isinstance(s, int) and s >= 500 and s != 999): groups["failing (confirmed)"].append((u, s))
        else: groups["blocked / unverifiable"].append((u, s))
    for g, items in groups.items():
        print(f"\nExternal — {g}: {len(items)}")
        for u, s in items: print(f"  {s}  {u}")

if __name__ == "__main__":
    sys.exit(main(external="--external" in sys.argv))
