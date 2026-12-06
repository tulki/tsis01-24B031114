# Check of the deployed site

Date: 2026-12-06, about 18:50 (UTC+5). Browser: my Chrome on Windows, driven by Claude in Chrome. The same checks as in `tests/check_site.py` were run as JavaScript inside the live page, because the Playwright container cannot reach InfinityFree (its network only allows package registries and GitHub).

URL: https://24b031114.infinityfreeapp.com/

| Check | Result |
| --- | --- |
| Opens over HTTPS, status 200 | PASS (protocol https:, status 200) |
| `http://` redirects to `https://` | PASS (navigation to http:// ended on https://) |
| Content-Security-Policy header from `.htaccess` | PASS: `default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'; frame-ancestors 'none'` |
| `X-Content-Type-Options` / `Referrer-Policy` | PASS: `nosniff` / `no-referrer` |
| css/style.css, js/i18n.js, js/app.js, img/avatar.svg | PASS: all 200 with correct content types |
| All 8 `data-section` blocks present | PASS |
| KK button: html lang, untranslated keys, title | PASS: kk, 0, "Тукубаев Құдайберген - жеке сайт" |
| RU button | PASS: ru, 0, "Тукубаев Кудайберген - личный сайт" |
| EN button | PASS: en, 0, "Tukubayev Kudaibergen - personal website" |
| Kazakh letters display correctly (UTF-8) | PASS: "Қазақстан-Британ техникалық университеті (ҚБТУ)", document charset UTF-8 |
| Insecure `http:` references | PASS: none |
| Images without alt | PASS: 0 |

Screenshot: `deployed-desktop-en.jpg`. The mobile layout on the live site was checked on a real phone during the manual test (see `docs/04_testing.md`).

Hosting note: on the very first visit InfinityFree may add `?i=1` to the URL after its browser security check; the page itself is unchanged.
