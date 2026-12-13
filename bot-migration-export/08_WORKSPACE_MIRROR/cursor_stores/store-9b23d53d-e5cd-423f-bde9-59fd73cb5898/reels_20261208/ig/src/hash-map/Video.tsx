import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame } from "remotion";
import { alpha, applyTheme, brand } from "../../brand";
import { FontsGate } from "../../fonts";
import { Background, Mono, card } from "../../ui";
import { prog } from "../../lib";
import { Cue } from "../../shared/VideoShell";
import { ReelShell, sfx, warnMotionGaps } from "../../shared/ReelUpgrades";
import { Cta, Edge, Hook, HookBoard, Intro, Recap, Save, Steps } from "./scenes/Scenes";
import { Chip } from "./Parts";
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
  sfx(wf("hook", "asked"), "click", 0.4),
  sfx(wf("hook", "map"), "pop", 0.4),
  sfx(wf("hook", "1million"), "chime"),
  sfx(wf("problem", "list"), "pop", 0.4),
  sfx(wf("problem", "check"), "tick"),
  sfx(wf("problem", "one", 1), "tick", 0.35),
  sfx(wf("problem", "million", 1), "tick"),
  sfx(wf("problem", "slow"), "buzz"),
  sfx(sceneOf("question").startFrame - 8, "whoosh"),
  sfx(sceneOf("question").startFrame + 6, "pop", 0.4),
  sfx(sceneOf("question").startFrame + 12, "tick", 0.35),
  sfx(sceneOf("question").startFrame + 18, "tick", 0.35),
  sfx(sceneOf("question").startFrame + 24, "tick", 0.35),
  sfx(wf("question", "build"), "click"),
  sfx(wf("step1", "step") + 2, "pop"),
  sfx(wf("step1", "lockers"), "pop", 0.4),
  sfx(wf("step1", "number"), "click", 0.4),
  sfx(wf("step1", "buckets") - 6, "whoosh", 0.3),
  sfx(wf("step1", "buckets"), "tick", 0.4),
  sfx(wf("step1", "16buckets"), "chime", 0.45),
  sfx(wf("step2", "step") - 8, "whoosh"),
  sfx(wf("step2", "hash"), "pop"),
  sfx(wf("step2", "98262") - 2, "click", 0.4),
  sfx(wf("step2", "divide"), "tick"),
  sfx(wf("step2", "remainder"), "pop", 0.4),
  sfx(wf("step2", "bucket6"), "chime", 0.45),
  sfx(wf("step3", "step") - 8, "whoosh"),
  sfx(wf("step3", "ask"), "pop", 0.4),
  sfx(wf("step3", "again"), "click", 0.4),
  sfx(wf("step3", "jumps") - 2, "whoosh", 0.3),
  sfx(wf("step3", "jumps") + 10, "pop"),
  sfx(wf("step3", "no"), "tick"),
  sfx(wf("step3", "1step") - 2, "chime"),
  sfx(wf("twist", "but") - 8, "whoosh"),
  sfx(wf("twist", "same"), "tick"),
  sfx(wf("twist", "ape"), "pop", 0.4),
  sfx(wf("twist", "bucket6"), "buzz"),
  sfx(wf("twist", "lost"), "buzz", 0.35),
  sfx(wf("step4", "step") - 8, "whoosh"),
  sfx(wf("step4", "collisions"), "pop"),
  sfx(wf("step4", "list"), "click", 0.4),
  sfx(wf("step4", "side"), "pop", 0.4),
  sfx(wf("step4", "only"), "chime", 0.4),
  sfx(wf("step4", "java"), "tick"),
  sfx(wf("step4", "75full") - 2, "pop"),
  sfx(wf("step4", "32buckets") - 2, "whoosh", 0.3),
  sfx(wf("step4", "short", 1), "chime"),
  sfx(wf("save", "save"), "pop"),
  sfx(sceneOf("recap").startFrame + 2, "pop"),
  sfx(wf("recap", "hash") - 4, "tick", 0.35),
  sfx(wf("recap", "jumps") - 4, "tick", 0.35),
  sfx(wf("recap", "collisions") - 4, "tick", 0.35),
  sfx(wf("recap", "foursteps") - 4, "chime"),
  sfx(sceneOf("edge").startFrame + 8, "pop"),
  sfx(wf("edge", "hash"), "buzz", 0.35),
  sfx(wf("edge", "fast"), "click"),
  sfx(wf("edge", "comment"), "pop"),
  sfx(wf("cta", "comment") + 2, "click"),
  sfx(wf("cta", "follow"), "chime"),
];

const every = (a: number, b: number, step = 30) => Array.from({ length: Math.max(0, Math.floor((b - a) / step)) }, (_, k) => a + k * step);
export const quietChanges: number[] = [
  20, 40, 60, 80,
  ...every(sceneOf("problem").startFrame, sceneOf("cta").startFrame, 36),
  wf("cta", "explain"), wf("cta", "interview"), wf("cta", "below"), wf("cta", "more"), wf("cta", "more") + 34, wf("cta", "more") + 80,
];
export const motionGaps = warnMotionGaps("HashMap", [...cues.map((c) => c.f + 3), ...quietChanges, ...data.scenes.map((s) => s.startFrame)], data.durationInFrames, 60);

export const HashMapVideo: React.FC<{ theme?: string }> = ({ theme }) => (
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

/** 1080x1920 cover: same wording as the hook frame (How a hash map works · 1 million · KEYS, FOUND IN · 1 step). */
export const HashMapCover: React.FC<{ theme?: string }> = () => {
  applyTheme("magenta");
  const col = brand.color;
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: col.bg }}>
        <Background />
        <div style={{ position: "absolute", left: 70, right: 70, top: 260 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 112, letterSpacing: -4, color: col.text, lineHeight: 0.98, whiteSpace: "nowrap" }}>
            How a hash map
            <br />
            <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: col.accent, fontSize: 140 }}>works</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 560, height: 230, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${col.accent}`, padding: "24px 40px", boxSizing: "border-box", boxShadow: `0 0 40px ${alpha(col.accent, 0.35)}`, display: "flex", alignItems: "center", gap: 34 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 116, color: col.accent, letterSpacing: -5, lineHeight: 1, whiteSpace: "nowrap" }}>1 million</div>
          <div>
            <Mono size={24} color={col.muted} weight={700} spacing={3}>KEYS, FOUND IN</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 56, color: col.text, letterSpacing: -2, lineHeight: 1.05, whiteSpace: "nowrap" }}>1 step</div>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 840, height: 600, ...card(0.25), overflow: "hidden" }}>
          <div style={{ position: "absolute", left: 30, right: 30, top: 22, display: "flex", justifyContent: "space-between", alignItems: "center", zIndex: 2 }}>
            <Mono size={24} color={col.muted} weight={700} spacing={3}>HASH MAP · 16 BUCKETS</Mono>
            <Chip text="NO SEARCH" p={1} solid size={24} />
          </div>
          <HookBoard f={30} still />
        </div>
      </AbsoluteFill>
    </FontsGate>
  );
};
