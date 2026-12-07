#!/usr/bin/env bash
set -euo pipefail

branch="${1:?Pass the default branch name}"
git check-ref-format "refs/heads/$branch"
files=(README.md data/papers.json review/pending.json)

git add -- "${files[@]}"
if git diff --cached --quiet -- "${files[@]}"; then
  echo "No catalog changes to commit"
  exit 0
fi
git -c user.name='github-actions[bot]' -c user.email='41898282+github-actions[bot]@users.noreply.github.com' \
  commit --only -m "Update autonomous driving paper catalog" -- "${files[@]}"
git push origin "HEAD:refs/heads/$branch"

