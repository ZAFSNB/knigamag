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
#    gh project field-create умеет только создавать поля, поэтому новый
#    вариант встроенного поля Status добавляется через GraphQL API.
PNUM=$(gh project list --owner "$OWNER" --format json --limit 100 \
  --jq ".projects[] | select(.title==\"$TITLE\") | .number" | head -1)
if [ -z "$PNUM" ]; then
  gh project create --owner "$OWNER" --title "$TITLE" >/dev/null
  PNUM=$(gh project list --owner "$OWNER" --format json --limit 100 \
    --jq ".projects[] | select(.title==\"$TITLE\") | .number" | head -1)
fi
echo "Project №$PNUM"

Q_PROJECT='
query($login: String!, $number: Int!) {
  user(login: $login) {
    projectV2(number: $number) {
      id
      fields(first: 20) {
        nodes { ... on ProjectV2SingleSelectField { id name options { id name } } }
      }
    }
  }
}'
PROJECT_ID=$(gh api graphql -F login="$OWNER" -F number="$PNUM" -f query="$Q_PROJECT" \
  --jq '.data.user.projectV2.id')
FIELD_ID=$(gh api graphql -F login="$OWNER" -F number="$PNUM" -f query="$Q_PROJECT" \
  --jq '.data.user.projectV2.fields.nodes[] | select(.name=="Status") | .id')
HAS_CHECK=$(gh api graphql -F login="$OWNER" -F number="$PNUM" -f query="$Q_PROJECT" \
  --jq '[.data.user.projectV2.fields.nodes[] | select(.name=="Status") | .options[] | select(.name=="To check")] | length')
if [ "$HAS_CHECK" = "0" ]; then
  gh api graphql -F projectId="$PROJECT_ID" -F fieldId="$FIELD_ID" \
    -F name="To check" -F color="ORANGE" -f query='
    mutation($projectId: ID!, $fieldId: ID!, $name: String!, $color: ProjectV2SingleSelectFieldOptionColor!) {
      createProjectV2FieldOption(input: {
        projectId: $projectId, fieldId: $fieldId, name: $name, color: $color
      }) { projectV2SingleSelectFieldOption { id name } }
    }' --jq '.data.createProjectV2FieldOption.projectV2SingleSelectFieldOption.name'
fi

gh project link "$PNUM" --owner "$OWNER" --repo "$OWNER/$REPO" 2>/dev/null || true

# Номера берём из реального списка, а не из предположения 1..15
ISSUES=$(gh issue list --repo "$OWNER/$REPO" --state all --limit 100 \
  --json number --jq '.[].number')
for n in $ISSUES; do
  URL="https://github.com/$OWNER/$REPO/issues/$n"
  gh project item-add "$PNUM" --owner "$OWNER" --url "$URL" >/dev/null 2>&1 || true
  gh project item-edit "$PNUM" --owner "$OWNER" --url "$URL" \
    --field Status --value "Done" >/dev/null 2>&1 || true
  gh issue close "$n" --repo "$OWNER/$REPO" >/dev/null 2>&1 || true
done
echo "Тикетов добавлено на доску и закрыто: $(echo "$ISSUES" | wc -w)"

# 5. Включить GitHub Pages из каталога /docs ветки production
gh api -X POST "repos/$OWNER/$REPO/pages" \
  -f 'source[branch]=production' -f 'source[path]=/docs' || true
echo "Готово: https://$OWNER.github.io/$REPO/"
