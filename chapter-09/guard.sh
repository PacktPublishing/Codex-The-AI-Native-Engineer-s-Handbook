#!/usr/bin/env bash
# Teaching wrapper: invoke from the main repository checkout.
set -euo pipefail
if [ "$#" -lt 2 ] || ! [[ "$1" =~ ^[1-9][0-9]*$ ]]; then
    echo "Usage: guard.sh MAX COMMAND [ARGS...]" >&2
    exit 2
fi
MAX=$1
shift
BASE=$(git rev-parse HEAD)
DIR=$(mktemp -d)
git worktree add --detach "$DIR" "$BASE"
cd "$DIR"
for ((i=1; i<=MAX; i++)); do
    if timeout 300 "$@" &&
        git diff --quiet "$BASE" -- tests/ &&
        [ -z "$(git status --porcelain --untracked-files=all -- tests/)" ] &&
        timeout 60 python -m pytest -q; then
        echo "Ready for review: $DIR (attempt $i)"
        exit 0
    fi
done
echo "UNFINISHED: $DIR (attempt cap reached)"
exit 1
