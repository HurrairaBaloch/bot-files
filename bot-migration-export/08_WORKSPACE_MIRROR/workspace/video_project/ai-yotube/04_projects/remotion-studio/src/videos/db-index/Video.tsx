import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame } from "remotion";
import { alpha, applyTheme, brand } from "../../brand";
import { FontsGate } from "../../fonts";
import { Background, Mono } from "../../ui";
import { prog } from "../../lib";
import { Cue } from "../../shared/VideoShell";
import { ReelShell, sfx, warnMotionGaps } from "../../shared/ReelUpgrades";
import { Cta, Edge, Hook, Intro, Recap, Save, Steps } from "./scenes/Scenes";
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
  sfx(wf("hook", "100"), "chime"),
  sfx(wf("hook", "million"), "tick", 0.4),
  sfx(wf("hook", "27"), "chime"),
  sfx(wf("hook", "steps"), "pop"),
  sfx(wf("problem", "100"), "pop", 0.4),
  sfx(wf("problem", "one", 1), "tick"),
  sfx(wf("problem", "millions"), "buzz", 0.35),
  sfx(wf("problem", "slow"), "buzz"),
  sfx(sceneOf("question").startFrame - 8, "whoosh"),
  sfx(wf("question", "index"), "pop"),
  sfx(wf("question", "27"), "tick", 0.35),
  sfx(wf("question", "lets"), "click"),
  sfx(wf("step1", "step") + 2, "pop"),
  sfx(wf("step1", "books"), "pop", 0.4),
  sfx(wf("step1", "dont"), "buzz", 0.3),
  sfx(wf("step1", "page"), "tick"),
  sfx(wf("step1", "jump"), "whoosh", 0.35),
  sfx(wf("step1", "rows"), "chime", 0.45),
  sfx(wf("step2", "step") - 8, "whoosh"),
  sfx(wf("step2", "sorted"), "pop"),
  sfx(wf("step2", "middle"), "click"),
  sfx(wf("step2", "right"), "buzz", 0.3),
  sfx(wf("step2", "left"), "buzz", 0.3),
  sfx(wf("step2", "half", 1), "chime"),
  sfx(wf("step3", "step") - 8, "whoosh"),
  sfx(wf("step3", "100"), "pop"),
  sfx(wf("step3", "cut"), "whoosh", 0.3),
  sfx(wf("step3", "27"), "chime"),
  sfx(wf("step3", "one"), "tick"),
  sfx(wf("step3", "binary"), "pop"),
  sfx(wf("step3", "points"), "chime", 0.45),
  sfx(wf("twist", "but") - 8, "whoosh"),
  sfx(wf("twist", "27"), "pop"),
  sfx(wf("twist", "disk"), "buzz"),
  sfx(wf("twist", "27", 1), "buzz", 0.35),
  sfx(wf("step4", "step") - 8, "whoosh"),
  sfx(wf("step4", "btree"), "pop"),
  sfx(wf("step4", "page"), "click"),
  sfx(wf("step4", "3"), "chime"),
  sfx(wf("step4", "4"), "tick", 0.4),
  sfx(wf("step4", "row"), "chime"),
  sfx(wf("save", "save"), "pop"),
  sfx(sceneOf("recap").startFrame + 2, "pop"),
  sfx(wf("recap", "sorted") - 6, "pop", 0.4),
  sfx(wf("recap", "points") - 6, "pop", 0.4),
  sfx(wf("recap", "btree") - 6, "pop", 0.4),
  sfx(wf("recap", "four") - 4, "chime"),
  sfx(wf("recap", "thats"), "tick", 0.35),
  sfx(sceneOf("edge").startFrame + 8, "pop"),
  sfx(wf("edge", "no"), "buzz"),
  sfx(wf("edge", "comment"), "pop"),
  sfx(wf("cta", "comment") + 2, "click"),
  sfx(wf("cta", "follow"), "chime"),
];

export const quietChanges: number[] = [
  0, 20, 40, 60, 80, wf("hook", "one"), wf("hook", "row"), wf("hook", "steps"),
  wf("problem", "table"), wf("problem", "rows"), wf("problem", "find"),
  wf("question", "how"), wf("question", "find"), wf("question", "build"),
  wf("step1", "think"), wf("step1", "word"), wf("step1", "open"), wf("step1", "right"), wf("step1", "page", 1), wf("step1", "database"), wf("step1", "same"),
  wf("step2", "keeps"), wf("step2", "find"), wf("step2", "smaller"), wf("step2", "bigger"), wf("step2", "each"),
  wf("step3", "start"), wf("step3", "again"), wf("step3", "left"), wf("step3", "search"), wf("step3", "row"),
  wf("twist", "wait"), wf("twist", "reads"), wf("twist", "wait", 1),
  wf("step4", "real"), wf("step4", "holds"), wf("step4", "jumps"), wf("step4", "often"), wf("step4", "thats"), wf("step4", "million"),
  wf("save", "interview"), wf("recap", "index"), wf("recap", "books"), wf("recap", "half"), wf("recap", "keeps"), wf("recap", "many"), wf("recap", "keys"), wf("recap", "page"), wf("recap", "index", 2),
  wf("edge", "case"), wf("edge", "what") - 4, wf("edge", "column"), wf("edge", "fix"),
  wf("cta", "explain"), wf("cta", "interview"), wf("cta", "more"), wf("cta", "more") + 34,
];
export const motionGaps = warnMotionGaps("DbIndex", [...cues.map((c) => c.f + 3), ...quietChanges, ...data.scenes.map((s) => s.startFrame)], data.durationInFrames, 60);

export const DbIndexVideo: React.FC<{ theme?: string }> = ({ theme }) => (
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

/** 1080x1920 cover: same wording as the hook (INTERVIEWER ASKED · How a database index works · 27 · STEPS TO FIND 1 ROW · in 100 million). */
export const DbIndexCover: React.FC<{ theme?: string }> = () => {
  applyTheme("cyan");
  const col = brand.color;
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: col.bg }}>
        <Background />
        <div style={{ position: "absolute", left: 70, right: 70, top: 280 }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, letterSpacing: 6, color: col.accent }}>INTERVIEWER ASKED:</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 118, letterSpacing: -4, color: col.text, lineHeight: 0.98, marginTop: 22 }}>
            How a database
            <br />
            <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: col.accent, fontSize: 140 }}>index works</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 720, height: 230, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${col.accent}`, padding: "24px 40px", boxSizing: "border-box", boxShadow: `0 0 40px ${alpha(col.accent, 0.35)}`, display: "flex", alignItems: "center", gap: 34 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 170, color: col.accent, letterSpacing: -6, lineHeight: 1, whiteSpace: "nowrap" }}>27</div>
          <div>
            <Mono size={28} color={col.muted} weight={700} spacing={3}>STEPS TO FIND 1 ROW</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 60, color: col.text, letterSpacing: -2, lineHeight: 1.1, whiteSpace: "nowrap" }}>in 100 million</div>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 1000, height: 420, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${alpha(col.accent, 0.45)}`, overflow: "hidden", padding: "28px 28px" }}>
          <Mono size={24} color={col.muted} weight={700} spacing={3}>SORTED KEYS</Mono>
          <div style={{ display: "flex", gap: 10, marginTop: 22, justifyContent: "center" }}>
            {[10, 20, 30, 40, 50, 60, 70, 80, 90, 100].map((k) => (
              <div key={k} style={{
                width: 78, height: 110, borderRadius: 16,
                background: k === 70 ? col.accent : alpha(col.accent, 0.14),
                color: k === 70 ? col.bg : col.text,
                border: `3px solid ${k === 70 ? col.accent : alpha(col.accent, 0.4)}`,
                display: "flex", alignItems: "center", justifyContent: "center",
                fontFamily: brand.font.mono, fontWeight: 800, fontSize: 28,
                boxShadow: k === 70 ? `0 0 24px ${alpha(col.accent, 0.55)}` : undefined,
                transform: k === 70 ? "scale(1.08)" : undefined,
              }}>{k}</div>
            ))}
          </div>
          <div style={{ marginTop: 28, display: "flex", gap: 14, alignItems: "center" }}>
            <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, color: col.bg, background: col.accent, borderRadius: 12, padding: "8px 16px" }}>FIND KEY 70</span>
            <Mono size={24} color={col.muted} weight={700}>≈ 27 steps · not 100 million reads</Mono>
          </div>
        </div>
      </AbsoluteFill>
    </FontsGate>
  );
};
