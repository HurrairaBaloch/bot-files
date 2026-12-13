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
  sfx(wf("hook", "garbage"), "pop", 0.4),
  sfx(wf("hook", "1millisecond"), "chime"),
  sfx(wf("problem", "object"), "pop", 0.4),
  sfx(wf("problem", "user"), "click", 0.4),
  sfx(wf("problem", "list"), "click", 0.4),
  sfx(wf("problem", "memory"), "tick"),
  sfx(wf("problem", "millions"), "pop"),
  sfx(wf("problem", "millions") + 10, "tick", 0.35),
  sfx(wf("problem", "millions") + 20, "tick", 0.35),
  sfx(wf("problem", "fills"), "whoosh", 0.3),
  sfx(wf("problem", "crashes"), "buzz"),
  sfx(sceneOf("question").startFrame - 8, "whoosh"),
  sfx(wf("question", "throws") - 30, "pop", 0.4),
  sfx(wf("question", "throws") - 22, "tick", 0.35),
  sfx(wf("question", "throws") - 14, "tick", 0.35),
  sfx(wf("question", "throws") - 6, "tick", 0.35),
  sfx(wf("question", "build"), "click"),
  sfx(wf("step1", "step") + 2, "pop"),
  sfx(wf("step1", "restaurant"), "pop", 0.4),
  sfx(wf("step1", "waiter"), "whoosh", 0.3),
  sfx(wf("step1", "garbage") - 6, "chime", 0.45),
  sfx(wf("step1", "memory"), "click", 0.4),
  sfx(wf("step1", "objects") - 6, "whoosh", 0.3),
  sfx(wf("step1", "garbage", 1), "buzz", 0.4),
  sfx(wf("step1", "reach"), "pop", 0.4),
  sfx(wf("step2", "step") - 8, "whoosh"),
  sfx(wf("step2", "mark"), "pop"),
  sfx(wf("step2", "roots"), "chime", 0.4),
  sfx(wf("step2", "variables"), "click", 0.4),
  sfx(wf("step2", "reference") - 4, "whoosh", 0.3),
  sfx(wf("step2", "marks"), "tick"),
  sfx(wf("step2", "marks") + 10, "tick"),
  sfx(wf("step2", "marks") + 20, "tick"),
  sfx(wf("step2", "alive"), "chime", 0.45),
  sfx(wf("step3", "step") - 8, "whoosh"),
  sfx(wf("step3", "sweep"), "pop"),
  sfx(wf("step3", "not"), "buzz", 0.4),
  sfx(wf("step3", "frees") - 2, "pop"),
  sfx(wf("step3", "two"), "click", 0.4),
  sfx(wf("step3", "point"), "buzz", 0.35),
  sfx(wf("step3", "freed"), "chime", 0.45),
  sfx(wf("twist", "but") - 8, "whoosh"),
  sfx(wf("twist", "stop"), "buzz"),
  sfx(wf("twist", "stoptheworld"), "pop"),
  sfx(wf("twist", "big"), "click", 0.4),
  sfx(wf("twist", "seconds"), "buzz", 0.4),
  sfx(wf("step4", "step") - 8, "whoosh"),
  sfx(wf("step4", "generations"), "pop"),
  sfx(wf("step4", "die"), "pop", 0.4),
  sfx(wf("step4", "young", 1), "tick"),
  sfx(wf("step4", "old"), "tick"),
  sfx(wf("step4", "modern"), "whoosh", 0.3),
  sfx(wf("step4", "while"), "click", 0.4),
  sfx(wf("step4", "1millisecond"), "chime"),
  sfx(wf("save", "save"), "pop"),
  sfx(sceneOf("recap").startFrame + 2, "pop"),
  sfx(wf("recap", "marks") - 4, "tick", 0.35),
  sfx(wf("recap", "sweeps") - 4, "tick", 0.35),
  sfx(wf("recap", "young") - 4, "tick", 0.35),
  sfx(wf("recap", "four") - 4, "chime"),
  sfx(sceneOf("edge").startFrame + 8, "pop"),
  sfx(wf("edge", "adding"), "click"),
  sfx(wf("edge", "cant"), "buzz", 0.35),
  sfx(wf("edge", "comment"), "pop"),
  sfx(wf("cta", "comment") + 2, "click"),
  sfx(wf("cta", "follow"), "chime"),
];

export const quietChanges: number[] = [
  20, 40, 60, 80, 100,
  wf("problem", "time"), wf("problem", "makes"), wf("problem", "takes"), wf("problem", "app"), wf("problem", "nobody"), wf("problem", "cleans"), wf("problem", "memory", 1), wf("problem", "and"),
  wf("question", "so"), wf("question", "objects"), wf("question", "stopped"), wf("question", "lets"),
  wf("step1", "think"), wf("step1", "clears"), wf("step1", "table"), wf("step1", "nobody"), wf("step1", "sitting"), wf("step1", "works"), wf("step1", "way"), wf("step1", "room"), wf("step1", "tables"), wf("step1", "object"), wf("step1", "code"), wf("step1", "anymore"),
  wf("step2", "two"), wf("step2", "the"), wf("step2", "starts"), wf("step2", "roots", 1), wf("step2", "things"), wf("step2", "using"), wf("step2", "now"), wf("step2", "local"), wf("step2", "it"), wf("step2", "follows"), wf("step2", "arrow"), wf("step2", "object"), wf("step2", "reaches"),
  wf("step3", "three"), wf("step3", "any"), wf("step3", "marked"), wf("step3", "never"), wf("step3", "again"), wf("step3", "so"), wf("step3", "collector"), wf("step3", "memory"), wf("step3", "even"), wf("step3", "objects"), wf("step3", "each"), wf("step3", "nothing"), wf("step3", "reaches"),
  wf("twist", "wait"), wf("twist", "mark"), wf("twist", "old"), wf("twist", "collectors"), wf("twist", "whole"), wf("twist", "app"), wf("twist", "called"), wf("twist", "pause"), wf("twist", "apps"), wf("twist", "could"),
  wf("step4", "four"), wf("step4", "most"), wf("step4", "young"), wf("step4", "so"), wf("step4", "checks"), wf("step4", "often"), wf("step4", "rarely"), wf("step4", "java"), wf("step4", "also"), wf("step4", "work"), wf("step4", "runs"), wf("step4", "and"), wf("step4", "garbage"), wf("step4", "pauses"),
  wf("save", "interview"), wf("recap", "objects"), wf("recap", "reach"), wf("recap", "garbage"), wf("recap", "everything"), wf("recap", "roots"), wf("recap", "checks"), wf("recap", "often"), wf("recap", "steps"), wf("recap", "collection"),
  wf("edge", "case"), wf("edge", "app"), wf("edge", "list"), wf("edge", "never"), wf("edge", "removes"), wf("edge", "collector"), wf("edge", "free"), wf("edge", "bug"),
  wf("cta", "explain"), wf("cta", "interview"), wf("cta", "below"), wf("cta", "more"), wf("cta", "more") + 34, wf("cta", "more") + 80,
];
export const motionGaps = warnMotionGaps("GarbageCollection", [...cues.map((c) => c.f + 3), ...quietChanges, ...data.scenes.map((s) => s.startFrame)], data.durationInFrames, 60);

export const GarbageCollectionVideo: React.FC<{ theme?: string }> = ({ theme }) => (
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

/** 1080x1920 cover: same wording as the hook frame (How garbage collection works · <1 ms · PAUSE TO CLEAN MEMORY · in Java). */
export const GarbageCollectionCover: React.FC<{ theme?: string }> = () => {
  applyTheme("mint");
  const col = brand.color;
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: col.bg }}>
        <Background />
        <div style={{ position: "absolute", left: 70, right: 70, top: 260 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 112, letterSpacing: -4, color: col.text, lineHeight: 0.98, whiteSpace: "nowrap" }}>
            How garbage
            <br />
            collection <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: col.accent, fontSize: 140 }}>works</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 560, height: 230, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${col.accent}`, padding: "24px 40px", boxSizing: "border-box", boxShadow: `0 0 40px ${alpha(col.accent, 0.35)}`, display: "flex", alignItems: "center", gap: 30 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 124, color: col.accent, letterSpacing: -5, lineHeight: 1, whiteSpace: "nowrap" }}>&lt;1 ms</div>
          <div>
            <Mono size={24} color={col.muted} weight={700} spacing={3}>PAUSE TO CLEAN MEMORY</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: col.text, letterSpacing: -2, lineHeight: 1.05, whiteSpace: "nowrap" }}>in Java</div>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 840, height: 600, ...card(0.25), overflow: "hidden" }}>
          <div style={{ position: "absolute", left: 30, right: 30, top: 22, display: "flex", justifyContent: "space-between", alignItems: "center", zIndex: 2 }}>
            <Mono size={24} color={col.muted} weight={700} spacing={3}>HEAP MEMORY</Mono>
            <Chip text="GC CLEANING" p={1} solid size={24} />
          </div>
          <HookBoard f={30} still />
        </div>
      </AbsoluteFill>
    </FontsGate>
  );
};
