import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame } from "remotion";
import { alpha, applyTheme, brand } from "../../brand";
import { FontsGate } from "../../fonts";
import { Background, Mono } from "../../ui";
import { prog } from "../../lib";
import { Cue } from "../../shared/VideoShell";
import { ReelShell, sfx, warnMotionGaps } from "../../shared/ReelUpgrades";
import { Cta, Edge, Hook, Intro, Recap, Save, Steps } from "./scenes/Scenes";
import { I, Node, Wave } from "./scenes/Parts";
import { data, sceneOf, wf } from "./timeline";

/** Short dip between scenes (same as http-cookies / packet-routing): no two scenes' badges on screen together. */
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
  sfx(1, "whoosh", 0.3),
  sfx(wf("hook", "24"), "chime"),
  sfx(wf("hook", "billion"), "tick", 0.4),
  sfx(wf("hook", "wifi"), "pop"),
  // problem
  sfx(wf("problem", "cable"), "buzz"),
  sfx(wf("problem", "video"), "pop", 0.4),
  sfx(wf("problem", "streams"), "click"),
  sfx(wf("problem", "air") - 8, "whoosh", 0.3),
  sfx(wf("problem", "air"), "pop"),
  sfx(wf("problem", "radio"), "pop", 0.4),
  sfx(wf("problem", "light"), "tick"),
  sfx(wf("problem", "cant"), "buzz"),
  // question
  sfx(sceneOf("question").startFrame - 8, "whoosh"),
  ...[0, 1, 2, 3, 4].map((k) => sfx(wf("question", "ones") + k * 3, "tick", 0.3)),
  sfx(wf("question", "wave"), "whoosh", 0.3),
  sfx(wf("question", "only"), "pop"),
  sfx(wf("question", "lets"), "click"),
  // step 1
  sfx(wf("step1", "step") + 2, "pop"),
  sfx(wf("step1", "flashlight"), "pop", 0.4),
  sfx(wf("step1", "blink"), "click"),
  sfx(wf("step1", "off"), "click", 0.4),
  sfx(wf("step1", "read"), "chime", 0.45),
  sfx(wf("step1", "router"), "pop"),
  sfx(wf("step1", "changes") - 6, "whoosh", 0.3),
  sfx(wf("step1", "height"), "click"),
  sfx(wf("step1", "timing"), "click"),
  sfx(wf("step1", "pattern"), "tick"),
  sfx(wf("step1", "ones"), "chime"),
  // step 2
  sfx(wf("step2", "step") - 8, "whoosh"),
  sfx(wf("step2", "channel"), "pop"),
  sfx(wf("step2", "lane"), "click"),
  sfx(wf("step2", "24") - 6, "whoosh", 0.3),
  sfx(wf("step2", "24"), "pop"),
  sfx(wf("step2", "walls"), "tick"),
  sfx(wf("step2", "crowded"), "buzz"),
  sfx(wf("step2", "5"), "pop"),
  sfx(wf("step2", "faster"), "chime", 0.45),
  sfx(wf("step2", "reach"), "buzz", 0.3),
  // step 3
  sfx(wf("step3", "step") - 8, "whoosh"),
  sfx(wf("step3", "devices"), "pop"),
  sfx(wf("step3", "turns"), "tick"),
  sfx(wf("step3", "listens"), "click"),
  sfx(wf("step3", "quiet"), "chime", 0.4),
  sfx(wf("step3", "talks"), "whoosh", 0.3),
  sfx(wf("step3", "not"), "buzz"),
  sfx(wf("step3", "waits"), "tick"),
  sfx(wf("step3", "every") - 6, "whoosh", 0.3),
  sfx(wf("step3", "address"), "pop"),
  sfx(wf("step3", "keeps"), "chime"),
  // twist
  sfx(wf("twist", "but") - 8, "whoosh"),
  sfx(wf("twist", "walls"), "pop"),
  sfx(wf("twist", "neighbors"), "pop", 0.4),
  sfx(wf("twist", "hear"), "buzz"),
  sfx(wf("twist", "every"), "buzz", 0.3),
  // step 4
  sfx(wf("step4", "step") - 8, "whoosh"),
  sfx(wf("step4", "lock"), "click"),
  sfx(wf("step4", "password"), "click", 0.4),
  sfx(wf("step4", "key"), "chime"),
  sfx(wf("step4", "scrambled"), "whoosh", 0.3),
  sfx(wf("step4", "noise"), "pop"),
  sfx(wf("step4", "and", 1), "pop", 0.4),
  sfx(wf("step4", "wifi", 1), "chime"),
  // save + recap
  sfx(wf("save", "save"), "pop"),
  sfx(sceneOf("recap").startFrame + 2, "pop"),
  sfx(wf("recap", "channel") - 6, "pop", 0.4),
  sfx(wf("recap", "turns", 1) - 6, "pop", 0.4),
  sfx(wf("recap", "key") - 6, "pop", 0.4),
  sfx(wf("recap", "four") - 4, "chime"),
  sfx(wf("recap", "thats"), "tick", 0.35),
  // edge + cta
  sfx(sceneOf("edge").startFrame + 8, "pop"),
  sfx(wf("edge", "same"), "buzz"),
  sfx(wf("edge", "comment"), "pop"),
  sfx(wf("cta", "comment") + 2, "click"),
  sfx(wf("cta", "follow"), "chime"),
];

/** Visual changes without their own SFX (small pops, camera nudges, counters) - for the motion-gap check. */
export const quietChanges: number[] = [
  wf("hook", "interviewer"), 27, 54, 81, wf("hook", "second"),
  wf("problem", "phone"), wf("problem", "fly"), wf("problem", "waves"), wf("problem", "like"), wf("problem", "eyes"),
  wf("question", "how"), wf("question", "ride"), wf("question", "reach"), wf("question", "phone"), wf("question", "build"),
  wf("step1", "think"), wf("step1", "message"), wf("step1", "same"), wf("step1", "waves"), wf("step1", "means"), wf("step1", "zeros"),
  wf("step2", "travel"), wf("step2", "road"), wf("step2", "far"), wf("step2", "its"), wf("step2", "is"), wf("step2", "as"),
  wf("step3", "share"), wf("step3", "one"), wf("step3", "first"), wf("step3", "air"), wf("step3", "random"), wf("step3", "carries"), wf("step3", "own"),
  wf("twist", "radio"), wf("twist", "laptop"), wf("twist", "send"),
  wf("step4", "helps"), wf("step4", "secret"), wf("step4", "message"), wf("step4", "neighbor"), wf("step4", "billion"), wf("step4", "second"),
  wf("save", "interview"), wf("recap", "router"), wf("recap", "waves"), wf("recap", "channel"), wf("recap", "turns", 1), wf("recap", "key"), wf("recap", "data"), wf("recap", "scrambles"), wf("recap", "wifi"),
  wf("edge", "case"), wf("edge", "what") - 4, wf("edge", "neighbors"), wf("edge", "fix"),
  wf("cta", "explain"), wf("cta", "interview"), wf("cta", "more"), wf("cta", "more") + 34,
];
export const motionGaps = warnMotionGaps("Wifi", [...cues.map((c) => c.f + 3), ...quietChanges, ...data.scenes.map((s) => s.startFrame)], data.durationInFrames, 60);

export const WifiVideo: React.FC<{ theme?: string }> = ({ theme }) => (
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

/** 1080x1920 cover: same wording as the hook (INTERVIEWER ASKED · How WiFi works · 2.4 GHz = wiggles a second · 2.4 billion). */
export const WifiCover: React.FC<{ theme?: string }> = () => {
  applyTheme("mint");
  const c = brand.color;
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: c.bg }}>
        <Background />
        <div style={{ position: "absolute", left: 70, right: 70, top: 290 }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, letterSpacing: 6, color: c.accent }}>INTERVIEWER ASKED:</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 150, letterSpacing: -5, color: c.text, lineHeight: 0.98, marginTop: 24 }}>
            How WiFi
            <br />
            <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 170 }}>works</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 720, height: 360, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${alpha(c.accent, 0.5)}`, overflow: "hidden" }}>
          <div style={{ position: "absolute", left: 50, top: 70 }}><Node d={I.router} label="ROUTER" size={170} glow={0.6} /></div>
          <div style={{ position: "absolute", left: 660, top: 70 }}><Node d={I.phone} label="PHONE" size={170} glow={0.3} /></div>
          <div style={{ position: "absolute", left: 265, top: 105 }}><Wave w={390} h={110} cycles={5} phase={0.6} sw={6} /></div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 1120, height: 230, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${c.accent}`, padding: "24px 40px", boxSizing: "border-box", boxShadow: `0 0 40px ${alpha(c.accent, 0.35)}`, display: "flex", alignItems: "center", gap: 30 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 120, color: c.accent, letterSpacing: -5, lineHeight: 1, whiteSpace: "nowrap" }}>2.4 GHz</div>
          <div>
            <Mono size={26} color={c.muted} weight={700} spacing={3}>= WIGGLES A SECOND</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 56, color: c.text, letterSpacing: -2, lineHeight: 1.1, whiteSpace: "nowrap" }}>2.4 billion</div>
          </div>
        </div>
      </AbsoluteFill>
    </FontsGate>
  );
};
