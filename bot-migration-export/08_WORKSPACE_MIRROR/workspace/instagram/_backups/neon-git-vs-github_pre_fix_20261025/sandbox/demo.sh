#!/bin/bash
# Git vs GitHub demo: push fails with no remote; works after `git remote add` (a local bare repo stands in for GitHub).
set +e; T=$(mktemp -d); cd $T
git --version
git init -q -b main app && cd app && git -c user.email=dev@example.com -c user.name=dev commit -q --allow-empty -m "first commit"
echo '$ git push'; git push 2>&1 | head -1
git init -q --bare ../github-stand-in.git
echo '$ git remote add origin <url>'; git remote add origin ../github-stand-in.git
echo '$ git push -u origin main'; git push -u origin main 2>&1 | grep -E "new branch|set up to track"
rm -rf $T
