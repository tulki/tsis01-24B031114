---
id: 2
date: 2026-12-06
tool: Claude (claude.ai, agent with a Linux workspace)
model: Claude Opus 5.5
stage: implementation
---
## Prompt summary

Generate the first version of the website in `src/` from `requirements.csv` and `03_design.md`: one page, plain HTML/CSS/JS, texts only in `i18n.js`, my real content facts, a list of things never to publish, and the markers the automated grader needs.

## Exact prompt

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

## Complete response

The assistant wrote six files (`src/index.html`, `src/js/i18n.js`, `src/js/app.js`, `src/css/style.css`, `src/img/avatar.svg`, `src/.htaccess`). Their full content as generated is saved unchanged in `docs/evidence/first-output/` (commit `c4d66f1`). It checked that the three languages have the same keys, took desktop and mobile screenshots (`docs/evidence/first-output-desktop.png`, `first-output-mobile.png`) and replied (in Russian):

```
Первая версия сайта готова, это и есть first usable output по твоему промпту.

**Что сгенерировано в `src/`** (закоммичено, копия как есть лежит в `docs/evidence/first-output/`, там же скрины десктопа и мобилки):
- `index.html`: одна страница, 8 секций с `data-section`, skip link, `header`/`nav`/`main`/`footer`, английский текст как запасной вариант, если JS выключен
- `js/i18n.js`: все тексты на kk/ru/en, 78 ключей, набор ключей во всех трёх языках одинаковый (проверил)
- `js/app.js`: язык берётся из `?lang=`, потом из localStorage, потом из языка браузера, иначе en. Меняет `<html lang>`, title, meta description и `aria-pressed`. Есть анимация появления секций, она отключается при reduced motion
- `css/style.css`: шапка прилипает к верху, KK/RU/EN всегда видны, сетка на телефоне в одну колонку, видимый фокус
- `img/avatar.svg`: инициалы KT, сделал сам, он же favicon
- `.htaccess`: редирект на HTTPS

Свой GitHub ты не дал, поэтому две ссылки сейчас ведут на `https://github.com/` с пометкой TODO. Поправлю, когда пришлёшь ссылку на репо. Казахский текст я переводил сам, его надо дать почитать носителю.

**Следующий этап, testing.** Отправь мне это сообщение и добавь ссылку на репо и адрес поддомена InfinityFree:
```

followed by the testing prompt used in exchange 3.

## Output used

All six files were used as the base of the site. The structure, the language switcher and the CSS stayed; later changes are listed below and in exchanges 3-6.

## Problems found

- Two GitHub links were placeholders (`https://github.com/` with a TODO comment), because I had not given my username.
- No Content-Security-Policy, although NFR-04 asks for one (found by test T-18 in exchange 3).
- The response said "78 keys"; the real number was 65 (found when `check_i18n.js` was written in exchange 5).
- The Kazakh text was translated by the AI; I cannot fully verify it myself.

## Changes made

- Real links `https://github.com/tulki` and the repository URL (commit `937bb39`).
- CSP added in exchange 4, wording and other fixes after the review in exchange 6.

## Verification sources

- Screenshots of the first output, my own reading of the English and Russian texts against my facts.
- The automated checks in exchange 3.
