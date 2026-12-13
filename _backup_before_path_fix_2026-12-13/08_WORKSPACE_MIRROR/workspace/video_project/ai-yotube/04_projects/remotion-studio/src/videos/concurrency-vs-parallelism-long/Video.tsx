import React from "react";
import * as X from "./Scenes";
import { Cue, Seq, Shell } from "./K";
import { wf } from "./timeline";
const safe = (id: string, w: string, d = 0, nth = 0) => { try { return wf(id, w, nth) - d; } catch { return -100; } };
const cues: Cue[] = [
  { f: safe("hook", "hundred", 2), s: "pop", v: 0.35 },
  { f: safe("hook", "answer", 2), s: "chime", v: 0.35 },
  { f: safe("hook2", "not", 2), s: "buzz", v: 0.3 },
  { f: safe("serial", "wait", 2), s: "buzz", v: 0.3 },
  { f: safe("concdef", "concurrency", 2), s: "chime", v: 0.35 },
  { f: safe("pardef", "parallelism", 2), s: "chime", v: 0.35 },
  { f: safe("illusion", "illusion", 2), s: "pop", v: 0.35 },
  { f: safe("split", "four", 2, 2), s: "chime", v: 0.35 },
  { f: safe("danger", "race", 2), s: "buzz", v: 0.3 },
  { f: safe("race", "7", 2), s: "buzz", v: 0.3 },
  { f: safe("race", "lock", 2), s: "chime", v: 0.35 },
  { f: safe("cta", "subscribe", 2), s: "pop", v: 0.4 },
];
const S: [string, React.FC][] = [
  ["hook", X.Hook], ["hook2", X.Hook2], ["confuse", X.Confuse], ["oneline", X.Oneline], ["promise", X.Promise_],
  ["task", X.Task], ["core", X.Core], ["kitchen", X.Kitchen], ["serial", X.Serial], ["juggle", X.Juggle],
  ["concdef", X.Concdef], ["second", X.Second], ["pardef", X.Pardef], ["map", X.MapS], ["switch", X.Switch],
  ["illusion", X.Illusion], ["waiting", X.Waiting], ["usewait", X.Usewait], ["async", X.Async], ["cpubound", X.Cpubound],
  ["nohelp", X.Nohelp], ["split", X.Split], ["upto", X.Upto], ["matrix", X.Matrix], ["threads", X.Threads],
  ["danger", X.Danger], ["race", X.Race], ["which", X.Which], ["interview", X.Interview], ["recap", X.Recap], ["cta", X.Cta],
];
export const CvpVideo: React.FC = () => (
  <Shell cues={cues}>{S.map(([id, C]) => <Seq key={id} id={id}><C /></Seq>)}</Shell>
);
