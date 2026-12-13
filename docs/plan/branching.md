# Правила работы с ветками и коммитами (ЛР 9, п. 2.2)

## Ветки

| Ветка | Назначение | Правило |
|---|---|---|
| `production` | Релиз-версия | Только слияние из `development` после прохождения проверок; прямые коммиты запрещены |
| `development` | Тестовая версия | Основная ветка разработки; слияние `feature/*` через pull request |
| `feature/<issue>-<slug>` | Задача из GitHub Projects | Создаётся от `development`, удаляется после слияния |

Схема: `feature/*` → `development` (PR, ревью) → колонка `To check` →
тестирование → `Done` → release PR `development` → `production`.

## Формат коммитов

Conventional Commits: `<type>(<scope>): <описание>`, где `type` ∈
`feat`, `fix`, `docs`, `chore`, `refactor`, `test`. Каждый коммит ссылается на
issue: `Closes #N`. Пример:
`feat(catalog): add full-text search with trigram similarity (Closes #12)`.

## Определение готовности

1. Ветка объединена с `development`, конфликтов нет.
2. `python manage.py check` и `python manage.py migrate` выполняются без ошибок.
3. Задача перемещена в `To check`, тестировщик проверил критерии приёмки.
4. После проверки — `Done`, issue закрыт.
