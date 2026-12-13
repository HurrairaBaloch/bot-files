import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame } from "remotion";
import { alpha, applyTheme, brand } from "../../brand";
import { FontsGate } from "../../fonts";
import { Background, Mono } from "../../ui";
import { prog } from "../../lib";
import { Cue } from "../../shared/VideoShell";
import { ReelShell, sfx, warnMotionGaps } from "../../shared/ReelUpgrades";
import { Cta, Edge, Hook, Intro, Recap, Save, Steps } from "./scenes/Scenes";
import { I, Svg } from "./Parts";
import { data, sceneOf, wf } from "./timeline";

/** Short dip between scenes: no two scenes' badges on screen together. */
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

export const cues: Cue[] = [
  sfx(1, "whoosh", 0.3),
  sfx(wf("hook", "4"), "pop"),
  sfx(wf("hook", "1"), "chime"),
  sfx(wf("hook", "requests"), "tick", 0.4),
  sfx(wf("problem", "one"), "pop", 0.4),
  sfx(wf("problem", "1"), "tick"),
  sfx(wf("problem", "slow"), "buzz", 0.35),
  sfx(wf("problem", "crashes"), "buzz"),
  sfx(wf("problem", "errors"), "buzz", 0.35),
  sfx(sceneOf("question").startFrame - 8, "whoosh"),
  sfx(wf("question", "4"), "pop"),
  sfx(wf("question", "250000"), "chime"),
  sfx(wf("question", "lets"), "click"),
  sfx(wf("step1", "step") + 2, "pop"),
  sfx(wf("step1", "supermarket"), "pop", 0.4),
  sfx(wf("step1", "cashier"), "tick"),
  sfx(wf("step1", "long"), "buzz", 0.3),
  sfx(wf("step1", "4"), "whoosh", 0.35),
  sfx(wf("step1", "helper"), "pop"),
  sfx(wf("step1", "requests"), "chime", 0.45),
  sfx(wf("step2", "step") - 8, "whoosh"),
  sfx(wf("step2", "one"), "pop"),
  sfx(wf("step2", "sits"), "click"),
  sfx(wf("step2", "first"), "tick"),
  sfx(wf("step2", "forwards"), "whoosh", 0.3),
  sfx(wf("step2", "servers"), "chime", 0.45),
  sfx(wf("step3", "step") - 8, "whoosh"),
  sfx(wf("step3", "pick"), "click"),
  sfx(wf("step3", "round"), "pop"),
  sfx(wf("step3", "one"), "tick", 0.4),
  sfx(wf("step3", "two"), "tick", 0.4),
  sfx(wf("step3", "three", 1), "tick", 0.4),
  sfx(wf("step3", "four"), "tick", 0.4),
  sfx(wf("step3", "one", 1), "tick", 0.4),
  sfx(wf("step3", "250000"), "chime"),
  sfx(wf("step3", "least"), "pop"),
  sfx(wf("step3", "fewest"), "click"),
  sfx(wf("twist", "but") - 8, "whoosh"),
  sfx(wf("twist", "crashes"), "buzz"),
  sfx(wf("twist", "fourth"), "buzz", 0.3),
  sfx(wf("twist", "one", 1), "buzz", 0.4),
  sfx(wf("step4", "step") - 8, "whoosh"),
  sfx(wf("step4", "health"), "pop"),
  sfx(wf("step4", "checks", 1), "tick"),
  sfx(wf("step4", "answering"), "buzz", 0.35),
  sfx(wf("step4", "out"), "whoosh", 0.35),
  sfx(wf("step4", "3"), "pop"),
  sfx(wf("step4", "back"), "chime"),
  sfx(wf("step4", "million"), "chime"),
  sfx(wf("save", "save"), "pop"),
  sfx(sceneOf("recap").startFrame + 2, "pop"),
  sfx(wf("recap", "sits") - 6, "pop", 0.4),
  sfx(wf("recap", "picks") - 6, "pop", 0.4),
  sfx(wf("recap", "health") - 6, "pop", 0.4),
  sfx(wf("recap", "four") - 4, "chime"),
  sfx(wf("recap", "thats"), "tick", 0.35),
  sfx(sceneOf("edge").startFrame + 8, "pop"),
  sfx(wf("edge", "login"), "click"),
  sfx(wf("edge", "2"), "buzz"),
  sfx(wf("edge", "comment"), "pop"),
  sfx(wf("cta", "comment") + 2, "click"),
  sfx(wf("cta", "follow"), "chime"),
];

export const quietChanges: number[] = [
  0, 20, 40, 60, 80, wf("hook", "servers"), wf("hook", "million"),
  wf("problem", "answer"), wf("problem", "time"), wf("problem", "million"), wf("problem", "users"),
  wf("question", "split"), wf("question", "each"), wf("question", "build"),
  wf("step1", "think"), wf("step1", "with"), wf("step1", "open"), wf("step1", "door"), wf("step1", "shopper"), wf("step1", "lane"), wf("step1", "load"),
  wf("step2", "users"), wf("step2", "address"), wf("step2", "every"), wf("step2", "reaches"), wf("step2", "behind"), wf("step2", "never"),
  wf("step3", "how"), wf("step3", "simplest"), wf("step3", "takes"), wf("step3", "each"), wf("step3", "requests"), wf("step3", "connections"), wf("step3", "picks"), wf("step3", "open"),
  wf("twist", "wait"), wf("twist", "what"), wf("twist", "sends"), wf("twist", "fail"),
  wf("step4", "every"), wf("step4", "seconds"), wf("step4", "each"), wf("step4", "stops"), wf("step4", "taken"), wf("step4", "load", 1), wf("step4", "healthy"), wf("step4", "thats"), wf("step4", "servers", 1),
  wf("save", "interview"), wf("recap", "load"), wf("recap", "helper"), wf("recap", "door"), wf("recap", "address"), wf("recap", "round"), wf("recap", "least"), wf("recap", "broken"), wf("recap", "steps"), wf("recap", "balancer", 1),
  wf("edge", "case"), wf("edge", "what") - 4, wf("edge", "lives"), wf("edge", "fix"),
  wf("cta", "explain"), wf("cta", "interview"), wf("cta", "more"), wf("cta", "more") + 34,
];
export const motionGaps = warnMotionGaps("LoadBalancer", [...cues.map((c) => c.f + 3), ...quietChanges, ...data.scenes.map((s) => s.startFrame)], data.durationInFrames, 60);

export const LoadBalancerVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <ReelShell data={data} theme={theme} cues={cues}>
    <CleanSeq id="hook"><Hook /></CleanSeq>
    <CleanSeq id="problem" to="question"><Intro /></CleanSeq>
    <CleanSeq id="step1" to="step4"><Steps /></CleanSeq>
    <CleanSeq id="save"><Sequence from={-16} layout="none"><Save /></Sequence></CleanSeq>
    <CleanSeq id="recap"><Sequence from={-14} layout="none"><Recap /></Sequence></CleanSeq>
    <CleanSeq id="edge"><Edge /></CleanSeq>
    <CleanSeq id="cta"><Sequence from={-20} layout="none"><Cta /></Sequence></CleanSeq>
  </ReelShell>
);

/** 1080x1920 cover: same wording as the hook (INTERVIEWER ASKED · How a load balancer works · 1 million · REQUESTS · 4 servers). */
export const LoadBalancerCover: React.FC<{ theme?: string }> = () => {
  applyTheme("lime");
  const col = brand.color;
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: col.bg }}>
        <Background />
        <div style={{ position: "absolute", left: 70, right: 70, top: 280 }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, letterSpacing: 6, color: col.accent }}>INTERVIEWER ASKED:</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 118, letterSpacing: -4, color: col.text, lineHeight: 0.98, marginTop: 22 }}>
            How a load
            <br />
            <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: col.accent, fontSize: 140 }}>balancer works</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 720, height: 230, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${col.accent}`, padding: "24px 40px", boxSizing: "border-box", boxShadow: `0 0 40px ${alpha(col.accent, 0.35)}`, display: "flex", alignItems: "center", gap: 34 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 132, color: col.accent, letterSpacing: -5, lineHeight: 1, whiteSpace: "nowrap" }}>1 million</div>
          <div>
            <Mono size={28} color={col.muted} weight={700} spacing={3}>REQUESTS</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 60, color: col.text, letterSpacing: -2, lineHeight: 1.1, whiteSpace: "nowrap" }}>4 servers</div>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 1000, height: 420, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${alpha(col.accent, 0.45)}`, overflow: "hidden", padding: "28px 28px", boxSizing: "border-box" }}>
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
            <Mono size={24} color={col.muted} weight={700} spacing={3}>TRAFFIC · LIVE</Mono>
            <span style={{ display: "inline-flex", alignItems: "center", gap: 14, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 30, letterSpacing: 3, color: col.bg, background: col.accent, borderRadius: 14, padding: "10px 22px" }}>LOAD BALANCER</span>
            <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, color: col.bg, background: col.accent, borderRadius: 12, padding: "6px 14px" }}>4 SERVERS</span>
          </div>
          <div style={{ display: "flex", gap: 18, marginTop: 60, justifyContent: "center" }}>
            {["S1", "S2", "S3", "S4"].map((s) => (
              <div key={s} style={{ width: 200, height: 170, borderRadius: 22, border: `3px solid ${alpha(col.accent, 0.6)}`, background: alpha(col.accent, 0.1), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 8 }}>
                <Svg d={I.server} col={col.accent} size={60} />
                <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 30, color: col.text }}>{s}</span>
                <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, color: col.accent }}>250,000</span>
              </div>
            ))}
          </div>
          <div style={{ marginTop: 26, textAlign: "center" }}>
            <Mono size={26} color={col.muted} weight={700}>1,000,000 ÷ 4 = 250,000 requests each</Mono>
          </div>
        </div>
      </AbsoluteFill>
    </FontsGate>
  );
};
