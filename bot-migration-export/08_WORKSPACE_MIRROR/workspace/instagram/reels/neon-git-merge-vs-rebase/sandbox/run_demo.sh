#!/bin/bash
# Real run: teammate pushes first, our push is rejected; then merge vs rebase.
set -u; T=$(mktemp -d); cd $T
export GIT_AUTHOR_NAME=you GIT_AUTHOR_EMAIL=you@example.com GIT_COMMITTER_NAME=you GIT_COMMITTER_EMAIL=you@example.com
git -c init.defaultBranch=main init -q --bare origin.git
git -c init.defaultBranch=main clone -q origin.git sam 2>/dev/null; cd sam; git checkout -q -b main 2>/dev/null; echo a>a.txt; git add .; git commit -qm "A: start"; git push -q origin main; cd ..
git clone -q origin.git you; git clone -q origin.git you2
cd sam; echo b>b.txt; git add .; git commit -qm "B: teammate fix"; git push -q origin main; cd ..
for d in you you2; do cd $d; echo c>c.txt; git add .; git commit -qm "C: my feature"; cd ..; done
echo '=== 1) $ git push   (teammate pushed first)'; cd you; git push origin main 2>&1; cd ..
echo; echo '=== 2) $ git pull --no-rebase  (MERGE)'; cd you; git pull --no-rebase origin main 2>&1; echo '$ git log --oneline --graph'; git log --oneline --graph --format='%s'; cd ..
echo; echo '=== 3) $ git pull --rebase  (REBASE)'; cd you2; git pull --rebase origin main 2>&1; echo '$ git log --oneline --graph'; git log --oneline --graph --format='%s'; echo '$ git push'; git push origin main 2>&1; cd ..
git --version
