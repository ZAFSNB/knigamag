# Управление проектом в GitHub Projects (ЛР 9, п. 2.3, с. 4–5 методички)

Документация: GitHub «Managing project boards», статья «Как эффективно
работать с тикетами (issues) на GitHub», пример `DotNetRu/Server/issues`.

## Порядок действий

1. Изучена документация по управлению проектами в GitHub.
2. На основе каждой задачи [плана работ](backend_plan.md) создан тикет
   (issue #1…#15, см. [issues.md](issues.md)).
3. Тимлид (Чжао Аофэй) создаёт Project в основном репозитории.
4. К автоматически созданным вариантам `To do`, `In progress`, `Done`
   поля `Status` добавлен вариант `To check`.
5. Задачи добавляются на доску; описание содержит чеклист. Готовая задача
   перемещается в `To check` и передаётся участнику, отвечающему за
   тестирование; после прохождения тестов — в `Done`, issue закрывается.
6. Поскольку все задачи плана уже выполнены и проверены, #1…#15 находятся
   в `Done`, а issues закрыты.

Всё перечисленное выполняется автоматически сценарием
[scripts/push_to_github.sh](../../scripts/push_to_github.sh) после
`gh auth login --scopes project`; ручных действий в интерфейсе не требуется.

## Состояние доски

| Колонка | Значение | Задачи |
|---|---|---|
| To do | Ожидает взятия в работу | — |
| In progress | В разработке в ветке `feature/*` | — |
| To check | Передано на тестирование | — |
| Done | Тесты пройдены, issue закрыт | #1–#15 |

## Команды (после `gh auth login --scopes project`)

```bash
OWNER=$(gh api user --jq .login)
PNUM=$(gh project list --owner "$OWNER" --format json \
  --jq '.projects[] | select(.title=="КнигаМаг — ЛР7-9") | .number')
# id проекта и поля Status — через gh api graphql (user.projectV2)
# новый вариант Status:
gh api graphql -F projectId="$PROJECT_ID" -F fieldId="$FIELD_ID" \
  -F name="To check" -F color="ORANGE" -f query='
  mutation($projectId: ID!, $fieldId: ID!, $name: String!, $color: ProjectV2SingleSelectFieldOptionColor!) {
    createProjectV2FieldOption(input: { projectId: $projectId, fieldId: $fieldId, name: $name, color: $color }) {
      projectV2SingleSelectFieldOption { id name }
    }
  }'
gh project link "$PNUM" --owner "$OWNER" --repo "$OWNER/knigamag"
gh project item-add "$PNUM" --owner "$OWNER" \
  --url "https://github.com/$OWNER/knigamag/issues/1"
gh project item-edit "$PNUM" --owner "$OWNER" \
  --url "https://github.com/$OWNER/knigamag/issues/1" --field Status --value Done
gh issue close 1 --repo "$OWNER/knigamag"
```

`gh project field-create` создаёт только новые поля, поэтому вариант
встроенного поля `Status` добавляется GraphQL-мутацией
`createProjectV2FieldOption`. Полный сценарий с перебором всех issues:
[scripts/push_to_github.sh](../../scripts/push_to_github.sh).
