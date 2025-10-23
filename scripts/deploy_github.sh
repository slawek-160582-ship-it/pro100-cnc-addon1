#!/usr/bin/env bash
# Automatyczne utworzenie repo, commit i wypchnięcie na GitHub
set -e

# Sprawdź, czy użytkownik podał login GitHub
if [ -z "$1" ]; then
    echo "Użycie: ./deploy_github.sh <GITHUB_LOGIN>"
    exit 1
fi

GITHUB_LOGIN=$1

git init
git add .
git commit -m "Initial commit: Pro100 CNC addon prototype with Guillotine nesting"

if command -v gh >/dev/null 2>&1; then
  echo "Tworzenie repo na GitHub..."
  gh repo create $GITHUB_LOGIN/pro100-cnc-addon --private --source=. --remote=origin --push
else
  echo "Zainstaluj GitHub CLI (gh) lub utwórz repo ręcznie."
fi
