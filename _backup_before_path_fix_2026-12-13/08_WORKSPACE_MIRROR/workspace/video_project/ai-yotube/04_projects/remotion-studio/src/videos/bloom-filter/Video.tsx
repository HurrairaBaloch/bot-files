import React from "react";
import { Cue, SceneSeq, VideoShell } from "../../shared/VideoShell";
import { Hook, Slow } from "./scenes/Intro";
import { Cta, Real, Recap, Size } from "./scenes/Outro";
import { Stage } from "./scenes/Stage";
import { data, wf } from "./timeline";

// Sound cues anchored to spoken words (scene-change whooshes are added by VideoShell).
const cues: Cue[] = [
  { f: wf("hook", "taken") - 2, s: "buzz", v: 0.45 },
  { f: wf("hook", "how"), s: "pop" },
  { f: wf("slow", "keystroke"), s: "tick" },
  { f: wf("slow", "expensive"), s: "buzz", v: 0.55 },
  { f: wf("idea", "bits"), s: "pop" },
  { f: wf("add", "three"), s: "tick" },
  { f: wf("add", "one", 1) - 2, s: "pop", v: 0.7 },
  { f: wf("add", "sam") + 20, s: "pop", v: 0.6 },
  { f: wf("check", "zero") - 4, s: "tick", v: 0.8 },
  { f: wf("check", "definitely"), s: "chime", v: 0.55 },
  { f: wf("catch", "already"), s: "tick" },
  { f: wf("catch", "maybe"), s: "buzz", v: 0.4 },
  { f: wf("maybe", "database") - 4, s: "whoosh", v: 0.4 },
  { f: wf("maybe", "false"), s: "pop" },
  { f: wf("maybe", "never"), s: "chime", v: 0.6 },
  { f: wf("size", "ten") - 4, s: "pop" },
  { f: wf("size", "gigabytes") - 4, s: "chime", v: 0.5 },
  { f: wf("real", "cassandra") - 6, s: "pop", v: 0.7 },
  { f: wf("real", "hbase") - 6, s: "pop", v: 0.7 },
  { f: wf("real", "bigtable") - 6, s: "pop", v: 0.7 },
  { f: wf("recap", "hash") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "bits") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "no") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "maybe") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const BloomFilterVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data} theme={theme} cues={cues}>
    <SceneSeq data={data} id="hook"><Hook /></SceneSeq>
    <SceneSeq data={data} id="slow"><Slow /></SceneSeq>
    <SceneSeq data={data} id="idea" to="maybe"><Stage /></SceneSeq>
    <SceneSeq data={data} id="size"><Size /></SceneSeq>
    <SceneSeq data={data} id="real"><Real /></SceneSeq>
    <SceneSeq data={data} id="recap"><Recap /></SceneSeq>
    <SceneSeq data={data} id="cta"><Cta /></SceneSeq>
  </VideoShell>
);
