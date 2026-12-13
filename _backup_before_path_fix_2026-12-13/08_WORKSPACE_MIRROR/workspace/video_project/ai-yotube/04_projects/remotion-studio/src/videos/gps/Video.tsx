import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame } from "remotion";
import { alpha, applyTheme, brand } from "../../brand";
import { FontsGate } from "../../fonts";
import { Background, Mono } from "../../ui";
import { prog } from "../../lib";
import { Cue, VideoShell } from "../../shared/VideoShell";
import { Cta, Fourth, Hook, Problem, Question, Recap, SkyMap, Steps, Twist } from "./scenes/Scenes";
import { data, wf } from "./timeline";

/** Short dip between scenes (same as qr-code / password-hashing): no two scenes' badges on screen together. */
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
  { f: wf("hook", "gps") - 2, s: "whoosh", v: 0.4 },
  { f: wf("hook", "20000") - 2, s: "pop", v: 0.55 },
  { f: wf("hook", "away") - 2, s: "chime", v: 0.6 },
  { f: wf("problem", "never") - 3, s: "buzz", v: 0.4 },
  { f: wf("problem", "listens") - 3, s: "pop", v: 0.45 },
  { f: wf("problem", "internet") - 3, s: "chime", v: 0.4 },
  { f: wf("question", "listening") - 3, s: "pop", v: 0.45 },
  { f: wf("question", "are") - 3, s: "pop", v: 0.45 },
  { f: wf("question", "lets") - 3, s: "tick", v: 0.5 },
  { f: wf("time", "atomic") - 3, s: "pop", v: 0.5 },
  { f: wf("time", "again") - 3, s: "tick", v: 0.45 },
  { f: wf("time", "time") - 3, s: "tick", v: 0.45 },
  { f: wf("time", "where") - 3, s: "chime", v: 0.45 },
  { f: wf("delay", "late") - 3, s: "whoosh", v: 0.4 },
  { f: wf("delay", "007") - 3, s: "tick", v: 0.45 },
  { f: wf("delay", "light") - 3, s: "pop", v: 0.45 },
  { f: wf("delay", "distance") - 3, s: "chime", v: 0.5 },
  { f: wf("spheres", "sphere") - 3, s: "pop", v: 0.45 },
  { f: wf("spheres", "three", 1) - 3, s: "pop", v: 0.45 },
  { f: wf("spheres", "spot") - 3, s: "chime", v: 0.5 },
  { f: wf("spheres", "trilateration") - 3, s: "tick", v: 0.45 },
  { f: wf("twist", "wait") - 2, s: "whoosh", v: 0.4 },
  { f: wf("twist", "cheap") - 3, s: "buzz", v: 0.4 },
  { f: wf("twist", "microsecond") - 3, s: "tick", v: 0.45 },
  { f: wf("twist", "300") - 3, s: "pop", v: 0.55 },
  { f: wf("twist", "street") - 3, s: "buzz", v: 0.5 },
  { f: wf("fourth", "fourth") - 3, s: "pop", v: 0.55 },
  { f: wf("fourth", "clock") - 3, s: "chime", v: 0.5 },
  { f: wf("fourth", "sky") - 3, s: "tick", v: 0.45 },
  { f: wf("fourth", "5") - 3, s: "chime", v: 0.6 },
  { f: wf("recap", "time") - 6, s: "pop", v: 0.6 },
  { f: wf("recap", "delay") - 6, s: "pop", v: 0.6 },
  { f: wf("recap", "spot") - 6, s: "pop", v: 0.6 },
  { f: wf("recap", "fourth") - 6, s: "pop", v: 0.6 },
  { f: wf("recap", "one") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const GpsVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data} theme={theme} cues={cues}>
    <CleanSeq id="hook"><Hook /></CleanSeq>
    <CleanSeq id="problem"><Problem /></CleanSeq>
    <CleanSeq id="question"><Question /></CleanSeq>
    <CleanSeq id="time" to="spheres"><Steps /></CleanSeq>
    <CleanSeq id="twist"><Twist /></CleanSeq>
    <CleanSeq id="fourth"><Fourth /></CleanSeq>
    <CleanSeq id="recap"><Sequence from={-14} layout="none"><Recap /></Sequence></CleanSeq>
    <CleanSeq id="cta"><Sequence from={-20} layout="none"><Cta /></Sequence></CleanSeq>
  </VideoShell>
);

/** 1080x1920 cover: readable title + the 20,000+ km number + satellites -> phone. */
export const GpsCover: React.FC<{ theme?: string }> = () => {
  applyTheme("cyan");
  const c = brand.color;
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: c.bg }}>
        <Background />
        <div style={{ position: "absolute", left: 70, right: 70, top: 290 }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, letterSpacing: 6, color: c.accent }}>INTERVIEW QUESTION</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 150, letterSpacing: -5, color: c.text, lineHeight: 0.98, marginTop: 24 }}>
            How GPS
            <br />
            <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 170 }}>works</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 700, height: 360, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${alpha(c.accent, 0.5)}`, overflow: "hidden" }}>
          <SkyMap w={940} h={360} f={0} pin={{ x: 470, y: 320 }} pinOn={1} beams={[1, 1, 1, 1]}
            sats={[{ x: 120, y: 130, on: 1 }, { x: 350, y: 70, on: 1 }, { x: 590, y: 70, on: 1 }, { x: 820, y: 130, on: 1 }]} />
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 1100, height: 230, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${c.accent}`, padding: "24px 40px", boxSizing: "border-box", boxShadow: `0 0 40px ${alpha(c.accent, 0.35)}`, display: "flex", alignItems: "center", gap: 30 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 104, color: c.accent, letterSpacing: -5, lineHeight: 1, whiteSpace: "nowrap" }}>20,000+ km</div>
          <div>
            <Mono size={26} color={c.muted} weight={700} spacing={3}>SATELLITES</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 46, color: c.text, letterSpacing: -2, lineHeight: 1.1, whiteSpace: "nowrap" }}>up high</div>
          </div>
        </div>
      </AbsoluteFill>
    </FontsGate>
  );
};
