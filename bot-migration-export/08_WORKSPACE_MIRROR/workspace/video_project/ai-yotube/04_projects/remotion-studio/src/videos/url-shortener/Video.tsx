import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame } from "remotion";
import { alpha, applyTheme, brand } from "../../brand";
import { FontsGate } from "../../fonts";
import { Background, Mono } from "../../ui";
import { prog } from "../../lib";
import { Cue, VideoShell } from "../../shared/VideoShell";
import { Cache, Cta, Hook, I, Problem, Question, Recap, Steps, Svg, Twist } from "./scenes/Scenes";
import { data, wf } from "./timeline";

/**
 * Like Kit's CleanSeq (no two scenes' badges on screen together), but a much shorter dip:
 * out over the last 3 frames, next scene in over its first 2 (its cards are already mid-pop on frame 0), so there are no dim near-empty frames at cuts.
 */
const QuickFade: React.FC<{ len: number; first: boolean; last: boolean; children: React.ReactNode }> = ({ len, first, last, children }) => {
  const f = useCurrentFrame();
  const enter = first ? 1 : prog(f, -1, 3); // first frame already ~70% in: no fully black frame at a cut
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
  { f: wf("hook", "7") - 2, s: "pop", v: 0.5 },
  { f: wf("hook", "35") - 2, s: "chime", v: 0.55 },
  { f: wf("problem", "2000") - 3, s: "tick", v: 0.45 },
  { f: wf("problem", "hard") - 3, s: "buzz", v: 0.4 },
  { f: wf("problem", "ugly") - 3, s: "buzz", v: 0.35 },
  { f: wf("problem", "url") - 4, s: "pop", v: 0.55 },
  { f: wf("problem", "bitly") - 3, s: "tick", v: 0.45 },
  { f: wf("question", "right") - 3, s: "pop", v: 0.5 },
  { f: wf("question", "trillions") - 3, s: "tick", v: 0.5 },
  { f: wf("question", "lets") - 4, s: "pop", v: 0.45 },
  { f: wf("save", "saves") - 3, s: "pop", v: 0.5 },
  { f: wf("save", "million") - 3, s: "chime", v: 0.45 },
  { f: wf("encode", "small") - 3, s: "tick", v: 0.4 },
  { f: wf("encode", "capital") - 3, s: "tick", v: 0.4 },
  { f: wf("encode", "0") - 3, s: "tick", v: 0.4 },
  { f: wf("encode", "4c92") - 3, s: "chime", v: 0.6 },
  { f: wf("redirect", "click") - 3, s: "pop", v: 0.5 },
  { f: wf("redirect", "finds") - 3, s: "tick", v: 0.45 },
  { f: wf("redirect", "sends") - 3, s: "whoosh", v: 0.4 },
  { f: wf("redirect", "redirect") - 3, s: "pop", v: 0.6 },
  { f: wf("twist", "wait") - 2, s: "whoosh", v: 0.4 },
  { f: wf("twist", "each") - 2, s: "tick", v: 0.4 },
  { f: wf("twist", "62", 0) - 3, s: "pop", v: 0.5 },
  { f: wf("twist", "62", 1) - 3, s: "tick", v: 0.45 },
  { f: wf("twist", "35", 1) - 3, s: "chime", v: 0.6 },
  { f: wf("twist", "enough") - 4, s: "pop", v: 0.7 },
  { f: wf("cache", "cache") - 4, s: "pop", v: 0.55 },
  { f: wf("cache", "never") - 3, s: "chime", v: 0.5 },
  { f: wf("recap", "save") - 4, s: "pop", v: 0.6 },
  { f: wf("recap", "number") - 6, s: "pop", v: 0.6 },
  { f: wf("recap", "base") - 6, s: "pop", v: 0.6 },
  { f: wf("recap", "redirect") - 6, s: "pop", v: 0.6 },
  { f: wf("recap", "one") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const UrlShortenerVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data} theme={theme} cues={cues}>
    <CleanSeq id="hook"><Hook /></CleanSeq>
    <CleanSeq id="problem"><Problem /></CleanSeq>
    <CleanSeq id="question"><Question /></CleanSeq>
    <CleanSeq id="save" to="redirect"><Steps /></CleanSeq>
    <CleanSeq id="twist"><Twist /></CleanSeq>
    <CleanSeq id="cache"><Cache /></CleanSeq>
    <CleanSeq id="recap"><Sequence from={-14} layout="none"><Recap /></Sequence></CleanSeq>
    <CleanSeq id="cta"><Sequence from={-20} layout="none"><Cta /></Sequence></CleanSeq>
  </VideoShell>
);

/** 1080x1920 cover: readable title + 7 characters -> 3.5 trillion links. */
export const UrlShortenerCover: React.FC<{ theme?: string }> = () => {
  applyTheme("orange");
  const c = brand.color;
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: c.bg }}>
        <Background />
        <div style={{ position: "absolute", left: 70, right: 70, top: 290 }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, letterSpacing: 6, color: c.accent }}>INTERVIEW QUESTION</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 150, letterSpacing: -5, color: c.text, lineHeight: 0.98, marginTop: 24 }}>
            How short
            <br />
            links <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 170 }}>work</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 760, height: 200, borderRadius: 36, background: brand.t.cardTop, border: `2px solid ${alpha(c.accent, 0.6)}`, display: "flex", alignItems: "center", justifyContent: "center", gap: 12 }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 46, color: c.muted }}>bit.ly/</span>
          {"aB3xK9q".split("").map((ch, i) => (
            <div key={i} style={{ width: 86, height: 104, borderRadius: 18, border: `2px solid ${c.accent}`, background: alpha(c.accent, 0.14), display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 54, color: c.accent }}>{ch}</div>
          ))}
        </div>
        <div style={{ position: "absolute", left: 0, right: 0, top: 985, display: "flex", justifyContent: "center" }}>
          <Svg d={I.down} col={c.accent} size={70} sw={2.6} />
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 1075, height: 230, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${c.accent}`, padding: "26px 40px", boxSizing: "border-box", boxShadow: `0 0 40px ${alpha(c.accent, 0.35)}` }}>
          <Mono size={28} color={c.muted} weight={700} spacing={4}>7 CHARACTERS = ROOM FOR</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 112, color: c.accent, letterSpacing: -4, lineHeight: 1.1 }}>3.5 trillion</div>
        </div>
      </AbsoluteFill>
    </FontsGate>
  );
};
