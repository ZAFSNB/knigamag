#!/usr/bin/env bash
# Публикация семи страниц wiki в GitHub Wiki репозитория «КнигаМаг».
# Перед запуском один раз создать первую страницу в интерфейсе:
# https://github.com/<owner>/knigamag/wiki -> «Create the first page».
# GitHub не создаёт <repo>.wiki.git и не имеет API для wiki до этого шага.
set -e
ROOT=$(cd "$(dirname "$0")/.." && pwd)
REMOTE=$(git -C "$ROOT" remote get-url origin)
OWNER=$(echo "$REMOTE" | sed -E 's#.*github\.com[:/]([^/]+)/.*#\1#')
REPO=$(basename "$REMOTE" .git)
echo "Wiki: https://github.com/$OWNER/$REPO/wiki"

W=$(mktemp -d)
git clone -q "https://github.com/$OWNER/$REPO.wiki.git" "$W"
cp "$ROOT"/docs/wiki/{Home,Functional-Requirements,Application-Files,Additional-Specification,Database-Schema,Project-API,Project-Presentation}.md "$W"/
cd "$W"
git add -A
if git diff --cached --quiet; then
  echo "Страницы уже актуальны"
else
  git -c user.name="Zhao Aofei" -c user.email="$OWNER@users.noreply.github.com" \
    commit -q -m "docs: publish seven wiki pages"
  git push
fi
echo "Готово: 7 страниц wiki"
