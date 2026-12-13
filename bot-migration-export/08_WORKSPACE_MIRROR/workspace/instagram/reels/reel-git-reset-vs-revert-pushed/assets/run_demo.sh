#!/usr/bin/env bash
# Sandbox for Interview Question #11 (git reset vs git revert on a pushed commit).
# Builds a throwaway bare "shared" repo + a clone, pushes commits "good" then "bad", then runs commands.sh line by line.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
export GIT_AUTHOR_NAME=dev GIT_AUTHOR_EMAIL=dev@example.com GIT_COMMITTER_NAME=dev GIT_COMMITTER_EMAIL=dev@example.com
export GIT_AUTHOR_DATE="2026-10-17T09:00:00+05:00" GIT_COMMITTER_DATE="2026-10-17T09:00:00+05:00"
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
git init -q --bare -b main "$T/shared.git"
git clone -q "$T/shared.git" "$T/me" 2>/dev/null
cd "$T/me"
git checkout -q -b main
echo v1 > app.txt; git add app.txt; git commit -qm "good"
echo bug > app.txt; git commit -qam "bad"
git push -q origin main
while IFS= read -r cmd; do
  case "$cmd" in
    "# scenario B"*) git reset -q --hard origin/main; continue ;;   # back to the pushed state for the 2nd way
    ""|"#"*) continue ;;
  esac
  out="$(eval "$cmd" 2>&1)"; rc=$?
  case "$cmd" in
    "git reset"*) echo "reset: branch now ends at $(git log -1 --format=%s)" ;;
    "git revert"*) echo "revert: new commit $(git log -1 --format=%s)" ;;
    "git push"*) if [ $rc -eq 0 ]; then echo "push: accepted"; else echo "push: rejected (non-fast-forward)"; echo "$out" | grep -q 'non-fast-forward' || echo "unexpected: $out"; fi ;;
  esac
done < "$HERE/commands.sh"
echo "shared history: $(git log origin/main --format=%s | paste -sd, - | sed 's/,/, /g')"
