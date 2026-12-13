# Схема базы данных

![ERD](../diagrams/08_erd.png)

*ERD — 13 таблиц «КнигаМаг» (ЛР 3, рисунок 22)*

![ORD](../diagrams/09_ord.png)

*ORD — отображение Django ORM на таблицы*

**SQL-файл:** [docs/sql/schema.sql](../sql/schema.sql)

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
| `orders_order`, `orders_orderitem` | Заказы | user_id, book_id |
| `cart_cart`, `cart_cartitem` | Корзина | user_id, book_id |
| `favorites_favorite` | Избранное | user_id, book_id |
| `users_user`, `users_role` | Пользователи и роли | role_id |

Индексы: по `publish DESC`, `slug`, GIN-индекс `gin_trgm_ops` по `title`.
