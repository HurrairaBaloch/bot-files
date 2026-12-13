import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame } from "remotion";
import { applyTheme, brand, alpha } from "../../brand";
import { FontsGate } from "../../fonts";
import { Background, Mono, card } from "../../ui";
import { prog } from "../../lib";
import { Cue } from "../../shared/VideoShell";
import { ReelShell, sfx, warnMotionGaps } from "../../shared/ReelUpgrades";
import { Svg, I } from "./Parts";
import { Cta, Edge, Hook, HookBoard, HookCard, Intro, Recap, Save, Steps } from "./scenes/Scenes";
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
  sfx(wf("hook", "jump"), "click", 0.4),
  sfx(wf("hook", "1600times"), "chime"),
  sfx(wf("hook", "how"), "pop", 0.4),
  sfx(wf("problem", "open"), "pop", 0.4),
  sfx(wf("problem", "pop"), "pop", 0.45),
  sfx(wf("problem", "music"), "chime", 0.4),
  sfx(wf("problem", "wires"), "tick"),
  sfx(wf("problem", "phones"), "pop", 0.4),
  sfx(wf("problem", "stay"), "buzz", 0.3),
  sfx(sceneOf("question").startFrame - 8, "whoosh"),
  sfx(sceneOf("question").startFrame + 6, "pop", 0.4),
  sfx(sceneOf("question").startFrame + 12, "tick", 0.35),
  sfx(sceneOf("question").startFrame + 18, "tick", 0.35),
  sfx(sceneOf("question").startFrame + 24, "tick", 0.35),
  sfx(wf("question", "build"), "click"),
  sfx(wf("step1", "step") + 2, "pop"),
  sfx(wf("step1", "calls"), "pop", 0.4),
  sfx(wf("step1", "search") - 2, "whoosh", 0.3),
  sfx(wf("step1", "pairing"), "click", 0.4),
  sfx(wf("step1", "answer"), "pop", 0.4),
  sfx(wf("step1", "shows"), "chime", 0.4),
  sfx(wf("step2", "step") - 8, "whoosh"),
  sfx(wf("step2", "tap"), "click", 0.45),
  sfx(wf("step2", "secret", 1), "pop", 0.4),
  sfx(wf("step2", "pairing"), "tick"),
  sfx(wf("step2", "save"), "pop", 0.4),
  sfx(wf("step2", "reconnect"), "chime", 0.4),
  sfx(wf("twist", "but") - 8, "whoosh"),
  sfx(wf("twist", "wifi"), "buzz", 0.3),
  sfx(wf("twist", "microwave"), "buzz", 0.3),
  sfx(wf("twist", "cut"), "tick"),
  sfx(wf("step3", "step") - 8, "whoosh"),
  sfx(wf("step3", "79channels"), "pop", 0.4),
  sfx(wf("step3", "1600times"), "chime", 0.45),
  sfx(wf("step3", "pattern"), "click", 0.4),
  sfx(wf("step3", "skipped") - 2, "pop"),
  sfx(wf("step4", "step") - 8, "whoosh"),
  sfx(wf("step4", "cut"), "whoosh", 0.3),
  sfx(wf("step4", "check"), "tick"),
  sfx(wf("step4", "broken"), "buzz", 0.35),
  sfx(wf("step4", "again"), "pop", 0.4),
  sfx(wf("step4", "never"), "chime", 0.4),
  sfx(wf("save", "save"), "pop"),
  sfx(sceneOf("recap").startFrame + 2, "pop"),
  sfx(wf("recap", "secret") - 4, "tick", 0.35),
  sfx(wf("recap", "hop") - 4, "tick", 0.35),
  sfx(wf("recap", "packets") - 4, "tick", 0.35),
  sfx(wf("recap", "foursteps") - 4, "chime"),
  sfx(sceneOf("edge").startFrame + 8, "pop"),
  sfx(wf("edge", "another"), "whoosh", 0.35),
  sfx(wf("edge", "wall"), "tick"),
  sfx(wf("edge", "playing"), "buzz", 0.3),
  sfx(wf("edge", "comment"), "pop"),
  sfx(wf("cta", "comment") + 2, "click"),
  sfx(wf("cta", "follow"), "chime"),
];

const every = (a: number, b: number, step = 30) => Array.from({ length: Math.max(0, Math.floor((b - a) / step)) }, (_, k) => a + k * step);
export const quietChanges: number[] = [
  20, 40, 60, 80,
  ...every(sceneOf("problem").startFrame, sceneOf("cta").startFrame, 36),
  wf("cta", "devices"), wf("cta", "own"), wf("cta", "number"), wf("cta", "more"), wf("cta", "more") + 34, wf("cta", "more") + 80,
];
export const motionGaps = warnMotionGaps("Bluetooth", [...cues.map((c) => c.f + 3), ...quietChanges, ...data.scenes.map((s) => s.startFrame)], data.durationInFrames, 60);

export const BluetoothVideo: React.FC<{ theme?: string }> = ({ theme }) => (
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
export const BluetoothCover: React.FC<{ theme?: string }> = () => {
  applyTheme("purple");
  const col = brand.color;
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: col.bg }}>
        <Background />
        <div style={{ position: "absolute", left: 70, right: 70, top: 200, display: "flex", alignItems: "center", gap: 16 }}>
          <Svg d={I.music} col={col.accent} size={60} sw={2} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 700, fontSize: 44, color: col.text, whiteSpace: "nowrap" }}>You just put in your <span style={{ color: col.accent }}>earbuds</span></span>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 300 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 112, letterSpacing: -4, color: col.text, lineHeight: 0.98, whiteSpace: "nowrap" }}>
            How Bluetooth
            <br />
            <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: col.accent, fontSize: 140 }}>works</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 0, right: 0, top: 110 }}>
          <HookCard f={30} land={0.6} />
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 880, height: 520, ...card(0.25), overflow: "hidden" }}>
          <div style={{ position: "absolute", left: 30, right: 30, top: 22, zIndex: 2 }}>
            <Mono size={24} color={col.muted} weight={700} spacing={3}>PHONE · EARBUDS · CHANNEL HOPS</Mono>
          </div>
          <HookBoard f={30} still />
        </div>
      </AbsoluteFill>
    </FontsGate>
  );
};
export const _unused = alpha;
