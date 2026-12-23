#!/bin/sh
# Makes a local branch `all-together` with main and every branch that isn't merged yet.
# Nothing is pushed and no other branch changes. Run it from the root of the repository:
#   sh handoff/join-branches.sh
# When two branches wrote the same file differently, the first one wins. handoff/joining.md names those files.
set -eu

if [ -n "$(git status --porcelain --untracked-files=no)" ]; then
  echo "Commit or put away your changes first." >&2
  exit 1
fi

git fetch --quiet --prune origin '+refs/heads/*:refs/remotes/origin/*'
git checkout --quiet -B all-together origin/main

for branch in $(git for-each-ref --sort=refname --format='%(refname:short)' refs/remotes/origin); do
  case "$branch" in origin/main | origin/HEAD | origin) continue ;; esac
  if git merge-base --is-ancestor "$branch" HEAD; then continue; fi
  if git merge --quiet --no-edit -X ours "$branch" >/dev/null 2>&1; then
    echo "joined  $branch"
  else
    git merge --abort 2>/dev/null || true
    echo "LEFT OUT, does not fit: $branch"
  fi
done

echo "You are now on the local branch all-together."
