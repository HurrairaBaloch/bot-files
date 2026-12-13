import React from "react";
import { CleanSeq } from "../../shared/Kit";
import { Cue, VideoShell } from "../../shared/VideoShell";
import { Answer, Cta, Fix, Hook, Idea, Parts, Real, Recap, Stage, Twist } from "./scenes/Scenes";
import { data, wf } from "./timeline";

const cues: Cue[] = [
  { f: wf("hook", "full") - 2, s: "buzz", v: 0.5 },
  { f: wf("hook", "who") - 4, s: "pop" },
  { f: wf("hook", "kicked") - 2, s: "buzz", v: 0.4 },
  { f: wf("answer", "used"), s: "buzz", v: 0.4 },
  { f: wf("answer", "lru") - 2, s: "pop" },
  { f: wf("answer", "lru") + 4, s: "pop", v: 0.5 },
  { f: wf("idea", "recently"), s: "chime", v: 0.45 },
  { f: wf("idea", "again") - 4, s: "whoosh", v: 0.4 },
  { f: wf("idea", "go") - 4, s: "tick" },
  { f: wf("read", "a", 0) - 2, s: "pop", v: 0.6 },
  { f: wf("read", "b") - 2, s: "pop", v: 0.6 },
  { f: wf("read", "c") - 2, s: "pop", v: 0.6 },
  { f: wf("read", "read"), s: "tick" },
  { f: wf("read", "front") - 6, s: "whoosh", v: 0.45 },
  { f: wf("evict", "d") - 2, s: "pop" },
  { f: wf("evict", "full"), s: "tick", v: 0.8 },
  { f: wf("evict", "back"), s: "buzz", v: 0.4 },
  { f: wf("evict", "evicted"), s: "buzz", v: 0.55 },
  { f: wf("evict", "evicted") + 10, s: "whoosh", v: 0.4 },
  { f: wf("map", "two") - 2, s: "pop", v: 0.6 },
  { f: wf("map", "hash") - 2, s: "pop" },
  { f: wf("map", "finds"), s: "tick" },
  { f: wf("map", "constant") - 2, s: "chime", v: 0.5 },
  { f: wf("list", "doubly"), s: "whoosh", v: 0.35 },
  { f: wf("list", "front") - 2, s: "tick" },
  { f: wf("list", "back") - 2, s: "tick" },
  { f: wf("list", "constant") - 2, s: "chime", v: 0.5 },
  { f: wf("twist", "scan") - 4, s: "whoosh", v: 0.45 },
  { f: wf("twist", "hot"), s: "buzz", v: 0.55 },
  { f: wf("fix", "middle") - 2, s: "pop" },
  { f: wf("fix", "hot"), s: "chime", v: 0.55 },
  { f: wf("real", "redis") - 6, s: "pop", v: 0.7 },
  { f: wf("real", "python") - 6, s: "pop", v: 0.7 },
  { f: wf("recap", "hash") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "linked") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "use") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "full") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const LruCacheVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data} theme={theme} cues={cues}>
    <CleanSeq data={data} id="hook"><Hook /></CleanSeq>
    <CleanSeq data={data} id="answer"><Answer /></CleanSeq>
    <CleanSeq data={data} id="idea"><Idea /></CleanSeq>
    <CleanSeq data={data} id="read" to="evict"><Stage /></CleanSeq>
    <CleanSeq data={data} id="map" to="list"><Parts /></CleanSeq>
    <CleanSeq data={data} id="twist"><Twist /></CleanSeq>
    <CleanSeq data={data} id="fix"><Fix /></CleanSeq>
    <CleanSeq data={data} id="real"><Real /></CleanSeq>
    <CleanSeq data={data} id="recap"><Recap /></CleanSeq>
    <CleanSeq data={data} id="cta"><Cta /></CleanSeq>
  </VideoShell>
);
