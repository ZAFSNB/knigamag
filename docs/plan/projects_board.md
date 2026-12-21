# Управление проектом в GitHub Projects (ЛР 9, п. 2.3, с. 4–5 методички)

Документация: GitHub «Managing project boards», статья «Как эффективно
работать с тикетами (issues) на GitHub», пример `DotNetRu/Server/issues`.

## Порядок действий

1. Изучена документация по управлению проектами в GitHub.
2. На основе каждой задачи [плана работ](backend_plan.md) создан тикет
   (issue #1…#15, см. [issues.md](issues.md)); для второй итерации добавлен
   issue #16.
3. Тимлид (Чжао Аофэй) создаёт Project в основном репозитории.
4. Стандартные варианты `Todo` / `In Progress` переименованы в `To do` /
   `In progress` и добавлен вариант `To check` (мутация
   `updateProjectV2Field`, см. ниже).
5. Задачи добавляются на доску; описание содержит чеклист. Готовая задача
   перемещается в `To check` и передаётся участнику, отвечающему за
   тестирование; после прохождения тестов — в `Done`, issue закрывается.
6. Поскольку все задачи плана уже выполнены и проверены, #1…#16 находятся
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
| Done | Тесты пройдены, issue закрыт | #1–#16 |

## Команды (после `gh auth login --scopes project`)

```bash
OWNER=$(gh api user --jq .login)
PNUM=$(gh project list --owner "$OWNER" --format json \
  --jq '.projects[] | select(.title=="КнигаМаг — ЛР7-9") | .number')
# Вся настройка доски одной командой:
python scripts/setup_project_board.py "$OWNER" knigamag "$PNUM"
```

Скрипт получает id проекта и поля `Status` запросом
`user(login:).projectV2(number:)`, затем вызывает мутацию
`updateProjectV2Field` с **полным** набором `singleSelectOptions`:

```graphql
mutation($input: UpdateProjectV2FieldInput!) {
  updateProjectV2Field(input: $input) {
    projectV2Field { ... on ProjectV2SingleSelectField { id options { id name } } }
  }
}
```

Существующие варианты передаются со своими `id`, `name`, `color` и
`description`, новый `To check` — без `id`; это важно, так как мутация
замещает весь список, а не добавляет один вариант. Передача `id` с новым
`name` переименовывает вариант, не теряя уже назначенные карточки. Далее скрипт связывает
Project с репозиторием (`linkProjectV2ToRepository`), добавляет issues
(`addProjectV2ItemById`), ставит `Status = Done`
(`updateProjectV2ItemFieldValue`) и закрывает issues через REST API.
Мутации `createProjectV2FieldOption` в схеме GitHub GraphQL нет — её
использование приводит к ошибке `Field ... doesn't exist on type 'Mutation'`.
Полный сценарий: [scripts/push_to_github.sh](../../scripts/push_to_github.sh).
