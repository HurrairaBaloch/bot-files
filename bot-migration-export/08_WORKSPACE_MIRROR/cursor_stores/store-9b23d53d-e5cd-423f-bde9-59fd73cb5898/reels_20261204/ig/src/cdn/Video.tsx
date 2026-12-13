import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame } from "remotion";
import { alpha, applyTheme, brand } from "../../brand";
import { FontsGate } from "../../fonts";
import { Background, Mono, card } from "../../ui";
import { prog } from "../../lib";
import { Cue } from "../../shared/VideoShell";
import { ReelShell, sfx, warnMotionGaps } from "../../shared/ReelUpgrades";
import { Cta, Edge, Hook, Intro, Recap, Save, Steps, TripMap } from "./scenes/Scenes";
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
  sfx(wf("hook", "cdn"), "pop"),
  sfx(wf("hook", "12000km"), "tick"),
  sfx(wf("hook", "20km"), "chime"),
  sfx(wf("problem", "12000km"), "pop", 0.4),
  sfx(wf("problem", "light"), "whoosh", 0.3),
  sfx(wf("problem", "200000km"), "tick"),
  sfx(wf("problem", "round"), "pop", 0.4),
  sfx(wf("problem", "120milliseconds") - 4, "tick"),
  sfx(wf("problem", "3roundtrips"), "tick", 0.4),
  sfx(wf("problem", "3roundtrips") + 10, "tick", 0.4),
  sfx(wf("problem", "3roundtrips") + 20, "tick", 0.4),
  sfx(wf("problem", "360milliseconds"), "buzz"),
  sfx(wf("problem", "see") - 4, "buzz", 0.3),
  sfx(sceneOf("question").startFrame - 8, "whoosh"),
  sfx(wf("question", "cut"), "pop"),
  sfx(wf("question", "lets"), "click"),
  sfx(wf("step1", "step") + 2, "pop"),
  sfx(wf("step1", "library"), "pop", 0.4),
  sfx(wf("step1", "branch"), "tick"),
  sfx(wf("step1", "cdn"), "chime", 0.45),
  sfx(wf("step1", "copies", 1) - 16, "whoosh", 0.35),
  sfx(wf("step1", "edge"), "pop"),
  sfx(wf("step1", "cities"), "tick"),
  sfx(wf("step2", "step") - 8, "whoosh"),
  sfx(wf("step2", "type"), "click"),
  sfx(wf("step2", "nearest"), "pop"),
  sfx(wf("step2", "20km"), "chime", 0.45),
  sfx(wf("step2", "12000km"), "buzz", 0.3),
  sfx(wf("step2", "1millisecond"), "chime"),
  sfx(wf("step3", "step") - 8, "whoosh"),
  sfx(wf("step3", "checks") - 8, "whoosh", 0.25),
  sfx(wf("step3", "do"), "click"),
  sfx(wf("step3", "hit"), "chime"),
  sfx(wf("step3", "sends"), "tick", 0.4),
  sfx(wf("step3", "not"), "whoosh", 0.25),
  sfx(wf("step3", "miss"), "buzz"),
  sfx(wf("step3", "gets"), "whoosh", 0.3),
  sfx(wf("step3", "once"), "tick"),
  sfx(wf("step3", "keeps"), "pop"),
  sfx(wf("step3", "next"), "click"),
  sfx(wf("step3", "hit", 1), "chime", 0.45),
  sfx(wf("twist", "but") - 8, "whoosh"),
  sfx(wf("twist", "changes"), "click"),
  sfx(wf("twist", "old"), "buzz", 0.35),
  sfx(wf("twist", "old", 1), "buzz"),
  sfx(wf("step4", "step") - 8, "whoosh"),
  sfx(wf("step4", "expiry"), "pop"),
  sfx(wf("step4", "1hour"), "tick"),
  sfx(wf("step4", "ttl"), "pop", 0.4),
  sfx(wf("step4", "after"), "buzz", 0.3),
  sfx(wf("step4", "checks"), "whoosh", 0.3),
  sfx(wf("step4", "again"), "chime", 0.45),
  sfx(wf("step4", "purge"), "click"),
  sfx(wf("step4", "deletes"), "tick", 0.4),
  sfx(wf("step4", "everywhere"), "pop", 0.4),
  sfx(wf("step4", "12000km"), "pop"),
  sfx(wf("step4", "20km"), "chime"),
  sfx(wf("save", "save"), "pop"),
  sfx(sceneOf("recap").startFrame + 2, "pop"),
  sfx(wf("recap", "nearest") - 4, "tick", 0.35),
  sfx(wf("recap", "hit") - 4, "tick", 0.35),
  sfx(wf("recap", "expire") - 4, "tick", 0.35),
  sfx(wf("recap", "four") - 4, "chime"),
  sfx(sceneOf("edge").startFrame + 8, "pop"),
  sfx(wf("edge", "bank"), "click"),
  sfx(wf("edge", "bank") + 6, "buzz", 0.35),
  sfx(wf("edge", "comment"), "pop"),
  sfx(wf("cta", "comment") + 2, "click"),
  sfx(wf("cta", "follow"), "chime"),
];

export const quietChanges: number[] = [
  20, 40, 60, 80, wf("hook", "turns"), wf("hook", "into"),
  wf("problem", "website"), wf("problem", "server"), wf("problem", "away"), wf("problem", "fiber"), wf("problem", "moves"), wf("problem", "second"),
  wf("problem", "there"), wf("problem", "takes"), wf("problem", "secure"), wf("problem", "needs"), wf("problem", "thats"), wf("problem", "anything"),
  wf("question", "how"), wf("question", "wait"), wf("question", "build"),
  wf("step1", "think"), wf("step1", "main"), wf("step1", "far"), wf("step1", "town"), wf("step1", "popular"), wf("step1", "websites"), wf("step1", "keeps"), wf("step1", "files"), wf("step1", "servers"),
  wf("step2", "address"), wf("step2", "sends"), wf("step2", "server"), wf("step2", "now"), wf("step2", "trip"), wf("step2", "not"), wf("step2", "light"), wf("step2", "under"),
  wf("step3", "edge"), wf("step3", "have"), wf("step3", "file"), wf("step3", "yes"), wf("step3", "copy"), wf("step3", "away"), wf("step3", "thats"), wf("step3", "main"), wf("step3", "copy", 1), wf("step3", "person"), wf("step3", "nearby"),
  wf("twist", "wait"), wf("twist", "what"), wf("twist", "file"), wf("twist", "edge"), wf("twist", "still"), wf("twist", "users"), wf("twist", "page"),
  wf("step4", "every"), wf("step4", "gets"), wf("step4", "time"), wf("step4", "called"), wf("step4", "live"), wf("step4", "main"), wf("step4", "urgent"), wf("step4", "site"), wf("step4", "which"), wf("step4", "old"), wf("step4", "thats"), wf("step4", "cdn"), wf("step4", "trip"),
  wf("save", "interview"), wf("recap", "cdn"), wf("recap", "keeps"), wf("recap", "you"), wf("recap", "sends"), wf("recap", "edge"), wf("recap", "serves"), wf("recap", "fetches"), wf("recap", "miss"), wf("recap", "lets"), wf("recap", "steps"), wf("recap", "cdn", 1),
  wf("edge", "case"), wf("edge", "what") - 4, wf("edge", "page"), wf("edge", "own"), wf("edge", "balance"), wf("edge", "handle"),
  wf("cta", "explain"), wf("cta", "interview"), wf("cta", "below"), wf("cta", "more"), wf("cta", "more") + 34,
];
export const motionGaps = warnMotionGaps("Cdn", [...cues.map((c) => c.f + 3), ...quietChanges, ...data.scenes.map((s) => s.startFrame)], data.durationInFrames, 60);

export const CdnVideo: React.FC<{ theme?: string }> = ({ theme }) => (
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

/** 1080x1920 cover: same wording as the hook frame (How a CDN works · 12,000 km · TRIP, TURNED INTO · 20 km). */
export const CdnCover: React.FC<{ theme?: string }> = () => {
  applyTheme("orange");
  const col = brand.color;
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: col.bg }}>
        <Background />
        <div style={{ position: "absolute", left: 70, right: 70, top: 280 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 140, letterSpacing: -5, color: col.text, lineHeight: 0.98 }}>
            How a CDN
            <br />
            <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: col.accent, fontSize: 170 }}>works</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 680, height: 230, borderRadius: 36, background: brand.t.cardTop, border: `3px solid ${col.accent}`, padding: "24px 40px", boxSizing: "border-box", boxShadow: `0 0 40px ${alpha(col.accent, 0.35)}`, display: "flex", alignItems: "center", gap: 30 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 124, color: col.accent, letterSpacing: -5, lineHeight: 1, whiteSpace: "nowrap" }}>12,000 km</div>
          <div>
            <Mono size={24} color={col.muted} weight={700} spacing={3}>TRIP, TURNED INTO</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 72, color: col.text, letterSpacing: -2, lineHeight: 1.05, whiteSpace: "nowrap" }}>20 km</div>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 950, height: 620, ...card(0.25), overflow: "hidden" }}>
          <div style={{ position: "absolute", left: 30, right: 30, top: 22, display: "flex", justifyContent: "space-between", alignItems: "center", zIndex: 2 }}>
            <Mono size={24} color={col.muted} weight={700} spacing={3}>YOUR PAGE · LIVE</Mono>
            <Chip text="WITH A CDN" p={1} solid size={24} />
          </div>
          <div style={{ position: "absolute", left: -5, top: 40, width: 960, height: 560 }}>
            <TripMap f={30} land20={1} still />
          </div>
        </div>
      </AbsoluteFill>
    </FontsGate>
  );
};
