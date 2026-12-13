"""Create (or refresh) a video from a script JSON.

  1. voice-over + word timing  -> src/videos/<id>/data.json  (make_voiceover.py)
  2. scaffold src/videos/<id>/ with a WORKING starter layout (never overwrites existing files)
  3. register it in src/videos/index.ts so Remotion shows it as a composition

Usage: python new_video.py <script.json> [--skip-tts] [--force]
Then replace the starter scenes in src/videos/<id>/Video.tsx with topic-specific visuals.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]  # studio root = parent of 05_scripts
SRC = ROOT / "04_projects" / "remotion-studio" / "src"

TIMELINE = '''import { makeTimeline, VideoData } from "../../lib";
import data from "./data.json";

export const { sceneOf, wf, DURATION } = makeTimeline(data as VideoData);
export { data };
'''

VIDEO = '''import React from "react";
import { CleanSeq } from "../../shared/Kit";
import { KeywordScene } from "../../shared/KeywordScene";
import { ReelShell } from "../../shared/ReelUpgrades";
import { data } from "./timeline";

// STARTER layout on the 2026-11-27 Reel shell (keyword captions, INTERVIEW PREP badge, ducked music, SFX).
// Replace the scene components with topic visuals (HookStage, AnalogyCard, Camera, SaveForInterview,
// InterviewSayThis, CliffhangerCard, CtaScene) - see 08_docs/REEL_UPGRADES_2026-11-27.md.
// Anchor animation + sfx() cues to spoken words with wf("<scene>", "<word>") from ./timeline.
export const __PASCAL__Video: React.FC<{ theme?: string }> = ({ theme }) => (
  <ReelShell data={data} theme={theme}>
    {data.scenes.map((s) => (
      <CleanSeq key={s.id} data={data} id={s.id}>
        <KeywordScene data={data} id={s.id} />
      </CleanSeq>
    ))}
  </ReelShell>
);
'''

INDEX = '''import { VideoDef } from "../../lib";
import { __PASCAL__Video } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "__PASCAL__", Component: __PASCAL__Video, data };
'''


def main():
    script = Path(sys.argv[1]).resolve()
    cfg = json.loads(script.read_text(encoding="utf-8"))
    vid = cfg["id"]
    pascal = "".join(p.capitalize() for p in re.split(r"[-_]", vid))
    camel = pascal[0].lower() + pascal[1:]
    extra = [a for a in sys.argv[2:] if a.startswith("--")]

    subprocess.run([sys.executable, str(ROOT / "05_scripts" / "make_voiceover.py"), str(script), *extra], check=True)

    folder = SRC / "videos" / vid
    for name, tpl in (("timeline.ts", TIMELINE), ("Video.tsx", VIDEO), ("index.ts", INDEX)):
        f = folder / name
        if f.exists():
            print(f"keep   {f.relative_to(SRC)} (exists)")
        else:
            f.write_text(tpl.replace("__PASCAL__", pascal), encoding="utf-8")
            print(f"create {f.relative_to(SRC)}")

    reg = SRC / "videos" / "index.ts"
    s = reg.read_text(encoding="utf-8")
    if f'"./{vid}"' not in s:
        s = s.replace("// </imports>", f'import {{ video as {camel} }} from "./{vid}";\n// </imports>')
        s = s.replace("  // </registry>", f"  {camel},\n  // </registry>")
        reg.write_text(s, encoding="utf-8")
        print(f"registered composition '{pascal}'")

    data = json.loads((folder / "data.json").read_text(encoding="utf-8"))
    print(f"\nready: composition={pascal} theme={data['theme']} {data['durationInFrames'] / 30:.1f}s")
    print(f"preview: cd 04_projects/remotion-studio && npm run studio")
    print(f"render : npx remotion render src/index.ts {pascal} ../../03_exports/shorts/{vid}_raw.mp4 --codec=h264 --crf=18")


if __name__ == "__main__":
    main()
