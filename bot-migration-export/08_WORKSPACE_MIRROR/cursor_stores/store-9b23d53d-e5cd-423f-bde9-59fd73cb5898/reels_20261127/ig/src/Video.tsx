import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame } from "remotion";
import { alpha, applyTheme, brand } from "../../brand";
import { FontsGate } from "../../fonts";
import { Background, Mono } from "../../ui";
import { prog } from "../../lib";
import { Cue, VideoShell } from "../../shared/VideoShell";
import { Cta, Hook, Photo, Problem, Question, Recap, Steps, Twist, Zero } from "./scenes/Scenes";
import { data, wf } from "./timeline";

/** Short dip between scenes (same as gps / qr-code): no two scenes' badges on screen together. */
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
  { f: wf("hook", "jpeg") - 2, s: "whoosh", v: 0.4 },
  { f: wf("hook", "10") - 2, s: "pop", v: 0.55 },
  { f: wf("hook", "smaller") - 2, s: "chime", v: 0.6 },
  { f: wf("problem", "megapixel") - 3, s: "tick", v: 0.45 },
  { f: wf("problem", "pixels") - 3, s: "pop", v: 0.45 },
  { f: wf("problem", "3") - 3, s: "tick", v: 0.45 },
  { f: wf("problem", "36") - 3, s: "buzz", v: 0.4 },
  { f: wf("question", "3.6") - 3, s: "pop", v: 0.45 },
  { f: wf("question", "fine") - 3, s: "pop", v: 0.45 },
  { f: wf("question", "lets") - 3, s: "tick", v: 0.5 },
  { f: wf("color", "brightness") - 3, s: "pop", v: 0.45 },
  { f: wf("color", "color") - 3, s: "pop", v: 0.45 },
  { f: wf("color", "better") - 3, s: "tick", v: 0.45 },
  { f: wf("color", "4") - 3, s: "chime", v: 0.5 },
  { f: wf("blocks", "cut") - 3, s: "whoosh", v: 0.35 },
  { f: wf("blocks", "8") - 3, s: "tick", v: 0.45 },
  { f: wf("blocks", "64") - 3, s: "chime", v: 0.5 },
  { f: wf("patterns", "recipe") - 3, s: "pop", v: 0.45 },
  { f: wf("patterns", "smooth") - 3, s: "tick", v: 0.45 },
  { f: wf("patterns", "busy") - 3, s: "tick", v: 0.45 },
  { f: wf("patterns", "dct") - 3, s: "chime", v: 0.5 },
  { f: wf("twist", "wait") - 2, s: "whoosh", v: 0.4 },
  { f: wf("twist", "nothing") - 3, s: "buzz", v: 0.45 },
  { f: wf("twist", "big") - 3, s: "buzz", v: 0.4 },
  { f: wf("zero", "busy") - 3, s: "tick", v: 0.45 },
  { f: wf("zero", "zero") - 3, s: "pop", v: 0.55 },
  { f: wf("zero", "packs") - 3, s: "tick", v: 0.45 },
  { f: wf("zero", "zeros") - 3, s: "pop", v: 0.45 },
  { f: wf("zero", "smaller") - 3, s: "chime", v: 0.6 },
  { f: wf("recap", "color") - 6, s: "pop", v: 0.6 },
  { f: wf("recap", "blocks") - 6, s: "pop", v: 0.6 },
  { f: wf("recap", "patterns") - 6, s: "pop", v: 0.6 },
  { f: wf("recap", "zero") - 6, s: "pop", v: 0.6 },
  { f: wf("recap", "ten") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const JpegVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data} theme={theme} cues={cues}>
    <CleanSeq id="hook"><Hook /></CleanSeq>
    <CleanSeq id="problem"><Problem /></CleanSeq>
    <CleanSeq id="question"><Question /></CleanSeq>
    <CleanSeq id="color" to="patterns"><Steps /></CleanSeq>
    <CleanSeq id="twist"><Twist /></CleanSeq>
    <CleanSeq id="zero"><Zero /></CleanSeq>
    <CleanSeq id="recap"><Sequence from={-14} layout="none"><Recap /></Sequence></CleanSeq>
    <CleanSeq id="cta"><Sequence from={-20} layout="none"><Cta /></Sequence></CleanSeq>
  </VideoShell>
);

/** 1080x1920 cover: readable title + the 10x number + the photo. */
export const JpegCover: React.FC<{ theme?: string }> = () => {
  applyTheme("lime");
  const c = brand.color;
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: c.bg }}>
        <Background />
        <div style={{ position: "absolute", left: 70, right: 70, top: 290 }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, letterSpacing: 6, color: c.accent }}>INTERVIEW QUESTION</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 150, letterSpacing: -5, color: c.text, lineHeight: 0.98, marginTop: 24 }}>
            How JPEG
            <br />
            <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 170 }}>works</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 700, height: 360, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${alpha(c.accent, 0.5)}`, overflow: "hidden", display: "flex", alignItems: "center", justifyContent: "center" }}>
          <Photo w={500} grid8={1} />
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 1100, height: 230, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${c.accent}`, padding: "24px 40px", boxSizing: "border-box", boxShadow: `0 0 40px ${alpha(c.accent, 0.35)}`, display: "flex", alignItems: "center", gap: 34 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 130, color: c.accent, letterSpacing: -6, lineHeight: 1, whiteSpace: "nowrap" }}>10×</div>
          <div>
            <Mono size={26} color={c.muted} weight={700} spacing={3}>SMALLER PHOTOS</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 56, color: c.text, letterSpacing: -2, lineHeight: 1.1, whiteSpace: "nowrap" }}>36 MB → 3.6 MB</div>
          </div>
        </div>
      </AbsoluteFill>
    </FontsGate>
  );
};
