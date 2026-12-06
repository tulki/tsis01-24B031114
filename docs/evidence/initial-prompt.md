# Exact initial prompt (implementation, iteration 1)

Tool: Claude (claude.ai, agent with a Linux workspace). Model: Claude Opus 5.5. Date: 2026-12-06, 18:27 (UTC+5).

The first usable output is saved in `first-output/` (the files exactly as generated) with screenshots `first-output-desktop.png` and `first-output-mobile.png`. The full exchange is in `ai/exchange-02.md`.

```
Implementation, iteration 1. Generate the first version of my personal website in src/ of the repo tsis01-24B031114.

Context:
- Requirements: docs/requirements.csv (FR-01..FR-11, NFR-01..NFR-08, US-01..US-08, AC-01..AC-12).
- Design: docs/03_design.md - one page, plain HTML/CSS/JS, no frameworks, no external requests. Texts live only in src/js/i18n.js (kk, ru, en, same keys), src/js/app.js does the switching, src/css/style.css the look, src/img/avatar.svg my own initials "KT", src/.htaccess forces HTTPS.
- Content facts (do not invent anything else): Tukubayev Kudaibergen, 3rd-year student at KBTU (Kazakh-British Technical University), major "Computer Systems and Software", entered in 2024. Before KBTU: Lyceum No. 134, Mathematics-Physics-Informatics track, graduated with honours. City history olympiad: 3rd place in the city, 1st in the district. Took part in the Decentrathon 6.0 hackathon (Oct 2026, Support Copilot case). Sports: table tennis, running, gym; FC Kairat fan. I like automation - writing software that makes processes easier: a Telegram bot that collects TikTok channel stats for a friend, a plain HTML page for recording table tennis match stats, maptA (a goal-tree app, team project in the Open Source course). Courses this semester: Computer Architecture, Software Engineering (AI-Driven), Open Source, Differential Equations, Theoretical Foundations of Electrical Engineering, Philosophy. Plans: bring information systems and software into business processes for better accountability, statistics collection, management, and simpler work (higher labour productivity). Contact: k_tukubayev@kbtu.kz and my GitHub.
- Never publish: phone, address, grades, ENT score, documents, photos, friends' names.

Constraints for automated checks:
- data-testid="lang-kk", "lang-ru", "lang-en" buttons visible in the header; switching changes <html lang> to kk/ru/en.
- Sections with data-section: intro, education, subjects, activities, projects, plans, contact, privacy.
- <meta charset="utf-8">, viewport meta, meaningful <title>, alt on every image, no horizontal scroll at 375 px, only relative or https links.
- Skip link, visible focus, aria-pressed on the active language button, prefers-reduced-motion respected.

Output: the complete files, ready to upload to htdocs.
```
