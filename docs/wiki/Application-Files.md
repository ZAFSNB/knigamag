# Диаграмма файлов приложения

## Структура

```
knigamag/
├── manage.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── knigamag/                 # проект: settings, urls, wsgi, asgi
│   ├── settings.py           # переменные окружения, PostgreSQL, e-mail
│   └── urls.py               # admin, catalog, sitemap, feed
├── catalog/                  # приложение (главы 1–3)
│   ├── models.py             # Book, Author, Publisher, Topic, Review, Subscription
│   ├── admin.py              # административный сайт, фасеты
│   ├── views.py              # CBV, пагинация, письма, отзывы, поиск
│   ├── urls.py               # ЧПУ «дата + слаг»
│   ├── forms.py              # EmailBookForm, ReviewForm, SearchForm
│   ├── feeds.py              # RSS-лента новинок
│   ├── sitemaps.py           # sitemap каталога
│   ├── templatetags/catalog_tags.py
│   ├── migrations/           # 0001_initial, 0002_pg_trgm
│   ├── fixtures/books.json   # перенос данных (глава 3)
│   ├── templates/            # base, list, detail, search, recommend, pagination
│   └── static/catalog/css/site.css
├── docs/                     # ТЗ, диаграммы, sql, wiki, план, презентация, отчёт
├── site/                     # GitHub Pages (структура, аналогичная wiki)
└── scripts/push_to_github.sh
```

![Диаграмма компонентов](../diagrams/06_component.png)

## Описание

`knigamag/` содержит конфигурацию; вся доменная логика вынесена в `catalog/`.
Шаблоны наследуют `base.html` и используют style guide ЛР 5 (цветовые токены,
типографика, цели касания 44 × 44 pt, alt-текст обложек — P7).
Диаграмма развёртывания: [07_deployment.png](../diagrams/07_deployment.png).
