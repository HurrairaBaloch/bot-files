import React from "react";
import { CleanSeq } from "../../shared/Kit";
import { Cue, VideoShell } from "../../shared/VideoShell";
import { Accept, Cta, Draft, Hook, Real, Recap, Slow, Speed, Twist, Verify } from "./scenes/Scenes";
import { data, wf } from "./timeline";

const cues: Cue[] = [
  { f: wf("hook", "llms"), s: "tick", v: 0.5 },
  { f: wf("hook", "3x") - 6, s: "pop" },
  { f: wf("hook", "faster") + 4, s: "chime", v: 0.5 },
  { f: wf("slow", "token") - 6, s: "tick", v: 0.4 },
  { f: wf("slow", "token") + 6, s: "tick", v: 0.4 },
  { f: wf("slow", "token") + 18, s: "tick", v: 0.4 },
  { f: wf("slow", "all") - 6, s: "whoosh", v: 0.35 },
  { f: wf("slow", "memory") - 4, s: "buzz", v: 0.45 },
  { f: wf("draft", "draft") - 8, s: "pop", v: 0.55 },
  { f: wf("draft", "five") - 6, s: "pop", v: 0.5 },
  { f: wf("draft", "fast") - 6, s: "whoosh", v: 0.35 },
  { f: wf("verify", "checks") - 8, s: "whoosh", v: 0.35 },
  { f: wf("verify", "one") - 4, s: "tick" },
  { f: wf("verify", "one", 1) - 4, s: "chime", v: 0.5 },
  { f: wf("accept", "keep") - 4, s: "chime", v: 0.5 },
  { f: wf("accept", "wrong") - 4, s: "buzz", v: 0.5 },
  { f: wf("accept", "throws") - 2, s: "tick" },
  { f: wf("accept", "right") - 4, s: "pop", v: 0.6 },
  { f: wf("twist", "twist") - 2, s: "pop", v: 0.6 },
  { f: wf("twist", "alone") - 2, s: "tick" },
  { f: wf("twist", "same") - 4, s: "chime", v: 0.6 },
  { f: wf("speed", "code") - 4, s: "tick" },
  { f: wf("speed", "more") - 4, s: "pop", v: 0.5 },
  { f: wf("speed", "paper") - 6, s: "whoosh", v: 0.35 },
  { f: wf("speed", "2") - 4, s: "chime", v: 0.55 },
  { f: wf("real", "llama.cpp") - 6, s: "pop", v: 0.7 },
  { f: wf("real", "vllm") - 6, s: "pop", v: 0.7 },
  { f: wf("real", "google") - 6, s: "pop", v: 0.7 },
  { f: wf("recap", "draft") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "verify") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "keep") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "same") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const SpeculativeDecodingVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data} theme={theme} cues={cues}>
    <CleanSeq data={data} id="hook"><Hook /></CleanSeq>
    <CleanSeq data={data} id="slow"><Slow /></CleanSeq>
    <CleanSeq data={data} id="draft"><Draft /></CleanSeq>
    <CleanSeq data={data} id="verify"><Verify /></CleanSeq>
    <CleanSeq data={data} id="accept"><Accept /></CleanSeq>
    <CleanSeq data={data} id="twist"><Twist /></CleanSeq>
    <CleanSeq data={data} id="speed"><Speed /></CleanSeq>
    <CleanSeq data={data} id="real"><Real /></CleanSeq>
    <CleanSeq data={data} id="recap"><Recap /></CleanSeq>
    <CleanSeq data={data} id="cta"><Cta /></CleanSeq>
  </VideoShell>
);
