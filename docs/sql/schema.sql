-- Схема базы данных «КнигаМаг» (PostgreSQL 16), ЛР9 п. 2.1 / ЛР3 ERD
-- Файл используется страницей wiki «Схема базы данных».
CREATE EXTENSION IF NOT EXISTS pg_trgm;

CREATE TABLE users_role (
  id bigserial PRIMARY KEY,
  name varchar(100) NOT NULL UNIQUE
);
CREATE TABLE users_user (
  id bigserial PRIMARY KEY,
  username varchar(150) NOT NULL UNIQUE,
  password varchar(128) NOT NULL,         -- хэш, НФТ-3
  email varchar(254) NOT NULL,
  role_id bigint REFERENCES users_role(id)
);
CREATE TABLE catalog_author (
  id bigserial PRIMARY KEY,
  first_name varchar(100) NOT NULL,
  last_name varchar(100) NOT NULL,
  bio text NOT NULL DEFAULT ''
);
CREATE TABLE catalog_publisher (
  id bigserial PRIMARY KEY,
  name varchar(200) NOT NULL UNIQUE,
  address varchar(255) NOT NULL DEFAULT '',
  contacts varchar(255) NOT NULL DEFAULT ''
);
CREATE TABLE catalog_topic (
  id bigserial PRIMARY KEY,
  name varchar(100) NOT NULL UNIQUE,
  slug varchar(100) NOT NULL UNIQUE
);
CREATE TABLE catalog_book (
  id bigserial PRIMARY KEY,
  title varchar(250) NOT NULL,
  slug varchar(250) NOT NULL,
  author_id bigint NOT NULL REFERENCES catalog_author(id),
  publisher_id bigint NOT NULL REFERENCES catalog_publisher(id),
  topic_id bigint NOT NULL REFERENCES catalog_topic(id),
  description text NOT NULL DEFAULT '',
  cover varchar(100) NOT NULL DEFAULT '',
  price numeric(9,2) NOT NULL DEFAULT 0,
  stock integer NOT NULL DEFAULT 0,
  rating numeric(3,2) NOT NULL DEFAULT 0,
  publish timestamptz NOT NULL,
  created timestamptz NOT NULL,
  updated timestamptz NOT NULL,
  status varchar(2) NOT NULL DEFAULT 'DF',
  UNIQUE (slug, publish)
);
CREATE INDEX catalog_book_publish_idx ON catalog_book (publish DESC);
CREATE INDEX catalog_book_slug_idx ON catalog_book (slug);
CREATE INDEX catalog_book_title_trgm_idx ON catalog_book USING gin (title gin_trgm_ops);
CREATE TABLE catalog_review (
  id bigserial PRIMARY KEY,
  book_id bigint NOT NULL REFERENCES catalog_book(id),
  name varchar(80) NOT NULL,
  email varchar(254) NOT NULL,
  body text NOT NULL,
  rating smallint NOT NULL DEFAULT 5,
  created timestamptz NOT NULL,
  active boolean NOT NULL DEFAULT TRUE
);
CREATE TABLE catalog_subscription (
  id bigserial PRIMARY KEY,
  email varchar(254) NOT NULL,
  publisher_id bigint REFERENCES catalog_publisher(id),
  book_id bigint REFERENCES catalog_book(id),
  created timestamptz NOT NULL
);
CREATE TABLE orders_order (
  id bigserial PRIMARY KEY,
  user_id bigint REFERENCES users_user(id),
  number varchar(32) NOT NULL UNIQUE,
  date timestamptz NOT NULL,
  total numeric(10,2) NOT NULL,
  status varchar(32) NOT NULL
);
CREATE TABLE orders_orderitem (
  id bigserial PRIMARY KEY,
  order_id bigint NOT NULL REFERENCES orders_order(id),
  book_id bigint NOT NULL REFERENCES catalog_book(id),
  quantity integer NOT NULL,
  price numeric(9,2) NOT NULL
);
CREATE TABLE cart_cart (
  id bigserial PRIMARY KEY,
  user_id bigint REFERENCES users_user(id)
);
CREATE TABLE cart_cartitem (
  id bigserial PRIMARY KEY,
  cart_id bigint NOT NULL REFERENCES cart_cart(id),
  book_id bigint NOT NULL REFERENCES catalog_book(id),
  quantity integer NOT NULL
);
CREATE TABLE favorites_favorite (
  id bigserial PRIMARY KEY,
  user_id bigint NOT NULL REFERENCES users_user(id),
  book_id bigint NOT NULL REFERENCES catalog_book(id),
  UNIQUE (user_id, book_id)
);
CREATE TABLE taggit_tag (
  id bigserial PRIMARY KEY,
  name varchar(100) NOT NULL,
  slug varchar(100) NOT NULL
);
CREATE TABLE taggit_taggeditem (
  id bigserial PRIMARY KEY,
  tag_id bigint NOT NULL REFERENCES taggit_tag(id),
  content_type_id bigint NOT NULL,
  object_id bigint NOT NULL
);
