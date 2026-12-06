# Agent instructions

## Scope

Personal website of Tukubayev Kudaibergen (KBTU) for TSIS #01. One static page in three languages (kk, ru, en). No backend, no login, no forms, no external requests. Everything in `src/` is uploaded to InfinityFree `htdocs` as it is.

Do not invent facts about the owner. Content facts are listed in `docs/02_content_privacy.md`; anything not there must not appear on the site.

## Commands

```
# local preview
cd src && python3 -m http.server 8765

# translation keys check (kk / ru / en have the same keys, HTML uses only existing keys)
node tests/check_i18n.js

# acceptance checks (Playwright + Chrome), works for local and deployed URLs
python3 tests/check_site.py http://localhost:8765/ --json out.json --shots out_dir
python3 tests/check_site.py https://24b031114.infinityfreeapp.com/
```

## Conventions

- Texts live only in `src/js/i18n.js`. Add a key to all three languages at once. In `index.html` use `data-i18n="key"` for text and `data-i18n-attr="attr:key"` for attributes; keep the English text in HTML as the no-JS fallback.
- Keep these markers: `data-testid="lang-kk|lang-ru|lang-en"` on the language buttons, `data-section` on the eight sections, `aria-pressed` on the active language button.
- No inline scripts, inline styles or `on*=` handlers: the Content-Security-Policy allows only `'self'`.
- The CSP exists twice on purpose: in the `<meta>` tag of `index.html` and as a header in `.htaccess` (which also adds `frame-ancestors`). Change both together.
- Only relative links or `https://` links. No third-party assets; if one is ever added, list it in `LICENSES.md`.
- Never commit passwords, FTP data, tokens, test logins, phone numbers, addresses, grades or documents.
- Commit messages: imperative, one change per commit.

## Acceptance criteria

The acceptance criteria are AC-01..AC-12 in `docs/requirements.csv`. A change is done when `node tests/check_i18n.js` passes and `tests/check_site.py` reports all tests PASS, locally and on the deployed HTTPS site.

- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.
