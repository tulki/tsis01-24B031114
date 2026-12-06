"""Automated checks for the TSIS #01 website.

Usage: python3 tests/check_site.py URL [--json out.json] [--shots DIR]
Runs headless Chromium (Playwright) and prints PASS/FAIL per test.
"""
import argparse
import asyncio
import json
import re
import sys
from urllib.parse import urljoin, urlparse

from playwright.async_api import async_playwright

SECTIONS = ["intro", "education", "subjects", "activities", "projects", "plans", "contact", "privacy"]
LANGS = ["kk", "ru", "en"]

results = []


def record(test_id, ac_id, category, ok, detail):
    results.append({"test_id": test_id, "ac_id": ac_id, "category": category,
                    "result": "PASS" if ok else "FAIL", "detail": detail})


async def texts_match(page, lang):
    """Every [data-i18n] element shows the dictionary text for lang."""
    return await page.evaluate(
        """(lang) => {
            const d = window.I18N[lang];
            const bad = [];
            document.querySelectorAll('[data-i18n]').forEach(el => {
                const k = el.getAttribute('data-i18n');
                if (el.textContent !== d[k]) bad.push(k);
            });
            return bad;
        }""", lang)


async def main(url, json_out, shots):
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        ctx = await browser.new_context(viewport={"width": 1280, "height": 900}, reduced_motion="reduce")
        page = await ctx.new_page()
        console_errors = []
        page.on("console", lambda m: console_errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: console_errors.append(str(e)))
        resp = await page.goto(url, wait_until="networkidle")

        # T-01..T-03 language switching
        for tid, ac, lang in [("T-01", "AC-01", "ru"), ("T-02", "AC-02", "kk"), ("T-03", "AC-03", "en")]:
            if lang == "en":
                await page.click('[data-testid="lang-ru"]')
            await page.click(f'[data-testid="lang-{lang}"]')
            html_lang = await page.evaluate("document.documentElement.lang")
            bad = await texts_match(page, lang)
            pressed = await page.get_attribute(f'[data-testid="lang-{lang}"]', "aria-pressed")
            title = await page.title()
            ok = html_lang == lang and not bad and pressed == "true"
            record(tid, ac, "language", ok,
                   f"html lang={html_lang}, untranslated keys={bad}, aria-pressed={pressed}, title='{title}'")
            if shots:
                await page.screenshot(path=f"{shots}/t-{lang}-desktop.png")

        # T-04 remember language after reload
        await page.click('[data-testid="lang-kk"]')
        await page.reload(wait_until="networkidle")
        html_lang = await page.evaluate("document.documentElement.lang")
        record("T-04", "AC-04", "language", html_lang == "kk", f"after reload html lang={html_lang}")
        await page.click('[data-testid="lang-en"]')

        # T-05 menu link to education
        await page.click('nav a[href="#education"]')
        await page.wait_for_timeout(600)
        in_view = await page.evaluate("""() => {
            const r = document.querySelector('[data-section="education"]').getBoundingClientRect();
            return r.top < window.innerHeight && r.bottom > 0; }""")
        edu_text = await page.inner_text('[data-section="education"]')
        ok = in_view and "KBTU" in edu_text and "Lyceum" in edu_text and "Computer Systems and Software" in edu_text
        record("T-05", "AC-05", "navigation", ok, f"hash={await page.evaluate('location.hash')}, in viewport={in_view}")

        # T-07 / T-08 contact links
        mail = await page.get_attribute('[data-section="contact"] a[href^="mailto:"]', "href")
        record("T-07", "AC-07", "links", mail == "mailto:k_tukubayev@kbtu.kz", f"mailto href={mail}")
        gh = page.locator('[data-section="contact"] a[href*="github.com"]')
        gh_href = await gh.get_attribute("href")
        gh_target = await gh.get_attribute("target")
        gh_rel = await gh.get_attribute("rel") or ""
        ok = gh_href.startswith("https://github.com/") and gh_href != "https://github.com/" and gh_target == "_blank" and "noopener" in gh_rel
        record("T-08", "AC-08", "links", ok, f"href={gh_href}, target={gh_target}, rel={gh_rel}")

        # T-09 projects
        proj = await page.evaluate("""() => {
            const s = document.querySelector('[data-section="projects"]');
            const cards = [...s.querySelectorAll('.card')];
            return {n: cards.length,
                    complete: cards.every(c => c.querySelector('h3')?.textContent.trim() && c.querySelector('p')?.textContent.trim()),
                    links: [...s.querySelectorAll('a')].map(a => a.href)}; }""")
        ok = proj["n"] >= 3 and proj["complete"] and all(h.startswith("https://") for h in proj["links"])
        record("T-09", "AC-09", "content", ok, f"cards={proj['n']}, complete={proj['complete']}, links={proj['links']}")

        # T-10 privacy statement in every language
        missing = []
        for lang in LANGS:
            await page.click(f'[data-testid="lang-{lang}"]')
            t = (await page.inner_text('[data-section="privacy"]')).lower()
            if "localstorage" not in t or "cookie" not in t:
                missing.append(lang)
        await page.click('[data-testid="lang-en"]')
        record("T-10", "AC-10", "privacy", not missing, f"languages missing cookie/localStorage words: {missing}")

        # T-11 skip link is first Tab stop and visible
        await page.goto(url, wait_until="networkidle")
        await page.keyboard.press("Tab")
        focused = await page.evaluate("""() => { const a = document.activeElement;
            const r = a.getBoundingClientRect();
            return {cls: a.className, href: a.getAttribute('href'), top: r.top, h: r.height,
                    outline: getComputedStyle(a).outlineStyle}; }""")
        ok = focused["cls"] == "skip-link" and focused["top"] >= 0 and focused["h"] > 0
        record("T-11", "AC-11", "accessibility", ok, f"focused={focused}")
        if shots:
            await page.screenshot(path=f"{shots}/t11-skip-link.png", clip={"x": 0, "y": 0, "width": 640, "height": 120})

        # T-12 alt text
        imgs = await page.evaluate("[...document.images].map(i => ({src: i.getAttribute('src'), alt: i.getAttribute('alt')}))")
        bad = [i for i in imgs if not (i["alt"] or "").strip()]
        record("T-12", "AC-12", "accessibility", imgs and not bad, f"images={len(imgs)}, without alt={bad}")

        # T-13 no insecure http:// links or assets
        insecure = await page.evaluate("""() => [...document.querySelectorAll('[href],[src]')]
            .map(e => e.getAttribute('href') || e.getAttribute('src'))
            .filter(v => /^http:/i.test(v))""")
        html_src = await (await ctx.request.get(url)).text()
        insecure += re.findall(r"""(?:href|src)=["']http://[^"']*""", html_src)
        record("T-13", "", "security", not insecure, f"insecure references={insecure}")

        # T-14 meta tags
        meta = await page.evaluate("""() => ({
            charset: document.querySelector('meta[charset]')?.getAttribute('charset'),
            viewport: document.querySelector('meta[name=viewport]')?.getAttribute('content'),
            title: document.title, docCharset: document.characterSet})""")
        ok = (meta["charset"] or "").lower() == "utf-8" and "width=device-width" in (meta["viewport"] or "") and len(meta["title"]) > 10
        record("T-14", "", "metadata", ok, str(meta))

        # T-15 all data-section blocks
        present = await page.evaluate("[...document.querySelectorAll('[data-section]')].map(s => s.dataset.section)")
        missing = [s for s in SECTIONS if s not in present]
        record("T-15", "", "structure", not missing, f"present={present}, missing={missing}")

        # T-16 broken local links and missing files
        refs = await page.evaluate("""() => [...document.querySelectorAll('a[href],link[href],script[src],img[src]')]
            .map(e => e.getAttribute('href') || e.getAttribute('src'))""")
        broken = []
        for ref in refs:
            if ref.startswith("#"):
                if ref != "#" and not await page.query_selector(ref):
                    broken.append(ref)
            elif ref.startswith("mailto:"):
                continue
            elif urlparse(urljoin(url, ref)).netloc == urlparse(url).netloc:
                r = await ctx.request.get(urljoin(url, ref))
                if r.status != 200:
                    broken.append(f"{ref} -> {r.status}")
        record("T-16", "", "links", not broken, f"checked={len(refs)}, broken={broken}")

        # T-06 mobile 375 px, all languages
        mob = await browser.new_context(viewport={"width": 375, "height": 812}, reduced_motion="reduce",
                                        is_mobile=True, has_touch=True)
        mp = await mob.new_page()
        await mp.goto(url, wait_until="networkidle")
        overflow = {}
        buttons_visible = True
        for lang in LANGS:
            await mp.click(f'[data-testid="lang-{lang}"]')
            overflow[lang] = await mp.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
            await mp.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            await mp.wait_for_timeout(200)
            buttons_visible = buttons_visible and await mp.is_visible(f'[data-testid="lang-{lang}"]') and \
                await mp.evaluate(f"""() => {{ const r = document.querySelector('[data-testid="lang-{lang}"]').getBoundingClientRect();
                    return r.top >= 0 && r.bottom <= window.innerHeight; }}""")
            if shots:
                await mp.evaluate("window.scrollTo(0, 0)")
                await mp.screenshot(path=f"{shots}/t06-mobile-{lang}.png", full_page=True)
        ok = all(v <= 0 for v in overflow.values()) and buttons_visible
        record("T-06", "AC-06", "responsive", ok, f"horizontal overflow px={overflow}, lang buttons in view after scroll={buttons_visible}")

        # T-17 no JavaScript errors
        record("T-17", "", "error handling", not console_errors, f"console errors={console_errors}")

        # T-18 Content-Security-Policy present (NFR-04)
        csp = await page.evaluate("document.querySelector('meta[http-equiv=\"Content-Security-Policy\"]')?.content || ''")
        header_csp = resp.headers.get("content-security-policy", "") if resp else ""
        record("T-18", "", "security", bool(csp or header_csp), f"meta CSP='{csp}', header CSP='{header_csp}'")

        # T-19 a shared ?lang= link does not override a later choice (review finding F-03)
        lp = await ctx.new_page()
        base = url.split("?")[0]
        await lp.goto(base + "?lang=ru", wait_until="networkidle")
        await lp.click('[data-testid="lang-kk"]')
        await lp.reload(wait_until="networkidle")
        got = await lp.evaluate("document.documentElement.lang")
        record("T-19", "AC-04", "language", got == "kk", f"opened ?lang=ru, clicked KK, reloaded: html lang={got}, url={lp.url}")

        # T-20 menu links to every section (FR-11); intro is reached by the name link
        nav = await page.evaluate("""() => [...document.querySelectorAll('header a[href^="#"]')].map(a => a.getAttribute('href').slice(1))""")
        missing = [s for s in SECTIONS if s not in nav]
        record("T-20", "", "navigation", not missing, f"header links={nav}, sections without a link={missing}")

        await browser.close()

    results.sort(key=lambda r: r["test_id"])
    width = max(len(r["detail"]) for r in results)
    for r in results:
        print(f"{r['test_id']:5} {r['ac_id']:6} {r['category']:15} {r['result']:4}  {r['detail'][:200]}")
    passed = sum(r["result"] == "PASS" for r in results)
    print(f"\n{passed}/{len(results)} passed against {url}")
    if json_out:
        with open(json_out, "w", encoding="utf-8") as f:
            json.dump({"url": url, "results": results}, f, ensure_ascii=False, indent=2)
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--json")
    ap.add_argument("--shots")
    a = ap.parse_args()
    sys.exit(asyncio.run(main(a.url, a.json, a.shots)))
