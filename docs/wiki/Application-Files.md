# Диаграмма файлов приложения

## Структура

```
knigamag/
├── manage.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── knigamag/                 # проект: settings, urls, wsgi, asgi
│   ├── settings.py           # переменные окружения, PostgreSQL, e-mail, CART_SESSION_ID
│   └── urls.py               # admin, catalog, orders, sitemap, feed
├── catalog/                  # приложение (главы 1–3)
│   ├── models.py             # Book, Author, Publisher, Topic, Review, Subscription
│   ├── admin.py              # административный сайт, фасеты
│   ├── views.py              # CBV, пагинация, письма, отзывы, поиск
│   ├── urls.py               # ЧПУ «дата + слаг»
│   ├── forms.py              # EmailBookForm, ReviewForm, SearchForm, SubscriptionForm
│   ├── feeds.py              # RSS-лента новинок
│   ├── sitemaps.py           # sitemap каталога
│   ├── templatetags/catalog_tags.py
│   ├── migrations/           # 0001_initial, 0002_pg_trgm
│   ├── fixtures/books.json   # перенос данных (глава 3)
│   ├── templates/            # base, list, detail, search, recommend, pagination
│   └── static/catalog/css/site.css
├── orders/                   # вторая итерация: корзина и заказы (ЛР 1–6)
│   ├── cart.py               # корзина на основе сессий (CART_SESSION_ID)
│   ├── models.py             # Order, OrderItem, 6 статусов
│   ├── forms.py              # OrderCreateForm (оформление без регистрации)
│   ├── views.py              # cart_add/remove/detail, order_create/created, notify_order
│   ├── urls.py               # /cart/, /order/create/, /order/created/
│   ├── admin.py              # OrderAdmin, OrderItemInline, письмо при смене статуса
│   ├── templatetags/cart_tags.py  # cart_item_count для base.html
│   ├── migrations/0001_initial.py
│   └── templates/orders/     # cart/detail, order/create, order/created
├── docs/                     # ТЗ, диаграммы, sql, wiki, план, презентация, отчёт
├── site/                     # GitHub Pages (структура, аналогичная wiki)
└── scripts/                  # push_to_github.sh, setup_project_board.py, push_wiki.sh
```

![Диаграмма компонентов](https://raw.githubusercontent.com/ZAFSNB/knigamag/production/docs/diagrams/06_component.png)

## Описание

`knigamag/` содержит конфигурацию; доменная логика разделена между двумя
приложениями: `catalog/` реализует главы 1–3 книги (каталог, отзывы, теги,
поиск), `orders/` — вторую итерацию по требованиям ЛР 1–6 (корзина, заказ без
регистрации, статусы и уведомления). Корзина хранится в сессии, поэтому таблиц
`cart_*` в базе нет; заказ фиксируется в `orders_order` / `orders_orderitem`.
Шаблоны наследуют `base.html` и используют style guide ЛР 5 (цветовые токены,
типографика, цели касания 44 × 44 pt, alt-текст обложек — P7).
Диаграмма развёртывания:
[07_deployment.png](https://github.com/ZAFSNB/knigamag/blob/production/docs/diagrams/07_deployment.png)
(открыть изображение:
[raw](https://raw.githubusercontent.com/ZAFSNB/knigamag/production/docs/diagrams/07_deployment.png)).
