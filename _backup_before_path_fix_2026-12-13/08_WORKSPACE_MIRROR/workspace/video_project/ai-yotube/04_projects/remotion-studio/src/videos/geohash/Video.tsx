import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame } from "remotion";
import { applyTheme, brand } from "../../brand";
import { FontsGate } from "../../fonts";
import { prog, VideoData } from "../../lib";
import { Background, Mono } from "../../ui";
import { Cue, VideoShell } from "../../shared/VideoShell";
import { Cta, Fix, Halve, Hook, Letters, Prefix, Problem, Real, Recap, Search, Twist, Zoom } from "./scenes/Scenes";
import { data, wf } from "./timeline";

/**
 * Like Kit's CleanSeq (no two scenes ever on screen together, so badges never overlap), but with a
 * shorter 4-frame out / 5-frame in that never drops below ~35% opacity, so there is no near-empty frame between scenes.
 */
const QuickSeq: React.FC<{ id: string; children: React.ReactNode }> = ({ id, children }) => {
  const d = data as unknown as VideoData;
  const s = d.scenes.find((x) => x.id === id)!;
  const len = s.endFrame - s.startFrame;
  return (
    <Sequence from={s.startFrame} durationInFrames={len}>
      <QuickFade duration={len} first={s.startFrame === 0} last={s.endFrame >= d.durationInFrames}>{children}</QuickFade>
    </Sequence>
  );
};
const QuickFade: React.FC<{ duration: number; first: boolean; last: boolean; children: React.ReactNode }> = ({ duration, first, last, children }) => {
  const f = useCurrentFrame();
  // never below 0.35: the outgoing scene dips to ~0.5, the incoming one starts at 0.35 -> no near-empty frames, no overlap
  const enter = first ? 1 : 0.35 + 0.65 * prog(f, 0, 5);
  const exit = last ? 1 : 1 - 0.65 * prog(f, duration - 4, 4, (t) => t);
  return <AbsoluteFill style={{ opacity: Math.min(enter, exit), transform: `translateY(${(1 - enter) * 14}px)` }}>{children}</AbsoluteFill>;
};

const cues: Cue[] = [
  { f: wf("hook", "geohash"), s: "tick", v: 0.5 },
  { f: wf("hook", "12") - 2, s: "pop" },
  { f: wf("problem", "near") - 2, s: "tick", v: 0.45 },
  { f: wf("problem", "slow") - 4, s: "buzz", v: 0.5 },
  { f: wf("halve", "east") - 3, s: "whoosh", v: 0.35 },
  { f: wf("halve", "bit") - 4, s: "pop", v: 0.55 },
  { f: wf("halve", "north") - 3, s: "whoosh", v: 0.35 },
  { f: wf("halve", "bit", 1) - 4, s: "pop", v: 0.55 },
  { f: wf("zoom", "60") - 2, s: "pop", v: 0.6 },
  { f: wf("zoom", "4") - 4, s: "chime", v: 0.5 },
  { f: wf("zoom", "matchbox") - 6, s: "pop", v: 0.55 },
  { f: wf("letters", "letter") - 4, s: "tick" },
  { f: wf("letters", "12") - 4, s: "chime", v: 0.6 },
  { f: wf("prefix", "clever") - 2, s: "pop", v: 0.6 },
  { f: wf("prefix", "start") - 4, s: "chime", v: 0.5 },
  { f: wf("prefix", "kilometer") - 4, s: "tick" },
  { f: wf("search", "prefix") - 4, s: "tick", v: 0.5 },
  { f: wf("search", "fast") - 6, s: "chime", v: 0.6 },
  { f: wf("twist", "catch") - 2, s: "pop", v: 0.6 },
  { f: wf("twist", "g") - 3, s: "buzz", v: 0.45 },
  { f: wf("twist", "u") - 3, s: "buzz", v: 0.45 },
  { f: wf("twist", "nothing") - 6, s: "pop", v: 0.7 },
  { f: wf("fix", "8") - 6, s: "whoosh", v: 0.4 },
  { f: wf("fix", "8") + 12, s: "chime", v: 0.6 },
  { f: wf("real", "redis") - 4, s: "pop", v: 0.6 },
  { f: wf("real", "52-bit") - 4, s: "tick" },
  { f: wf("real", "9") - 4, s: "chime", v: 0.55 },
  { f: wf("recap", "half") - 4, s: "pop", v: 0.6 },
  { f: wf("recap", "letters") - 4, s: "pop", v: 0.6 },
  { f: wf("recap", "prefix") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const GeohashVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data as never} theme={theme} cues={cues}>
    <QuickSeq id="hook"><Hook /></QuickSeq>
    <QuickSeq id="problem"><Problem /></QuickSeq>
    <QuickSeq id="halve"><Halve /></QuickSeq>
    <QuickSeq id="zoom"><Zoom /></QuickSeq>
    <QuickSeq id="letters"><Letters /></QuickSeq>
    <QuickSeq id="prefix"><Prefix /></QuickSeq>
    <QuickSeq id="search"><Search /></QuickSeq>
    <QuickSeq id="twist"><Twist /></QuickSeq>
    <QuickSeq id="fix"><Fix /></QuickSeq>
    <QuickSeq id="real"><Real /></QuickSeq>
    <QuickSeq id="recap"><Recap /></QuickSeq>
    <QuickSeq id="cta"><Cta /></QuickSeq>
  </VideoShell>
);

/** Static cover (1080x1920): same look, big readable title + the hook result. No captions/top bar. */
export const GeohashCover: React.FC<{ theme?: string }> = () => {
  applyTheme("cyan");
  const c = brand.color;
  const code = "ttsgdznxbbjq";
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: c.bg }}>
        <Background />
        <div style={{ position: "absolute", left: 70, right: 70, top: 300 }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, letterSpacing: 6, color: c.accent }}>GEOHASH</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 128, letterSpacing: -5, color: c.text, lineHeight: 0.98, marginTop: 24 }}>
            Any spot on Earth
            <br />
            <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 150 }}>in 12 letters</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 900, height: 360, borderRadius: 36, background: brand.t.cardTop, border: `1.5px solid ${brand.t.cardBorder}`, padding: "40px 44px", boxSizing: "border-box", display: "flex", flexDirection: "column", justifyContent: "space-between" }}>
          <Mono size={30} color={c.muted} weight={700} spacing={4}>MINAR-E-PAKISTAN, LAHORE</Mono>
          <div style={{ display: "flex", gap: 8 }}>
            {code.split("").map((ch, i) => (
              <div key={i} style={{ flex: 1, height: 100, borderRadius: 14, display: "flex", alignItems: "center", justifyContent: "center", background: "rgba(94,231,255,0.12)", border: `2px solid ${c.accent}`, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 60, color: c.accent }}>{ch}</div>
            ))}
          </div>
          <Mono size={34} color={c.text} weight={700} spacing={2}>≈ a 4 cm box</Mono>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 1320, fontFamily: brand.font.sans, fontWeight: 800, fontSize: 54, color: c.text, letterSpacing: -1 }}>
          How apps find <span style={{ color: c.accent }}>who is near you</span>
        </div>
      </AbsoluteFill>
    </FontsGate>
  );
};
