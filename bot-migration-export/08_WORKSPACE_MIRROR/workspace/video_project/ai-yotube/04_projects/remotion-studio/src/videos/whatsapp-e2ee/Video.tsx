import React from "react";
import { CleanSeq } from "../../shared/Kit";
import { Cue } from "../../shared/VideoShell";
import { Backup, Cta, Hook, Keys, Lock, Problem, Ratchet, Recap, Secret, Twist, Verify } from "./scenes/Scenes";
import { GoldShell } from "./Shell";
import { TL, TLProvider, tlHi, tlUr } from "./timeline";

const cuesFor = ({ wf }: TL): Cue[] => [
  { f: wf("hook", "message") - 2, s: "tick", v: 0.45 },
  { f: wf("hook", "nahi") - 4, s: "buzz", v: 0.5 },
  { f: wf("problem", "lock") - 4, s: "pop", v: 0.5 },
  { f: wf("problem", "chabi") - 4, s: "pop", v: 0.5 },
  { f: wf("keys", "public") - 2, s: "whoosh", v: 0.35 },
  { f: wf("keys", "bahar") - 4, s: "buzz", v: 0.45 },
  { f: wf("secret", "secret") - 4, s: "chime", v: 0.5 },
  { f: wf("secret", "jata") - 4, s: "buzz", v: 0.4 },
  { f: wf("lock", "lock") - 2, s: "tick", v: 0.5 },
  { f: wf("lock", "signal") - 4, s: "pop", v: 0.6 },
  { f: wf("ratchet", "leak") - 4, s: "buzz", v: 0.5 },
  { f: wf("ratchet", "safe") - 4, s: "chime", v: 0.5 },
  { f: wf("verify", "60") - 4, s: "tick", v: 0.45 },
  { f: wf("verify", "same") - 4, s: "chime", v: 0.55 },
  { f: wf("twist", "twist") - 2, s: "pop", v: 0.6 },
  { f: wf("twist", "metadata") - 4, s: "pop", v: 0.7 },
  { f: wf("backup", "nahi") - 4, s: "buzz", v: 0.5 },
  { f: wf("backup", "on") - 2, s: "chime", v: 0.6 },
  { f: wf("recap", "phone") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "travel") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "key") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "backup") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

const Body: React.FC<{ tl: TL }> = ({ tl }) => {
  const data = tl.data;
  return (
    <TLProvider tl={tl}>
      <GoldShell data={data} cues={cuesFor(tl)}>
        <CleanSeq data={data} id="hook"><Hook /></CleanSeq>
        <CleanSeq data={data} id="problem"><Problem /></CleanSeq>
        <CleanSeq data={data} id="keys"><Keys /></CleanSeq>
        <CleanSeq data={data} id="secret"><Secret /></CleanSeq>
        <CleanSeq data={data} id="lock"><Lock /></CleanSeq>
        <CleanSeq data={data} id="ratchet"><Ratchet /></CleanSeq>
        <CleanSeq data={data} id="verify"><Verify /></CleanSeq>
        <CleanSeq data={data} id="twist"><Twist /></CleanSeq>
        <CleanSeq data={data} id="backup"><Backup /></CleanSeq>
        <CleanSeq data={data} id="recap"><Recap /></CleanSeq>
        <CleanSeq data={data} id="cta"><Cta /></CleanSeq>
      </GoldShell>
    </TLProvider>
  );
};

export const WhatsappE2eeUrVideo: React.FC<{ theme?: string }> = () => <Body tl={tlUr} />;
export const WhatsappE2eeHiVideo: React.FC<{ theme?: string }> = () => <Body tl={tlHi} />;
