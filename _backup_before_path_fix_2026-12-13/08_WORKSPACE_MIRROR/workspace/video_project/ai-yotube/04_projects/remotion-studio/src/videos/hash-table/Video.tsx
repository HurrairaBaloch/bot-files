import React from "react";
import { Cue, SceneSeq, VideoShell } from "../../shared/VideoShell";
import { Hook } from "./scenes/Hook";
import { Cta, Real, Recap } from "./scenes/Outro";
import { Slow } from "./scenes/Slow";
import { Stage } from "./scenes/Stage";
import { data, wf } from "./timeline";

// Sound cues anchored to spoken words (scene-change whooshes are added by VideoShell).
const cues: Cue[] = [
  { f: wf("hook", "one"), s: "pop" },
  { f: wf("hook", "single"), s: "chime", v: 0.5 },
  { f: wf("slow", "check"), s: "tick" },
  { f: wf("slow", "linear"), s: "buzz", v: 0.55 },
  { f: wf("idea", "function"), s: "pop" },
  { f: wf("hash", "three", 0), s: "pop" },
  { f: wf("hash", "slot") + 22, s: "tick", v: 0.9 },
  { f: wf("lookup", "jump"), s: "whoosh", v: 0.4 },
  { f: wf("lookup", "step"), s: "pop" },
  { f: wf("lookup", "constant"), s: "chime" },
  { f: wf("collision", "three") + 18, s: "tick" },
  { f: wf("collision", "collision"), s: "buzz" },
  { f: wf("chain", "list"), s: "tick" },
  { f: wf("chain", "alex") - 4, s: "pop", v: 0.7 },
  { f: wf("chain", "maya") - 4, s: "pop", v: 0.7 },
  { f: wf("chain", "two"), s: "chime", v: 0.5 },
  { f: wf("resize", "seventy"), s: "tick" },
  { f: wf("resize", "doubles"), s: "whoosh", v: 0.45 },
  { f: wf("resize", "rehashes") + 22, s: "whoosh", v: 0.3 },
  { f: wf("resize", "rehashes") + 48, s: "pop", v: 0.8 },
  { f: wf("resize", "fast"), s: "chime" },
  { f: wf("real", "dicts") - 6, s: "pop", v: 0.7 },
  { f: wf("real", "maps") - 6, s: "pop", v: 0.7 },
  { f: wf("real", "redis") - 6, s: "pop", v: 0.7 },
  { f: wf("recap", "hash") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "jump") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "collisions") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "grow") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "save") - 2, s: "pop", v: 0.8 },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const HashTableVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data} theme={theme} cues={cues}>
    <SceneSeq data={data} id="hook"><Hook /></SceneSeq>
    <SceneSeq data={data} id="slow"><Slow /></SceneSeq>
    <SceneSeq data={data} id="idea" to="resize"><Stage /></SceneSeq>
    <SceneSeq data={data} id="real"><Real /></SceneSeq>
    <SceneSeq data={data} id="recap"><Recap /></SceneSeq>
    <SceneSeq data={data} id="cta"><Cta /></SceneSeq>
  </VideoShell>
);
