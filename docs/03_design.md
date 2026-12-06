# Design

## Sitemap and wireframes

- Sitemap: `diagrams/sitemap.mmd` (rendered `diagrams/sitemap.png`).
- Desktop wireframe: `diagrams/wireframe-desktop.mmd` (`.png`).
- Mobile wireframe (375 px): `diagrams/wireframe-mobile.mmd` (`.png`).

The site is one page with eight sections. The header with the menu and the KK / RU / EN buttons stays at the top on every screen size.

## UML diagrams

- Sequence diagram of loading the page and switching the language: `diagrams/sequence-language.mmd`.
- Component diagram of the files and how they depend on each other: `diagrams/components.mmd`.

Both are Mermaid sources and can be edited as text. PNG renders are next to them, made with mermaid-cli.

## Architecture and page structure

Static site, no backend and no build step. Files in `src/` are uploaded to `htdocs` as they are.

| File | Role |
| --- | --- |
| `index.html` | Semantic page: `header`, `nav`, `main`, one `section` per `data-section`, `footer`. Every text node has a `data-i18n` key. English text is in the HTML as a fallback when JavaScript is off. |
| `css/style.css` | All presentation: CSS variables, grid, responsive rules, focus styles, reduced motion. |
| `js/i18n.js` | One object with three dictionaries `kk`, `ru`, `en` with the same keys. This is the only place where content lives. |
| `js/app.js` | Picks the language, fills texts, sets `html lang`, title and meta description, saves the choice, small reveal animation. |
| `img/avatar.svg` | My own SVG with initials, also used as favicon. |
| `.htaccess` | Redirects HTTP to HTTPS on InfinityFree. |

## Navigation

The menu contains anchor links to `#education`, `#subjects`, `#activities`, `#projects`, `#plans`, `#contact`. The privacy statement is linked from the footer. A "Skip to content" link is the first focusable element. Since it is one page, a visitor can never get lost when switching language: the scroll position stays the same.

## Language switching

1. On load `app.js` takes the language from `?lang=` in the URL, then from `localStorage`, then from the browser language (`kk`, `ru`), otherwise `en`.
2. It replaces the text of every element with `data-i18n="key"` (and `data-i18n-attr` for `aria-label`, `alt`, `content`).
3. It sets `<html lang>` to `kk`, `ru` or `en`, updates `<title>` and the meta description, and marks the active button with `aria-pressed="true"`.
4. A click on a button with `data-testid="lang-kk|lang-ru|lang-en"` repeats steps 2 and 3 and saves the choice.

The flow is shown in `diagrams/sequence-language.mmd`.

## Storage

Only one value is stored: `localStorage["lang"]`. The site sets no cookies (the InfinityFree security check adds its own `__test` cookie), and there is no database and no form. Source files are backed up in the GitHub repository.

## Design decisions and trade-offs

**D-01. One page with a client-side dictionary instead of three separate HTML files per language.**
- Gain: one structure for all languages, so translations cannot drift apart; adding a fact means editing one file; switching is instant and keeps the scroll position.
- Cost: without JavaScript only the English fallback is shown; search engines mostly see English. For a small personal site this is acceptable.

**D-02. Plain HTML, CSS and JavaScript without a CSS framework or libraries.**
- Gain: no external requests, nothing to license, a strict Content-Security-Policy is possible, page weight stays small, I can explain every line.
- Cost: more CSS written by hand and no ready components. With one page this is a small amount of code.

**D-03. `mailto:` link instead of a contact form.**
- Gain: no backend, no input to validate on a server, no stored personal data, no spam handling.
- Cost: the university email is visible to bots, and visitors need a mail client. I accept it because it is a university address.

## Reused components

None. No frameworks, fonts, icons or images from other people are used. The avatar SVG was made for this site. See LICENSES.md.
