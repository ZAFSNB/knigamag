# Итоговый отчёт по лабораторным работам № 7–9

**Тема:** книжный онлайн-магазин «КнигаМаг» (knigamag.by).
**Выполнил:** Чжао Аофэй, студент группы 13, БГУ, ФПМИ, кафедра ТП.

## 1. Выполнение всех заданий глав 1–3

| Работа | Глава книги | Результат |
|---|---|---|
| ЛР 7 | Chapter 1 «Building a Blog Application» (с. 34–85) | Окружение, проект `knigamag`, приложение `catalog`, 6 моделей и миграции, административный сайт с фасетами, `PublishedManager`, представления, URL, шаблоны, статика |
| ЛР 8 | Chapter 2 «Enhancing Your Blog and Adding Social Features» (с. 88–137) | `get_absolute_url`, ЧПУ «дата + слаг», пагинация и обработка её ошибок, CBV, формы, письма и `.env`, модель `Review` и `ReviewForm`, пересчёт рейтинга |
| ЛР 9 | Chapter 3 «Extending Your Blog Application» (с. 138–196) | `django-taggit`, похожие книги, пользовательские теги/фильтры, sitemap, RSS, Docker + PostgreSQL, перенос данных, полнотекстовый поиск с весами/ранжированием/триграммами |

Все задания глав адаптированы на тему «КнигаМаг»; подробное соответствие
приведено в разделе «Единая тема проекта» (`Лабораторная_работа_7-9_Тема_КнигаМаг_Адаптация.docx`).

## 2. Документация проекта (п. 2.2–2.5 задания ЛР 9)

1. **ТЗ** (`docs/TZ.md`) на основе отчёта ЛР 1: постановка задачи, стратегия
   дизайна, бизнес-процессы и Use case, деятельность, классы и объекты,
   компоненты, развёртывание, ERD и ORD; 9 диаграмм в `docs/diagrams/`.
2. **Структура репозитория**, ветки `production` и `development`, правила
   работы с ветками (`docs/plan/branching.md`, `CONTRIBUTING.md`); разработка
   ведётся только через Git.
3. **GitHub Projects**: доска с колонками To do / In progress / To check /
   Done, 16 issues с чеклистами (`docs/plan/projects_board.md`, `issues.md`).
4. **План работ по бэкенду** на основе ТЗ с распределением задач
   (`docs/plan/backend_plan.md`).
5. **README, wiki и GitHub Pages**: README из 6 блоков, 7 страниц wiki, сайт
   Pages с той же структурой и презентация проекта.

## 3. Проверка качества

| Проверка | Результат |
|---|---|
| `python manage.py check` | System check identified no issues |
| `python manage.py makemigrations --check --dry-run` | No changes detected (включая `orders.0001_initial`) |
| `python manage.py migrate` | Применены `catalog.0001/0002` и `orders.0001_initial` |
| `python manage.py loaddata books` | 80 объектов фикстуры: 14 книг (12 в наличии), 9 авторов, 5 издательств, 5 тематик, 17 тегов |
| ORM и шаблонные теги | `Book.published`, `get_absolute_url`, `markdown` фильтр, `cart_item_count` работают |
| Критерии ЛР 6 | P3, P4, P5, P7 реализованы в шаблонах, формах и поиске; P2 — автозаполнение полей формы заказа; P1 — ограничение следующей итерации |

## 4. Вклад участников и распределение работ

Проект выполняется индивидуально, поэтому все роли совмещены одним
участником:

| Участник | Роль | Вклад |
|---|---|---|
| Чжао Аофэй | Тимлид | ТЗ, диаграммы, ветки и правила, GitHub Projects, README/wiki/Pages, итоговый отчёт |
| Чжао Аофэй | Backend-разработчик | Все задания глав 1–3, вторая итерация ЛР 1–6 (`orders/`), Docker/Compose, миграции, фикстуры, шаблоны |
| Чжао Аофэй | Тестировщик | `manage.py check`, миграции, загрузка данных, сквозной сценарий заказа в Docker, проверка критериев ЛР 6, колонка To check → Done |

## 5. Информация по коммитам

Коммиты оформлены по Conventional Commits и ссылаются на issues; полный
журнал формируется командой `git log --oneline --decorate --all` и сохраняется
в `docs/plan/git_log.txt`.

| Сообщение коммита | Содержание |
|---|---|
| `chore: init repository and branching rules (#1)` | .gitignore, .env.example, CONTRIBUTING, правила веток |
| `docs: add TZ with 8 diagram types (#2)` | ТЗ, 9 диаграмм PlantUML/PNG, sql-файл |
| `chore: add Docker and PostgreSQL environment (#3)` | Dockerfile, compose, requirements, manage.py, knigamag/ |
| `feat(catalog): add models and migrations (#4)` | Модели, 0001_initial, 0002_pg_trgm, books.json |
| `feat(admin): administration site with facets (#5)` | catalog/admin.py |
| `feat(views): orm querysets, cbv, pagination, search (#6)` | catalog/views.py: менеджер, выборки, CBV, пагинация, письма, отзывы, поиск |
| `feat(templates): urls, templates and style guide assets (#7)` | urls.py, шаблоны, CSS style guide ЛР 5 |
| `feat(ch2): forms for email, review and search (#8)` | forms.py (EmailBookForm, ReviewForm, SearchForm) |
| `feat(ch3): sitemap and rss feed (#9)` | sitemaps.py, feeds.py |
| `feat(ch3): custom template tags and filters (#10)` | templatetags/catalog_tags.py |
| `docs: readme and seven wiki pages (#11)` | README (6 блоков), docs/wiki/ (7 страниц) |
| `docs: github pages site and publish script (#12)` | docs/index.html, docs/site/, _config.yml, push_to_github.sh |
| `docs: backend plan, issues and project board (#13)` | backend_plan.md, issues.md, projects_board.md |
| `docs: project presentation (#14)` | Презентация проекта (12 слайдов) |
| `docs: final report and ci workflow (#15)` | Итоговый отчёт, git_log.txt, .github/workflows/ci.yml |
| `docs: align README with six required sections (#11)` | Шесть блоков README по требованиям методички |
| `chore: commit README owner substitution before push (#12)` | push_to_github.sh: подстановка владельца фиксируется до отправки |
| `chore: automate project board setup via GraphQL (#13)` | To check, link, item-add/Status=Done, закрытие issues полностью в скрипте |
| `docs: set repository owner in README (#11)` | Создан запуском push_to_github.sh: `<owner>` → ZAFSNB |
| `chore: make publish script idempotent (#13)` | Повторный запуск не дублирует issues, git_log.txt выровнен с историей |
| `docs: add wiki publishing script (#12)` | scripts/push_wiki.sh: публикация 7 страниц wiki после создания первой |
| `fix: use updateProjectV2Field for project board (#13)` | scripts/setup_project_board.py: корректная мутация, 4 колонки, 15 issues в Done (позже добавлен #16) |
| `fix: add Pillow to requirements for ImageField (#3)` | Docker-сборка: `ImageField` требует Pillow; `docker compose up --build` и smoke-тесты пройдены |
| `chore: make wiki publish script path-safe (#12)` | `push_wiki.sh` работает с не-ASCII путями (отказ от `git -C`), сообщение коммита передаётся аргументом |
| `feat(orders): add cart and guest checkout for LR 1-6 (#16)` | Приложение `orders`: корзина на сессиях, заказ без регистрации, статусы, уведомления, миграция, интеграция в сайт и Docker; синхронизация ТЗ, README, wiki, Pages и отчёта |
| `docs: record second iteration in final report (#15)` | Итоговый отчёт дополнен §8 и строками коммитов второй итерации |
| `feat(catalog): extend demo fixture to 12 available books (#16)` | Фикстура расширена до 80 объектов: 14 книг (12 `AV`), 9 авторов, 5 издательств, 5 тематик, 17 тегов, 30 связей; заработали пагинация, фильтры, теги, похожие книги и поиск |
| `fix(wiki): use absolute links and document demo admin (#14)` | все ссылки wiki и изображения переведены на абсолютные URL (относительные `../` не работают в отдельном wiki-репозитории); в README и отчёт добавлены данные демонстрационного суперпользователя `admin` |

## 6. Ограничение

Единственное действие, требующее участия пользователя, — авторизация
`gh auth login --scopes project` (браузер / токен): создание удалённого
репозитория, Project, issues и Pages выполняется через внешний аккаунт.
После авторизации сценарий `scripts/push_to_github.sh` полностью настраивает
доску: добавляет вариант `To check` в поле `Status` GraphQL-мутацией
`updateProjectV2Field` (существующие варианты передаются со своими id),
связывает Project с репозиторием, добавляет все issues, переносит их
в `Done` и закрывает. Логика вынесена в `scripts/setup_project_board.py`.
Ручных действий в интерфейсе GitHub не требуется. Сценарий идемпотентен: при повторном запуске существующие
issues, Project и вариант `To check` не дублируются.

Исключение — GitHub Wiki: GitHub создаёт репозиторий `<repo>.wiki.git` только
после первого создания страницы в интерфейсе (API для wiki отсутствует). После
одного нажатия «Create the first page» сценарий `scripts/push_wiki.sh`
публикует все 7 страниц из `docs/wiki/` одной командой.

## 7. Проверка в Docker (фактический запуск)

Контейнеры подняты командой `docker compose up -d --build` на Docker Desktop
4.102.0 (Docker Engine 29.10.1, Compose v5.8.1, бэкенд WSL 2). До сборки
выявлена и устранена ошибка: `catalog.Book.cover` — `ImageField`, для которого
в `requirements.txt` не хватало `Pillow`; после добавления зависимости
`manage.py check` проходит без замечаний.

| Проверка | Результат |
|---|---|
| `docker compose ps` | `db` — `healthy` (postgres:16), `web` — `Up`, порт 8000 |
| Миграции | Применены все, включая `catalog.0002_pg_trgm`; расширение `pg_trgm` активно |
| Фикстура | `Installed 80 object(s)`: 14 книг, из них 12 со статусом `AV` и остатком > 0; 9 авторов, 5 издательств, 5 тематик, 17 тегов, 30 связей `taggit.taggeditem` |
| Пагинация каталога | `/` — 9 карточек, `/?page=2` — 3 (при `PAGINATION_DEFAULT = 9`) |
| Фильтры и теги | `/?topic=design` — 3 книги; `/tag/ux/` — 2; блок похожих книг на карточке — 2–3 книги |
| Полнотекстовый поиск | `query=Python` — 1, `query=интерфейсов` — 2, `query=Питер` — 2 |
| `GET /` | 200, «Каталог книг» |
| `GET /new/` | 200, «Новинки» — HTML-страница книг по `-publish` (навигация больше не ведёт на XML) |
| `GET /2026/01/15/django-5-by-example/` | 200, ЧПУ-адрес книги |
| `GET /search/?query=Django` | 200, найдена «Django 5 By Example» (PostgreSQL FTS) |
| `GET /sitemap.xml` | 200 |
| `GET /feed/` | 200, RSS «КнигаМаг — новинки и поступления» |
| `GET /admin/login/` | 200 |
| Вход в админку | Создан суперпользователь `admin` / `KnigaMag2026`; POST `/admin/login/` → 302 `/admin/`, доступны 5 групп моделей (книги, заказы, авторы, издательства и др.) |
| Подсказка на форме входа | `templates/admin/login.html` отображает демо-логин и пароль прямо на странице `/admin/login/` — значения можно скопировать, исключая ошибки в регистре (K, M заглавные) |

Книги со статусами `OS` и `PO` намеренно не открываются напрямую:
`Book.published` фильтрует только `AV` (демонстрация статусов из ЛР1).

## 8. Вторая итерация: реализация требований ЛР 1–6 на сайте

Для сохранения преемственности результатов ЛР 1–6 добавлено приложение
`orders/` (issue #16): корзина на основе сессий (`CART_SESSION_ID`), заказ без
регистрации (US-3, ФТ-5), модели `Order`/`OrderItem` с шестью статусами,
обработка заказа менеджером (US-5, ФТ-8) и уведомления по e-mail (ФТ-11).
Оплата имитируется флагом `Order.paid`, платёжные данные не запрашиваются;
профиль, роли, избранное, REST API по ЛР 4 и автоотмена заказов (ФТ-12)
остаются следующими итерациями.

| Проверка сквозного сценария | Результат |
|---|---|
| `POST /cart/add/1/` | 302 → `/cart/`, в шапке «Корзина (1)» |
| `GET /cart/` | «Django 5 By Example», «Итого», «Оформить заказ» |
| `GET /order/create/` | форма: имя, фамилия, e-mail, телефон, адрес, город, индекс, комментарий; автозаполнение (P2) |
| `POST /order/create/` | 302 → `/order/created/`, «Заказ №1 оформлен» |
| База данных | `orders_order`: Мария Иванова, `status=PD`, `paid=True`, `total=59.90`; `orders_orderitem`: 1 × 59.90 |
| Очистка корзины | «Корзина (0)», «Корзина пуста» |
| Смена статуса в admin | `status=PR` («В обработке»), письмо «Статус заказа №1 изменён на «В обработке».» в консоли (console.EmailBackend в DEBUG) |
| `manage.py check` / `makemigrations --check --dry-run` | 0 issues / No changes detected |
| `loaddata books` | Installed 80 object(s) from 1 fixture(s) |
| `docker compose up -d --build` | `db` healthy, `web` Up; `/`, `/cart/`, `/order/created/`, `/admin/login/` — 200 |

Документация синхронизирована: `docs/TZ.md`, `README.md`, 7 страниц wiki,
6 страниц Pages и `docs/index.html`, презентация, `issues.md`, `projects_board.md`,
итоговый отчёт и `git_log.txt`. Доска GitHub Projects содержит 16 карточек
в колонке `Done`, все issues закрыты.
