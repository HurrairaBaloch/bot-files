import React from "react";
import { CleanSeq } from "../../shared/Kit";
import { Cue, VideoShell } from "../../shared/VideoShell";
import { Chain, Cta, Freeze, Hook, MathScene, Nines, Recap, Rehook, Spend } from "./scenes/Scenes";
import { data, wf } from "./timeline";

const cues: Cue[] = [
  { f: wf("hook", "999"), s: "tick", v: 0.45 },
  { f: wf("hook", "43") - 4, s: "buzz", v: 0.5 },
  { f: wf("math", "43200") - 4, s: "tick", v: 0.45 },
  { f: wf("math", "43") - 4, s: "pop", v: 0.55 },
  { f: wf("math", "error") - 4, s: "chime", v: 0.5 },
  { f: wf("nines", "9999") - 4, s: "pop", v: 0.55 },
  { f: wf("nines", "4") - 4, s: "tick", v: 0.45 },
  { f: wf("nines", "26") - 4, s: "pop", v: 0.55 },
  { f: wf("rehook", "no") - 2, s: "buzz", v: 0.5 },
  { f: wf("rehook", "googles") - 4, s: "whoosh", v: 0.35 },
  { f: wf("spend", "deploys") - 4, s: "tick", v: 0.45 },
  { f: wf("spend", "experiments") - 4, s: "tick", v: 0.45 },
  { f: wf("spend", "risky") - 4, s: "tick", v: 0.45 },
  { f: wf("spend", "ship") - 4, s: "chime", v: 0.5 },
  { f: wf("freeze", "zero") - 4, s: "buzz", v: 0.55 },
  { f: wf("freeze", "except") - 4, s: "pop", v: 0.5 },
  { f: wf("chain", "three") - 4, s: "whoosh", v: 0.35 },
  { f: wf("chain", "997") - 4, s: "pop", v: 0.55 },
  { f: wf("chain", "130") - 4, s: "buzz", v: 0.5 },
  { f: wf("recap", "count") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "spend") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "freeze") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const ErrorBudgetVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data} theme={theme} cues={cues}>
    <CleanSeq data={data} id="hook"><Hook /></CleanSeq>
    <CleanSeq data={data} id="math"><MathScene /></CleanSeq>
    <CleanSeq data={data} id="nines"><Nines /></CleanSeq>
    <CleanSeq data={data} id="rehook"><Rehook /></CleanSeq>
    <CleanSeq data={data} id="spend"><Spend /></CleanSeq>
    <CleanSeq data={data} id="freeze"><Freeze /></CleanSeq>
    <CleanSeq data={data} id="chain"><Chain /></CleanSeq>
    <CleanSeq data={data} id="recap"><Recap /></CleanSeq>
    <CleanSeq data={data} id="cta"><Cta /></CleanSeq>
  </VideoShell>
);
