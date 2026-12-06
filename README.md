# TSIS #01 personal website

## Student

Tukubayev Kudaibergen, ID 24B031114, KBTU, group Tue, 16 - 19.

## Links

- Website: https://24b031114.infinityfreeapp.com/
- Repository: https://github.com/tulki/tsis01-24B031114
- Release: tag `v1.0`
- Vibe-coding platform: Claude (claude.ai), no public project link

## Scope

A one-page personal website in Kazakh, Russian and English: introduction, education (KBTU, lyceum), current courses, activities and achievements, projects, plans, contact and privacy statement. Static HTML, CSS and JavaScript, no frameworks, no backend, no login, no external requests. Hosted on InfinityFree over HTTPS.

Acceptance criteria: AC-01..AC-12 in `docs/requirements.csv`. Agent rules and conventions: `AGENTS.md`.

## How to run

```
cd src && python3 -m http.server 8765      # open http://localhost:8765/
node tests/check_i18n.js                    # translation keys check
python3 tests/check_site.py http://localhost:8765/   # Playwright acceptance checks
```

Deploy: upload the contents of `src/` (including `.htaccess`) to `htdocs` with the InfinityFree File Manager.

## Repository map

```
src/                 website files as uploaded to htdocs
  index.html         the page, sections marked with data-section
  css/style.css      styles
  js/i18n.js         all texts in kk / ru / en
  js/app.js          language switcher and animation
  img/avatar.svg     own SVG avatar
  .htaccess          HTTPS redirect, security headers
tests/               check_site.py (Playwright), check_i18n.js
docs/                01-08 documents, requirements.csv, tests.csv
  diagrams/          Mermaid sources (.mmd) and renders: sequence, components, sitemap, wireframes
  evidence/          initial prompt, first output, test runs, screenshots
ai/                  exchange-01..06: AI exchanges
submission/          01_Report.pdf, 02_Source.txt, 03_AI_Evidence.pdf, 04_Demo.txt, 05_presentation.pptx
```

> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.

> In submission.json, `group` must be exactly one of: `Tue, 13 - 16`, `Tue, 16 - 19`, `Thu, 14 - 17`.
