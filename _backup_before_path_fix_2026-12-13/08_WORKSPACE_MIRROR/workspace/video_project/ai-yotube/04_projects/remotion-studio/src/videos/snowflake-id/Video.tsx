import React from "react";
import { CleanSeq } from "../../shared/Kit";
import { Cue, VideoShell } from "../../shared/VideoShell";
import { Bits, Cta, Hook, MathScene, Problem, Real, Recap, Sorted, Twist, Uuid } from "./scenes/Scenes";
import { data, wf } from "./timeline";

const cues: Cue[] = [
  { f: wf("hook", "snowflake"), s: "tick", v: 0.5 },
  { f: wf("hook", "million") + 2, s: "pop" },
  { f: wf("hook", "no") - 4, s: "buzz", v: 0.45 },
  { f: wf("problem", "unique"), s: "tick", v: 0.45 },
  { f: wf("problem", "one", 1) - 2, s: "tick", v: 0.45 },
  { f: wf("problem", "dies") - 2, s: "buzz", v: 0.55 },
  { f: wf("problem", "nobody") - 4, s: "pop", v: 0.5 },
  { f: wf("uuid", "uuids") - 2, s: "whoosh", v: 0.35 },
  { f: wf("uuid", "128") - 2, s: "pop", v: 0.5 },
  { f: wf("uuid", "scatter") - 4, s: "tick", v: 0.45 },
  { f: wf("uuid", "index") - 4, s: "buzz", v: 0.4 },
  { f: wf("bits", "64") - 4, s: "pop", v: 0.55 },
  { f: wf("bits", "41") - 4, s: "tick" },
  { f: wf("bits", "10") - 4, s: "tick" },
  { f: wf("bits", "12") - 4, s: "tick" },
  { f: wf("bits", "sequence") - 2, s: "chime", v: 0.5 },
  { f: wf("math", "69") - 4, s: "pop", v: 0.55 },
  { f: wf("math", "1,024") - 4, s: "pop", v: 0.55 },
  { f: wf("math", "4,096") - 4, s: "pop", v: 0.55 },
  { f: wf("math", "each") - 2, s: "chime", v: 0.6 },
  { f: wf("sorted", "bigger") - 4, s: "tick" },
  { f: wf("sorted", "timestamp") - 4, s: "chime", v: 0.5 },
  { f: wf("twist", "catch") - 2, s: "pop", v: 0.6 },
  { f: wf("twist", "backwards") - 2, s: "whoosh", v: 0.4 },
  { f: wf("twist", "repeat") - 4, s: "buzz", v: 0.55 },
  { f: wf("twist", "refuses") - 4, s: "pop", v: 0.7 },
  { f: wf("real", "discord") - 6, s: "pop", v: 0.7 },
  { f: wf("real", "instagram") - 6, s: "pop", v: 0.7 },
  { f: wf("real", "41") - 6, s: "pop", v: 0.6 },
  { f: wf("recap", "time") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "machine") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "sequence") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "64") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const SnowflakeIdVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data} theme={theme} cues={cues}>
    <CleanSeq data={data} id="hook"><Hook /></CleanSeq>
    <CleanSeq data={data} id="problem"><Problem /></CleanSeq>
    <CleanSeq data={data} id="uuid"><Uuid /></CleanSeq>
    <CleanSeq data={data} id="bits"><Bits /></CleanSeq>
    <CleanSeq data={data} id="math"><MathScene /></CleanSeq>
    <CleanSeq data={data} id="sorted"><Sorted /></CleanSeq>
    <CleanSeq data={data} id="twist"><Twist /></CleanSeq>
    <CleanSeq data={data} id="real"><Real /></CleanSeq>
    <CleanSeq data={data} id="recap"><Recap /></CleanSeq>
    <CleanSeq data={data} id="cta"><Cta /></CleanSeq>
  </VideoShell>
);
