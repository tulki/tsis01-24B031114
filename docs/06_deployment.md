# Deployment and launch

## Hosting platforms (all must use HTTPS)

| Platform | Use | HTTPS |
| --- | --- | --- |
| InfinityFree (free plan, free subdomain) | hosts the website | yes, system-wide certificate for free subdomains, http redirects to https |
| GitHub | public source repository | yes |

No domain or hosting was bought.

## Public URL

https://24b031114.infinityfreeapp.com/

## Release tag

`v1.0` in https://github.com/tulki/tsis01-24B031114. The full 40-character SHA of `v1.0` is given in the submission form (`git rev-parse v1.0`).

## Launch date

2026-12-06. Account and subdomain created around 18:35, files uploaded and site live around 18:46 (UTC+5).

## Screenshots

- `evidence/deployed/deployed-desktop-en.jpg` - the live site in Chrome.
- `evidence/local-run-4/t06-mobile-kk.png`, `t06-mobile-ru.png`, `t06-mobile-en.png` - 375 px layout of the release build.

## Steps

1. Created an InfinityFree account and the free subdomain `24b031114.infinityfreeapp.com`.
2. Tried to add an SSL certificate: the panel says free subdomains no longer support custom certificates and are protected by a system-wide certificate, so no action was needed.
3. Zipped the contents of `src/` (including `.htaccess`), uploaded to `htdocs` with the File Manager and extracted it; removed the default InfinityFree start page.
4. Checked the live site (see below).

## Checks on hosted site

Done on 2026-12-06 in Chrome, details in `evidence/deployed/deployed-check.md` (T-21): HTTPS 200, `http://` redirects to `https://`, CSP / nosniff / referrer headers present, all four assets 200, all 8 sections present, KK / RU / EN switching with correct `html lang` and titles, Kazakh letters correct (UTF-8), no `http:` references, all images have alt. The mobile layout on the live site was checked on a real phone during the manual test (`04_testing.md`).

## Hosting limitations

- On the first visit InfinityFree runs a browser security check, adds a `__test` cookie and may add `?i=1` to the URL. Clients without JavaScript or cookies (some bots) cannot open the site.
- A new subdomain can take time to be visible everywhere because of DNS caching.
- No custom SSL certificate on free subdomains; the shared certificate is used.
- Free plan limits (daily hits, CPU) and possible short downtime; no server-side logs.
