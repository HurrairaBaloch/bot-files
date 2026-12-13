import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame } from "remotion";
import { alpha, applyTheme, brand } from "../../brand";
import { FontsGate } from "../../fonts";
import { Background, Mono } from "../../ui";
import { prog } from "../../lib";
import { Cue } from "../../shared/VideoShell";
import { ReelShell, sfx, warnMotionGaps } from "../../shared/ReelUpgrades";
import { Cta, Edge, Hook, Intro, Recap, Save, Steps } from "./scenes/Scenes";
import { H, short } from "./scenes/Parts";
import { data, sceneOf, wf } from "./timeline";

/** Short dip between scenes (same as wifi / http-cookies): no two scenes' badges on screen together. */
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
  sfx(wf("hook", "40"), "chime"),
  sfx(wf("hook", "characters"), "tick", 0.4),
  sfx(wf("hook", "git"), "pop"),
  sfx(wf("hook", "every"), "tick", 0.35),
  // problem
  sfx(wf("problem", "breaks"), "buzz"),
  sfx(wf("problem", "want"), "click"),
  sfx(wf("problem", "yesterdays"), "pop", 0.4),
  sfx(wf("problem", "saving") - 8, "whoosh", 0.3),
  sfx(wf("problem", "saving"), "pop", 0.4),
  sfx(wf("problem", "final"), "pop", 0.4),
  sfx(wf("problem", "2"), "pop", 0.4),
  sfx(wf("problem", "really"), "pop", 0.4),
  sfx(wf("problem", "messy"), "buzz"),
  // question
  sfx(sceneOf("question").startFrame - 8, "whoosh"),
  ...[0, 1, 2, 3].map((k) => sfx(wf("question", "every") + k * 4, "tick", 0.3)),
  sfx(wf("question", "where"), "pop"),
  sfx(wf("question", "lets"), "click"),
  // step 1
  sfx(wf("step1", "step") + 2, "pop"),
  sfx(wf("step1", "photo"), "pop", 0.4),
  sfx(wf("step1", "commit"), "click"),
  sfx(wf("step1", "snapshot"), "click"),
  sfx(wf("step1", "whole"), "tick"),
  sfx(wf("step1", "files") - 6, "whoosh", 0.3),
  sfx(wf("step1", "files"), "pop"),
  sfx(wf("step1", "copied"), "tick"),
  sfx(wf("step1", "points"), "chime", 0.45),
  // step 2
  sfx(wf("step2", "step") - 8, "whoosh"),
  sfx(wf("step2", "id"), "pop"),
  sfx(wf("step2", "hash"), "tick"),
  sfx(wf("step2", "snapshot", 1), "pop", 0.4),
  sfx(wf("step2", "message"), "pop", 0.4),
  sfx(wf("step2", "time"), "pop", 0.4),
  sfx(wf("step2", "sha1"), "click"),
  sfx(wf("step2", "out") - 6, "whoosh", 0.3),
  sfx(wf("step2", "characters"), "chime"),
  sfx(wf("step2", "change") - 6, "whoosh", 0.3),
  sfx(wf("step2", "letter"), "click"),
  sfx(wf("step2", "completely"), "buzz"),
  // step 3
  sfx(wf("step3", "step") - 8, "whoosh"),
  sfx(wf("step3", "each"), "pop"),
  sfx(wf("step3", "parent"), "pop", 0.4),
  sfx(wf("step3", "link"), "click"),
  sfx(wf("step3", "chain"), "chime", 0.45),
  sfx(wf("step3", "newest"), "tick"),
  sfx(wf("step3", "first"), "tick"),
  sfx(wf("step3", "change") - 6, "whoosh", 0.3),
  sfx(wf("step3", "old"), "buzz", 0.3),
  sfx(wf("step3", "every"), "buzz"),
  sfx(wf("step3", "too"), "pop", 0.4),
  // twist
  sfx(wf("twist", "but") - 8, "whoosh"),
  sfx(wf("twist", "branch"), "pop"),
  sfx(wf("twist", "full"), "whoosh", 0.3),
  sfx(wf("twist", "not"), "buzz"),
  sfx(wf("twist", "free"), "chime"),
  // step 4
  sfx(wf("step4", "step") - 8, "whoosh"),
  sfx(wf("step4", "pointer"), "pop"),
  sfx(wf("step4", "tiny"), "pop", 0.4),
  sfx(wf("step4", "holds"), "click"),
  sfx(wf("step4", "when"), "pop"),
  sfx(wf("step4", "moves"), "whoosh", 0.3),
  sfx(wf("step4", "head"), "click"),
  sfx(wf("step4", "knows"), "chime", 0.45),
  sfx(wf("step4", "40"), "tick", 0.35),
  sfx(wf("step4", "version"), "chime"),
  // save + recap
  sfx(wf("save", "save"), "pop"),
  sfx(sceneOf("recap").startFrame + 2, "pop"),
  sfx(wf("recap", "hash") - 6, "pop", 0.4),
  sfx(wf("recap", "chain") - 6, "pop", 0.4),
  sfx(wf("recap", "pointers") - 6, "pop", 0.4),
  sfx(wf("recap", "four") - 4, "chime"),
  sfx(wf("recap", "thats"), "tick", 0.35),
  // edge + cta
  sfx(sceneOf("edge").startFrame + 8, "pop"),
  sfx(wf("edge", "two"), "pop", 0.4),
  sfx(wf("edge", "same"), "buzz"),
  sfx(wf("edge", "comment"), "pop"),
  sfx(wf("cta", "comment") + 2, "click"),
  sfx(wf("cta", "follow"), "chime"),
];

/** Visual changes without their own SFX (small pops, camera nudges, counters) - for the motion-gap check. */
export const quietChanges: number[] = [
  wf("hook", "interviewer"), 20, 40, 60, 80, wf("hook", "version"),
  wf("problem", "code"), wf("problem", "version"), wf("problem", "fast"),
  wf("question", "remember"), wf("question", "know"), wf("question", "build"),
  wf("step1", "think"), wf("step1", "album"), wf("step1", "takes"), wf("step1", "like"), wf("step1", "change"), wf("step1", "old"),
  wf("step2", "gives"), wf("step2", "runs"), wf("step2", "come"), wf("step2", "40"), wf("step2", "one"), wf("step2", "hash", 1),
  wf("step3", "saves"), wf("step3", "before"), wf("step3", "commits"), wf("step3", "back"), wf("step3", "after"),
  wf("twist", "wait"), wf("twist", "sounds"), wf("twist", "copy"), wf("twist", "project"), wf("twist", "almost"),
  wf("step4", "branch"), wf("step4", "file"), wf("step4", "forward"), wf("step4", "points"), wf("step4", "youre"), wf("step4", "where"), wf("step4", "thats"), wf("step4", "save"),
  wf("save", "interview"), wf("recap", "commits"), wf("recap", "snapshots"), wf("recap", "hash"), wf("recap", "chain"), wf("recap", "pointers"), wf("recap", "hashes"), wf("recap", "git"),
  wf("edge", "case"), wf("edge", "what") - 4, wf("edge", "line"), wf("edge", "fix"),
  wf("cta", "explain"), wf("cta", "interview"), wf("cta", "more"), wf("cta", "more") + 34,
];
export const motionGaps = warnMotionGaps("HowGitWorks", [...cues.map((c) => c.f + 3), ...quietChanges, ...data.scenes.map((s) => s.startFrame)], data.durationInFrames, 60);

export const HowGitWorksVideo: React.FC<{ theme?: string }> = ({ theme }) => (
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

/** 1080x1920 cover: same wording as the hook (INTERVIEWER ASKED · How Git works · 40 · CHARACTERS = ONE COMMIT ID · a SHA-1 hash). */
export const HowGitWorksCover: React.FC<{ theme?: string }> = () => {
  applyTheme("magenta");
  const c = brand.color;
  const dots = [H.c1, H.c2, H.c3];
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: c.bg }}>
        <Background />
        <div style={{ position: "absolute", left: 70, right: 70, top: 290 }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, letterSpacing: 6, color: c.accent }}>INTERVIEWER ASKED:</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 150, letterSpacing: -5, color: c.text, lineHeight: 0.98, marginTop: 24 }}>
            How Git
            <br />
            <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 170 }}>works</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 720, height: 360, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${alpha(c.accent, 0.5)}`, overflow: "hidden" }}>
          <div style={{ position: "absolute", left: 140, right: 140, top: 178, height: 6, background: alpha(c.accent, 0.5) }} />
          {dots.map((h, k) => (
            <div key={h} style={{ position: "absolute", left: 80 + k * 300, top: 120, width: 120, display: "flex", flexDirection: "column", alignItems: "center", gap: 14 }}>
              <div style={{ width: 120, height: 120, borderRadius: 60, background: k === 2 ? c.accent : c.bg, border: `5px solid ${c.accent}`, boxShadow: `0 0 30px ${alpha(c.accent, 0.5)}` }} />
              <Mono size={26} color={c.text} weight={700} spacing={1}>{short(h)}</Mono>
            </div>
          ))}
          <div style={{ position: "absolute", left: 650, top: 30 }}>
            <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, color: c.bg, background: c.accent, borderRadius: 12, padding: "6px 18px" }}>main</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 1120, height: 230, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${c.accent}`, padding: "24px 40px", boxSizing: "border-box", boxShadow: `0 0 40px ${alpha(c.accent, 0.35)}`, display: "flex", alignItems: "center", gap: 34 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 150, color: c.accent, letterSpacing: -5, lineHeight: 1, whiteSpace: "nowrap" }}>40</div>
          <div>
            <Mono size={28} color={c.muted} weight={700} spacing={3}>CHARACTERS = ONE COMMIT ID</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 60, color: c.text, letterSpacing: -2, lineHeight: 1.1, whiteSpace: "nowrap" }}>a SHA-1 hash</div>
          </div>
        </div>
      </AbsoluteFill>
    </FontsGate>
  );
};
