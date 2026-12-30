#!/usr/bin/env python3
"""Build the downloadable PDF CV.

Reads cv/cv.yml (CV content), plus the website's shared data in _data/
(publications.yml, funding.yml, students.yml, profile.yml), renders
cv/template.html.j2, and prints it to assets/cv/Etienne_Tajeuna_CV.pdf with
headless Chrome. Publications, funding, students and service therefore always
match the website.

Usage:  python3 cv/build_cv.py [--html-only]
Requires: python3 with PyYAML and Jinja2, and Google Chrome / Chromium.
"""
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader
from markupsafe import Markup, escape

ROOT = Path(__file__).resolve().parent.parent
CV_DIR = ROOT / "cv"
OUT_PDF = ROOT / "assets" / "cv" / "Etienne_Tajeuna_CV.pdf"
SCHOLAR = "https://scholar.google.com/citations?user=KMJ0lxsAAAAJ"
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def ym(d):
    """'2026-01' -> 'Jan 2026'; '2026' stays as is."""
    d = str(d)
    return f"{MONTHS[int(d[5:7]) - 1]} {d[:4]}" if len(d) == 7 else d


def supervision(students):
    """Group _data/students.yml into the structure the template expects."""
    def row(s):
        if s["status"] == "current":
            date = f"Since {ym(s['start'])}"
        else:
            a, b = str(s["start"]), str(s["end"])
            if len(a) == len(b) == 7 and a[:4] == b[:4]:          # same year: "May–Aug 2025"
                span = f"{MONTHS[int(a[5:7]) - 1]}–{ym(b)}"
            else:
                span = f"{ym(a)}–{ym(b)}"
            date = f"{span} (completed)"
        return {"name": s["name"], "where": s["institution"], "topic": s["topic"], "date": date,
                "cosup": " and ".join(s.get("co_supervisors") or []) or None}

    def pick(level):
        group = [x for x in students if x["level"] == level and x.get("public")]
        current = sorted((x for x in group if x["status"] == "current"), key=lambda x: str(x["start"]), reverse=True)
        done = sorted((x for x in group if x["status"] != "current"), key=lambda x: str(x.get("end", "")), reverse=True)
        return [row(x) for x in current + done]   # newest first, current before completed

    return [
        {"level": "Doctoral Level", "students": pick("doctoral")},
        {"level": "Master’s Level", "groups": [
            {"label": "Research Master’s", "students": pick("research-masters")},
            {"label": "Professional Master’s", "students": pick("professional-masters")},
            {"label": "Graduate Diploma (DESS)", "students": pick("dess")},
        ]},
        {"level": "Undergraduate Level", "students": pick("undergraduate")},
    ]


def service(profile):
    items = []
    for s in profile["service"]:
        if not s.get("verified"):
            continue
        body = s["body"]
        if s["type"] == "editorial":
            body = f"<em>{body.replace(' (Elsevier)', '')}</em> journal (Elsevier)"
        items.append(f"{s['role']}, {body}.")
    items.append("Reviewer (peer review) for international conferences and journals in machine learning and data mining.")
    items.append("Community partnership (NGO): SOCODEVI, through Mitacs programs.")
    items.append("Industry partnership with Hulotech through Mitacs programs.")
    return items


def find_chrome():
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome"):
        path = shutil.which(name)
        if path:
            return path
    sys.exit("Chrome/Chromium not found on PATH.")


def main():
    cv = yaml.safe_load((CV_DIR / "cv.yml").read_text(encoding="utf-8"))
    pubs = yaml.safe_load((ROOT / "_data" / "publications.yml").read_text(encoding="utf-8"))
    for p in pubs:
        authors = p.get("authors") or ""
        p["authors_html"] = Markup(str(escape(authors)).replace("E. Tajeuna", "<strong>E. Tajeuna</strong>"))

    funding = yaml.safe_load((ROOT / "_data" / "funding.yml").read_text(encoding="utf-8"))
    for a in funding:
        a["total"] = sum(g["amount"] for p in a["programs"] for g in p["grants"])
        a["count"] = sum(len(p["grants"]) for p in a["programs"])

    data = ROOT / "_data"
    cv["supervision"] = supervision(yaml.safe_load((data / "students.yml").read_text(encoding="utf-8"))["students"])
    cv["service"] = service(yaml.safe_load((data / "profile.yml").read_text(encoding="utf-8")))

    env = Environment(loader=FileSystemLoader(CV_DIR), autoescape=False, trim_blocks=True, lstrip_blocks=True)
    env.filters["cad"] = lambda n: f"CAD ${n:,.0f}"
    html = env.get_template("template.html.j2").render(cv=cv, pubs=pubs, funding=funding, scholar=SCHOLAR,
                                                     updated=date.today().strftime("%B %Y"))

    with tempfile.TemporaryDirectory() as tmp:
        html_path = Path(tmp) / "cv.html"
        html_path.write_text(html, encoding="utf-8")
        if "--html-only" in sys.argv:
            dest = CV_DIR / "cv-preview.html"
            dest.write_text(html, encoding="utf-8")
            print(f"Wrote {dest}")
            return
        OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(
            [find_chrome(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
             f"--user-data-dir={tmp}/profile", f"--print-to-pdf={OUT_PDF}", html_path.as_uri()],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
    print(f"Wrote {OUT_PDF}")


if __name__ == "__main__":
    main()
