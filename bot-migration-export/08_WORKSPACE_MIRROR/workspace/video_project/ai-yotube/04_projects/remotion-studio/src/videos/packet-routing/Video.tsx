import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame } from "remotion";
import { alpha, applyTheme, brand } from "../../brand";
import { FontsGate } from "../../fonts";
import { Background, Mono } from "../../ui";
import { prog } from "../../lib";
import { Cue } from "../../shared/VideoShell";
import { ReelShell, sfx, warnMotionGaps } from "../../shared/ReelUpgrades";
import { Cta, Edge, Hook, Intro, Recap, Save, Steps } from "./scenes/Scenes";
import { EDGES, Network, NODES, PATH_A, PATH_B, pathEdges } from "./scenes/Net";
import { data, sceneOf, wf } from "./timeline";

/** Short dip between scenes (same as jpeg / gps): no two scenes' badges on screen together. */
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
  // hook
  sfx(wf("hook", "2000"), "chime"),
  sfx(wf("hook", "packets"), "pop", 0.4),
  sfx(wf("hook", "no"), "buzz"),
  // problem
  sfx(wf("problem", "you"), "pop"),
  sfx(wf("problem", "3"), "pop"),
  sfx(wf("problem", "networks"), "pop"),
  sfx(wf("problem", "1500"), "tick"),
  sfx(wf("problem", "cut"), "whoosh"),
  sfx(wf("problem", "2000"), "chime"),
  sfx(wf("problem", "packets"), "pop"),
  // question (camera pan at scene start)
  sfx(sceneOf("question").startFrame - 8, "whoosh"),
  sfx(wf("question", "machine"), "pop"),
  sfx(wf("question", "whole"), "buzz"),
  sfx(wf("question", "arrive"), "whoosh"),
  sfx(wf("question", "lets"), "click"),
  // step 1
  sfx(wf("step1", "step") + 2, "pop"),
  sfx(wf("step1", "envelope"), "pop"),
  sfx(wf("step1", "packets"), "pop"),
  sfx(wf("step1", "label"), "click"),
  sfx(wf("step1", "going"), "tick"),
  sfx(wf("step1", "came"), "tick"),
  sfx(wf("step1", "home"), "chime"),
  // step 2
  sfx(wf("step2", "step") - 8, "whoosh"),
  sfx(wf("step2", "packet") - 6, "whoosh", 0.3),
  sfx(wf("step2", "router"), "pop"),
  sfx(wf("step2", "table"), "click"),
  sfx(wf("step2", "sends"), "whoosh", 0.3),
  sfx(wf("step2", "hop"), "pop"),
  sfx(wf("step2", "no"), "buzz"),
  sfx(wf("step2", "next"), "chime"),
  // step 3
  sfx(wf("step3", "step") - 8, "whoosh"),
  ...[0, 1, 2, 3].map((k) => sfx(wf("step3", "hop") - 4 + 12 + k * 18, "tick", 0.4)),
  sfx(wf("step3", "world"), "chime"),
  sfx(wf("step3", "different"), "whoosh"),
  sfx(wf("step3", "breaks"), "buzz"),
  sfx(wf("step3", "update"), "click"),
  sfx(wf("step3", "around"), "chime"),
  // twist
  sfx(wf("twist", "but") - 8, "whoosh"),
  sfx(wf("twist", "but") + 10, "pop", 0.35),
  sfx(wf("twist", "out"), "buzz"),
  sfx(wf("twist", "lost"), "buzz"),
  sfx(wf("twist", "scrambled"), "buzz"),
  // step 4
  sfx(wf("step4", "step") - 8, "whoosh"),
  sfx(wf("step4", "number"), "pop"),
  sfx(wf("step4", "in"), "whoosh"),
  sfx(wf("step4", "sent"), "chime"),
  sfx(wf("step4", "tcp"), "pop"),
  sfx(wf("step4", "2000"), "tick"),
  sfx(wf("step4", "one"), "chime"),
  // save + recap
  sfx(sceneOf("save").startFrame + 1, "pop"),
  sfx(sceneOf("recap").startFrame + 2, "pop"),
  sfx(wf("recap", "hop") - 6, "pop", 0.4),
  sfx(wf("recap", "any") - 6, "pop", 0.4),
  sfx(wf("recap", "number") - 6, "pop", 0.4),
  sfx(wf("recap", "four") - 4, "chime"),
  // edge + cta
  sfx(sceneOf("edge").startFrame + 8, "pop"),
  sfx(wf("edge", "loop"), "buzz"),
  sfx(wf("edge", "comment"), "pop"),
  sfx(wf("cta", "comment") + 2, "click"),
  sfx(wf("cta", "follow"), "chime"),
];

/** Visual changes that carry no SFX on purpose (small pops, camera nudges, counters) - for the motion-gap check. */
export const quietChanges: number[] = [
  wf("hook", "interviewer"), wf("problem", "photo"), wf("problem", "bytes"), wf("problem", "pieces"), wf("problem", "photo", 1),
  wf("question", "how"), wf("question", "every"),
  wf("step1", "mailing"), wf("step1", "write"), wf("step1", "ip") - 6, wf("step1", "from"), wf("step1", "device"), wf("step1", "each"),
  wf("step2", "box"), wf("step2", "along"), wf("step2", "checks"), wf("step2", "closer"), wf("step2", "whole"), wf("step2", "table") - 6,
  wf("step3", "router"), wf("step3", "packets"), wf("step3", "routers"), wf("step3", "tables"),
  wf("twist", "different"), wf("twist", "order"), wf("twist", "photo"),
  wf("step4", "place"), wf("step4", "each"), wf("step4", "phone"), wf("step4", "lost"), wf("step4", "tcp") - 6, wf("step4", "photo"),
  wf("save", "interview"), wf("recap", "label") , wf("recap", "2000"), wf("recap", "one"),
  wf("edge", "case"), wf("edge", "what") - 4, wf("edge", "forever"), wf("edge", "fix"),
  wf("cta", "explain"), wf("cta", "interview"), wf("cta", "more"), wf("cta", "more") + 34,
];
export const motionGaps = warnMotionGaps("PacketRouting", [...cues.map((c) => c.f + 3), ...quietChanges, ...data.scenes.map((s) => s.startFrame)], data.durationInFrames, 60);

export const PacketRoutingVideo: React.FC<{ theme?: string }> = ({ theme }) => (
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

/** 1080x1920 cover: readable title + the 2,000 packets number + the network. */
export const PacketRoutingCover: React.FC<{ theme?: string }> = () => {
  applyTheme("purple");
  const c = brand.color;
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: c.bg }}>
        <Background />
        <div style={{ position: "absolute", left: 70, right: 70, top: 290 }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, letterSpacing: 6, color: c.accent }}>INTERVIEW QUESTION</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 150, letterSpacing: -5, color: c.text, lineHeight: 0.98, marginTop: 24 }}>
            How routing
            <br />
            <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 170 }}>works</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 720, height: 360, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${alpha(c.accent, 0.5)}`, overflow: "hidden" }}>
          <div style={{ position: "absolute", left: 171, top: -14, width: 880, height: 560, transform: "scale(0.68)", transformOrigin: "0 0" }}>
            <Network w={880} h={560} f={0} nodes={NODES} edges={EDGES} hot={[...pathEdges(PATH_A), ...pathEdges(PATH_B)]}
              packets={[{ path: PATH_A, u: 0.4 }, { path: PATH_B, u: 0.65, col: c.alt }]} />
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 1120, height: 230, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${c.accent}`, padding: "24px 40px", boxSizing: "border-box", boxShadow: `0 0 40px ${alpha(c.accent, 0.35)}`, display: "flex", alignItems: "center", gap: 30 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 130, color: c.accent, letterSpacing: -5, lineHeight: 1, whiteSpace: "nowrap" }}>2,000</div>
          <div>
            <Mono size={26} color={c.muted} weight={700} spacing={3}>PACKETS · 1 PHOTO</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 52, color: c.text, letterSpacing: -2, lineHeight: 1.1, whiteSpace: "nowrap" }}>no map</div>
          </div>
        </div>
      </AbsoluteFill>
    </FontsGate>
  );
};
