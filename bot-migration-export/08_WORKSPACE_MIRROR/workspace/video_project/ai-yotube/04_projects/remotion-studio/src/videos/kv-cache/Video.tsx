import React from "react";
import { CleanSeq } from "../../shared/Kit";
import { Cue, VideoShell } from "../../shared/VideoShell";
import { Attend, Cta, Fix, Hook, Naive, Pages, Recap, Rehook, Shrink, Size } from "./scenes/Scenes";
import { data, wf } from "./timeline";

const cues: Cue[] = [
  { f: wf("hook", "kv"), s: "tick", v: 0.45 },
  { f: wf("hook", "slower") - 4, s: "buzz", v: 0.45 },
  { f: wf("attend", "token") - 4, s: "pop", v: 0.5 },
  { f: wf("attend", "looks") - 2, s: "whoosh", v: 0.35 },
  { f: wf("attend", "keys") - 4, s: "tick", v: 0.45 },
  { f: wf("attend", "values") - 4, s: "tick", v: 0.45 },
  { f: wf("naive", "1000") - 4, s: "tick", v: 0.45 },
  { f: wf("naive", "999") - 4, s: "buzz", v: 0.4 },
  { f: wf("naive", "1001") - 4, s: "tick", v: 0.45 },
  { f: wf("naive", "again") - 4, s: "buzz", v: 0.5 },
  { f: wf("fix", "once") - 4, s: "pop", v: 0.55 },
  { f: wf("fix", "reuse") - 4, s: "chime", v: 0.5 },
  { f: wf("fix", "one") - 4, s: "pop", v: 0.55 },
  { f: wf("rehook", "catch") - 4, s: "pop", v: 0.7 },
  { f: wf("rehook", "memory") - 2, s: "buzz", v: 0.5 },
  { f: wf("size", "half") - 4, s: "pop", v: 0.6 },
  { f: wf("size", "gigabytes") - 4, s: "buzz", v: 0.5 },
  { f: wf("shrink", "shares") - 2, s: "whoosh", v: 0.35 },
  { f: wf("shrink", "8x") - 4, s: "chime", v: 0.6 },
  { f: wf("pages", "pages") - 4, s: "tick", v: 0.5 },
  { f: wf("pages", "80%") - 4, s: "buzz", v: 0.45 },
  { f: wf("pages", "4%") - 4, s: "chime", v: 0.6 },
  { f: wf("recap", "store") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "reuse") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "pay") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const KvCacheVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data} theme={theme} cues={cues}>
    <CleanSeq data={data} id="hook"><Hook /></CleanSeq>
    <CleanSeq data={data} id="attend"><Attend /></CleanSeq>
    <CleanSeq data={data} id="naive"><Naive /></CleanSeq>
    <CleanSeq data={data} id="fix"><Fix /></CleanSeq>
    <CleanSeq data={data} id="rehook"><Rehook /></CleanSeq>
    <CleanSeq data={data} id="size"><Size /></CleanSeq>
    <CleanSeq data={data} id="shrink"><Shrink /></CleanSeq>
    <CleanSeq data={data} id="pages"><Pages /></CleanSeq>
    <CleanSeq data={data} id="recap"><Recap /></CleanSeq>
    <CleanSeq data={data} id="cta"><Cta /></CleanSeq>
  </VideoShell>
);
