#!/usr/bin/env bash
# Публикация «КнигаМаг» на GitHub: репозиторий, ветки, issues, Project, Pages.
# Запускать после: gh auth login
set -e
gh auth status >/dev/null
OWNER=$(gh api user --jq .login)
REPO=knigamag
echo "Владелец: $OWNER"

# 1. Подставить имя владельца в ссылки README и зафиксировать изменение,
#    иначе --push отправит старую версию с <owner>
sed -i "s/<owner>/$OWNER/g" README.md
git add README.md
git commit -m "docs: set repository owner in README (#11)" 2>/dev/null || true

# 2. Создать удалённый репозиторий и отправить обе ветки
git remote remove origin 2>/dev/null || true
gh repo create "$REPO" --public --source=. --remote=origin --push || \
  git remote add origin "https://github.com/$OWNER/$REPO.git"
git push -u origin development
git push -u origin production

# 3. Создать issues по плану работ (15 тикетов)
TITLES=(
"chore: структура репозитория и ветки production/development"
"docs: техническое задание и 8 видов диаграмм"
"chore: Docker + PostgreSQL окружение"
"feat(catalog): модели Book/Author/Publisher/Topic/Review"
"feat(admin): административный сайт и фасетные фильтры"
"feat(orm): PublishedManager и выборки каталога"
"feat(views): каталог, карточка книги, шаблоны и статика"
"feat(ch2): канонический URL, ЧПУ, пагинация, CBV"
"feat(ch2): формы, отправка писем, .env"
"feat(ch2): отзывы Review и пересчёт рейтинга"
"feat(ch3): taggit, похожие книги, template tags/filters"
"feat(ch3): sitemap и RSS-лента новинок"
"feat(ch3): полнотекстовый поиск и триграммы PostgreSQL"
"docs: README, wiki, GitHub Pages, презентация"
"test: проверка качества и итоговый отчёт"
)
for t in "${TITLES[@]}"; do
  gh issue create --repo "$OWNER/$REPO" --title "$t" \
    --body "См. docs/plan/backend_plan.md и docs/plan/issues.md (issue с чеклистом)." \
    --label "documentation" 2>/dev/null || true
done

# 4. Создать Project (тимлид), добавить колонку To check в интерфейсе
gh project create --owner "$OWNER" --title "КнигаМаг — ЛР7-9" || true
echo "Добавьте список To check к To do / In progress / Done (с. 5 методички)."

# 5. Включить GitHub Pages из каталога /docs ветки production
gh api -X POST "repos/$OWNER/$REPO/pages" \
  -f 'source[branch]=production' -f 'source[path]=/docs' || true
echo "Готово: https://$OWNER.github.io/$REPO/"
