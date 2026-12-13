# Управление проектом в GitHub Projects (ЛР 9, п. 2.3, с. 4–5 методички)

Документация: GitHub «Managing project boards», статья «Как эффективно
работать с тикетами (issues) на GitHub», пример `DotNetRu/Server/issues`.

## Порядок действий

1. Изучена документация по управлению проектами в GitHub.
2. На основе каждой задачи [плана работ](backend_plan.md) создан тикет
   (issue #1…#15, см. [issues.md](issues.md)).
3. Тимлид (Чжао Аофэй) создаёт Project в основном репозитории.
4. К автоматически созданным спискам `To do`, `In progress`, `Done`
   добавлен список `To check`.
5. Задачи добавляются через `+` в заголовке списка; описание содержит чеклист.
6. Готовая задача перемещается в `To check` и передаётся участнику,
   отвечающему за тестирование.
7. После прохождения тестов задача перемещается в `Done`, issue закрывается.

## Состояние доски

| Колонка | Значение | Задачи |
|---|---|---|
| To do | Ожидает взятия в работу | — |
| In progress | В разработке в ветке `feature/*` | — |
| To check | Передано на тестирование | — |
| Done | Тесты пройдены, issue закрыт | #1–#15 |

## Команды (после `gh auth login`)

```bash
OWNER=$(gh api user --jq .login)
gh project create --owner "$OWNER" --title "КнигаМаг — ЛР7-9"
# список To check добавляется в интерфейсе Project или через gh project field-update
gh issue create --repo "$OWNER/knigamag" --title "..." --body-file issue.md --label "ch3"
```

Полный сценарий: [scripts/push_to_github.sh](../../scripts/push_to_github.sh).
