import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame } from "remotion";
import { alpha, applyTheme, brand } from "../../brand";
import { FontsGate } from "../../fonts";
import { Background, Mono } from "../../ui";
import { prog } from "../../lib";
import { Cue, VideoShell } from "../../shared/VideoShell";
import { Check, Cta, H_FINAL, Hook, I, Problem, PW, Question, Recap, Steps, Svg, Twist } from "./scenes/Scenes";
import { data, wf } from "./timeline";

/** Short dip between scenes (same as qr-code): no two scenes' badges on screen together, no dim near-empty frames. */
const QuickFade: React.FC<{ len: number; first: boolean; last: boolean; children: React.ReactNode }> = ({ len, first, last, children }) => {
  const f = useCurrentFrame();
  const enter = first ? 1 : prog(f, -1, 3);
  const exit = last ? 1 : 1 - prog(f, len - 3, 3, (t) => t);
  return <AbsoluteFill style={{ opacity: Math.min(enter, exit), transform: `translateY(${(1 - enter) * 14}px)` }}>{children}</AbsoluteFill>;
};
const CleanSeq: React.FC<{ id: string; to?: string; children: React.ReactNode }> = ({ id, to, children }) => {
  const s = data.scenes.find((x) => x.id === id)!;
  const end = to ? data.scenes.find((x) => x.id === to)!.endFrame : s.endFrame;
  const len = end - s.startFrame;
  return (
    <Sequence from={s.startFrame} durationInFrames={len}>
      <QuickFade len={len} first={s.startFrame === 0} last={end >= data.durationInFrames}>{children}</QuickFade>
    </Sequence>
  );
};

const cues: Cue[] = [
  { f: wf("hook", "hash") - 2, s: "whoosh", v: 0.4 },
  { f: wf("hook", "600000") - 2, s: "pop", v: 0.55 },
  { f: wf("hook", "times") - 2, s: "chime", v: 0.6 },
  { f: wf("problem", "password") - 3, s: "buzz", v: 0.4 },
  { f: wf("problem", "steal") - 3, s: "pop", v: 0.45 },
  { f: wf("problem", "once") - 3, s: "buzz", v: 0.45 },
  { f: wf("question", "check") - 3, s: "pop", v: 0.45 },
  { f: wf("question", "knowing") - 3, s: "pop", v: 0.45 },
  { f: wf("question", "lets") - 3, s: "tick", v: 0.5 },
  { f: wf("salt", "salt") - 3, s: "pop", v: 0.5 },
  { f: wf("salt", "random") - 3, s: "tick", v: 0.45 },
  { f: wf("salt", "every") - 3, s: "tick", v: 0.45 },
  { f: wf("salt", "mixed") - 3, s: "chime", v: 0.45 },
  { f: wf("hash", "hash") - 3, s: "whoosh", v: 0.4 },
  { f: wf("hash", "oneway") - 3, s: "pop", v: 0.45 },
  { f: wf("hash", "same") - 3, s: "tick", v: 0.45 },
  { f: wf("hash", "back") - 3, s: "buzz", v: 0.4 },
  { f: wf("repeat", "again") - 3, s: "tick", v: 0.45 },
  { f: wf("repeat", "600000") - 3, s: "pop", v: 0.6 },
  { f: wf("repeat", "moment") - 3, s: "chime", v: 0.4 },
  { f: wf("repeat", "stuck") - 3, s: "buzz", v: 0.45 },
  { f: wf("twist", "wait") - 2, s: "whoosh", v: 0.4 },
  { f: wf("twist", "same", 1) - 3, s: "buzz", v: 0.45 },
  { f: wf("twist", "lists") - 3, s: "tick", v: 0.45 },
  { f: wf("twist", "unique") - 3, s: "chime", v: 0.55 },
  { f: wf("check", "salt") - 3, s: "pop", v: 0.45 },
  { f: wf("check", "hash") - 3, s: "pop", v: 0.45 },
  { f: wf("check", "log") - 3, s: "tick", v: 0.45 },
  { f: wf("check", "match") - 3, s: "chime", v: 0.6 },
  { f: wf("recap", "salt") - 6, s: "pop", v: 0.6 },
  { f: wf("recap", "hash") - 6, s: "pop", v: 0.6 },
  { f: wf("recap", "repeat") - 6, s: "pop", v: 0.6 },
  { f: wf("recap", "store") - 6, s: "pop", v: 0.6 },
  { f: wf("recap", "one") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const PasswordHashingVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data} theme={theme} cues={cues}>
    <CleanSeq id="hook"><Hook /></CleanSeq>
    <CleanSeq id="problem"><Problem /></CleanSeq>
    <CleanSeq id="question"><Question /></CleanSeq>
    <CleanSeq id="salt" to="repeat"><Steps /></CleanSeq>
    <CleanSeq id="twist"><Twist /></CleanSeq>
    <CleanSeq id="check"><Check /></CleanSeq>
    <CleanSeq id="recap"><Sequence from={-14} layout="none"><Recap /></Sequence></CleanSeq>
    <CleanSeq id="cta"><Sequence from={-20} layout="none"><Cta /></Sequence></CleanSeq>
  </VideoShell>
);

/** 1080x1920 cover: readable title + the 600,000x number + password -> hash. */
export const PasswordHashingCover: React.FC<{ theme?: string }> = () => {
  applyTheme("magenta");
  const c = brand.color;
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: c.bg }}>
        <Background />
        <div style={{ position: "absolute", left: 70, right: 70, top: 290 }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, letterSpacing: 6, color: c.accent }}>INTERVIEW QUESTION</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 132, letterSpacing: -5, color: c.text, lineHeight: 0.98, marginTop: 24 }}>
            How password
            <br />
            hashing <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 150 }}>works</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 720, height: 300, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${alpha(c.accent, 0.5)}`, padding: "34px 40px", boxSizing: "border-box", display: "flex", flexDirection: "column", gap: 24 }}>
          <div style={{ display: "flex", alignItems: "center", gap: 18 }}>
            <Svg d={I.lock} col={c.accent} size={56} />
            <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 54, color: c.text }}>{PW}</span>
          </div>
          <div style={{ display: "flex", alignItems: "center", gap: 18 }}>
            <Svg d={I.arrow} col={c.accent} size={56} sw={2.4} />
            <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 54, color: c.accent }}>{H_FINAL}…</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 1080, height: 230, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${c.accent}`, padding: "24px 40px", boxSizing: "border-box", boxShadow: `0 0 40px ${alpha(c.accent, 0.35)}`, display: "flex", alignItems: "center", gap: 30 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 120, color: c.accent, letterSpacing: -5, lineHeight: 1 }}>600,000×</div>
          <div>
            <Mono size={28} color={c.muted} weight={700} spacing={4}>HASHED</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 48, color: c.text, letterSpacing: -2, lineHeight: 1.1 }}>never saved</div>
          </div>
        </div>
      </AbsoluteFill>
    </FontsGate>
  );
};
