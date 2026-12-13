import React from "react";
import * as X from "./Scenes";
import { Cue, Seq, Shell } from "./WB";
import { wf } from "./timeline";

const safe = (id: string, w: string, d = 0, nth = 0) => { try { return wf(id, w, nth) - d; } catch { return -100; } };
const cues: Cue[] = [
  { f: safe("hook", "200", 3), s: "buzz", v: 0.4 },
  { f: safe("hook", "every", 3), s: "pop", v: 0.45 },
  { f: safe("what", "no", 3), s: "buzz", v: 0.35 },
  { f: safe("why", "fair", 3), s: "chime", v: 0.4 },
  { f: safe("status", "429", 3), s: "buzz", v: 0.4 },
  { f: safe("fixed", "resets", 3), s: "tick", v: 0.45 },
  { f: safe("bug", "200", 3), s: "buzz", v: 0.4 },
  { f: safe("bug", "Double", 3), s: "pop", v: 0.5 },
  { f: safe("log", "exact", 3), s: "chime", v: 0.4 },
  { f: safe("counter", "allowed", 3), s: "chime", v: 0.45 },
  { f: safe("bucket", "drops", 3), s: "tick", v: 0.45 },
  { f: safe("bucket", "empty", 3), s: "buzz", v: 0.35 },
  { f: safe("burst", "10", 3), s: "whoosh", v: 0.35 },
  { f: safe("leaky", "overflows", 3), s: "buzz", v: 0.35 },
  { f: safe("servers", "300", 3), s: "buzz", v: 0.4 },
  { f: safe("servers", "Redis", 3), s: "chime", v: 0.45 },
  { f: safe("race", "atomic", 3), s: "chime", v: 0.4 },
  { f: safe("interview", "Four", 3, 1), s: "pop", v: 0.4 },
  { f: safe("cta", "subscribe", 3), s: "chime", v: 0.5 },
];
const S: [string, React.FC][] = [
  ["hook", X.Hook], ["what", X.What], ["why", X.Why], ["status", X.Status], ["fixed", X.Fixed], ["bug", X.Bug], ["log", X.Log],
  ["counter", X.Counter], ["bucket", X.BucketScene], ["burst", X.Burst], ["leaky", X.Leaky], ["servers", X.Servers], ["race", X.Race],
  ["where", X.Where], ["interview", X.Interview], ["recap", X.Recap], ["cta", X.Cta],
];
export const RateLimitingLongVideo: React.FC = () => (
  <Shell cues={cues}>{S.map(([id, C]) => <Seq key={id} id={id}><C /></Seq>)}</Shell>
);
