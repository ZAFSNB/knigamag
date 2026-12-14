#!/usr/bin/env bash
# Публикация «КнигаМаг» на GitHub: репозиторий, ветки, issues, Project, Pages.
# Запускать после: gh auth login --scopes project
set -e
gh auth status >/dev/null
if ! gh auth status 2>&1 | grep -q "'project'"; then
  echo "Не хватает scope 'project'. Выполните: gh auth login --scopes project" >&2
  exit 1
fi
OWNER=$(gh api user --jq .login)
REPO=knigamag
TITLE="КнигаМаг — ЛР7-9"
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
# повторный запуск сценария не должен дублировать уже созданные issues
EXISTING=$(gh issue list --repo "$OWNER/$REPO" --state all --limit 100 \
  --json title --jq '.[].title')
for t in "${TITLES[@]}"; do
  if echo "$EXISTING" | grep -Fxq "$t"; then
    continue
  fi
  gh issue create --repo "$OWNER/$REPO" --title "$t" \
    --body "См. docs/plan/backend_plan.md и docs/plan/issues.md (issue с чеклистом)." \
    || echo "Предупреждение: issue не создан: $t" >&2
done

# 4. Project: колонка To check, связь с репозиторием, тикеты и статус Done.
#    В схеме GitHub GraphQL НЕТ createProjectV2FieldOption: вариант встроенного
#    поля Status добавляется мутацией updateProjectV2Field, которая замещает
#    весь набор вариантов (существующие передаются со своими id).
#    Логика вынесена в scripts/setup_project_board.py.
PNUM=$(gh project list --owner "$OWNER" --format json --limit 100 \
  --jq ".projects[] | select(.title==\"$TITLE\") | .number" | head -1)
if [ -z "$PNUM" ]; then
  gh project create --owner "$OWNER" --title "$TITLE" >/dev/null
  PNUM=$(gh project list --owner "$OWNER" --format json --limit 100 \
    --jq ".projects[] | select(.title==\"$TITLE\") | .number" | head -1)
fi
echo "Project №$PNUM"
if command -v python >/dev/null 2>&1; then PY=python; else PY=python3; fi
"$PY" scripts/setup_project_board.py "$OWNER" "$REPO" "$PNUM"

# 5. Включить GitHub Pages из каталога /docs ветки production
gh api -X POST "repos/$OWNER/$REPO/pages" \
  -f 'source[branch]=production' -f 'source[path]=/docs' || true
echo "Готово: https://$OWNER.github.io/$REPO/"
