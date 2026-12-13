import React from "react";
import { Cue, Seq16, Shell16 } from "./Shell16";
import * as X from "./Scenes";
import { data, wf } from "./timeline";

const safe = (id: string, w: string, d = 0) => { try { return wf(id, w) - d; } catch { return -100; } };
const cues: Cue[] = [
  { f: safe("hook", "fifth", 4), s: "pop", v: 0.45 },
  { f: safe("hook", "80", 2), s: "buzz", v: 0.45 },
  { f: safe("hook", "20", 4), s: "chime", v: 0.5 },
  { f: safe("cache", "hit", 4), s: "tick", v: 0.45 },
  { f: safe("cache", "miss", 2), s: "buzz", v: 0.35 },
  { f: safe("mod", "3", 4), s: "pop", v: 0.45 },
  { f: safe("add", "2", 4), s: "buzz", v: 0.4 },
  { f: safe("eighty", "8003", 4), s: "pop", v: 0.5 },
  { f: safe("stampede", "down", 2), s: "buzz", v: 0.45 },
  { f: safe("idea", "circle", 4), s: "chime", v: 0.5 },
  { f: safe("clockwise", "first", 4), s: "pop", v: 0.45 },
  { f: safe("addring", "only", 4), s: "chime", v: 0.5 },
  { f: safe("remove", "dies", 2), s: "buzz", v: 0.4 },
  { f: safe("uneven", "53", 4), s: "buzz", v: 0.4 },
  { f: safe("vnodes", "20", 4), s: "chime", v: 0.5 },
  { f: safe("lookup", "10", 4), s: "pop", v: 0.45 },
  { f: safe("jump", "five", 4), s: "tick", v: 0.45 },
  { f: safe("cta", "subscribe", 4), s: "chime", v: 0.6 },
];
const S: [string, React.FC][] = [
  ["hook", X.Hook], ["cache", X.Cache], ["many", X.Many], ["hash", X.Hash], ["mod", X.Mod], ["add", X.Add], ["eighty", X.Eighty], ["worse", X.Worse],
  ["stampede", X.Stampede], ["idea", X.Idea], ["ring", X.RingScene], ["clockwise", X.Clockwise], ["addring", X.AddRing], ["remove", X.Remove],
  ["uneven", X.Uneven], ["vnodes", X.VNodes], ["bonus", X.Bonus], ["replicas", X.Replicas], ["lookup", X.Lookup], ["real", X.Real], ["nginx", X.Nginx],
  ["jump", X.Jump], ["recap", X.Recap], ["cta", X.Cta],
];
export const ConsistentHashingLongVideo: React.FC = () => (
  <Shell16 data={data} cues={cues.filter((q) => q.f >= 0)}>
    {S.map(([id, C]) => <Seq16 key={id} data={data} id={id}><C /></Seq16>)}
  </Shell16>
);
