---
id: 4
date: 2026-12-06
tool: Claude (claude.ai, agent with a Linux workspace)
model: Claude Opus 5.5
stage: debugging
---
## Prompt summary

Find why T-18 fails (no Content-Security-Policy), fix it without `'unsafe-inline'` and without breaking the language switcher or the animation, and rerun all checks. I also sent a screenshot of the InfinityFree account form.

## Exact prompt

```
24b031114.infinityfreeapp.com
не вижу инфу насчет сертификата.

промпт:
"Debugging. T-18 fails: there is no Content-Security-Policy (NFR-04). Find the cause, fix it without breaking the language switcher or the reveal animation (no 'unsafe-inline'), and rerun the full check to prove the fix and that nothing else broke."
```

(A screenshot of the InfinityFree "Create Account" form was attached. It is not stored in the repository because it showed the hosting password.)

## Complete response

The assistant searched `index.html` for inline scripts, inline styles and `on*=` handlers (none found), added the CSP meta tag and headers, reran the full check and a separate animation check, and committed `f5749b3`. Reply (in Russian):

```
T-18 починил, сейчас 18 из 18. Коммит запушен.

## Debugging: что было и как починил

**Причина.** В первой версии Content-Security-Policy просто не было: ни `<meta>` в HTML, ни заголовка от сервера. Сначала проверил, что строгая политика ничего не сломает. Inline-скриптов, inline-стилей и обработчиков вида `onclick=` на странице нет, весь JS и CSS подключён отдельными файлами. Значит, `'unsafe-inline'` не нужен.

**Что изменил:**
- `src/index.html`: добавил `<meta http-equiv="Content-Security-Policy">`. Скрипты, стили и картинки разрешены только со своего домена, `object-src 'none'`, `base-uri 'self'`, `form-action 'none'`.
- `src/.htaccess`: та же политика плюс `frame-ancestors 'none'` уже заголовком от сервера. Эта директива внутри meta не работает. Ещё добавил `X-Content-Type-Options: nosniff` и `Referrer-Policy: no-referrer`.

**Доказательство** лежит в `docs/evidence/local-run-2/`:
- полный прогон: **18/18 PASS**. T-18 показывает политику в meta, всё остальное по-прежнему проходит.
- отдельная проверка анимации без reduced motion: `js-reveal` включается, после прокрутки показаны 7 из 7 секций, переключение на RU работает, ошибок в консоли и нарушений CSP нет.
- скриншоты мобилки на 3 языках и skip link.

## InfinityFree
⚠️ На твоём скриншоте виден пароль хостинга. Прежде чем нажать Create Account, нажми кнопку обновления справа от пароля, чтобы он сменился. Этот скриншот я в репо и в отчёты не кладу.

Про сертификат. Он появится, когда аккаунт будет создан:
1. Нажми Create Account и подожди, пока статус станет Active. Обычно это несколько минут.
2. В клиентской зоне открой этот аккаунт. В меню будет **SSL Certificates**: New SSL Certificate, выбери `24b031114.infinityfreeapp.com`, проверка пройдёт сама, потом Install.
3. Если не найдёшь, пришли скриншот страницы аккаунта.

## Следующий этап: refactoring. Отправь как есть:
```

followed by the refactoring prompt used in exchange 5.

## Output used

- The CSP meta tag in `src/index.html` and the header block in `src/.htaccess`.
- The warning about the visible hosting password (I regenerated it).

## Problems found

- The SSL instructions were again not right for a free subdomain (the panel refused a custom certificate; HTTPS was already provided).
- Having the CSP in two places can drift apart (later raised by the review, R-09).

## Changes made

- No SSL certificate was issued; documented in `06_deployment.md`.
- A note in `AGENTS.md` that both CSP copies must be changed together.

## Verification sources

- `docs/evidence/local-run-2/output.txt` (18/18) and `reveal-check.txt` (animation works, no CSP violations).
- On the live site the CSP header was seen in the response (T-21, `docs/evidence/deployed/deployed-check.md`).
