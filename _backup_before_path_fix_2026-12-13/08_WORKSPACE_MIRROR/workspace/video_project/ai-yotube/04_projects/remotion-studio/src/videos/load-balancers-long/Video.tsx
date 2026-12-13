import React from "react";
import { Cue, Seq16, Shell16 } from "./Shell16";
import { Flaw, Herd, Hook, Least, Proof, RoundRobin, Two, Weighted, What } from "./ScenesA";
import { Active, Cta, Drain, Interview, L4, L7, Passive, Spof, Sticky, StickyFix } from "./ScenesB";
import { data, wf } from "./timeline";

const cues: Cue[] = [
  { f: wf("hook", "triples") - 4, s: "tick", v: 0.4 },
  { f: wf("hook", "falls") - 2, s: "buzz", v: 0.45 },
  { f: wf("hook", "load") - 4, s: "chime", v: 0.5 },
  { f: wf("what", "address") - 4, s: "pop", v: 0.45 },
  { f: wf("what", "dies") - 2, s: "buzz", v: 0.4 },
  { f: wf("rr", "default") - 4, s: "pop", v: 0.45 },
  { f: wf("weighted", "weight") - 4, s: "pop", v: 0.45 },
  { f: wf("flaw", "stuck") - 4, s: "buzz", v: 0.4 },
  { f: wf("least", "fewest") - 4, s: "chime", v: 0.5 },
  { f: wf("herd", "rush") - 4, s: "buzz", v: 0.45 },
  { f: wf("two", "less") - 4, s: "chime", v: 0.5 },
  { f: wf("proof", "exponential") - 4, s: "pop", v: 0.5 },
  { f: wf("passive", "one") - 4, s: "buzz", v: 0.4 },
  { f: wf("active", "dead") - 4, s: "buzz", v: 0.4 },
  { f: wf("active", "six") - 4, s: "pop", v: 0.45 },
  { f: wf("l4", "network") - 4, s: "pop", v: 0.4 },
  { f: wf("l7", "api") - 4, s: "tick", v: 0.45 },
  { f: wf("l7", "images") - 4, s: "tick", v: 0.45 },
  { f: wf("sticky", "logged") - 4, s: "buzz", v: 0.45 },
  { f: wf("stickyfix", "dies") - 2, s: "buzz", v: 0.4 },
  { f: wf("stickyfix", "stateless") - 4, s: "chime", v: 0.5 },
  { f: wf("drain", "300") - 4, s: "pop", v: 0.45 },
  { f: wf("spof", "dies") - 2, s: "buzz", v: 0.45 },
  { f: wf("spof", "backup") - 2, s: "chime", v: 0.5 },
  { f: wf("cta", "subscribe") - 4, s: "chime", v: 0.6 },
];

const S: [string, React.FC][] = [
  ["hook", Hook], ["what", What], ["rr", RoundRobin], ["weighted", Weighted], ["flaw", Flaw], ["least", Least], ["herd", Herd], ["two", Two],
  ["proof", Proof], ["passive", Passive], ["active", Active], ["l4", L4], ["l7", L7], ["sticky", Sticky], ["stickyfix", StickyFix], ["drain", Drain],
  ["spof", Spof], ["interview", Interview], ["cta", Cta],
];

export const LoadBalancersLongVideo: React.FC = () => (
  <Shell16 data={data} cues={cues}>
    {S.map(([id, C]) => (
      <Seq16 key={id} data={data} id={id}><C /></Seq16>
    ))}
  </Shell16>
);
