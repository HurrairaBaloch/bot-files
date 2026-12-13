import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame } from "remotion";
import { alpha, applyTheme, brand } from "../../brand";
import { FontsGate } from "../../fonts";
import { Background, Mono } from "../../ui";
import { prog } from "../../lib";
import { Cue, VideoShell } from "../../shared/VideoShell";
import { Cta, Hook, I, Path, Problem, Question, Recap, Svg, Ttl, Twist } from "./scenes/Scenes";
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
  { f: wf("hook", "400") + 2, s: "pop", v: 0.5 },
  { f: wf("hook", "13") - 2, s: "pop", v: 0.6 },
  { f: wf("problem", "number") - 3, s: "tick", v: 0.45 },
  { f: wf("problem", "ip") - 2, s: "chime", v: 0.5 },
  { f: wf("problem", "phone") - 3, s: "pop", v: 0.45 },
  { f: wf("question", "find") - 2, s: "pop", v: 0.5 },
  { f: wf("question", "milliseconds") - 4, s: "tick", v: 0.5 },
  { f: wf("cache", "cache") - 4, s: "tick", v: 0.45 },
  { f: wf("cache", "done") - 3, s: "chime", v: 0.45 },
  { f: wf("resolver", "not") - 3, s: "buzz", v: 0.4 },
  { f: wf("resolver", "resolver") - 4, s: "pop", v: 0.55 },
  { f: wf("resolver", "1.1.1.1") - 3, s: "pop", v: 0.45 },
  { f: wf("walk", "root") - 4, s: "pop", v: 0.55 },
  { f: wf("walk", ".com", 1) - 4, s: "pop", v: 0.55 },
  { f: wf("walk", "googles") - 4, s: "pop", v: 0.55 },
  { f: wf("walk", "ip") - 2, s: "chime", v: 0.6 },
  { f: wf("twist", "wait") - 2, s: "whoosh", v: 0.4 },
  { f: wf("twist", "planet") - 4, s: "buzz", v: 0.5 },
  { f: wf("twist", "trick") - 3, s: "pop", v: 0.6 },
  { f: wf("twist", "names") - 4, s: "pop", v: 0.5 },
  { f: wf("twist", "2000") - 4, s: "pop", v: 0.6 },
  { f: wf("twist", "nearby") - 3, s: "whoosh", v: 0.35 },
  { f: wf("twist", "anycast") - 4, s: "pop", v: 0.7 },
  { f: wf("ttl", "timer") - 2, s: "tick", v: 0.5 },
  { f: wf("ttl", "reused") - 4, s: "chime", v: 0.5 },
  { f: wf("ttl", "never") - 3, s: "pop", v: 0.5 },
  { f: wf("recap", "cache") - 4, s: "pop", v: 0.6 },
  { f: wf("recap", "resolver") - 4, s: "pop", v: 0.6 },
  { f: wf("recap", "root") - 4, s: "pop", v: 0.6 },
  { f: wf("recap", ".com") - 4, s: "pop", v: 0.6 },
  { f: wf("recap", "google") - 4, s: "pop", v: 0.6 },
  { f: wf("recap", "one") - 4, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const DnsLookupVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data} theme={theme} cues={cues}>
    <CleanSeq id="hook"><Hook /></CleanSeq>
    <CleanSeq id="problem"><Problem /></CleanSeq>
    <CleanSeq id="question"><Question /></CleanSeq>
    <CleanSeq id="cache" to="walk"><Path /></CleanSeq>
    <CleanSeq id="twist"><Twist /></CleanSeq>
    <CleanSeq id="ttl"><Ttl /></CleanSeq>
    <CleanSeq id="recap"><Recap /></CleanSeq>
    <CleanSeq id="cta"><Cta /></CleanSeq>
  </VideoShell>
);

/** 1080x1920 cover: readable title + the 400M names -> 13 servers conflict. */
export const DnsLookupCover: React.FC<{ theme?: string }> = () => {
  applyTheme("lime");
  const c = brand.color;
  const L = "ABCDEFGHIJKLM".split("");
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: c.bg }}>
        <Background />
        <div style={{ position: "absolute", left: 70, right: 70, top: 290 }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, letterSpacing: 6, color: c.accent }}>INTERVIEW QUESTION</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 150, letterSpacing: -5, color: c.text, lineHeight: 0.98, marginTop: 24 }}>
            How DNS
            <br />
            <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 170 }}>works</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 760, height: 210, borderRadius: 36, background: brand.t.cardTop, border: `2px solid ${alpha(c.accent, 0.6)}`, padding: "26px 40px", boxSizing: "border-box" }}>
          <Mono size={28} color={c.muted} weight={700} spacing={4}>WEBSITE NAMES</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 104, color: c.accent, letterSpacing: -4, lineHeight: 1.1 }}>400,000,000+</div>
        </div>
        <div style={{ position: "absolute", left: 0, right: 0, top: 990, display: "flex", justifyContent: "center" }}>
          <svg width="44" height="60" viewBox="0 0 40 56"><path d="M20 2v44M6 32l14 16 14-16" stroke={c.accent} strokeWidth="5" fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 1070, display: "flex", flexWrap: "wrap", gap: 14, justifyContent: "center" }}>
          {L.map((x) => (
            <div key={x} style={{ width: 118, height: 118, borderRadius: 26, background: brand.t.cardTop, border: `2px solid ${alpha(c.accent, 0.7)}`, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", boxShadow: `0 0 24px ${alpha(c.accent, 0.25)}` }}>
              <Svg d={I.server} col={c.accent} size={44} />
              <Mono size={26} color={c.text} weight={700}>{x}</Mono>
            </div>
          ))}
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 1360, fontFamily: brand.font.sans, fontWeight: 800, fontSize: 58, color: c.text, letterSpacing: -1, textAlign: "center" }}>
          Only <span style={{ color: c.accent }}>13 root servers</span>
        </div>
      </AbsoluteFill>
    </FontsGate>
  );
};
