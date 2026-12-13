import React from "react";
import * as X from "./Scenes";
import { Cue, Seq, Shell } from "./WB";
import { wf } from "./timeline";

const safe = (id: string, w: string, d = 0, nth = 0) => { try { return wf(id, w, nth) - d; } catch { return -100; } };
const cues: Cue[] = [
  { f: safe("hook", "41-byte", 3), s: "pop", v: 0.45 },
  { f: safe("hook", "40", 3), s: "tick", v: 0.45 },
  { f: safe("what", "distributed", 3), s: "chime", v: 0.4 },
  { f: safe("snapshot", "snapshot", 3), s: "chime", v: 0.4 },
  { f: safe("hash", "40", 3), s: "pop", v: 0.45 },
  { f: safe("hash", "64-character", 3), s: "tick", v: 0.4 },
  { f: safe("objects", "parent", 3), s: "tick", v: 0.4 },
  { f: safe("head", "HEAD", 3), s: "chime", v: 0.4 },
  { f: safe("branch", "41", 3), s: "pop", v: 0.5 },
  { f: safe("merge", "two", 3), s: "chime", v: 0.45 },
  { f: safe("rebase", "new", 3, 1), s: "tick", v: 0.4 },
  { f: safe("danger", "outside", 3), s: "buzz", v: 0.4 },
  { f: safe("remote", "Fetch", 3), s: "tick", v: 0.4 },
  { f: safe("push", "rejects", 3), s: "buzz", v: 0.4 },
  { f: safe("interview", "Four", 3, 1), s: "pop", v: 0.4 },
  { f: safe("cta", "subscribe", 3), s: "chime", v: 0.5 },
];
const S: [string, React.FC][] = [
  ["hook", X.Hook], ["what", X.What], ["snapshot", X.Snapshot], ["hash", X.Hash], ["objects", X.Objects],
  ["head", X.Head], ["branch", X.Branch], ["merge", X.Merge], ["rebase", X.Rebase], ["danger", X.Danger],
  ["remote", X.Remote], ["push", X.Push], ["interview", X.Interview], ["recap", X.Recap], ["cta", X.Cta],
];
export const HowGitWorksLongVideo: React.FC = () => (
  <Shell cues={cues}>{S.map(([id, C]) => <Seq key={id} id={id}><C /></Seq>)}</Shell>
);
