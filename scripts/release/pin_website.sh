#!/usr/bin/env bash
set -euo pipefail

# The website checkout uses its own write-enabled deploy key.
dataset=$(git rev-parse 'HEAD^{commit}')
cd "$1"
pin=upanishads-release.json
git config user.name 'github-actions[bot]'
git config user.email '41898282+github-actions[bot]@users.noreply.github.com'
for attempt in 1 2 3; do
    git fetch --quiet origin main
    git checkout --quiet -B publish-pin FETCH_HEAD
    if jq -e --argjson run "$GITHUB_RUN_NUMBER" '.run_number > $run' "$pin" >/dev/null; then
        echo 'A newer release has already updated the website.' >&2
        exit 1
    fi
    jq -n --arg sha "$dataset" --argjson run "$GITHUB_RUN_NUMBER" --argjson attempt "$GITHUB_RUN_ATTEMPT" \
        '{commit: $sha, run_number: $run, run_attempt: $attempt}' >"$pin"
    git add -- "$pin"
    if git diff --cached --quiet; then exit 0; fi
    git commit --quiet -m "Publish Upanishads at $dataset"
    if git push origin HEAD:refs/heads/main; then exit 0; fi
    sleep 2
done
echo 'Website main changed while publishing the revision.' >&2
exit 1
