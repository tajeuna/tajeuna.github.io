# Site baseline and source of truth

Recorded 2026-12-30, before the academic-presence redesign (Tasks 02–08).
This folder is excluded from the built site.

## Stack and deployment
- **Jekyll** site built by **GitHub Pages** (classic build, no Actions workflow) from `main` of `tajeuna/tajeuna.github.io` → https://tajeuna.github.io/
- No theme gem: all markup and CSS live in `_layouts/default.html` (shell, nav, footer, animated graph background) and `_layouts/home.html` (homepage).
- Plugins (`_config.yml`): `jekyll-feed`, `jekyll-seo-tag` (declared, but the `{% seo %}` tag is not used yet).
- No `robots.txt`, `sitemap.xml`, canonical tags or structured data yet.

## Local preview (repeatable build)
Requires Docker only; reproduces GitHub Pages' Jekyll 3.10 and plugins via the `github-pages` gem.

```
scripts/serve.sh          # live preview at http://localhost:4000 (auto-reload)
scripts/serve.sh build    # one-off build into _site/
python3 scripts/data_summary.py   # counts derived from _data, verification status
```
Baseline build: succeeds, 9 HTML/XML pages + CV PDF + portrait.

## Public routes (must be preserved)
| Route | Source | Notes |
|---|---|---|
| `/` | `index.md` → `_layouts/home.html` | hero + portrait, theme cards, cybersecurity band, visitor counter (to remove) |
| `/research/` | `research.md` | anchor `#cybersecurity` must stay valid |
| `/publications/` | `publications.md` | rendered from `_data/publications.yml` |
| `/teaching/` | `teaching.md` | hand-written |
| `/students/` | `students.md` | hand-written (duplicated in `cv/cv.yml`) |
| `/projects/` | `projects.md` | labelled "Funding" in nav; from `_data/funding.yml` |
| `/cv/` | `cv.md` | hand-written + publications/funding includes |
| `/contact/` | `contact.md` | |
| `/assets/cv/Etienne_Tajeuna_CV.pdf` | built by `cv/build_cv.py` from `cv/cv.yml` + `_data` | stable URL |
| `/feed.xml` | jekyll-feed | |

## Source of truth (data)
All public facts are moving into `_data/` (Jekyll's native data mechanism), read by both the website and the PDF CV builder:

| File | Holds |
|---|---|
| `_data/profile.yml` | identity, name variants, appointments, education, research positioning, service, external profile URLs, portrait |
| `_data/publications.yml` | bibliography with `type`, `status`, `verified` |
| `_data/funding.yml` | grants by agency with `role`, `status`, `amount`, `verified` |
| `_data/students.yml` | supervision with `level`, `status`, `role`, dates, `public`, `verified` |
| `_data/teaching.yml` | courses by institution, level, role |

Rules: every record has a `verified` flag; pages render only verified (or explicitly approved) facts; counts and totals are computed from the data, never typed. Open questions are kept in a private, git-ignored checklist (`private/`), never in the repository.

Known duplication to remove in later tasks: `students.md`, `teaching.md`, `cv.md` and `cv/cv.yml` repeat facts that now live in `_data/`.

## Privacy guards
- `.gitignore` and `_config.yml` `exclude` keep source CVs, application dossiers, portrait originals, the improvement backlog and `private/` out of git and out of the built site.
- The repository is public: never put personal contact details, confidential proposals, unpublished submissions or student-identifying details without permission in tracked files.
