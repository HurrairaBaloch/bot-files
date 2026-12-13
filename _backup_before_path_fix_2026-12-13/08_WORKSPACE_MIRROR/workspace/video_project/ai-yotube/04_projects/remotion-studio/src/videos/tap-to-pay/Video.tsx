import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame } from "remotion";
import { alpha, applyTheme, brand } from "../../brand";
import { FontsGate } from "../../fonts";
import { Background, Mono, card } from "../../ui";
import { prog } from "../../lib";
import { Cue } from "../../shared/VideoShell";
import { ReelShell, sfx, warnMotionGaps } from "../../shared/ReelUpgrades";
import { Svg, I } from "./Parts";
import { Cta, Edge, Hook, HookBoard, Intro, Recap, Save, Steps } from "./scenes/Scenes";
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
  sfx(wf("hook", "pays"), "click", 0.4),
  sfx(wf("hook", "4centimeters"), "chime"),
  sfx(wf("hook", "card"), "pop", 0.4),
  sfx(wf("problem", "hold"), "pop", 0.4),
  sfx(wf("problem", "beep"), "chime", 0.45),
  sfx(wf("problem", "stranger"), "tick"),
  sfx(wf("problem", "card"), "pop", 0.4),
  sfx(wf("problem", "copied"), "buzz", 0.35),
  sfx(wf("problem", "safe"), "pop", 0.4),
  sfx(sceneOf("question").startFrame - 8, "whoosh"),
  sfx(sceneOf("question").startFrame + 6, "pop", 0.4),
  sfx(sceneOf("question").startFrame + 12, "tick", 0.35),
  sfx(sceneOf("question").startFrame + 18, "tick", 0.35),
  sfx(sceneOf("question").startFrame + 24, "tick", 0.35),
  sfx(wf("question", "build"), "click"),
  sfx(wf("step1", "step") + 2, "pop"),
  sfx(wf("step1", "whisper"), "pop", 0.4),
  sfx(wf("step1", "reader") - 6, "whoosh", 0.3),
  sfx(wf("step1", "nfc"), "click", 0.4),
  sfx(wf("step1", "4centimeters"), "chime", 0.45),
  sfx(wf("step1", "battery"), "tick"),
  sfx(wf("step1", "powers"), "pop", 0.4),
  sfx(wf("step2", "step") - 8, "whoosh"),
  sfx(wf("step2", "wallet"), "pop"),
  sfx(wf("step2", "not"), "buzz", 0.3),
  sfx(wf("step2", "token"), "click", 0.4),
  sfx(wf("step2", "shop"), "pop", 0.4),
  sfx(wf("step2", "bank"), "chime", 0.4),
  sfx(wf("twist", "but") - 8, "whoosh"),
  sfx(wf("twist", "copies"), "buzz"),
  sfx(wf("twist", "pay"), "tick"),
  sfx(wf("step3", "step") - 8, "whoosh"),
  sfx(wf("step3", "onetime"), "pop", 0.4),
  sfx(wf("step3", "secret"), "click", 0.4),
  sfx(wf("step3", "amount"), "pop", 0.4),
  sfx(wf("step3", "counter"), "pop", 0.4),
  sfx(wf("step3", "random"), "pop", 0.4),
  sfx(wf("step3", "code", 1), "chime", 0.45),
  sfx(wf("step3", "payment"), "tick"),
  sfx(wf("step3", "copied"), "buzz", 0.35),
  sfx(wf("step3", "useless") - 2, "pop"),
  sfx(wf("step4", "step") - 8, "whoosh"),
  sfx(wf("step4", "sends"), "whoosh", 0.3),
  sfx(wf("step4", "network"), "click", 0.4),
  sfx(wf("step4", "swaps"), "pop", 0.4),
  sfx(wf("step4", "checks"), "tick"),
  sfx(wf("step4", "approved") - 2, "chime"),
  sfx(wf("step4", "second"), "pop", 0.4),
  sfx(wf("save", "save"), "pop"),
  sfx(sceneOf("recap").startFrame + 2, "pop"),
  sfx(wf("recap", "token") - 4, "tick", 0.35),
  sfx(wf("recap", "onetime") - 4, "tick", 0.35),
  sfx(wf("recap", "bank") - 4, "tick", 0.35),
  sfx(wf("recap", "foursteps") - 4, "chime"),
  sfx(sceneOf("edge").startFrame + 8, "pop"),
  sfx(wf("edge", "thief"), "whoosh", 0.35),
  sfx(wf("edge", "charge"), "buzz", 0.35),
  sfx(wf("edge", "comment"), "pop"),
  sfx(wf("cta", "comment") + 2, "click"),
  sfx(wf("cta", "follow"), "chime"),
];

const every = (a: number, b: number, step = 30) => Array.from({ length: Math.max(0, Math.floor((b - a) / step)) }, (_, k) => a + k * step);
export const quietChanges: number[] = [
  20, 40, 60, 80,
  ...every(sceneOf("problem").startFrame, sceneOf("cta").startFrame, 36),
  wf("cta", "tapped"), wf("cta", "month"), wf("cta", "number"), wf("cta", "more"), wf("cta", "more") + 34, wf("cta", "more") + 80,
];
export const motionGaps = warnMotionGaps("TapToPay", [...cues.map((c) => c.f + 3), ...quietChanges, ...data.scenes.map((s) => s.startFrame)], data.durationInFrames, 60);

export const TapToPayVideo: React.FC<{ theme?: string }> = ({ theme }) => (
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

/** 1080x1920 cover: same wording as the hook frame. */
export const TapToPayCover: React.FC<{ theme?: string }> = () => {
  applyTheme("orange");
  const col = brand.color;
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: col.bg }}>
        <Background />
        <div style={{ position: "absolute", left: 70, right: 70, top: 200, display: "flex", alignItems: "center", gap: 16 }}>
          <Svg d={I.coffee} col={col.accent} size={60} sw={2} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 700, fontSize: 44, color: col.text, whiteSpace: "nowrap" }}>You just paid for coffee with <span style={{ color: col.accent }}>one tap</span></span>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 300 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 112, letterSpacing: -4, color: col.text, lineHeight: 0.98, whiteSpace: "nowrap" }}>
            How tap to pay
            <br />
            <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: col.accent, fontSize: 140 }}>works</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 600, height: 230, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${col.accent}`, padding: "24px 40px", boxSizing: "border-box", boxShadow: `0 0 40px ${alpha(col.accent, 0.35)}`, display: "flex", alignItems: "center", gap: 30 }}>
          <div>
            <Mono size={24} color={col.muted} weight={700} spacing={3}>PAYS FROM</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 110, color: col.accent, letterSpacing: -4, lineHeight: 1, whiteSpace: "nowrap" }}>4 cm</div>
          </div>
          <div style={{ marginLeft: "auto", textAlign: "right" }}>
            <Mono size={24} color={col.muted} weight={700} spacing={3}>SHOP NEVER SEES</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 46, color: col.text, letterSpacing: -1, lineHeight: 1.05, whiteSpace: "nowrap" }}>your card number</div>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 880, height: 520, ...card(0.25), overflow: "hidden" }}>
          <div style={{ position: "absolute", left: 30, right: 30, top: 22, zIndex: 2 }}>
            <Mono size={24} color={col.muted} weight={700} spacing={3}>PHONE WALLET · CARD READER</Mono>
          </div>
          <HookBoard f={30} still />
        </div>
      </AbsoluteFill>
    </FontsGate>
  );
};
