import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame } from "remotion";
import { alpha, applyTheme, brand } from "../../brand";
import { FontsGate } from "../../fonts";
import { Background, Mono } from "../../ui";
import { prog } from "../../lib";
import { Cue, VideoShell } from "../../shared/VideoShell";
import { Cta, Hook, Huffman, I, Problem, Question, Real, Recap, Steps, Svg, Twist } from "./scenes/Scenes";
import { data, wf } from "./timeline";

/**
 * Like Kit's CleanSeq (no two scenes' badges on screen together), but a much shorter dip:
 * out over the last 3 frames, next scene in over its first 3 (its cards are already mid-pop on frame 0), so there are no dim near-empty frames at cuts.
 */
const QuickFade: React.FC<{ len: number; first: boolean; last: boolean; children: React.ReactNode }> = ({ len, first, last, children }) => {
  const f = useCurrentFrame();
  const enter = first ? 1 : prog(f, 0, 3);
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
  { f: wf("hook", "gb") - 2, s: "pop", v: 0.5 },
  { f: wf("hook", "mb") - 3, s: "chime", v: 0.55 },
  { f: wf("problem", "repeats") - 3, s: "tick", v: 0.45 },
  { f: wf("problem", "again") - 3, s: "pop", v: 0.4 },
  { f: wf("problem", "wastes") - 3, s: "buzz", v: 0.45 },
  { f: wf("question", "smaller") - 4, s: "pop", v: 0.5 },
  { f: wf("question", "single") - 3, s: "chime", v: 0.45 },
  { f: wf("question", "lets") - 4, s: "pop", v: 0.5 },
  { f: wf("window", "reads") - 4, s: "tick", v: 0.45 },
  { f: wf("window", "32") - 4, s: "pop", v: 0.55 },
  { f: wf("pointer", "second") - 3, s: "pop", v: 0.5 },
  { f: wf("pointer", "repeat") - 3, s: "pop", v: 0.5 },
  { f: wf("pointer", "doesnt") - 2, s: "buzz", v: 0.4 },
  { f: wf("pointer", "back") - 3, s: "whoosh", v: 0.4 },
  { f: wf("pointer", "13") - 3, s: "tick", v: 0.5 },
  { f: wf("pointer", "5") - 3, s: "tick", v: 0.5 },
  { f: wf("pointer", "pointer") - 4, s: "pop", v: 0.7 },
  { f: wf("huffman", "short") - 4, s: "pop", v: 0.5 },
  { f: wf("huffman", "longer") - 4, s: "pop", v: 0.45 },
  { f: wf("huffman", "dot") - 4, s: "tick", v: 0.5 },
  { f: wf("huffman", "huffman") - 4, s: "chime", v: 0.55 },
  { f: wf("twist", "wait") - 2, s: "whoosh", v: 0.4 },
  { f: wf("twist", "mb") - 3, s: "buzz", v: 0.45 },
  { f: wf("twist", "repeated") - 3, s: "pop", v: 0.5 },
  { f: wf("twist", "writes") - 3, s: "pop", v: 0.5 },
  { f: wf("twist", "over") - 3, s: "tick", v: 0.45 },
  { f: wf("twist", "258") - 3, s: "pop", v: 0.55 },
  { f: wf("twist", "2") - 4, s: "chime", v: 0.6 },
  { f: wf("real", "text") - 4, s: "pop", v: 0.5 },
  { f: wf("real", "photos") - 4, s: "pop", v: 0.45 },
  { f: wf("recap", "remember") - 4, s: "pop", v: 0.6 },
  { f: wf("recap", "pointers") - 6, s: "pop", v: 0.6 },
  { f: wf("recap", "short") - 8, s: "pop", v: 0.6 },
  { f: wf("recap", "nothing") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const ZipCompressionVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data} theme={theme} cues={cues}>
    <CleanSeq id="hook"><Hook /></CleanSeq>
    <CleanSeq id="problem"><Problem /></CleanSeq>
    <CleanSeq id="question"><Question /></CleanSeq>
    <CleanSeq id="window" to="pointer"><Steps /></CleanSeq>
    <CleanSeq id="huffman"><Huffman /></CleanSeq>
    <CleanSeq id="twist"><Twist /></CleanSeq>
    <CleanSeq id="real"><Real /></CleanSeq>
    <CleanSeq id="recap"><Recap /></CleanSeq>
    <CleanSeq id="cta"><Sequence from={-20} layout="none"><Cta /></Sequence></CleanSeq>
  </VideoShell>
);

/** 1080x1920 cover: readable title + the 1 GB -> 1 MB result. */
export const ZipCompressionCover: React.FC<{ theme?: string }> = () => {
  applyTheme("purple");
  const c = brand.color;
  const tile = (label: string, value: string, hot: boolean) => (
    <div style={{ flex: 1, height: 230, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${hot ? c.accent : alpha(c.text, 0.2)}`, padding: "26px 34px", boxSizing: "border-box", boxShadow: hot ? `0 0 40px ${alpha(c.accent, 0.35)}` : "none" }}>
      <Mono size={28} color={hot ? c.accent : c.muted} weight={700} spacing={4}>{label}</Mono>
      <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 120, color: hot ? c.accent : c.text, letterSpacing: -5, lineHeight: 1.1 }}>{value}</div>
    </div>
  );
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: c.bg }}>
        <Background />
        <div style={{ position: "absolute", left: 70, right: 70, top: 290 }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, letterSpacing: 6, color: c.accent }}>INTERVIEW QUESTION</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 150, letterSpacing: -5, color: c.text, lineHeight: 0.98, marginTop: 24 }}>
            How ZIP
            <br />
            <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 170 }}>works</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 780, display: "flex", alignItems: "center", gap: 26 }}>
          {tile("BEFORE", "1 GB", false)}
          <Svg d={I.arrow} col={c.accent} size={80} sw={2.6} />
          {tile("AFTER", "1 MB", true)}
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 1080, display: "flex", justifyContent: "center", gap: 12 }}>
          {"TO·BE·OR·NOT·TO·BE".split("").map((ch, i) => (
            <div key={i} style={{ width: 46, height: 64, borderRadius: 10, border: `2px solid ${i >= 13 ? c.accent : i < 5 ? c.alt : alpha(c.text, 0.18)}`, background: i >= 13 ? alpha(c.accent, 0.2) : i < 5 ? alpha(c.alt, 0.16) : brand.t.cardTop, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 32, color: ch === "·" ? alpha(c.text, 0.3) : c.text }}>{ch}</div>
          ))}
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 1200, fontFamily: brand.font.sans, fontWeight: 800, fontSize: 58, color: c.text, letterSpacing: -1, textAlign: "center" }}>
          One clever <span style={{ color: c.accent }}>trick</span>
        </div>
      </AbsoluteFill>
    </FontsGate>
  );
};
