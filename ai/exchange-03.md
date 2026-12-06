---
id: 3
date: 2026-12-06
tool: Claude (claude.ai, agent with a Linux workspace)
model: Claude Opus 5.5
stage: testing
---
## Prompt summary

Write an automated Playwright check that covers every acceptance criterion it can, plus technical checks, run it on the local build, report real PASS / FAIL and list what must be checked by hand. I also gave the repository URL and asked about InfinityFree.

## Exact prompt

```
во-первых: https://github.com/tulki/tsis01-24B031114 (правильно название репо?)
во-вторых: мне нужно создать аккаунт в этом InfinityFree? или что ещё?
в-третьих, промпт: "Testing. Write an automated Playwright check (tests/check_site.py) that runs against a URL and verifies every acceptance criterion it can (AC-01..AC-12 from docs/requirements.csv) plus: no http:// links or assets, no broken local links, meta charset/viewport/title, no horizontal scroll at 375 px in all three languages, every data-section present. Run it against the local build, report PASS/FAIL per test with real output, and list what can only be checked by hand."
```

## Complete response

The assistant pushed the local history to GitHub, replaced the placeholder GitHub links (commit `937bb39`), wrote `tests/check_site.py` (commit `df15661`), ran it and saved the output to `docs/evidence/local-run-1/`. Reply (in Russian):

```
Название репо правильное, всё запушил: 7 коммитов уже на GitHub. Ссылки на GitHub на сайте заменил на `github.com/tulki` и на сам репо.

## Testing: результат

Написал `tests/check_site.py`. Он открывает сайт в headless Chrome через Playwright и проверяет каждый AC, который можно проверить автоматически, плюс технические проверки. Прогнал на локальной сборке, вывод сохранён в `docs/evidence/local-run-1/`:

T-01  AC-01  language        PASS  html lang=ru, untranslated keys=[], aria-pressed=true
T-02  AC-02  language        PASS  html lang=kk, untranslated keys=[], aria-pressed=true
T-03  AC-03  language        PASS  html lang=en, untranslated keys=[], aria-pressed=true
T-04  AC-04  language        PASS  after reload html lang=kk
T-05  AC-05  navigation      PASS  hash=#education, in viewport=True
T-06  AC-06  responsive      PASS  horizontal overflow px={'kk': 0, 'ru': 0, 'en': 0}
T-07  AC-07  links           PASS  mailto href=mailto:k_tukubayev@kbtu.kz
T-08  AC-08  links           PASS  href=https://github.com/tulki, target=_blank, rel=noopener noreferrer
T-09  AC-09  content         PASS  cards=4, complete=True, links only https
T-10  AC-10  privacy         PASS  all 3 languages mention cookie and localStorage
T-11  AC-11  accessibility   PASS  first Tab = skip-link, visible, top=8px
T-12  AC-12  accessibility   PASS  images=1, without alt=[]
T-13         security        PASS  insecure references=[]
T-14         metadata        PASS  utf-8, viewport, title ok
T-15         structure       PASS  all 8 data-section present
T-16         links           PASS  checked=17, broken=[]
T-17         error handling  PASS  console errors=[]
T-18         security        FAIL  meta CSP='', header CSP=''

17/18 passed against http://localhost:8765/

**Нашёлся один настоящий дефект, T-18:** нет Content-Security-Policy, а NFR-04 его требует. Его разберём на этапе debugging.

**Руками проверить можно только это:**
- правильность казахского текста (нужен человек, который знает казахский)
- работу на настоящем телефоне и в другом браузере (Safari или Firefox)
- HTTPS и редирект с http на уже выложенном сайте
- ручной тест с другим человеком
- что текст читается и понятен человеку

## InfinityFree: да, нужен аккаунт

1. Зайди на infinityfree.com и зарегистрируйся, подтверди почту.
2. Create Account, выбери **бесплатный поддомен**. Имя, например, `kudaibergen` или `24b031114`, домен любой из списка. Пароль хостинга нигде не публикуй.
3. Когда аккаунт активируется, пришли мне адрес сайта.
4. В панели открой **SSL Certificates** и выпусти бесплатный сертификат для поддомена. Это может занять несколько минут.
5. Загрузку файлов сделаем, когда починим CSP. Дам архив и инструкцию.

## Следующий этап: debugging. Отправь как есть:
```

followed by the debugging prompt used in exchange 4. The full raw output of the run is in `docs/evidence/local-run-1/output.txt`.

## Output used

- `tests/check_site.py` with T-01..T-18, used for every later run.
- The list of manual checks (became the task list for my tester).
- InfinityFree setup steps 1-3 and 5.

## Problems found

- Step 4 (issue an SSL certificate) was wrong for my case: the InfinityFree panel said free subdomains no longer support custom certificates and are covered by a system-wide certificate.
- T-18 failed: no CSP (real defect).

## Changes made

- Skipped the SSL step; HTTPS works through the shared certificate (checked in T-21).
- T-18 became the debugging task (exchange 4).

## Verification sources

- Raw test output in `docs/evidence/local-run-1/output.txt` and `results.json`.
- The InfinityFree control panel message about SSL for free subdomains.
