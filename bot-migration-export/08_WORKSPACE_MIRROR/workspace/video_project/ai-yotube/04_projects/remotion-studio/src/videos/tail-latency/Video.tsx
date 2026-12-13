import React from "react";
import { CleanSeq } from "../../shared/Kit";
import { Cue, VideoShell } from "../../shared/VideoShell";
import { Cost, Cta, Fanout, Hedge, Hook, MathScene, Proof, Recap, Rehook, Server } from "./scenes/Scenes";
import { data, wf } from "./timeline";

const cues: Cue[] = [
  { f: wf("hook", "tail"), s: "tick", v: 0.45 },
  { f: wf("hook", "63%") - 4, s: "buzz", v: 0.5 },
  { f: wf("server", "10") - 4, s: "tick", v: 0.45 },
  { f: wf("server", "second") - 4, s: "buzz", v: 0.45 },
  { f: wf("server", "p99") - 2, s: "pop", v: 0.55 },
  { f: wf("fanout", "asks") - 2, s: "whoosh", v: 0.35 },
  { f: wf("fanout", "slowest") - 2, s: "buzz", v: 0.5 },
  { f: wf("math", "37%") - 4, s: "pop", v: 0.55 },
  { f: wf("math", "63%") - 4, s: "buzz", v: 0.5 },
  { f: wf("rehook", "no") - 2, s: "buzz", v: 0.5 },
  { f: wf("rehook", "more") - 6, s: "pop", v: 0.7 },
  { f: wf("hedge", "hedged") - 2, s: "tick", v: 0.5 },
  { f: wf("hedge", "late") - 4, s: "tick", v: 0.45 },
  { f: wf("hedge", "copy") - 2, s: "whoosh", v: 0.35 },
  { f: wf("hedge", "first") - 4, s: "chime", v: 0.55 },
  { f: wf("proof", "bigtable") - 4, s: "pop", v: 0.5 },
  { f: wf("proof", "1800") - 4, s: "buzz", v: 0.4 },
  { f: wf("proof", "74") - 4, s: "chime", v: 0.6 },
  { f: wf("cost", "2%") - 4, s: "pop", v: 0.65 },
  { f: wf("recap", "fan-out") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "watch") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "hedge") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const TailLatencyVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data} theme={theme} cues={cues}>
    <CleanSeq data={data} id="hook"><Hook /></CleanSeq>
    <CleanSeq data={data} id="server"><Server /></CleanSeq>
    <CleanSeq data={data} id="fanout"><Fanout /></CleanSeq>
    <CleanSeq data={data} id="math"><MathScene /></CleanSeq>
    <CleanSeq data={data} id="rehook"><Rehook /></CleanSeq>
    <CleanSeq data={data} id="hedge"><Hedge /></CleanSeq>
    <CleanSeq data={data} id="proof"><Proof /></CleanSeq>
    <CleanSeq data={data} id="cost"><Cost /></CleanSeq>
    <CleanSeq data={data} id="recap"><Recap /></CleanSeq>
    <CleanSeq data={data} id="cta"><Cta /></CleanSeq>
  </VideoShell>
);
