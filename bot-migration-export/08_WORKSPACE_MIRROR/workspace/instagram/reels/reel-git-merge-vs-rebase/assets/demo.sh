#!/usr/bin/env bash
# Demo: rebase + force-push of a shared branch -> teammate plain pull needs reconcile;
# merge pull shows 'feat 1' twice (old + new hash). Pro Git 3.6.
#
# Exact lines drawn on screen (must match Code visuals verbatim):
cat >/dev/null <<'SHOWN'
$ git rebase main
$ git push --force
# hashes changed
$ git pull
fatal: Need to specify how
to reconcile divergent
branches.
$ git pull --no-rebase
$ git log --oneline
b692d8d feat 1   # new
c6c8f40 feat 1   # old
SHOWN

set -euo pipefail
ROOT=$(mktemp -d)
trap 'rm -rf "$ROOT"' EXIT
cd "$ROOT"

git init -q -b main alice
cd alice
git config user.email a@example.com
git config user.name Alice
echo base > f.txt
git add f.txt
git commit -qm "base"
git checkout -qb feature
echo feat1 > feat.txt
git add feat.txt
git commit -qm "feat 1"
cd ..

git clone -q --bare alice shared.git
cd alice
git remote add origin ../shared.git
git push -q -u origin feature
git push -q -u origin main
cd ..

git clone -q shared.git bob
cd bob
git config user.email b@example.com
git config user.name Bob
git checkout -q feature
cd ..

# Alice: main advances; rebase feature; force-push
cd alice
git checkout -q main
echo more >> f.txt
git add f.txt
git commit -qm "main 2"
git push -q origin main
git checkout -q feature
git rebase main >/dev/null
git push -q --force origin feature
cd ..

# Bob: plain pull (needs reconcile)
set +e
PULL_OUT=$(cd bob && git pull 2>&1)
PULL_RC=$?
set -e
echo "plain_pull_rc=$PULL_RC"
echo "$PULL_OUT" | grep -F "Need to specify how to reconcile divergent branches" >/dev/null
echo "plain_pull: Need to specify how to reconcile divergent branches"

# Bob: merge pull -> duplicate 'feat 1'
cd bob
GIT_EDITOR=true git pull --no-rebase >/dev/null 2>&1
COUNT=$(git log --all --pretty=%s | grep -c '^feat 1$' || true)
echo "feat_1_count=$COUNT"
git log --all --pretty=%s | grep -n '^feat 1$' | head -5
HASHES=$(git log --all --pretty='%h %s' | grep 'feat 1' | awk '{print $1}' | tr '\n' ' ')
echo "feat_1_hashes: $HASHES"
test "$COUNT" -eq 2
echo "OK: rebase rewrote hash; merge pull kept both commits"
