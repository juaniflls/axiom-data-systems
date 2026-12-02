#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
case "${1:-}" in
  --public|--private) visibility="$1" ;;
  *) echo 'Usage: bash publish.sh --public | --private' >&2; exit 2 ;;
esac
[[ $# -eq 1 ]] || exit 2
repo='axiom-data-systems'
command -v python3 >/dev/null || { echo 'Install Python 3 first.' >&2; exit 1; }
python3 scripts/manifest.py
command -v git >/dev/null || { echo 'Install Git: xcode-select --install' >&2; exit 1; }
if ! command -v gh >/dev/null; then
  command -v brew >/dev/null || { echo 'Install GitHub CLI from https://cli.github.com/ first.' >&2; exit 1; }
  brew install gh
fi
if ! gh auth status --hostname github.com >/dev/null 2>&1; then
  gh auth login --hostname github.com --web --git-protocol https --scopes workflow
fi
owner=$(gh api --hostname github.com user --jq '.login')
uid=$(gh api --hostname github.com user --jq '.id')
echo "Target: https://github.com/$owner/$repo ($visibility)"
if gh repo view "$owner/$repo" >/dev/null 2>&1; then
  echo 'Repository already exists; stopping without overwriting.' >&2; exit 1
fi
if [[ -e .git ]] || git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo 'Folder is already within a Git repository; stopping to protect existing history.' >&2; exit 1
fi
if [[ -z "${GH_TOKEN:-}${GITHUB_TOKEN:-}" ]] && ! gh auth status --hostname github.com 2>&1 | grep -q "workflow"; then
  gh auth refresh --hostname github.com --scopes workflow
fi
git init -b main
git config --local user.name "$owner"
git config --local user.email "$uid+$owner@users.noreply.github.com"
git config --local --add credential.helper ''
git config --local --add credential.helper '!gh auth git-credential'
git add -- .gitignore .github README.md PUBLICACION.md MANIFEST.sha256.json publish.sh requirements.txt config.json Axiom_Data_Systems.ipynb datos resultados scripts
git diff --cached --stat
git commit -m 'Initial release: reproducible microeconomic research'
gh repo create "$owner/$repo" "$visibility" --source=. --remote=origin --description 'Computational economics and data science: simulated Costa Rican cloud infrastructure firm'
git push -u origin main
# Topics are optional metadata; a failure must not hide a successful publication.
gh repo edit "$owner/$repo" --add-topic microeconomics --add-topic data-science --add-topic python --add-topic jupyter-notebook --add-topic simulation --add-topic costa-rica || true
printf '\nPublished: https://github.com/%s/%s\n' "$owner" "$repo"
