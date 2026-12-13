import React from "react";
import { CleanSeq } from "../../shared/Kit";
import { Cue, VideoShell } from "../../shared/VideoShell";
import { BuildChange, Compare, Cta, Find, Hook, Real, Recap, Twist } from "./scenes/Scenes";
import { data, wf } from "./timeline";

const cues: Cue[] = [
  { f: wf("hook", "million"), s: "tick", v: 0.5 },
  { f: wf("hook", "one") - 4, s: "pop" },
  { f: wf("hook", "hash") + 4, s: "chime", v: 0.5 },
  { f: wf("build", "block") + 6, s: "pop", v: 0.5 },
  { f: wf("build", "pair"), s: "pop", v: 0.55 },
  { f: wf("build", "again", 1), s: "pop", v: 0.55 },
  { f: wf("build", "root") - 4, s: "chime", v: 0.6 },
  { f: wf("change", "byte"), s: "buzz", v: 0.55 },
  { f: wf("change", "hash"), s: "tick" },
  { f: wf("change", "above") - 4, s: "tick" },
  { f: wf("change", "above") + 8, s: "tick" },
  { f: wf("change", "root") - 4, s: "buzz", v: 0.45 },
  { f: wf("compare", "roots") - 6, s: "whoosh", v: 0.4 },
  { f: wf("compare", "same") - 2, s: "pop" },
  { f: wf("compare", "matches") - 2, s: "chime", v: 0.6 },
  { f: wf("find", "root") - 4, s: "buzz", v: 0.4 },
  { f: wf("find", "down") - 2, s: "tick" },
  { f: wf("find", "down") + 8, s: "tick" },
  { f: wf("find", "down") + 18, s: "tick" },
  { f: wf("find", "twenty") - 4, s: "chime", v: 0.55 },
  { f: wf("twist", "twist") - 2, s: "pop", v: 0.6 },
  { f: wf("twist", "million") - 4, s: "whoosh", v: 0.35 },
  { f: wf("twist", "twenty") - 2, s: "chime", v: 0.6 },
  { f: wf("real", "git") - 6, s: "pop", v: 0.7 },
  { f: wf("real", "bitcoin") - 6, s: "pop", v: 0.7 },
  { f: wf("real", "cassandra") - 6, s: "pop", v: 0.7 },
  { f: wf("recap", "hash") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "pair") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "compare") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "walk") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const MerkleTreeVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data} theme={theme} cues={cues}>
    <CleanSeq data={data} id="hook"><Hook /></CleanSeq>
    <CleanSeq data={data} id="build" to="change"><BuildChange /></CleanSeq>
    <CleanSeq data={data} id="compare"><Compare /></CleanSeq>
    <CleanSeq data={data} id="find"><Find /></CleanSeq>
    <CleanSeq data={data} id="twist"><Twist /></CleanSeq>
    <CleanSeq data={data} id="real"><Real /></CleanSeq>
    <CleanSeq data={data} id="recap"><Recap /></CleanSeq>
    <CleanSeq data={data} id="cta"><Cta /></CleanSeq>
  </VideoShell>
);
