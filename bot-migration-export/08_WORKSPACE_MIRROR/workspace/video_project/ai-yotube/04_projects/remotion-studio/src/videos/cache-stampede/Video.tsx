import React from "react";
import { CleanSeq } from "../../shared/Kit";
import { Cue, VideoShell } from "../../shared/VideoShell";
import { Cta, Early, Expire, Flood, Hook, Jitter, Lock, Normal, Recap, Rehook } from "./scenes/Scenes";
import { data, wf } from "./timeline";

const cues: Cue[] = [
  { f: wf("hook", "cache"), s: "tick", v: 0.45 },
  { f: wf("hook", "database") - 4, s: "buzz", v: 0.5 },
  { f: wf("normal", "hot") - 4, s: "pop", v: 0.5 },
  { f: wf("normal", "10000") - 3, s: "tick", v: 0.45 },
  { f: wf("normal", "none") - 4, s: "chime", v: 0.4 },
  { f: wf("expire", "out") - 2, s: "buzz", v: 0.45 },
  { f: wf("expire", "200") - 4, s: "tick", v: 0.45 },
  { f: wf("expire", "miss") - 4, s: "buzz", v: 0.5 },
  { f: wf("flood", "2000") - 4, s: "whoosh", v: 0.4 },
  { f: wf("flood", "slows") - 4, s: "buzz", v: 0.5 },
  { f: wf("flood", "more") - 4, s: "buzz", v: 0.45 },
  { f: wf("rehook", "2010") - 4, s: "pop", v: 0.6 },
  { f: wf("rehook", "25") - 4, s: "buzz", v: 0.5 },
  { f: wf("rehook", "deleting") - 4, s: "whoosh", v: 0.35 },
  { f: wf("lock", "one", 1) - 4, s: "pop", v: 0.55 },
  { f: wf("lock", "lock") - 4, s: "tick", v: 0.5 },
  { f: wf("lock", "1999") - 4, s: "pop", v: 0.45 },
  { f: wf("lock", "stale") - 4, s: "chime", v: 0.5 },
  { f: wf("jitter", "jitter") - 4, s: "pop", v: 0.55 },
  { f: wf("jitter", "random") - 4, s: "whoosh", v: 0.4 },
  { f: wf("jitter", "together") - 4, s: "chime", v: 0.5 },
  { f: wf("early", "early") - 4, s: "pop", v: 0.55 },
  { f: wf("early", "before") - 4, s: "tick", v: 0.5 },
  { f: wf("early", "served") - 2, s: "chime", v: 0.5 },
  { f: wf("recap", "lock") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "jitter") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "refresh") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const CacheStampedeVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data} theme={theme} cues={cues}>
    <CleanSeq data={data} id="hook"><Hook /></CleanSeq>
    <CleanSeq data={data} id="normal"><Normal /></CleanSeq>
    <CleanSeq data={data} id="expire"><Expire /></CleanSeq>
    <CleanSeq data={data} id="flood"><Flood /></CleanSeq>
    <CleanSeq data={data} id="rehook"><Rehook /></CleanSeq>
    <CleanSeq data={data} id="lock"><Lock /></CleanSeq>
    <CleanSeq data={data} id="jitter"><Jitter /></CleanSeq>
    <CleanSeq data={data} id="early"><Early /></CleanSeq>
    <CleanSeq data={data} id="recap"><Recap /></CleanSeq>
    <CleanSeq data={data} id="cta"><Cta /></CleanSeq>
  </VideoShell>
);
