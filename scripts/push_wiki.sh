#!/usr/bin/env bash
# Публикация семи страниц wiki в GitHub Wiki репозитория «КнигаМаг».
# Перед запуском один раз создать первую страницу в интерфейсе:
# https://github.com/<owner>/knigamag/wiki -> «Create the first page».
# GitHub не создаёт <repo>.wiki.git и не имеет API для wiki до этого шага.
# Необязательный аргумент — сообщение коммита.
set -e
cd "$(dirname "$0")/.."
REMOTE=$(git config --get remote.origin.url)
OWNER=$(echo "$REMOTE" | sed -E 's#.*github\.com[:/]([^/]+)/.*#\1#')
REPO=$(basename "$REMOTE" .git)
echo "Wiki: https://github.com/$OWNER/$REPO/wiki"

# ВАЖНО: клонировать ВНУТРИ проекта, а не в /tmp. В этом окружении Windows
# git.exe и Git Bash по-разному видят /tmp: `cd /tmp/...` ломает git, а
# cp в /tmp не виден git.exe. Относительный каталог в рабочем дереве виден обоим.
W=".wiki_publish_tmp"
rm -rf "$W"
git clone -q "https://github.com/$OWNER/$REPO.wiki.git" "$W"
cp docs/wiki/{Home,Functional-Requirements,Application-Files,Additional-Specification,Database-Schema,Project-API,Project-Presentation}.md "$W"/
git -C "$W" add -A
MSG=${1:-"docs: publish seven wiki pages"}
if git -C "$W" diff --cached --quiet; then
  echo "Страницы уже актуальны"
else
  git -C "$W" -c user.name="Zhao Aofei" -c user.email="$OWNER@users.noreply.github.com" \
    commit -q -m "$MSG"
  git -C "$W" push
fi
rm -rf "$W"
echo "Готово: 7 страниц wiki"
