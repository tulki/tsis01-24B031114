---
id: 1
date: 2026-12-06
tool: Claude (claude.ai, agent with a Linux workspace)
model: Claude Opus 5.5
stage: planning
---
## Prompt summary

I gave the assistant the assignment files (lesson slides "Lesson 14 - Software Engineering - TSIS 01.pdf", "TSIS #01 Submission Guide.pdf", the template zip, the saved MS Forms page and a screenshot of the Teams assignment) and asked what the requirements are and how to start. Then I answered its four planning questions.

## Exact prompt

Message 1 (18:13, in Russian, with the five files attached):

```
чо, давай делать. какие там требования, тосибоси?
```

Message 2, my answers to its questions (18:20):

```
Контент: если хочешь, я могу вытащить тебя из проекта, ты увидишь всё что нужно. но давай ещё сам скажу: закончил 134 Лицей, направление было "Математика-Физика-Информатика", закончил на красный аттестат, ент (Мат-Инф) сдал на 128 баллов, поступил в кбту в 2024 году, на направление "Вычислительная техника и программное обеспечение". Если нужно, можно указать что выигрывал городскую олимпиаду по истории (3 место в городе, 1 место в районе). Занимаюсь настольным теннисом, бегаю, хожу в зал. Болею за Кайрат. Увлекаюсь в каком-то смысле автоматизацией, создаю софт для облегчения тех или иных процессов, например скрипт (бот в тг) для сбора статистики канала в тт друга, сайт (чисто html) для сбора статистики матча по нт, есть проект maptA, в будущем (и вообще), собираюсь внедрять информационные системы (и софт естесна) в бизнес процессы, для а. лучшей подотчетности б. сбора статистики в. лучшего управления д. упрощения и облегчения процессов (повышение продуктивности труда)
GitHub: Создам пустой сам
Тестер: Найду человека сегодня
Ревью: Отдельный субагент
```

## Complete response

Response to message 1 (in Russian):

```
Дедлайн сегодня в 23:59, осталось ~5ч45м. Объём большой, но реальный. Вот что требуют:

**Сайт** (личный сайт-визитка, собранный с ИИ)
- Хостинг InfinityFree, бесплатный поддомен, обязательно **HTTPS**. Ничего не покупать.
- 3 языка kk/ru/en, переключатель на каждой странице, адаптив под телефон.
- Разделы: intro, education (KBTU, специальность, школа), subjects (пройденные предметы), activities (хобби, достижения), projects, plans, contact, privacy.
- Маркеры для автопроверки скриптом: `data-testid="lang-kk/ru/en"`, при переключении меняется `<html lang>`, блоки с `data-section`, у всех картинок alt, нет горизонтального скролла на 375px, никаких http-ссылок.
- Нельзя: телефон, адрес, оценки, документы, личные фото.

**Репо** - публичный GitHub `tsis01-24B031114` по шаблону, коммиты по ходу работы (не одним махом), тег `v1.0`.
- docs: 8 md-файлов (требования, приватность, дизайн, тесты, AI-ревью, деплой, рефлексия 400-600 слов, чекпоинты)
- requirements.csv: ≥8 FR, ≥6 NFR, ≥6 US с Given/When/Then, 2 итерации
- tests.csv: ≥12 тестов, каждый AC покрыт
- диаграммы в .mmd: use case/sequence, component, sitemap, wireframes desktop+mobile
- ai/exchange-01..06: реальные диалоги с ИИ (planning, implementation, testing, debugging, refactoring, review), промпт и ответ дословно
- AI-ревью кода агентом: ≥3 принятых, 1 исправленный, 1 отклонённый совет
- submission/: 01_Report.pdf, 02_Source.txt, 03_AI_Evidence.pdf, 04_Demo.txt, 05_presentation.pptx

**Форма** - ID, имя, группа `Tue, 16 - 19`, URL сайта, URL репо, SHA коммита v1.0 (40 символов), платформа "Claude", остальное пусто.

**Подводные камни**
- Честность: только реальные тесты, диалоги и чекпоинты. **Ручной тест с другим живым человеком обязателен** (минут 5 с телефона). Чекпоинтов с преподом не было - так и напишу "не проводились" (если были, скажи).
- Диалоги с ИИ: беру реальные сообщения из этого чата. Твоё сообщение выше = exchange-01 (planning). По ходу дам тебе пару коротких промптов, чтобы ты их отправил на нужных этапах.

**Кто что делает**
- Я: сайт, все доки, csv, диаграммы, ревью, оба PDF, pptx, коммиты и тег.
- Ты: **прямо сейчас регистрируйся на InfinityFree** и создай поддомен (SSL может включаться не сразу), потом загрузишь файлы по моей инструкции. Плюс пустой репо, тестер, форма.

Пара вопросов ниже, и начинаю.
```

Then it asked four questions in a form: (1) site content - major and year, lyceum, achievements, subjects, projects, hobbies, contact; (2) GitHub - "I create an empty repo myself (Recommended)" or "create it through my Chrome"; (3) manual tester - "I will find a person today" or "nobody"; (4) review - "separate subagent (Recommended)" or "you yourself in this chat".

Response to message 2: it created the repository from the template and wrote `docs/01_requirements.md`, `docs/requirements.csv`, `docs/02_content_privacy.md`, `docs/03_design.md` and five Mermaid diagrams (commits `3723c34`, `b14fd0c`, `c4998c5`, `231b81f`), then replied:

```
Требования, приватность и дизайн готовы (3 коммита локально). Теперь этап implementation: чтобы exchange был настоящим, **скопируй промпт ниже и отправь мне следующим сообщением** как есть. Мой ответ на него и будет "first usable output".

Параллельно: создай пустой **public** репо `tsis01-24B031114` (без README/.gitignore/license) и пришли мне его ссылку вместе с промптом. И как там InfinityFree?
```

followed by the implementation prompt that is saved in `docs/evidence/initial-prompt.md`.

## Output used

- The requirements summary and the split of work (who does what).
- `requirements.csv`: 11 FR, 8 NFR, 8 US, 12 AC in 2 iterations; `01_requirements.md`, `02_content_privacy.md`, `03_design.md` and the diagrams, all committed as generated and then reviewed.
- The structured implementation prompt, which I sent as exchange 2.

## Problems found

- The first summary listed "use case/sequence" for diagrams; the assistant drew a sequence diagram only, which is allowed by the guide ("one use-case or sequence").
- I first gave my ENT score and "red certificate"; both are grade-like. The assistant classified the ENT score as omitted and kept only "graduated with honours".
- It did not know my GitHub username yet, so later the site had placeholder links (fixed in exchange 3).

## Changes made

- English name of the major fixed to "Computer Systems and Software" in the privacy doc before committing.
- Kept checkpoints honest: they are written as self-reviews, not as teacher meetings.

## Verification sources

- The two PDFs from the course (requirement lists and the submission guide).
- My own facts about my education and projects.
- `docs/requirements.csv` counts checked against the guide (at least 8 FR, 6 NFR, 6 US with AC, 2 iterations).
