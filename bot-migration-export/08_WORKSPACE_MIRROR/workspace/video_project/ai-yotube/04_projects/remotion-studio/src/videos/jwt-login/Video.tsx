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
  sfx(wf("hook", "256bit"), "chime"),
  sfx(wf("hook", "fake"), "buzz", 0.35),
  sfx(wf("problem", "website"), "pop", 0.4),
  sfx(wf("problem", "50pages"), "tick"),
  sfx(wf("problem", "password") - 8, "whoosh", 0.3),
  sfx(wf("problem", "50times") - 2, "pop", 0.4),
  sfx(wf("problem", "no"), "buzz"),
  sfx(wf("problem", "database"), "pop"),
  sfx(wf("problem", "click"), "tick", 0.4),
  sfx(wf("problem", "millions"), "pop", 0.4),
  sfx(wf("problem", "slow"), "buzz"),
  sfx(sceneOf("question").startFrame - 8, "whoosh"),
  sfx(wf("question", "trust"), "pop"),
  sfx(wf("question", "trust") + 8, "tick", 0.35),
  sfx(wf("question", "trust") + 16, "tick", 0.35),
  sfx(wf("question", "trust") + 24, "tick", 0.35),
  sfx(wf("question", "build"), "click"),
  sfx(wf("step1", "step") + 2, "pop"),
  sfx(wf("step1", "hotel"), "pop", 0.4),
  sfx(wf("step1", "key") - 6, "whoosh", 0.3),
  sfx(wf("step1", "door"), "tick"),
  sfx(wf("step1", "login") - 6, "chime", 0.45),
  sfx(wf("step1", "email"), "click", 0.4),
  sfx(wf("step1", "password"), "click", 0.4),
  sfx(wf("step1", "send") + 26, "click"),
  sfx(wf("step1", "checks", 1), "chime", 0.45),
  sfx(wf("step1", "token") - 6, "whoosh", 0.35),
  sfx(wf("step1", "jwt"), "pop"),
  sfx(wf("step2", "step") - 8, "whoosh"),
  sfx(wf("step2", "3parts"), "tick"),
  sfx(wf("step2", "3parts") + 6, "tick", 0.35),
  sfx(wf("step2", "3parts") + 12, "tick", 0.35),
  sfx(wf("step2", "dots"), "click", 0.4),
  sfx(wf("step2", "header"), "pop"),
  sfx(wf("step2", "payload"), "pop"),
  sfx(wf("step2", "id"), "tick", 0.35),
  sfx(wf("step2", "signature"), "pop"),
  sfx(wf("step2", "secret"), "chime", 0.4),
  sfx(wf("step2", "only"), "click", 0.4),
  sfx(wf("step3", "step") - 8, "whoosh"),
  sfx(wf("step3", "sends") - 4, "whoosh", 0.3),
  sfx(wf("step3", "makes"), "click"),
  sfx(wf("step3", "makes") + 6, "tick", 0.4),
  sfx(wf("step3", "match"), "chime"),
  sfx(wf("step3", "youre"), "pop", 0.4),
  sfx(wf("step3", "no"), "click", 0.4),
  sfx(wf("step3", "change"), "click"),
  sfx(wf("step3", "1letter"), "pop", 0.4),
  sfx(wf("step3", "dont"), "buzz"),
  sfx(wf("step3", "rejected") - 2, "buzz", 0.45),
  sfx(wf("twist", "but") - 8, "whoosh"),
  sfx(wf("twist", "not"), "buzz", 0.35),
  sfx(wf("twist", "base64"), "pop"),
  sfx(wf("twist", "decode") - 4, "whoosh", 0.3),
  sfx(wf("twist", "read"), "pop"),
  sfx(wf("twist", "never"), "buzz"),
  sfx(wf("step4", "step") - 8, "whoosh"),
  sfx(wf("step4", "expiry"), "pop"),
  sfx(wf("step4", "15minutes"), "tick"),
  sfx(wf("step4", "after"), "buzz", 0.4),
  sfx(wf("step4", "no"), "pop", 0.35),
  sfx(wf("step4", "refresh"), "whoosh", 0.3),
  sfx(wf("step4", "new"), "chime", 0.45),
  sfx(wf("step4", "without"), "click", 0.4),
  sfx(wf("step4", "256bit"), "pop"),
  sfx(wf("step4", "fake"), "chime"),
  sfx(wf("save", "save"), "pop"),
  sfx(sceneOf("recap").startFrame + 2, "pop"),
  sfx(wf("recap", "3parts") - 4, "tick", 0.35),
  sfx(wf("recap", "seal") - 4, "tick", 0.35),
  sfx(wf("recap", "expire") - 4, "tick", 0.35),
  sfx(wf("recap", "four") - 4, "chime"),
  sfx(sceneOf("edge").startFrame + 8, "pop"),
  sfx(wf("edge", "out"), "click"),
  sfx(wf("edge", "still"), "buzz", 0.35),
  sfx(wf("edge", "comment"), "pop"),
  sfx(wf("cta", "comment") + 2, "click"),
  sfx(wf("cta", "follow"), "chime"),
];

export const quietChanges: number[] = [
  20, 40, 60, 80, wf("hook", "seal"), wf("hook", "logins"),
  wf("problem", "log"), wf("problem", "then"), wf("problem", "should"), wf("problem", "server"), wf("problem", "should", 1), wf("problem", "look"), wf("problem", "every"), wf("problem", "users"), wf("problem", "gets"),
  wf("question", "how"), wf("question", "server"), wf("question", "every"), wf("question", "lets"),
  wf("step1", "think"), wf("step1", "front"), wf("step1", "checks"), wf("step1", "id"), wf("step1", "then"), wf("step1", "card"), wf("step1", "show"), wf("step1", "works"), wf("step1", "way"), wf("step1", "you", 2), wf("step1", "server"), wf("step1", "once", 1), wf("step1", "gives"), wf("step1", "called"),
  wf("step2", "jwt"), wf("step2", "split"), wf("step2", "says"), wf("step2", "signed"), wf("step2", "says", 1), wf("step2", "who"), wf("step2", "like"), wf("step2", "seal"), wf("step2", "made"), wf("step2", "key"), wf("step2", "server"), wf("step2", "knows"),
  wf("step3", "on"), wf("step3", "click"), wf("step3", "browser"), wf("step3", "token"), wf("step3", "seal"), wf("step3", "again"), wf("step3", "secret"), wf("step3", "if"), wf("step3", "seals"), wf("step3", "in"), wf("step3", "lookup"), wf("step3", "even"), wf("step3", "seals", 1), wf("step3", "match", 1),
  wf("twist", "wait"), wf("twist", "payload"), wf("twist", "secret"), wf("twist", "its"), wf("twist", "format"), wf("twist", "anyone"), wf("twist", "so"), wf("twist", "it"), wf("twist", "put"), wf("twist", "password"), wf("twist", "jwt"),
  wf("step4", "every"), wf("step4", "token"), wf("step4", "time"), wf("step4", "like"), wf("step4", "that"), wf("step4", "server"), wf("step4", "app"), wf("step4", "uses"), wf("step4", "get"), wf("step4", "one"), wf("step4", "asking"), wf("step4", "password"), wf("step4", "and"), wf("step4", "seal"), wf("step4", "logins"),
  wf("save", "interview"), wf("recap", "server"), wf("recap", "password"), wf("recap", "gives"), wf("recap", "signed"), wf("recap", "checks", 1), wf("recap", "click"), wf("recap", "lets"), wf("recap", "steps"), wf("recap", "login"),
  wf("edge", "case"), wf("edge", "you"), wf("edge", "token"), wf("edge", "works"), wf("edge", "15minutes"), wf("edge", "stop"),
  wf("cta", "explain"), wf("cta", "interview"), wf("cta", "below"), wf("cta", "more"), wf("cta", "more") + 34, wf("cta", "more") + 80,
];
export const motionGaps = warnMotionGaps("JwtLogin", [...cues.map((c) => c.f + 3), ...quietChanges, ...data.scenes.map((s) => s.startFrame)], data.durationInFrames, 60);

export const JwtLoginVideo: React.FC<{ theme?: string }> = ({ theme }) => (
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

/** 1080x1920 cover: same wording as the hook frame (How JWT login works · 256-bit · SEAL THAT STOPS · fake logins). */
export const JwtLoginCover: React.FC<{ theme?: string }> = () => {
  applyTheme("purple");
  const col = brand.color;
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: col.bg }}>
        <Background />
        <div style={{ position: "absolute", left: 70, right: 70, top: 280 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 118, letterSpacing: -4, color: col.text, lineHeight: 0.98, whiteSpace: "nowrap" }}>
            How JWT login
            <br />
            <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: col.accent, fontSize: 170 }}>works</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 680, height: 230, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${col.accent}`, padding: "24px 40px", boxSizing: "border-box", boxShadow: `0 0 40px ${alpha(col.accent, 0.35)}`, display: "flex", alignItems: "center", gap: 30 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 124, color: col.accent, letterSpacing: -5, lineHeight: 1, whiteSpace: "nowrap" }}>256-bit</div>
          <div>
            <Mono size={24} color={col.muted} weight={700} spacing={3}>SEAL THAT STOPS</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: col.text, letterSpacing: -2, lineHeight: 1.05, whiteSpace: "nowrap" }}>fake logins</div>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 950, height: 620, ...card(0.25), overflow: "hidden" }}>
          <div style={{ position: "absolute", left: 30, right: 30, top: 22, display: "flex", justifyContent: "space-between", alignItems: "center", zIndex: 2 }}>
            <Mono size={24} color={col.muted} weight={700} spacing={3}>YOUR LOGIN TOKEN</Mono>
            <Chip text="HS256 SEAL" p={1} solid size={24} />
          </div>
          <HookBoard f={30} tFake={0} still />
        </div>
      </AbsoluteFill>
    </FontsGate>
  );
};
