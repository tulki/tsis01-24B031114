# AI workflow and agentic review

## Context given to the agent

The review was done by a separate Claude agent (Claude Code subagent, model Claude Opus 5.5) that did not see my chat, on 2026-12-06 around 18:45. It worked read-only on the repository at commit `51e86bf`. Its prompt (full text in `ai/exchange-06.md`) gave it:

- the repository map (what each file in `src/`, `tests/` and `docs/` does);
- the requirements file `docs/requirements.csv` with FR, NFR, US and AC IDs;
- the constraints: plain HTML/CSS/JS, no external requests, public repo without private data, HTTPS only;
- the markers the automated grader needs (`data-testid`, `data-section`, `html lang`, meta tags, alt, 375 px);
- the review areas: requirements, security, accessibility (WCAG 2.1 AA), maintainability, Kazakh and Russian text quality;
- the output format: findings with ID, area, severity, file and line, suggested change.

It returned 10 findings (F-01..F-10). I checked each one myself before deciding: contrast values by measuring, the `?lang=` bug by repeating the steps, the mobile header by measuring its height, the print issue in print emulation, and the cookie claim against InfinityFree's own forum and the deployed site.

## Review findings

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | F-01: The privacy text says "no cookies", but InfinityFree sets a security cookie (`__test`) on every visitor | accepted | The claim would be false on the live site. Text now says the site itself sets no cookies and the host adds one technical security cookie, in kk/ru/en | `94ed429`, `src/js/i18n.js` privacy_text, T-10 |
| R-02 | F-02: Focus outline `#f0a500` has only about 2:1 contrast, below WCAG 1.4.11 (3:1) | accepted | Verified, keyboard users could miss the focus. Changed to `#9a5b00` (about 5:1) | `94ed429`, `src/css/style.css` `:focus-visible`, T-11 |
| R-03 | F-03: After opening a `?lang=ru` link, choosing KK is lost on reload because the URL wins | accepted | Reproduced the bug. The click now also updates `?lang=` in the URL, new test added | `94ed429`, `src/js/app.js`, T-19 |
| R-04 | F-04: The menu has no link to the privacy section, so FR-11 is not fully met | accepted | Added a Privacy menu item with `nav_privacy` in three languages and a test that every section has a header link | `94ed429`, `src/index.html`, T-20 |
| R-05 | F-09: Sections that were never scrolled into view print blank because of the reveal animation | accepted | Confirmed in print emulation. Added a print rule that shows all sections | `94ed429`, `src/css/style.css` `@media print` |
| R-06 | F-07: On mobile the sticky header is 158-184 px tall and hides headings; make it static or add more scroll padding | corrected | The problem is real, but a static header would break AC-06 (language buttons always visible). Instead the mobile menu became one swipeable row: header 139 px, headings no longer hidden, no page overflow at 320 and 375 px | `94ed429`, `src/css/style.css` mobile rules, T-06 |
| R-07 | F-05 / F-06: Fix Kazakh grammar and Russian wording, and use the long dash "—" instead of " - " | corrected | Took the grammar and wording fixes ("Мәтіндерді ... өзім тексердім", "Увлечения и достижения", plans sentence). Did not take the long dash: I keep the short hyphen in all three languages for consistency. Kept "подотчётность" because accountability is exactly what I meant | `94ed429`, `src/js/i18n.js`, `tests/check_i18n.js` |
| R-08 | F-08: Use given-name-first order "Kudaibergen Tukubayev" everywhere to match the "KT" initials | corrected | I keep the surname-first order used in my university documents and the submission form. The real inconsistency was in Kazakh only, so the Kazakh name is now also surname-first | `94ed429`, `src/js/i18n.js` intro_name |
| R-09 | F-10: Add an HSTS header and keep only one copy of the CSP | rejected | HSTS on a shared free subdomain whose HTTPS I do not control could lock visitors out if the host certificate fails. The CSP is kept both in meta and in `.htaccess` on purpose: meta still protects if the host drops the header. A comment in AGENTS.md says the copies must match | `.htaccess`, `AGENTS.md` |
| R-10 | Extra note: add `lang` and accessible names to the KK/RU/EN buttons | rejected | Low value for this deadline; the group has an accessible label "Choose language" in each language and `aria-pressed` shows the active one. Listed as a next improvement in the reflection | `src/index.html` `.lang-switch` |

Totals: 5 accepted, 3 corrected, 2 rejected.
