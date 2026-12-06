# Testing, security and quality

All test results are in `tests.csv`. Every acceptance criterion AC-01..AC-12 has at least one test there (traceability: the `ac_id` column).

## Automated checks

| Tool | What it checks | Evidence |
| --- | --- | --- |
| `tests/check_site.py` (Playwright, headless Chrome) | T-01..T-20: three languages and `html lang`, remembered language, menu navigation, 375 px layout in all languages, contact links, projects, privacy text, skip link, alt text, no `http://`, meta tags, `data-section`, broken links and missing files, console errors, CSP, `?lang=` override, menu coverage | `evidence/local-run-1..4/` |
| `tests/check_i18n.js` (Node) | kk/ru/en have the same keys, no empty values, HTML uses only existing keys; a negative run on a broken copy fails as expected | `evidence/local-run-3/output.txt` |
| Same checks as JavaScript in the live page (Chrome) | T-21: HTTPS, http to https redirect, security headers, assets, languages, UTF-8 on the deployed site | `evidence/deployed/deployed-check.md` |

Test runs:

| Run | Build | Result |
| --- | --- | --- |
| local-run-1 | first version + real GitHub links | 17/18, T-18 FAIL (no CSP) |
| local-run-2 | after CSP fix | 18/18 |
| local-run-3 | after refactoring | 18/18, i18n check PASS |
| local-run-4 | after agentic review fixes, T-19 and T-20 added | 20/20, i18n check PASS |
| deployed | https://24b031114.infinityfreeapp.com/ | all checks PASS |

Browser coverage: Chrome (desktop, headless and my own Chrome on Windows) and the tester's phone browser (see below).

## Manual user testing

- **Who:** a friend of mine (name not published, he did not take part in building the site).
- **When:** 2026-12-06, about 19:00-19:05 (UTC+5), on the live site https://24b031114.infinityfreeapp.com/.
- **Device:** his own phone. He did not report the phone model or browser, so I do not list them.
- **Task list I sent him:** (1) switch KK / RU / EN and look for text left in another language; (2) scroll to the end: no sideways scrolling, readable without zoom, language buttons visible; (3) use the menu (Plans, Contact) and check the heading is not hidden; (4) tap email and GitHub; (5) choose KK, close the site and open it again; (6) if he knows Kazakh, look for mistakes.
- **His answers (in Telegram, translated from Russian), with phone screenshots he sent me:**
  - "Everything works, without any problems. All buttons work well."
  - "And the language does not change when I come back in." (point 5)
  - "The page does not move sideways." (point 2)
  - "Plans and contacts work." (point 3)
  - "The email opened." (point 4)
- **Not checked by him:** the GitHub link (he forgot it); it is covered by automated test T-08.
- **Defects found:** none.
- **Not covered:** he did not comment on the Kazakh text (point 6), so the Kazakh translation was checked only by the AI review (F-05). This is listed as a known limitation.

## Defects and corrections

| Defect | Found by | Fix | Verified by |
| --- | --- | --- | --- |
| No Content-Security-Policy (NFR-04) | T-18 in local-run-1 | CSP meta tag + headers in `.htaccess`, commit `f5749b3` | T-18 PASS in local-run-2, header seen on live site (T-21) |
| GitHub links were placeholders `https://github.com/` | my review of the first output | real profile and repository links, commit `937bb39` | T-08, T-09 |
| Privacy text claimed "no cookies", but InfinityFree sets a security cookie | agentic review F-01 | honest wording in kk/ru/en, commit `94ed429` | T-10 |
| Focus outline contrast about 2:1 | agentic review F-02 | darker outline `#9a5b00`, commit `94ed429` | T-11 and manual contrast measurement |
| `?lang=` link overrode the visitor's later choice | agentic review F-03 | click updates `?lang=` in the URL, commit `94ed429` | new T-19 |
| Privacy section missing from the menu | agentic review F-04 | menu item added, commit `94ed429` | new T-20 |
| Mobile sticky header too tall, headings hidden | agentic review F-07 | one swipeable menu row, header 139 px, commit `94ed429` | T-06, measurement in 320/375 px |
| Hidden sections in print | agentic review F-09 | `@media print` rule, commit `94ed429` | print emulation |
| Kazakh grammar and Russian wording | agentic review F-05/F-06 | text fixes, commit `94ed429` | `check_i18n.js`, T-01..T-03 |

## HTTPS, input validation, secrets, authentication, failure handling, backup

- **HTTPS:** the site is only served over HTTPS (shared InfinityFree certificate for free subdomains); `.htaccess` redirects `http://` to `https://` (checked on the live site, T-21). All links and assets are relative or `https://` (T-13).
- **Content-Security-Policy:** only `'self'` for scripts, styles and images, no inline code, `object-src 'none'`, `form-action 'none'`; header version adds `frame-ancestors 'none'`. Also `X-Content-Type-Options: nosniff`, `Referrer-Policy: no-referrer`.
- **Input validation:** the site has no forms. The only input is the `?lang=` URL parameter and the saved `localStorage` value; both are accepted only if they are exactly `kk`, `ru` or `en`, otherwise ignored. Texts are inserted with `textContent`, never as HTML, so no injection is possible.
- **Secrets:** no passwords, FTP data, tokens or keys in the repository or its history. The hosting password was regenerated and is not stored anywhere in the project.
- **Authentication:** none (`has_auth: false`), so there is no private area and no private content on the site.
- **Graceful failure:** without JavaScript the full English text is shown (it is in the HTML). If `localStorage` is blocked, the switcher still works, the choice is just not saved. If `IntersectionObserver` is missing or reduced motion is on, all sections are shown without animation.
- **Backup:** the source is in GitHub with the full history and the `v1.0` tag; the site can be redeployed from `src/` at any time.
