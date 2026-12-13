import React from "react";
import { CleanSeq } from "../../shared/Kit";
import { Cue, VideoShell } from "../../shared/VideoShell";
import { Answer, Cta, CurveStage, Down, Hook, Idea, Recap, Streak } from "./scenes/Scenes";
import { data, wf } from "./timeline";

const cues: Cue[] = [
  { f: wf("hook", "one") - 2, s: "pop", v: 0.7 },
  { f: wf("hook", "percent") - 1, s: "chime", v: 0.45 },
  { f: wf("answer", "thirty-seven") - 2, s: "pop", v: 0.7 },
  { f: wf("answer", "times") - 1, s: "chime", v: 0.55 },
  { f: wf("answer", "compounding") - 2, s: "whoosh", v: 0.4 },
  { f: wf("idea", "motivation") - 2, s: "buzz", v: 0.4 },
  { f: wf("idea", "fades") - 2, s: "whoosh", v: 0.35 },
  { f: wf("idea", "Tiny") - 2, s: "pop", v: 0.6 },
  { f: wf("math", "one") - 2, s: "tick", v: 0.7 },
  { f: wf("math", "one", 1) - 1, s: "pop", v: 0.55 },
  { f: wf("math", "year") - 2, s: "chime", v: 0.5 },
  { f: wf("curve", "one") - 2, s: "tick" },
  { f: wf("curve", "flat") - 2, s: "whoosh", v: 0.3 },
  { f: wf("curve", "hundred") - 2, s: "pop", v: 0.6 },
  { f: wf("curve", "steep") - 2, s: "chime", v: 0.55 },
  { f: wf("year", "three") - 2, s: "tick" },
  { f: wf("year", "thirty-seven") - 2, s: "chime", v: 0.7 },
  { f: wf("down", "worse") - 2, s: "buzz", v: 0.55 },
  { f: wf("down", "zero") - 2, s: "buzz", v: 0.45 },
  { f: wf("twist", "twist") - 2, s: "whoosh", v: 0.4 },
  { f: wf("twist", "one") - 2, s: "tick" },
  { f: wf("twist", "two") - 2, s: "buzz", v: 0.55 },
  { f: wf("twist", "habit") - 2, s: "buzz", v: 0.45 },
  { f: wf("do", "streak") - 2, s: "pop", v: 0.7 },
  { f: wf("do", "small") - 2, s: "chime", v: 0.65 },
  { f: wf("recap", "One") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "Compound") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "twice") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "Comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const OnePercentBetterVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data} theme={theme} cues={cues}>
    <CleanSeq data={data} id="hook"><Hook /></CleanSeq>
    <CleanSeq data={data} id="answer"><Answer /></CleanSeq>
    <CleanSeq data={data} id="idea"><Idea /></CleanSeq>
    <CleanSeq data={data} id="math" to="year"><CurveStage /></CleanSeq>
    <CleanSeq data={data} id="down"><Down /></CleanSeq>
    <CleanSeq data={data} id="twist" to="do"><Streak /></CleanSeq>
    <CleanSeq data={data} id="recap"><Recap /></CleanSeq>
    <CleanSeq data={data} id="cta"><Cta /></CleanSeq>
  </VideoShell>
);
