# Maintaining the website

The site is built by GitHub Pages from the `main` branch (classic build, no deploy
workflow). Content lives in `_data/` and is reused by the pages and the PDF CV, so
each fact is edited in one place.

| To update… | Edit | Then |
|---|---|---|
| Name, titles, service, profile links | `_data/profile.yml` | — |
| Publications (status: published / accepted / preprint) | `_data/publications.yml` | rebuild PDF |
| Grants | `_data/funding.yml` | rebuild PDF |
| Students (status: current / completed) | `_data/students.yml` | rebuild PDF |
| Courses, evaluations | `_data/teaching.yml` | rebuild PDF |
| Homepage highlights | `_data/highlights.yml` | — |
| PDF-only sections | `cv/cv.yml` | rebuild PDF |

Only entries with `verified: true` (and, for students, `public: true`) are shown.

## Local preview and checks (Docker)

```bash
scripts/serve.sh                 # preview at http://localhost:4000 (Ctrl-C to stop)
python3 cv/build_cv.py           # rebuild assets/cv/Etienne_Tajeuna_CV.pdf (needs Chrome, PyYAML, Jinja2)
scripts/serve.sh build           # production build into _site/
python3 scripts/check_site.py    # links, anchors, metadata, sitemap, privacy (add --external for outside links)
```

Run `check_site.py` after `serve.sh build`, not after `serve.sh`: the preview server
rewrites absolute URLs to localhost.

The same build and checks run on GitHub (`.github/workflows/site-check.yml`) on every
push and pull request and on the 1st of each month. They never deploy. A red ✗ on a
commit means a check failed; the Actions tab shows which one. External links that refuse
automated requests (LinkedIn, ResearchGate, ACM) are reported as "blocked", not as failures.

## Releasing a change

1. Work on a branch, preview locally, run the checks.
2. Open a pull request into `main`; wait for "Site check" to pass.
3. Merge. GitHub Pages publishes within a few minutes.
4. Open https://tajeuna.github.io/ (hard refresh) and download the PDF to confirm.

## Rolling back

- One change: `git revert <commit>` (or `git revert -m 1 <merge-commit>` for a merged PR), then push. Pages republishes the previous state.
- Emergency: in GitHub, open the merged pull request and click **Revert**, then merge the revert PR.
- History is never rewritten on `main`, so every earlier version stays recoverable.

## Monthly routine (about 20 minutes)

- [ ] Publications: move accepted papers to `published` once the DOI exists; add new ones; check new preprints.
- [ ] Students: graduations, new students (with their consent to be listed).
- [ ] Grants and roles: new awards, ended or new appointments.
- [ ] Rebuild the PDF, preview, run the checks, release.
- [ ] Look at the latest "Site check" run for external links that now fail.
- [ ] Search Console: indexing errors, impressions, queries with your name (`docs/SEARCH_CONSOLE.md`).
- [ ] Profiles: Google Scholar, ORCID, DBLP, LinkedIn, ResearchGate and UQO still match the website.

## Never commit

Personal phone numbers, home address, personal email, reference letters, evaluations,
application dossiers or drafts. Keep them in `private/` (git-ignored) or outside the
repository. The checker fails if a Gmail address, a phone number or a known private file
reaches the build.
