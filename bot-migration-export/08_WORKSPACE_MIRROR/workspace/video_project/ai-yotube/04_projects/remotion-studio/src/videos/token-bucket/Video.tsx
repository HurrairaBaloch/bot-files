import React from "react";
import { Cue, SceneSeq, VideoShell } from "../../shared/VideoShell";
import { Harsh, Hook } from "./scenes/Intro";
import { Cta, Real, Recap } from "./scenes/Outro";
import { Stage } from "./scenes/Stage";
import { Users } from "./scenes/Users";
import { data, wf } from "./timeline";

const cues: Cue[] = [
  { f: wf("hook", "thousand") - 2, s: "tick" },
  { f: wf("hook", "down") - 2, s: "buzz", v: 0.55 },
  { f: wf("hook", "everyone"), s: "pop" },
  { f: wf("harsh", "wall") - 2, s: "buzz", v: 0.45 },
  { f: wf("harsh", "blocked"), s: "buzz", v: 0.55 },
  { f: wf("idea", "bucket") - 2, s: "pop" },
  { f: wf("idea", "tokens"), s: "chime", v: 0.45 },
  { f: wf("idea", "one") - 2, s: "tick", v: 0.8 },
  { f: wf("refill", "refill") - 2, s: "tick" },
  { f: wf("refill", "ten"), s: "pop" },
  { f: wf("refill", "spill"), s: "tick", v: 0.7 },
  { f: wf("burst", "burst") - 2, s: "whoosh", v: 0.5 },
  { f: wf("burst", "return"), s: "pop" },
  { f: wf("empty", "empty") - 2, s: "buzz", v: 0.4 },
  { f: wf("empty", "four"), s: "buzz", v: 0.55 },
  { f: wf("empty", "stays"), s: "chime", v: 0.6 },
  { f: wf("twist", "global") - 4, s: "whoosh", v: 0.4 },
  { f: wf("twist", "everyone"), s: "buzz", v: 0.45 },
  { f: wf("peruser", "each") - 4, s: "pop", v: 0.7 },
  { f: wf("peruser", "going"), s: "chime", v: 0.55 },
  { f: wf("real", "amazon") - 6, s: "pop", v: 0.7 },
  { f: wf("real", "envoy") - 6, s: "pop", v: 0.7 },
  { f: wf("real", "guava") - 6, s: "pop", v: 0.7 },
  { f: wf("recap", "bucket") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "token") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "refill") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "reject") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const TokenBucketVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data} theme={theme} cues={cues}>
    <SceneSeq data={data} id="hook"><Hook /></SceneSeq>
    <SceneSeq data={data} id="harsh"><Harsh /></SceneSeq>
    <SceneSeq data={data} id="idea" to="empty"><Stage /></SceneSeq>
    <SceneSeq data={data} id="twist" to="peruser"><Users /></SceneSeq>
    <SceneSeq data={data} id="real"><Real /></SceneSeq>
    <SceneSeq data={data} id="recap"><Recap /></SceneSeq>
    <SceneSeq data={data} id="cta"><Cta /></SceneSeq>
  </VideoShell>
);
