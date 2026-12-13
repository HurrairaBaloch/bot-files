from __future__ import annotations

import argparse
import json
from pathlib import Path

from engine.planner import ROOT, create_project


def cmd_new(args: argparse.Namespace) -> None:
    root = create_project(
        topic=args.topic,
        duration_s=args.duration,
        genre=args.genre,
        projects_dir=Path(args.projects_dir) if args.projects_dir else None,
    )
    print(f"Created project: {root}")
    print(f"Package: {root / 'artifacts' / 'package.json'}")
    print("Next: generate picture clips from artifacts/CLIP_*_PROMPT.txt")
    print("Then: python scripts/render_voices.py --project", root)
    print("Then: python scripts/assemble.py --project", root)


def cmd_show(args: argparse.Namespace) -> None:
    pkg = Path(args.project) / "artifacts" / "package.json"
    data = json.loads(pkg.read_text(encoding="utf-8"))
    print(json.dumps({"title": data["story"]["title"], "genre": data["story"]["genre"], "clips": data["story"]["clip_count"], "cast": data["cast"]}, indent=2))


def main() -> None:
    p = argparse.ArgumentParser(description="What-If Story Engine (topic → production package)")
    sub = p.add_subparsers(dest="cmd", required=True)

    n = sub.add_parser("new", help="Create a new topic-driven project package")
    n.add_argument("--topic", required=True, help="Any topic: thriller, what-if, comedy, etc.")
    n.add_argument("--duration", type=int, default=30, help="Seconds, divisible by 10 (default 30)")
    n.add_argument("--genre", default=None, help="Optional: what_if|thriller|comedy|mystery|sci_fi|true_twist")
    n.add_argument("--projects-dir", default=None)
    n.set_defaults(func=cmd_new)

    s = sub.add_parser("show", help="Show package summary")
    s.add_argument("--project", required=True)
    s.set_defaults(func=cmd_show)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
