---
id: 6
date: 2026-12-06
tool: Claude Code subagent (general-purpose agent, started from my claude.ai session, read-only, did not see my chat)
model: Claude Opus 5.5
stage: review
---
## Prompt summary

Agentic code review of the repository against the requirements, security, accessibility (WCAG 2.1 AA), maintainability and the quality of the Kazakh and Russian texts. Context engineering: repository map, requirements file, constraints, grader markers, output format. Read-only.

## Exact prompt

```
You are reviewing a student's personal website before launch. Do NOT modify any files; this is a read-only review.

Repository: /home/claude/tsis01-24B031114
Repository map:
- src/index.html - the only page (8 sections with data-section: intro, education, subjects, activities, projects, plans, contact, privacy)
- src/css/style.css - all styles
- src/js/i18n.js - texts in kk (Kazakh), ru, en with identical keys
- src/js/app.js - language switcher (?lang, localStorage, browser language), html lang, aria-pressed, reveal animation
- src/img/avatar.svg - initials avatar, also favicon
- src/.htaccess - HTTPS redirect and security headers (host: InfinityFree free hosting, Apache, behind a proxy)
- docs/requirements.csv - requirements FR-01..FR-11, NFR-01..NFR-08, user stories and acceptance criteria AC-01..AC-12
- tests/check_site.py (Playwright) and tests/check_i18n.js - automated checks; both currently pass

Constraints: plain HTML/CSS/JS, no frameworks, no external requests, public repo (no secrets or private data: no phone, address, grades, documents, photos), HTTPS only. Automated grader requires data-testid="lang-kk|lang-ru|lang-en", <html lang> switching, data-section markers, meta charset/viewport/title, alt on all images, no horizontal scroll at 375 px.

Task: review the code against (1) the requirements in docs/requirements.csv, (2) security, (3) accessibility (WCAG 2.1 AA level, e.g. contrast, focus, landmarks, language of parts, touch targets), (4) maintainability, (5) quality of the Kazakh and Russian texts (grammar, natural wording, consistency with English). You may run commands to inspect (e.g. compute colour contrast ratios, grep), but do not edit files.

Output format: a numbered list of findings, each with: ID (F-01, F-02, ...), area, severity (high/medium/low), file and line or key, what is wrong, and a concrete suggested change. Give 6-10 findings, most important first. Be specific and only report things you actually verified. End with a one-paragraph overall assessment.
```

## Complete response

```
I verified 10 findings. The most serious one is that the site says "no cookies", but the host, InfinityFree, very likely sets a cookie on every visitor. I didn't change any files. `tests/check_i18n.js` and `tests/check_site.py` don't catch any of these findings.

1. F-01: Privacy / FR-10, AC-10. Severity: high.
   - Where: `src/js/i18n.js` `privacy_text` (en line 66, ru 133, kk 200); also `docs/03_design.md:46` and `docs/01_requirements.md:44`.
   - Problem: The text says "This site has no cookies". InfinityFree runs a mandatory browser security system that sets a `__test` cookie. On the host's own forum, the admin calls it "the only mandatory cookie we place on browsers" (Cookies used by InfinityFree: https://forum.infinityfree.com/t/cookies-used-by-infinityfree-i-fastnet/117294, Browser Security System: https://forum.infinityfree.com/t/browser-security-system-features-and-limitations/49353). So on the live site the claim is probably false. I checked this from the forum, not on the live URL.
   - Fix: Check DevTools > Application > Cookies on the deployed URL. Then change the wording in all three languages, for example: "The site itself sets no cookies, analytics or trackers. The free host (InfinityFree) adds one technical security cookie (`__test`). The site only stores your language choice in localStorage." Update both docs to match.

2. F-02: Accessibility, WCAG 1.4.11 Non-text Contrast. Severity: high.
   - Where: `src/css/style.css:32`, `:focus-visible { outline: 3px solid #f0a500 }`.
   - Problem: The focus ring doesn't reach the required 3:1 contrast anywhere. It measures 1.96:1 on the page background `#f7f8fa`, 2.08:1 on the white header (language buttons and nav links) and 2.91:1 next to the teal active button.
   - Fix: Use a darker ring, for example `outline: 3px solid var(--text)` (14.7:1) or `#9a5b00` (5.1:1 on the background, 5.4:1 on white).

3. F-03: Requirements FR-02 / AC-04 (remember language). Severity: medium.
   - Where: `src/js/app.js:19-26` (`pickLang`) and `:72-77` (click handler).
   - Problem: `?lang=` in the URL always wins over the saved choice, and clicking a button doesn't update the URL. I tested it: open `?lang=ru`, click KK, reload, and the page comes back in Russian. Anyone who arrives through a shared `?lang=` link can't keep their own choice.
   - Fix: In the click handler, also update the URL: `var u = new URL(location); if (u.searchParams.has("lang")) { u.searchParams.set("lang", btn.dataset.lang); history.replaceState(null, "", u); }`. Or drop the param after saving its value. Add a test for this case.

4. F-04: Requirements FR-11 (menu links to every section). Severity: medium.
   - Where: `src/index.html:25-34`.
   - Problem: The menu has 6 links for 8 `data-section` blocks. There is no menu item for `#privacy`, which is only linked from the footer (line 134). Intro is only reachable through the name link. FR-11 says "every section from the top of the page", and no test checks it.
   - Fix: Add `<li><a href="#privacy" data-i18n="nav_privacy">Privacy</a></li>`, with a `nav_privacy` key in kk, ru and en. Or narrow FR-11's wording. Re-check the 375 px layout afterwards (see F-07).

5. F-05: Kazakh text quality. Severity: medium.
   - Where: `src/js/i18n.js` kk entries.
   - `privacy_text` (line 200): "Мәтіндер ЖИ көмегімен жазылып, мен тексердім" is ungrammatical. The first part is passive with "мәтіндер" as subject, the second is active with "мен" as subject. Fix: "Мәтіндерді ЖИ көмегімен жазып, өзім тексердім."
   - `proj_tt_d` (line 184): two clauses are joined by a comma only. Fix: "...жинайтын Telegram-бот: сандарды қолмен көшірудің қажеті болмайды."
   - `sub_os_d` (167) and `sub_se_d` (165): "Біздің жоба - maptA" should be "Біздің жобамыз — maptA", with the possessive form and a real dash.
   - `proj_tennis_d` (186): "HTML бет" should be "HTML-бет", to match "Telegram-бот".

6. F-06: Russian text quality and typography in ru and kk. Severity: medium.
   - Where: `src/js/i18n.js`.
   - "Активности" (`nav_activities` line 79, `act_title` 107): this is an anglicism. Use "Увлечения и достижения" or "Внеучебная деятельность". In Kazakh, "Белсенділік" (145, 174) has the same problem; use "Хобби мен жетістіктер".
   - `plans_text` (127): "для лучшей подотчётности, ... лучшего управления" repeats "лучш-", and "подотчётность" is the wrong idea here. Suggested: "Хочу внедрять информационные системы и программы в бизнес-процессы, чтобы улучшить учёт и отчётность, автоматизировать сбор статистики, упростить управление и работу — то есть повысить производительность труда."
   - Dashes: a spaced hyphen " - " is used where Russian and Kazakh need "—". This affects `meta_title` (71, 138), `sub_se_d` (98, 165), `sub_os_d` (100, 167) and `act_sport_1` (109, 176).
   - Word choice: in `sub_se_d` (98), "запуск" should be "развёртывание". In `sub_intro` (94), "Курсы, которые я прохожу" sounds like online courses; use "Дисциплины, которые я изучаю".

7. F-07: Accessibility and responsiveness, sticky header on mobile. Severity: medium.
   - Where: `src/css/style.css:15` (`scroll-padding-top: 120px`), `:47-53`, `:171-178`.
   - Problem: I measured the sticky header at 158 px tall at 375 px width (all languages) and 184 px at 320 px in Russian. That is 25-29% of a 640 px-tall screen. After clicking "Plans", the h2 lands at y=156, so at 320 px in Russian about 28 px of the heading is hidden under the header.
   - Touch targets: nav links are 19 px tall with a 2 px gap between rows. WCAG 2.1 AA doesn't require a minimum size here (2.5.5 is AAA), but this fails 2.2's 2.5.8 (24 px).
   - Fix: At `max-width: 640px`, make the header `position: static` and keep only `.lang-switch` sticky. Or raise `scroll-padding-top` to about 200 px on mobile. Give `.main-nav a` `display:inline-block; padding:6px 0`.

8. F-08: Content consistency, name order and initials. Severity: low.
   - Where: `src/js/i18n.js` `intro_name`, `meta_title`, `meta_description`, `footer_copy` (en 4/5/16/68, ru 71/72/83/135, kk 138/139/150/202); `avatar_alt` ru line 82; English fallbacks in `src/index.html` lines 7, 8, 19, 41, 134.
   - Problem: English and Russian put the surname first ("Tukubayev Kudaibergen"), Kazakh puts the given name first ("Құдайберген Тукубаев"). The "KT" avatar and initials follow given-name-first order, which contradicts the English and Russian order.
   - Fix: Use one order in all three languages. "Kudaibergen Tukubayev" is the usual English order and matches "KT". Also check the Kazakh spelling of the surname against official documents.

9. F-09: Accessibility and usability, printing. Severity: low.
   - Where: `src/css/style.css:159-165` and `src/js/app.js:54-66`.
   - Problem: Sections only fade in once scrolled into view. I checked print mode with motion allowed and no scrolling: activities, projects, plans, contact and privacy all had computed `opacity: 0`, so they come out blank in print or "Save as PDF", which a recruiter might use.
   - Fix: Add `@media print { .js-reveal .reveal { opacity: 1; transform: none; } }`, or limit the reveal rules to `@media screen and (prefers-reduced-motion: no-preference)`.

10. F-10: Security and maintainability. Severity: low.
   - Where: `src/.htaccess:11-15` and `src/index.html:5`.
   - No HSTS: after the 301 redirect, the first visit can still be downgraded. Add `Header always set Strict-Transport-Security "max-age=31536000"`, without `includeSubDomains` or `preload` on the shared infinityfreeapp.com subdomain, and only after HTTPS is confirmed working.
   - CSP in two places: the policy is written in both the meta tag and the header, which only differ by `frame-ancestors`, so they will drift apart. The header block sits inside `<IfModule mod_headers.c>` and is silently dropped if the module is missing, but test T-18 passes on the meta tag alone. Extend T-18 to check the deployed response for `content-security-policy` with `frame-ancestors 'none'`, and for `x-content-type-options`. Keep a comment that the two copies must match.

Overall: The site is in good shape for launch. The structure is clean, there are no frameworks or external requests, the CSP is strict and has no inline code, all eight `data-section` markers and the `data-testid` buttons are present, the English fallbacks in the HTML match the dictionary exactly, localStorage access is guarded, and reduced motion is respected. Body text contrast is fine (muted 6.0:1, links 5.7:1, white on teal 6.05:1). I found no secrets or private data (phone, address, grades) in the repo. Before launch, fix four things:
- the "no cookies" claim against the real InfinityFree behaviour (F-01);
- the focus ring contrast (F-02);
- the language-memory bug with `?lang=` (F-03);
- the missing Privacy link in the menu (F-04).

The Kazakh and Russian texts are mostly correct. They need one grammar fix in Kazakh, better wording for "Активности" and the plans sentence, and proper "—" dashes. Two smaller things to consider:
- Screen readers read the KK/RU/EN buttons as bare letters in the current page language. Adding `lang` and an accessible name such as `aria-label="KK, Қазақша"` would help.
- Text tied to a date ("3rd year", "Fall 2026", "now in the 3rd year") repeats across three languages and several keys, and will need updating every semester.
```

## Output used

Accepted: F-01, F-02, F-03, F-04, F-09. Corrected: F-05/F-06 (grammar and wording yes, long dash no), F-07 (one swipeable menu row instead of a static header), F-08 (Kazakh order only). Rejected: F-10 (HSTS, single CSP) and the button `lang` note. Full table with reasons and evidence in `docs/05_ai_review.md`. All changes in commit `94ed429`.

## Problems found

- F-06 suggested replacing "подотчётность", but accountability is exactly what I meant, so I kept the word and only removed the repetition.
- F-07's first fix (static header) would break my own AC-06 (language buttons always visible).
- F-08 suggested given-name-first order, but my documents and the form use surname first.

## Changes made

See `docs/05_ai_review.md`. Two new tests were added for the fixed bugs: T-19 (`?lang=` override) and T-20 (menu covers every section).

## Verification sources

- My own measurements: focus contrast, mobile header height at 320 and 375 px (139 px after the fix, headings visible), print emulation.
- Repeating the `?lang=ru` then KK then reload steps (now T-19).
- InfinityFree forum posts linked by the agent, and the live site.
- `docs/evidence/local-run-4/output.txt`: 20/20 PASS and i18n check PASS after the fixes.
