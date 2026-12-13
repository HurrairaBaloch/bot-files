#!/usr/bin/env python3
"""Recreate the git reflog rescue demo and assert expected outputs."""
import shutil
import subprocess
import tempfile
from pathlib import Path

OUT = Path(__file__).resolve().parent


def run(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, check=True)


def main():
    tmp = Path(tempfile.mkdtemp(prefix="bcm-reflog-"))
    try:
        run(["git", "init", "-q"], tmp)
        run(["git", "config", "user.email", "demo@bytecodemedia.local"], tmp)
        run(["git", "config", "user.name", "Bytecodemedia Demo"], tmp)
        (tmp / "app.txt").write_text("start\n")
        run(["git", "add", "app.txt"], tmp)
        run(["git", "commit", "-q", "-m", "start"], tmp)
        (tmp / "app.txt").write_text("day of work\n")
        run(["git", "add", "app.txt"], tmp)
        run(["git", "commit", "-q", "-m", "feat: a full day of work"], tmp)
        lost_full = run(["git", "rev-parse", "HEAD"], tmp).stdout.strip()
        lost_short = run(["git", "rev-parse", "--short", "HEAD"], tmp).stdout.strip()
        run(["git", "reset", "--hard", "HEAD~1"], tmp)
        after = run(["git", "rev-parse", "--short", "HEAD"], tmp).stdout.strip()
        log_after = run(["git", "log", "--oneline"], tmp).stdout.strip()
        reflog = run(["git", "reflog"], tmp).stdout.strip()
        assert lost_short in reflog, reflog
        assert "feat: a full day of work" in reflog, reflog
        assert "reset: moving to HEAD~1" in reflog, reflog
        assert "day of work" not in log_after  # message gone from log
        assert after != lost_short
        # recover via branch
        run(["git", "branch", "rescue", lost_full], tmp)
        rescue_log = run(["git", "log", "--oneline", "rescue"], tmp).stdout.strip()
        assert lost_short in rescue_log and "feat: a full day of work" in rescue_log
        # recover via reset --hard in a fresh clone of the post-reset state
        tmp2 = Path(tempfile.mkdtemp(prefix="bcm-reflog2-"))
        try:
            run(["git", "init", "-q"], tmp2)
            run(["git", "config", "user.email", "demo@bytecodemedia.local"], tmp2)
            run(["git", "config", "user.name", "Bytecodemedia Demo"], tmp2)
            (tmp2 / "app.txt").write_text("start\n")
            run(["git", "add", "app.txt"], tmp2)
            run(["git", "commit", "-q", "-m", "start"], tmp2)
            (tmp2 / "app.txt").write_text("day of work\n")
            run(["git", "add", "app.txt"], tmp2)
            run(["git", "commit", "-q", "-m", "feat: a full day of work"], tmp2)
            h = run(["git", "rev-parse", "HEAD"], tmp2).stdout.strip()
            run(["git", "reset", "--hard", "HEAD~1"], tmp2)
            run(["git", "reset", "--hard", h], tmp2)
            recovered = run(["git", "log", "--oneline"], tmp2).stdout.strip()
            assert "feat: a full day of work" in recovered
        finally:
            shutil.rmtree(tmp2, ignore_errors=True)

        (OUT / "demo_hashes.txt").write_text(
            f"LOST_SHORT={lost_short}\nLOST_FULL={lost_full}\n"
        )
        (OUT / "reflog_output.txt").write_text(reflog + "\n")
        (OUT / "log_after_reset.txt").write_text(log_after + "\n")
        (OUT / "log_rescue.txt").write_text(rescue_log + "\n")
        (OUT / "log_after_recover_reset.txt").write_text(recovered + "\n")
        (OUT / "reflog_expire.txt").write_text("DEFAULT_REFLOG_EXPIRE=90.days\n")
        (OUT / "snippet_cmds.txt").write_text(
            "git reflog\n"
            "git branch rescue <hash>\n"
            "# or\n"
            "git reset --hard <hash>\n"
        )
        print(f"ASSERT_OK lost={lost_short} after={after} expire=90.days")
        print(f"REFLOG_LINES={len(reflog.splitlines())}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
