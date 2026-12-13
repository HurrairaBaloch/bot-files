import React from "react";
import { CleanSeq } from "../../shared/Kit";
import { Cue, VideoShell } from "../../shared/VideoShell";
import { Buckets, Coins, Cta, Hook, Problem, Real, Recap, Size, Twist, Zeros } from "./scenes/Scenes";
import { data, wf } from "./timeline";

const cues: Cue[] = [
  { f: wf("hook", "billion"), s: "tick", v: 0.5 },
  { f: wf("hook", "12") - 4, s: "pop" },
  { f: wf("hook", "kilobytes") + 6, s: "chime", v: 0.5 },
  { f: wf("problem", "unique"), s: "tick", v: 0.45 },
  { f: wf("problem", "64-bit"), s: "tick", v: 0.45 },
  { f: wf("problem", "8") - 2, s: "buzz", v: 0.5 },
  { f: wf("problem", "counter") - 4, s: "pop", v: 0.5 },
  { f: wf("coins", "flip"), s: "tick", v: 0.4 },
  { f: wf("coins", "rare") - 4, s: "pop", v: 0.55 },
  { f: wf("coins", "thousand") - 4, s: "chime", v: 0.5 },
  { f: wf("zeros", "hashes") - 4, s: "whoosh", v: 0.35 },
  { f: wf("zeros", "zeros") - 2, s: "pop", v: 0.55 },
  { f: wf("zeros", "twenty") - 4, s: "pop", v: 0.6 },
  { f: wf("zeros", "million") - 4, s: "chime", v: 0.6 },
  { f: wf("buckets", "lucky") - 4, s: "buzz", v: 0.45 },
  { f: wf("buckets", "16,384") - 4, s: "whoosh", v: 0.4 },
  { f: wf("buckets", "longest") - 4, s: "tick" },
  { f: wf("buckets", "averages") - 4, s: "chime", v: 0.55 },
  { f: wf("size", "6") - 4, s: "tick" },
  { f: wf("size", "12") - 4, s: "pop", v: 0.6 },
  { f: wf("size", "0.81") - 4, s: "pop", v: 0.5 },
  { f: wf("twist", "twist") - 2, s: "pop", v: 0.6 },
  { f: wf("twist", "max") - 2, s: "tick" },
  { f: wf("twist", "monday") - 4, s: "whoosh", v: 0.35 },
  { f: wf("twist", "twice") - 4, s: "chime", v: 0.6 },
  { f: wf("real", "redis") - 6, s: "pop", v: 0.7 },
  { f: wf("real", "bigquery") - 6, s: "pop", v: 0.7 },
  { f: wf("real", "reddit") - 6, s: "pop", v: 0.7 },
  { f: wf("recap", "hash") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "count") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "split") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "merge") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const HyperloglogVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data} theme={theme} cues={cues}>
    <CleanSeq data={data} id="hook"><Hook /></CleanSeq>
    <CleanSeq data={data} id="problem"><Problem /></CleanSeq>
    <CleanSeq data={data} id="coins"><Coins /></CleanSeq>
    <CleanSeq data={data} id="zeros"><Zeros /></CleanSeq>
    <CleanSeq data={data} id="buckets"><Buckets /></CleanSeq>
    <CleanSeq data={data} id="size"><Size /></CleanSeq>
    <CleanSeq data={data} id="twist"><Twist /></CleanSeq>
    <CleanSeq data={data} id="real"><Real /></CleanSeq>
    <CleanSeq data={data} id="recap"><Recap /></CleanSeq>
    <CleanSeq data={data} id="cta"><Cta /></CleanSeq>
  </VideoShell>
);
