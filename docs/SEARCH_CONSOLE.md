# Search Console and post-deployment checklist (owner only)

Nothing here is automated. Google indexing and ranking are never guaranteed;
these steps only make the site easy to crawl and let you see what Google sees.

## 1. Before deploying
- [ ] Repository Settings → Pages: "Enforce HTTPS" is ticked.
- [ ] `scripts/serve.sh build` completes without errors.

## 2. Verify ownership (once)
1. Open https://search.google.com/search-console and sign in with your own Google account.
2. Add property → **URL prefix** → `https://tajeuna.github.io/`.
3. Choose **HTML tag**. Copy only the `content="…"` value.
4. Put it in `_config.yml` as `google_site_verification: "…"`, commit, push, wait
   for GitHub Pages to deploy (1–2 min), then click **Verify**.
   The value is public by design; never commit passwords or API keys.

## 3. Submit and inspect
- [ ] Sitemaps → submit `sitemap.xml`. Status should become "Success" with 8 URLs.
- [ ] URL Inspection → test each URL, then **Request indexing**:
  `/`, `/research/`, `/publications/`, `/teaching/`, `/students/`, `/projects/`,
  `/cv/`, `/contact/`
- [ ] For the homepage, "Test live URL" → View tested page → check that the
  Person/ProfilePage structured data is detected without errors.

## 4. Validate metadata and previews
- [ ] https://search.google.com/test/rich-results with `https://tajeuna.github.io/`
- [ ] https://validator.schema.org with the homepage URL (Person, ProfilePage, no errors)
- [ ] LinkedIn Post Inspector (https://www.linkedin.com/post-inspector/) with the homepage:
  title, description and portrait appear. Re-run it after any change to refresh LinkedIn's cache.
- [ ] `https://tajeuna.github.io/robots.txt` and `/sitemap.xml` load (not 404).
- [ ] A made-up URL (e.g. `/xyz/`) shows the custom 404 page.

## 5. Monitoring (monthly, first 3 months)
- [ ] Pages → indexed vs. not indexed; investigate any "Crawled – not indexed" or errors.
- [ ] Performance → impressions and clicks; filter queries containing "tajeuna"
  (branded queries) to see whether people searching your name reach the site.
- [ ] Note which pages receive impressions (Research, Publications, CV).
- [ ] Settings → Crawl stats: no spike of 404 or server errors.
- [ ] After updating Scholar/ORCID/LinkedIn (Task 07), check that branded queries grow.
