# Interview Question #11: undo the pushed "bad" commit two ways (run by run_demo.sh, line by line)
# scenario A: reset
git reset --hard HEAD~1
git push origin main
# scenario B: revert
git revert --no-edit HEAD
git push origin main
