import React from "react";
import { CleanSeq } from "../../shared/Kit";
import { Cue, VideoShell } from "../../shared/VideoShell";
import { Answer, Commit, Cta, Hook, Real, Recap, Recovery, Twist, Why } from "./scenes/Scenes";
import { data, wf } from "./timeline";

const cues: Cue[] = [
  { f: wf("hook", "midwrite"), s: "buzz", v: 0.6 },
  { f: wf("hook", "there") - 4, s: "pop" },
  { f: wf("answer", "writeahead") - 4, s: "pop" },
  { f: wf("answer", "change") - 4, s: "whoosh", v: 0.4 },
  { f: wf("answer", "first") - 2, s: "chime", v: 0.5 },
  { f: wf("why", "random"), s: "tick" },
  { f: wf("why", "random") + 12, s: "tick", v: 0.5 },
  { f: wf("why", "adding") - 6, s: "pop", v: 0.6 },
  { f: wf("why", "sequential") - 2, s: "chime", v: 0.5 },
  { f: wf("append", "append") - 4, s: "pop" },
  { f: wf("append", "flush"), s: "whoosh", v: 0.45 },
  { f: wf("append", "fsync") + 6, s: "chime", v: 0.5 },
  { f: wf("commit", "committed") - 2, s: "chime", v: 0.65 },
  { f: wf("commit", "pages") - 2, s: "tick" },
  { f: wf("commit", "background") + 12, s: "pop", v: 0.5 },
  { f: wf("crash", "cuts") - 2, s: "buzz", v: 0.6 },
  { f: wf("crash", "stale") - 2, s: "tick" },
  { f: wf("crash", "half") - 2, s: "buzz", v: 0.4 },
  { f: wf("replay", "replays") - 2, s: "whoosh", v: 0.4 },
  { f: wf("replay", "checkpoint") - 2, s: "pop", v: 0.6 },
  { f: wf("replay", "back") - 2, s: "chime", v: 0.65 },
  { f: wf("twist", "forever"), s: "buzz", v: 0.4 },
  { f: wf("twist", "checkpoint") - 2, s: "pop" },
  { f: wf("twist", "disk") - 4, s: "tick" },
  { f: wf("twist", "recycled") - 2, s: "chime", v: 0.55 },
  { f: wf("real", "postgres") - 6, s: "pop", v: 0.7 },
  { f: wf("real", "sqlite") - 6, s: "pop", v: 0.7 },
  { f: wf("real", "mysqls") - 6, s: "pop", v: 0.7 },
  { f: wf("recap", "log") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "flush") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "say") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "replay") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const WriteAheadLogVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data} theme={theme} cues={cues}>
    <CleanSeq data={data} id="hook"><Hook /></CleanSeq>
    <CleanSeq data={data} id="answer"><Answer /></CleanSeq>
    <CleanSeq data={data} id="why"><Why /></CleanSeq>
    <CleanSeq data={data} id="append" to="commit"><Commit /></CleanSeq>
    <CleanSeq data={data} id="crash" to="replay"><Recovery /></CleanSeq>
    <CleanSeq data={data} id="twist"><Twist /></CleanSeq>
    <CleanSeq data={data} id="real"><Real /></CleanSeq>
    <CleanSeq data={data} id="recap"><Recap /></CleanSeq>
    <CleanSeq data={data} id="cta"><Cta /></CleanSeq>
  </VideoShell>
);
