import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame } from "remotion";
import { alpha, applyTheme, brand } from "../../brand";
import { FontsGate } from "../../fonts";
import { Background, Mono } from "../../ui";
import { prog } from "../../lib";
import { Cue, VideoShell } from "../../shared/VideoShell";
import { Cta, Hook, Problem, QR, Question, Recap, Scan, Steps, TornPiece, Twist } from "./scenes/Scenes";
import { data, wf } from "./timeline";

/**
 * Like Kit's CleanSeq (no two scenes' badges on screen together), but a much shorter dip:
 * out over the last 3 frames, next scene in over its first 2 (its cards are already mid-pop on frame 0), so there are no dim near-empty frames at cuts.
 */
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
  { f: wf("hook", "30%") - 2, s: "pop", v: 0.55 },
  { f: wf("hook", "scans") - 3, s: "chime", v: 0.6 },
  { f: wf("problem", "letters") - 3, s: "buzz", v: 0.4 },
  { f: wf("problem", "dark") - 3, s: "tick", v: 0.45 },
  { f: wf("problem", "light") - 3, s: "tick", v: 0.45 },
  { f: wf("problem", "link") - 3, s: "pop", v: 0.5 },
  { f: wf("problem", "second") - 3, s: "chime", v: 0.45 },
  { f: wf("question", "hold") - 3, s: "pop", v: 0.45 },
  { f: wf("question", "survive") - 3, s: "pop", v: 0.45 },
  { f: wf("question", "lets") - 3, s: "tick", v: 0.5 },
  { f: wf("bits", "ones") - 3, s: "tick", v: 0.45 },
  { f: wf("bits", "dark") - 3, s: "pop", v: 0.5 },
  { f: wf("bits", "light") - 3, s: "pop", v: 0.5 },
  { f: wf("finder", "corners") - 3, s: "pop", v: 0.55 },
  { f: wf("finder", "finder") - 3, s: "chime", v: 0.45 },
  { f: wf("finder", "where") - 3, s: "tick", v: 0.45 },
  { f: wf("finder", "up") - 3, s: "whoosh", v: 0.35 },
  { f: wf("backup", "backup") - 3, s: "pop", v: 0.5 },
  { f: wf("backup", "reedsolomon") - 10, s: "buzz", v: 0.35 },
  { f: wf("backup", "rebuild") - 1, s: "chime", v: 0.5 },
  { f: wf("twist", "wait") - 2, s: "whoosh", v: 0.4 },
  { f: wf("twist", "l") - 3, s: "tick", v: 0.45 },
  { f: wf("twist", "m") - 3, s: "tick", v: 0.45 },
  { f: wf("twist", "q") - 3, s: "tick", v: 0.45 },
  { f: wf("twist", "h") - 3, s: "pop", v: 0.6 },
  { f: wf("twist", "logo") - 3, s: "chime", v: 0.55 },
  { f: wf("scan", "corners") - 3, s: "pop", v: 0.5 },
  { f: wf("scan", "never") - 3, s: "buzz", v: 0.4 },
  { f: wf("scan", "reads") - 3, s: "whoosh", v: 0.35 },
  { f: wf("scan", "fixes") - 3, s: "chime", v: 0.5 },
  { f: wf("scan", "opens") - 3, s: "pop", v: 0.6 },
  { f: wf("recap", "bits") - 6, s: "pop", v: 0.6 },
  { f: wf("recap", "finder") - 6, s: "pop", v: 0.6 },
  { f: wf("recap", "backup") - 6, s: "pop", v: 0.6 },
  { f: wf("recap", "scan") - 6, s: "pop", v: 0.6 },
  { f: wf("recap", "one") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const QrCodeVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data} theme={theme} cues={cues}>
    <CleanSeq id="hook"><Hook /></CleanSeq>
    <CleanSeq id="problem"><Problem /></CleanSeq>
    <CleanSeq id="question"><Question /></CleanSeq>
    <CleanSeq id="bits" to="backup"><Steps /></CleanSeq>
    <CleanSeq id="twist"><Twist /></CleanSeq>
    <CleanSeq id="scan"><Scan /></CleanSeq>
    <CleanSeq id="recap"><Sequence from={-14} layout="none"><Recap /></Sequence></CleanSeq>
    <CleanSeq id="cta"><Sequence from={-20} layout="none"><Cta /></Sequence></CleanSeq>
  </VideoShell>
);

/** 1080x1920 cover: readable title + torn QR + "up to 30% can be torn off". */
export const QrCodeCover: React.FC<{ theme?: string }> = () => {
  applyTheme("mint");
  const c = brand.color;
  const QS = 470;
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: c.bg }}>
        <Background />
        <div style={{ position: "absolute", left: 70, right: 70, top: 290 }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, letterSpacing: 6, color: c.accent }}>INTERVIEW QUESTION</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 150, letterSpacing: -5, color: c.text, lineHeight: 0.98, marginTop: 24 }}>
            How QR
            <br />
            codes <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 170 }}>work</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 170, top: 700, width: QS, height: QS }}>
          <QR size={QS} tear={1} />
          <TornPiece size={QS} style={{ left: 0, top: 0, transform: "translate(120px, 26px) rotate(9deg)", transformOrigin: "80% 50%", opacity: 0.85 }} />
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 1220, height: 210, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${c.accent}`, padding: "24px 40px", boxSizing: "border-box", boxShadow: `0 0 40px ${alpha(c.accent, 0.35)}`, display: "flex", alignItems: "center", gap: 30 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 130, color: c.accent, letterSpacing: -5, lineHeight: 1 }}>30%</div>
          <div>
            <Mono size={28} color={c.muted} weight={700} spacing={4}>UP TO 30% TORN OFF</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 60, color: c.text, letterSpacing: -2, lineHeight: 1.1 }}>still scans ✓</div>
          </div>
        </div>
      </AbsoluteFill>
    </FontsGate>
  );
};
