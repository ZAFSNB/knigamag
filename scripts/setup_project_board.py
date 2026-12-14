#!/usr/bin/env python3
"""Настройка доски GitHub Projects (ЛР 9): Status -> +To check, issues -> Done.

Использование: python scripts/setup_project_board.py OWNER REPO PROJECT_NUMBER
Токен берётся из GH_TOKEN или `gh auth token` (нужен scope `project`).
"""
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request

API = "https://api.github.com"


def token():
    value = os.environ.get("GH_TOKEN")
    if value:
        return value.strip()
    return subprocess.check_output(["gh", "auth", "token"], text=True).strip()


TOKEN = token()


def request(path, method="GET", body=None, graphql=False):
    url = API + ("/graphql" if graphql else path)
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(
        url,
        data=data,
        method=method,
        headers={
            "Authorization": "Bearer " + TOKEN,
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/json",
            "User-Agent": "knigamag-setup",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as exc:
        raise RuntimeError("%s %s: %s" % (method, url, exc.read().decode()[:400])) from exc


def gql(query, variables=None):
    result = request("/graphql", "POST", {"query": query, "variables": variables or {}}, graphql=True)
    if "errors" in result:
        raise RuntimeError("GraphQL: " + json.dumps(result["errors"], ensure_ascii=False)[:600])
    return result["data"]


PROJECT_QUERY = """
query($login: String!, $number: Int!) {
  user(login: $login) {
    projectV2(number: $number) {
      id
      fields(first: 20) {
        nodes { ... on ProjectV2SingleSelectField { id name options { id name color description } } }
      }
      items(first: 100) { totalCount }
    }
  }
}
"""


def main():
    owner, repo, number = sys.argv[1], sys.argv[2], int(sys.argv[3])
    data = gql(PROJECT_QUERY, {"login": owner, "number": number})
    project = data["user"]["projectV2"]
    if not project:
        raise RuntimeError("Project №%s не найден" % number)
    project_id = project["id"]
    status = next(
        (f for f in project["fields"]["nodes"] if f and f.get("name") == "Status"), None
    )
    if not status:
        raise RuntimeError("Поле Status не найдено")

    # updateProjectV2Field ЗАМЕЩАЕТ набор вариантов: передаём все существующие
    # с их id и добавляем новый без id. createProjectV2FieldOption в схемы нет.
    # GitHub называет варианты по умолчанию "Todo" / "In Progress",
    # методичка требует "To do" / "In progress" — переименуем, сохранив id.
    canon = {"Todo": "To do", "In Progress": "In progress"}
    options = [
        {
            "id": o["id"],
            "name": canon.get(o["name"], o["name"]),
            "color": o["color"],
            "description": o["description"] or "",
        }
        for o in status["options"]
    ]
    renamed = any(o["name"] != s["name"] for o, s in zip(options, status["options"]))
    has_check = any(o["name"] == "To check" for o in options)
    if not has_check or renamed:
        if not has_check:
            new = {"name": "To check", "color": "ORANGE", "description": ""}
            pos = next((i for i, o in enumerate(options) if o["name"] == "Done"), len(options))
            options.insert(pos, new)
        gql(
            """mutation($input: UpdateProjectV2FieldInput!) {
              updateProjectV2Field(input: $input) {
                projectV2Field { ... on ProjectV2SingleSelectField { id options { id name } } }
              }
            }""",
            {"input": {"fieldId": status["id"], "singleSelectOptions": options}},
        )
        print("Status: To do / In progress / To check / Done")
        status = gql(PROJECT_QUERY, {"login": owner, "number": number})["user"]["projectV2"]
        status = next(f for f in status["fields"]["nodes"] if f and f.get("name") == "Status")
    else:
        print("Status: все четыре варианта уже настроены")

    done = next(o["id"] for o in status["options"] if o["name"] == "Done")
    field_id = status["id"]

    # Связь Project с репозиторием
    repo_id = gql(
        'query($owner:String!, $repo:String!){ repository(owner:$owner,name:$repo){ id } }',
        {"owner": owner, "repo": repo},
    )["repository"]["id"]
    try:
        gql(
            """mutation($input: LinkProjectV2ToRepositoryInput!) {
              linkProjectV2ToRepository(input: $input) { repository { id } }
            }""",
            {"input": {"projectId": project_id, "repositoryId": repo_id}},
        )
        print("Project связан с репозиторием")
    except RuntimeError as exc:
        print("Связь: %s" % str(exc)[:120])

    issues = request("/repos/%s/%s/issues?state=all&per_page=100" % (owner, repo))
    added = set_done = closed = 0
    for issue in issues:
        num, node_id = issue["number"], issue["node_id"]
        try:
            item = gql(
                """mutation($input: AddProjectV2ItemByIdInput!) {
                  addProjectV2ItemById(input: $input) { item { id } }
                }""",
                {"input": {"projectId": project_id, "contentId": node_id}},
            )["addProjectV2ItemById"]["item"]["id"]
            added += 1
        except RuntimeError:
            # уже на доске: ищем существующий item
            items = gql(
                """query($id: ID!) { node(id: $id) {
                  ... on ProjectV2 { items(first: 100) { nodes { id content { ... on Issue { number } } } } }
                } }""",
                {"id": project_id},
            )["node"]["items"]["nodes"]
            match = next((i["id"] for i in items if i.get("content") and i["content"].get("number") == num), None)
            if not match:
                continue
            item = match
        gql(
            """mutation($input: UpdateProjectV2ItemFieldValueInput!) {
              updateProjectV2ItemFieldValue(input: $input) { projectV2Item { id } }
            }""",
            {"input": {"projectId": project_id, "itemId": item, "fieldId": field_id,
                       "value": {"singleSelectOptionId": done}}},
        )
        set_done += 1
        if issue["state"] == "open":
            request("/repos/%s/%s/issues/%s" % (owner, repo, num), "PATCH", {"state": "closed"})
            closed += 1
    print("Issues: добавлено %s, в Done %s, закрыто %s" % (added, set_done, closed))
    print("Готово: https://github.com/%s/%s" % (owner, repo))


if __name__ == "__main__":
    main()
