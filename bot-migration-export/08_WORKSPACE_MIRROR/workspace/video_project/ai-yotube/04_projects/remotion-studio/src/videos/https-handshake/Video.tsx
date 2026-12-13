import React from "react";
import { AbsoluteFill } from "remotion";
import { applyTheme, brand, alpha } from "../../brand";
import { FontsGate } from "../../fonts";
import { Background } from "../../ui";
import { CleanSeq } from "../../shared/Kit";
import { Cue, VideoShell } from "../../shared/VideoShell";
import { Catch, Cert, Cta, Hook, Listener, Mix, Problem, Question, Recap, Strong } from "./scenes/Scenes";
import { data, wf } from "./timeline";

const cues: Cue[] = [
  { f: wf("hook", "https") + 2, s: "pop", v: 0.5 },
  { f: wf("hook", "password") - 2, s: "buzz", v: 0.4 },
  { f: wf("hook", "wi-fi") + 6, s: "pop", v: 0.5 },
  { f: wf("problem", "plain", 1) - 2, s: "tick", v: 0.45 },
  { f: wf("problem", "read") - 3, s: "buzz", v: 0.45 },
  { f: wf("problem", "change") - 3, s: "buzz", v: 0.55 },
  { f: wf("question", "secret") - 3, s: "pop", v: 0.5 },
  { f: wf("question", "never") - 3, s: "tick", v: 0.5 },
  { f: wf("question", "listening") - 6, s: "buzz", v: 0.45 },
  { f: wf("cert", "hello") - 4, s: "pop", v: 0.45 },
  { f: wf("cert", "certificate") - 6, s: "pop", v: 0.5 },
  { f: wf("cert", "trusts") - 2, s: "chime", v: 0.55 },
  { f: wf("mix", "secret") - 3, s: "pop", v: 0.5 },
  { f: wf("mix", "mix") - 2, s: "whoosh", v: 0.4 },
  { f: wf("mix", "again") - 4, s: "pop", v: 0.5 },
  { f: wf("mix", "same") - 3, s: "pop", v: 0.6 },
  { f: wf("mix", "key") - 2, s: "chime", v: 0.6 },
  { f: wf("listener", "sees"), s: "tick", v: 0.45 },
  { f: wf("listener", "unmix") - 3, s: "buzz", v: 0.5 },
  { f: wf("listener", "diffie-hellman") - 4, s: "pop", v: 0.7 },
  { f: wf("catch", "catch") - 2, s: "pop", v: 0.6 },
  { f: wf("catch", "slow") - 2, s: "tick", v: 0.5 },
  { f: wf("catch", "once") - 3, s: "pop", v: 0.6 },
  { f: wf("catch", "aes") - 4, s: "chime", v: 0.6 },
  { f: wf("strong", "options") - 4, s: "pop", v: 0.6 },
  { f: wf("strong", "guessing") - 4, s: "whoosh", v: 0.35 },
  { f: wf("strong", "universe") - 4, s: "pop", v: 0.6 },
  { f: wf("recap", "check") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "mix") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "lock") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "padlock") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const HttpsHandshakeVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data} theme={theme} cues={cues}>
    <CleanSeq data={data} id="hook"><Hook /></CleanSeq>
    <CleanSeq data={data} id="problem"><Problem /></CleanSeq>
    <CleanSeq data={data} id="question"><Question /></CleanSeq>
    <CleanSeq data={data} id="cert"><Cert /></CleanSeq>
    <CleanSeq data={data} id="mix"><Mix /></CleanSeq>
    <CleanSeq data={data} id="listener"><Listener /></CleanSeq>
    <CleanSeq data={data} id="catch"><Catch /></CleanSeq>
    <CleanSeq data={data} id="strong"><Strong /></CleanSeq>
    <CleanSeq data={data} id="recap"><Recap /></CleanSeq>
    <CleanSeq data={data} id="cta"><Cta /></CleanSeq>
  </VideoShell>
);

const LOCK = "M6 11h12v10H6zM8.5 11V7.5a3.5 3.5 0 0 1 7 0V11M12 15v2.5";
const OPEN = "M6 11h12v10H6zM8.5 11V7.5a3.5 3.5 0 0 1 6.8-1.2M12 15v2.5";

/** 1080x1920 cover: readable title + the HTTP vs HTTPS conflict. */
export const HttpsHandshakeCover: React.FC<{ theme?: string }> = () => {
  applyTheme("cyan");
  const c = brand.color;
  const row = (open: boolean) => (
    <div style={{ height: 230, borderRadius: 36, background: brand.t.cardTop, border: `2px solid ${open ? alpha(c.red, 0.6) : alpha(c.accent, 0.7)}`, padding: "30px 40px", boxSizing: "border-box", display: "flex", alignItems: "center", gap: 30 }}>
      <svg width="96" height="96" viewBox="0 0 24 24" fill="none" stroke={open ? c.red : c.accent} strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round"><path d={open ? OPEN : LOCK} /></svg>
      <div>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 30, letterSpacing: 4, color: open ? c.red : c.accent }}>{open ? "HTTP" : "HTTPS"}</div>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 54, color: open ? c.text : c.accent, marginTop: 8 }}>{open ? "password: sunny123" : "x9#Qf2+a7Lk0=bE"}</div>
      </div>
    </div>
  );
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: c.bg }}>
        <Background />
        <div style={{ position: "absolute", left: 70, right: 70, top: 300 }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, letterSpacing: 6, color: c.accent }}>INTERVIEW QUESTION</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 140, letterSpacing: -5, color: c.text, lineHeight: 0.98, marginTop: 24 }}>
            How HTTPS
            <br />
            <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 160 }}>works</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 800, display: "flex", flexDirection: "column", gap: 34 }}>
          {row(true)}
          {row(false)}
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 1360, fontFamily: brand.font.sans, fontWeight: 800, fontSize: 54, color: c.text, letterSpacing: -1 }}>
          Strangers share a <span style={{ color: c.accent }}>secret key</span>
        </div>
      </AbsoluteFill>
    </FontsGate>
  );
};
