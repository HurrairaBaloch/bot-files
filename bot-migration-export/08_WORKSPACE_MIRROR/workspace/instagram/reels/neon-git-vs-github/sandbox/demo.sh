#!/bin/bash
# Git vs GitHub demo (2026-10-25 fix): fresh-machine config (no init.defaultBranch), plain `git init`.
# A local bare repo stands in for GitHub. Shows: push with no remote fails; push main fails while branch is master;
# GitHub's order (remote add -> branch -M main -> push -u origin main) works.
set +e; T=$(mktemp -d); cd $T
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null GIT_CONFIG_NOSYSTEM=1
git --version
git init -q app 2>/dev/null && cd app && git -c user.email=dev@example.com -c user.name=dev commit -q --allow-empty -m "first commit"
echo "branch after plain git init: $(git branch --show-current)"
echo '$ git push'; git push 2>&1 | head -1
git init -q --bare ../github-stand-in.git
echo '$ git remote add origin <url>'; git remote add origin ../github-stand-in.git
echo '[without rename] $ git push -u origin main'; git push -u origin main 2>&1 | head -1
echo '$ git branch -M main'; git branch -M main; echo "branch now: $(git branch --show-current)"
echo '$ git push -u origin main'; git push -u origin main 2>&1 | grep -E "new branch|set up to track"
rm -rf $T
