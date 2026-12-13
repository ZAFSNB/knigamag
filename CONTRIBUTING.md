# Contributing

Автор и исполнитель проекта — **Чжао Аофэй**, студент группы 13 (БГУ, ФПМИ).
Реализованы: ТЗ и диаграммы, все задания глав 1–3 книги Django 5 By Example
с адаптацией на тему «КнигаМаг», окружение Docker + PostgreSQL, документация
README / wiki / GitHub Pages, план работ и итоговый отчёт.

## Ветки

- `production` — релиз-версия; `development` — тестовая версия;
- задачи ведутся в `feature/<issue>-<slug>`, сливаются в `development` через PR;
- в `production` — только release PR из `development`.

## Коммиты

Формат `<type>(<scope>): <описание> (Closes #N)`, например
`feat(ch3): postgresql full-text search (Closes #13)`.

## Проверка перед слиянием

```bash
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py migrate
python manage.py loaddata books
```

Подробнее: [docs/plan/branching.md](docs/plan/branching.md).
