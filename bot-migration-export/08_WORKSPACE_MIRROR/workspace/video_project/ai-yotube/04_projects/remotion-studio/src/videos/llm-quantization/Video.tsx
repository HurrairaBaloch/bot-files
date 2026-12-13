import React from "react";
import { CleanSeq } from "../../shared/Kit";
import { Cue, VideoShell } from "../../shared/VideoShell";
import { Bits, Cost, Cta, Fix, Hook, How, Real, Recap, Size, Twist } from "./scenes/Scenes";
import { data, wf } from "./timeline";

const cues: Cue[] = [
  { f: wf("hook", "four") - 8, s: "whoosh", v: 0.45 },
  { f: wf("hook", "four") + 8, s: "chime", v: 0.55 },
  { f: wf("size", "16bit"), s: "tick" },
  { f: wf("size", "bytes") - 4, s: "pop", v: 0.5 },
  { f: wf("size", "140") - 4, s: "pop" },
  { f: wf("size", "h100") - 6, s: "pop", v: 0.5 },
  { f: wf("size", "80") - 2, s: "buzz", v: 0.55 },
  { f: wf("bits", "8bit") - 4, s: "whoosh", v: 0.4 },
  { f: wf("bits", "8bit") + 14, s: "chime", v: 0.5 },
  { f: wf("bits", "4bit") - 4, s: "whoosh", v: 0.4 },
  { f: wf("bits", "scales") - 2, s: "tick" },
  { f: wf("how", "group") - 4, s: "pop", v: 0.5 },
  { f: wf("how", "biggest") - 2, s: "tick" },
  { f: wf("how", "scale") - 4, s: "pop" },
  { f: wf("how", "16") + 4, s: "chime", v: 0.55 },
  { f: wf("cost", "8bit") - 4, s: "pop", v: 0.5 },
  { f: wf("cost", "moves") - 2, s: "chime", v: 0.45 },
  { f: wf("cost", "4bit") - 4, s: "pop", v: 0.5 },
  { f: wf("cost", "drop") - 2, s: "tick" },
  { f: wf("twist", "outlier") - 4, s: "pop", v: 0.6 },
  { f: wf("twist", "stretches") - 2, s: "whoosh", v: 0.4 },
  { f: wf("twist", "zero"), s: "buzz", v: 0.6 },
  { f: wf("fix", "group") - 4, s: "pop", v: 0.6 },
  { f: wf("fix", "32") - 2, s: "tick" },
  { f: wf("fix", "outlier") - 2, s: "tick" },
  { f: wf("fix", "own", 1) - 2, s: "chime", v: 0.55 },
  { f: wf("real", "llamacpp") - 6, s: "pop", v: 0.7 },
  { f: wf("real", "gptq") - 6, s: "pop", v: 0.7 },
  { f: wf("real", "awq") - 6, s: "pop", v: 0.7 },
  { f: wf("recap", "bits") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "scale") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "round") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "watch") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const LlmQuantizationVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data} theme={theme} cues={cues}>
    <CleanSeq data={data} id="hook"><Hook /></CleanSeq>
    <CleanSeq data={data} id="size"><Size /></CleanSeq>
    <CleanSeq data={data} id="bits"><Bits /></CleanSeq>
    <CleanSeq data={data} id="how"><How /></CleanSeq>
    <CleanSeq data={data} id="cost"><Cost /></CleanSeq>
    <CleanSeq data={data} id="twist"><Twist /></CleanSeq>
    <CleanSeq data={data} id="fix"><Fix /></CleanSeq>
    <CleanSeq data={data} id="real"><Real /></CleanSeq>
    <CleanSeq data={data} id="recap"><Recap /></CleanSeq>
    <CleanSeq data={data} id="cta"><Cta /></CleanSeq>
  </VideoShell>
);
