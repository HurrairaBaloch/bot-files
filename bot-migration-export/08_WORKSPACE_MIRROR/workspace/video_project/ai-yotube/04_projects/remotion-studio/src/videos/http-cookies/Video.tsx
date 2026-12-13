import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame } from "remotion";
import { alpha, applyTheme, brand } from "../../brand";
import { FontsGate } from "../../fonts";
import { Background, Mono } from "../../ui";
import { prog } from "../../lib";
import { Cue } from "../../shared/VideoShell";
import { ReelShell, sfx, warnMotionGaps } from "../../shared/ReelUpgrades";
import { Cta, Edge, Hook, Intro, Recap, Save, Steps } from "./scenes/Scenes";
import { I, Node, Token } from "./scenes/Parts";
import { data, sceneOf, wf } from "./timeline";

/** Short dip between scenes (same as packet-routing / jpeg): no two scenes' badges on screen together. */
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
  // hook (token loop + number)
  sfx(wf("hook", "4"), "chime"),
  sfx(wf("hook", "cookie"), "pop", 0.4),
  sfx(wf("hook", "logged"), "chime", 0.4),
  // problem
  sfx(wf("problem", "click"), "click"),
  sfx(wf("problem", "request"), "pop"),
  sfx(wf("problem", "browser"), "pop", 0.4),
  sfx(wf("problem", "page"), "tick"),
  sfx(wf("problem", "http") - 8, "whoosh", 0.3),
  sfx(wf("problem", "http"), "pop"),
  sfx(wf("problem", "no"), "buzz"),
  sfx(wf("problem", "request", 1), "click", 0.4),
  sfx(wf("problem", "stranger"), "buzz"),
  // question
  sfx(sceneOf("question").startFrame - 8, "whoosh"),
  sfx(wf("question", "site"), "pop"),
  sfx(wf("question", "you"), "pop", 0.4),
  ...[0, 1, 2, 3].map((k) => sfx(wf("question", "single") + k * 6, "tick", 0.35)),
  sfx(wf("question", "lets"), "click"),
  // step 1
  sfx(wf("step1", "step") + 2, "pop"),
  sfx(wf("step1", "ticket"), "pop", 0.4),
  sfx(wf("step1", "websites"), "pop", 0.4),
  sfx(wf("step1", "log"), "pop"),
  sfx(wf("step1", "in"), "click"),
  sfx(wf("step1", "saves"), "tick"),
  sfx(wf("step1", "gives"), "whoosh", 0.3),
  sfx(wf("step1", "session"), "chime"),
  // step 2
  sfx(wf("step2", "step") - 8, "whoosh"),
  sfx(wf("step2", "sends"), "pop"),
  sfx(wf("step2", "setcookie"), "click"),
  sfx(wf("step2", "note"), "pop", 0.4),
  sfx(wf("step2", "browser") - 6, "whoosh", 0.3),
  sfx(wf("step2", "saves"), "chime"),
  sfx(wf("step2", "just"), "pop", 0.4),
  // step 3
  sfx(wf("step3", "step") - 8, "whoosh"),
  sfx(wf("step3", "sends"), "whoosh", 0.3),
  sfx(wf("step3", "itself"), "pop"),
  sfx(wf("step3", "reads"), "click"),
  sfx(wf("step3", "looks"), "tick"),
  sfx(wf("step3", "knows"), "chime"),
  sfx(wf("step3", "no"), "pop", 0.4),
  // twist
  sfx(wf("twist", "but") - 8, "whoosh"),
  sfx(wf("twist", "copies"), "whoosh", 0.3),
  sfx(wf("twist", "becomes"), "buzz"),
  sfx(wf("twist", "bad"), "buzz", 0.3),
  sfx(wf("twist", "read"), "click"),
  sfx(wf("twist", "steal"), "buzz"),
  // step 4
  sfx(wf("step4", "step") - 8, "whoosh"),
  sfx(wf("step4", "lock"), "click"),
  sfx(wf("step4", "httponly"), "pop"),
  sfx(wf("step4", "secure"), "pop"),
  sfx(wf("step4", "samesite"), "pop"),
  sfx(wf("step4", "4"), "tick"),
  sfx(wf("step4", "logged"), "chime"),
  // save + recap
  sfx(wf("save", "save"), "pop"),
  sfx(sceneOf("recap").startFrame + 2, "pop"),
  sfx(wf("recap", "setcookie") - 6, "pop", 0.4),
  sfx(wf("recap", "back") - 6, "pop", 0.4),
  sfx(wf("recap", "flags") - 6, "pop", 0.4),
  sfx(wf("recap", "four") - 4, "chime"),
  sfx(wf("recap", "4"), "tick", 0.35),
  // edge + cta
  sfx(sceneOf("edge").startFrame + 8, "pop"),
  sfx(wf("edge", "steals"), "buzz"),
  sfx(wf("edge", "comment"), "pop"),
  sfx(wf("cta", "comment") + 2, "click"),
  sfx(wf("cta", "follow"), "chime"),
];

/** Visual changes without their own SFX (small pops, camera nudges, counters) - for the motion-gap check. */
export const quietChanges: number[] = [
  wf("hook", "interviewer"), 27, 54, 81,
  wf("problem", "website"), wf("problem", "server"), wf("problem", "language"), wf("problem", "memory"), wf("problem", "server", 1),
  wf("question", "know"), wf("question", "click"), wf("question", "build"),
  wf("step1", "coat"), wf("step1", "hand"), wf("step1", "exactly"), wf("step1", "when") - 6, wf("step1", "details"), wf("step1", "side"), wf("step1", "id"),
  wf("step2", "header"), wf("step2", "reply"), wf("step2", "browser") - 6, wf("step2", "one"), wf("step2", "website"),
  wf("step3", "every"), wf("step3", "site"), wf("step3", "cookie"), wf("step3", "server") - 6, wf("step3", "session"), wf("step3", "password"),
  wf("twist", "anyone"), wf("twist", "ticket"), wf("twist", "bad") - 6, wf("twist", "page"), wf("twist", "login"),
  wf("step4", "flags"), wf("step4", "hides"), wf("step4", "https"), wf("step4", "sites"), wf("step4", "and") - 6,
  wf("save", "interview"), wf("recap", "ticket"), wf("recap", "time"), wf("recap", "4"), wf("recap", "stay"),
  wf("edge", "case"), wf("edge", "what") - 4, wf("edge", "anyway"), wf("edge", "fix"),
  wf("cta", "explain"), wf("cta", "interview"), wf("cta", "more"), wf("cta", "more") + 34,
];
export const motionGaps = warnMotionGaps("HttpCookies", [...cues.map((c) => c.f + 3), ...quietChanges, ...data.scenes.map((s) => s.startFrame)], data.durationInFrames, 60);

export const HttpCookiesVideo: React.FC<{ theme?: string }> = ({ theme }) => (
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

/** 1080x1920 cover: same wording as the hook (How cookies work · 4 KB · one tiny cookie keeps you logged in). */
export const HttpCookiesCover: React.FC<{ theme?: string }> = () => {
  applyTheme("orange");
  const c = brand.color;
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: c.bg }}>
        <Background />
        <div style={{ position: "absolute", left: 70, right: 70, top: 290 }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, letterSpacing: 6, color: c.accent }}>INTERVIEWER ASKED:</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 150, letterSpacing: -5, color: c.text, lineHeight: 0.98, marginTop: 24 }}>
            How cookies
            <br />
            <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 170 }}>work</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 720, height: 360, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${alpha(c.accent, 0.5)}`, overflow: "hidden" }}>
          <div style={{ position: "absolute", left: 60, top: 70 }}><Node d={I.browser} label="BROWSER" size={170} glow={0.6} /></div>
          <div style={{ position: "absolute", left: 640, top: 70 }}><Node d={I.server} label="SERVER" size={170} glow={0.3} /></div>
          <div style={{ position: "absolute", left: 300, top: 140 }}><Token text="sid=7f3a9c" /></div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 1120, height: 230, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${c.accent}`, padding: "24px 40px", boxSizing: "border-box", boxShadow: `0 0 40px ${alpha(c.accent, 0.35)}`, display: "flex", alignItems: "center", gap: 30 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 130, color: c.accent, letterSpacing: -5, lineHeight: 1, whiteSpace: "nowrap" }}>4 KB</div>
          <div>
            <Mono size={26} color={c.muted} weight={700} spacing={3}>ONE TINY COOKIE</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 52, color: c.text, letterSpacing: -2, lineHeight: 1.1, whiteSpace: "nowrap" }}>keeps you logged in</div>
          </div>
        </div>
      </AbsoluteFill>
    </FontsGate>
  );
};
