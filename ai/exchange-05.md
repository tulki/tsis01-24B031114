---
id: 5
date: 2026-12-06
tool: Claude (claude.ai, agent with a Linux workspace)
model: Claude Opus 5.5
stage: refactoring
---
## Prompt summary

Make the translation layer easier to maintain without changing behaviour: a script that fails on different keys or unknown HTML keys, a simpler `app.js`, and a full rerun of the checks.

## Exact prompt

```
промпт:
"Refactoring. Make the translation layer easier to maintain without changing behaviour: add a script (tests/check_i18n.js) that fails when kk/ru/en have different keys or the HTML uses a key that does not exist, simplify app.js where it is needlessly complex, then rerun all checks to prove nothing changed for the visitor."
```

(Two screenshots of the InfinityFree panel were attached: the SSL dialog and the account overview.)

## Complete response

The assistant wrote `tests/check_i18n.js`, rewrote `src/js/app.js`, ran the key check, a negative check on a broken copy and the full Playwright check (`docs/evidence/local-run-3/output.txt`), committed `51e86bf`, and also filled README.md, AGENTS.md, LICENSES.md and submission.json (commits `c46abbb`, `4e07d09`). It launched the review agent for exchange 6. Reply (in Russian):

```
Сертификат делать не нужно. Как написано в окне, бесплатные поддомены уже под общим системным HTTPS, так что окно просто закрой.

## Refactoring: результат (`docs/evidence/local-run-3/output.txt`)

**Что сделал:**
- Новый `tests/check_i18n.js`. Он падает, если у kk/ru/en разный набор ключей, если какое-то значение пустое или если в HTML используется ключ, которого нет в словаре. Проверяет и `data-i18n`, и `data-i18n-attr`.
- Упростил `src/js/app.js`:
  - выбор языка теперь один список кандидатов (`?lang`, сохранённый, браузерный) с фильтром вместо трёх `if`
  - вместо трёх обработчиков, по одному на кнопку, теперь один на весь переключатель
  - `getAttribute` заменил на `dataset`
  - localStorage вынес в маленький объект с try/catch

**Доказательство, что для посетителя ничего не поменялось:**
node tests/check_i18n.js -> keys per language: 65; keys used in HTML: 63 -> PASS
негативная проверка (удалил kk-ключ nav_plans и вписал в HTML опечатку plans_titel):
  FAIL - kk: missing key nav_plans / index.html uses unknown key plans_titel -> exit=1
python3 tests/check_site.py -> 18/18 passed

Нашёл и свою ошибку: в ответе на implementation я написал, что ключей 78. На самом деле их 65. Запишу это в exchange-02 в раздел "Problems found".

**Ещё сделал по ходу:** заполнил README.md, AGENTS.md (команды, конвенции, критерии), LICENSES.md и submission.json. Всё запушено, в репо уже 11 коммитов.

**Review:** уже запустил отдельного агента. Он без моего контекста смотрит код по требованиям, безопасности, доступности, поддерживаемости и качеству kk/ru текстов. Когда он закончит, разберу находки на принятые, исправленные и отклонённые. Потом соберу архив для загрузки.

**Пока ждём, найди тестера.** Это обязательный ручной тест с другим человеком, лучше с тем, кто знает казахский. Ему надо будет открыть сайт с телефона и проверить 5 пунктов, их пришлю вместе с деплоем.
```

## Output used

- `tests/check_i18n.js` (now part of the done criteria in AGENTS.md).
- The simplified `app.js` (one delegated click listener, guarded storage, candidate list for the language).
- README.md, AGENTS.md, LICENSES.md, submission.json drafts.

## Problems found

- The refactored `app.js` still let `?lang=` in the URL override the visitor's later choice; this old behaviour was kept by the refactoring and only found by the review (F-03).
- The response corrected its own earlier mistake (78 vs 65 keys).

## Changes made

- `?lang=` behaviour fixed after the review (exchange 6, test T-19).
- `submission.json` known limitations updated after deployment and the manual test.

## Verification sources

- `docs/evidence/local-run-3/output.txt`: key check PASS, negative check exit 1, Playwright 18/18.
