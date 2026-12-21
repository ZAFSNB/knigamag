# Схема базы данных

![ERD](https://raw.githubusercontent.com/ZAFSNB/knigamag/production/docs/diagrams/08_erd.png)

*ERD — 13 таблиц «КнигаМаг» (ЛР 3, рисунок 22)*

![ORD](https://raw.githubusercontent.com/ZAFSNB/knigamag/production/docs/diagrams/09_ord.png)

*ORD — отображение Django ORM на таблицы*

**SQL-файл:** [docs/sql/schema.sql](https://github.com/ZAFSNB/knigamag/blob/production/docs/sql/schema.sql)

## Основные таблицы

| Таблица | Назначение | Связи |
|---|---|---|
| `catalog_book` | Книги каталога | author_id, publisher_id, topic_id |
| `catalog_author` | Авторы | 1 : N к book |
| `catalog_publisher` | Издательства | 1 : N к book, subscription |
| `catalog_topic` | Тематики | 1 : N к book |
| `catalog_review` | Отзывы и оценки | book_id |
| `catalog_subscription` | Подписки на поступление/новости | book_id, publisher_id |
| `taggit_tag`, `taggit_taggeditem` | Теги django-taggit | object_id → book |
| `orders_order`, `orders_orderitem` | Заказы (реализованы) | book_id, order_id |
| `cart_cart`, `cart_cartitem` | Корзина (проект ЛР 3) | user_id, book_id |
| `favorites_favorite` | Избранное | user_id, book_id |
| `users_user`, `users_role` | Пользователи и роли | role_id |

Индексы: по `publish DESC`, `slug`, GIN-индекс `gin_trgm_ops` по `title`.

## Фактическая реализация (вторая итерация, ЛР 1–6)

Приведённая выше схема из 13 таблиц — проектное решение ЛР 3. В коде
реализовано подмножество, соответствующее второй итерации:

| Что реализовано | Где хранится |
|---|---|
| Каталог, отзывы, подписки, теги | `catalog_book`, `catalog_author`, `catalog_publisher`, `catalog_topic`, `catalog_review`, `catalog_subscription`, `taggit_*` |
| Заказ без регистрации (US-3, ФТ-5) | `orders_order` — ФИО, e-mail, телефон, адрес, статус из 6 значений, `paid` (имитация оплаты), итоговая сумма |
| Позиции заказа (цена на момент заказа) | `orders_orderitem` — `order_id`, `book_id` (PROTECT), `price`, `quantity` |
| Корзина (ФТ-3, ФТ-4) | **сессия Django** (`CART_SESSION_ID = knigamag_cart`), таблиц `cart_cart` / `cart_cartitem` в базе нет |

Таблицы `users_user`, `users_role`, `favorites_favorite` и платёжные данные
относятся к следующим итерациям: оформление заказа не требует регистрации,
оплата имитируется (ФТ-12 не реализована), платёжные данные не запрашиваются.
Миграция `orders.0001_initial` создаёт только `orders_order` и
`orders_orderitem`.
