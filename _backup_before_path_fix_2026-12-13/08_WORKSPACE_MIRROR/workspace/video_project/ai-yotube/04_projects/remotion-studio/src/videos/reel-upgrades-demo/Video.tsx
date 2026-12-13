/**
 * PROOF ONLY (2026-11-27): exercises every ReelUpgrades piece on top of the posted JPEG Reel's timing data
 * (read-only). Not a Reel to post. Composition id: ReelUpgradesDemo (registered in Root.tsx).
 */
import React from "react";
import { AbsoluteFill, Sequence } from "remotion";
import { applyTheme } from "../../brand";
import { Background } from "../../ui";
import { FontsGate } from "../../fonts";
import { Badge, CleanSeq } from "../../shared/Kit";
import { ANALOGY_ICONS, AnalogyPreset, AnalogyCard, Camera, CliffhangerCard, Drift, HookStage, ReelShell, SaveForInterview, sfx, warnMotionGaps } from "../../shared/ReelUpgrades";
import { Cue } from "../../shared/VideoShell";
import { card, Mono, SceneTitle } from "../../ui";
import { brand } from "../../brand";
import { data, sceneOf, wf } from "../jpeg/timeline";

const s = (id: string) => sceneOf(id).startFrame;

const cues: Cue[] = [
  sfx(wf("hook", "10"), "chime"),
  sfx(s("problem") + 10, "pop"),
  sfx(wf("problem", "pixels"), "pop"),
  sfx(wf("problem", "36"), "buzz"),
  sfx(wf("blocks", "cut"), "whoosh"),
  sfx(wf("patterns", "recipe"), "whoosh"),
  sfx(wf("twist", "nothing"), "buzz"),
  sfx(wf("zero", "zero"), "chime"),
  sfx(wf("recap", "color"), "pop"),
  sfx(wf("cta", "comment"), "click"),
];
warnMotionGaps("ReelUpgradesDemo", cues.map((c) => c.f), data.durationInFrames);

const Station: React.FC<{ x: number; y: number; n: string; title: string; sub: string }> = ({ x, y, n, title, sub }) => (
  <div style={{ position: "absolute", left: x - 440, top: y - 260, width: 880, height: 520, ...card(0.4), padding: 40, boxSizing: "border-box" }}>
    <Badge text={`STEP ${n}`} solid />
    <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 80, color: brand.color.text, marginTop: 30, letterSpacing: -2 }}>{title}</div>
    <Mono size={30}>{sub}</Mono>
  </div>
);

export const ReelUpgradesDemo: React.FC<{ theme?: string }> = ({ theme }) => (
  <ReelShell data={data} theme={theme} cues={cues}>
    <CleanSeq data={data} id="hook">
      <HookStage title="How JPEG" number="10×" label="SMALLER PHOTO" sub="36 MB → 3.6 MB" numberAt={wf("hook", "10")} />
    </CleanSeq>
    <CleanSeq data={data} id="problem" to="question">
      <SceneTitle kicker="01 / STEP ONE" title="Keep what" accent="matters" />
      <AnalogyCard preset="cook" count={1} real="A *chef* keeps the taste, skips the garnish" tech="*JPEG* keeps what eyes see" at={10} techAt={60} />
    </CleanSeq>
    <CleanSeq data={data} id="color" to="patterns">
      <SceneTitle kicker="02 / ONE BOARD" title="Pan, don't" accent="cut" />
      <Camera
        keys={[
          { at: 0, x: 540, y: 300 },
          { at: wf("blocks", "cut") - s("color") - 6, x: 540, y: 900, zoom: 1.05 },
          { at: wf("patterns", "recipe") - s("color") - 6, x: 540, y: 1500, zoom: 1 },
        ]}
      >
        <Station x={540} y={300} n="1" title="Color" sub="brightness vs color" />
        <Station x={540} y={900} n="2" title="8×8 blocks" sub="64 pixels each" />
        <Station x={540} y={1500} n="3" title="Patterns" sub="the DCT" />
      </Camera>
    </CleanSeq>
    <CleanSeq data={data} id="twist" to="zero">
      <SceneTitle kicker="03 / DRIFT" title="Never" accent="still" />
      <div style={{ position: "absolute", left: 60, right: 60, top: 600 }}>
        <Drift amp={8}><div style={{ ...card(0.3), padding: 60, fontFamily: brand.font.sans, fontWeight: 800, fontSize: 90, color: brand.color.text }}>Held board</div></Drift>
      </div>
    </CleanSeq>
    <CleanSeq data={data} id="recap">
      <SaveForInterview at={20} />
    </CleanSeq>
    <CleanSeq data={data} id="cta">
      <Sequence from={0} layout="none">
        <CliffhangerCard question="What if the photo is *already* a JPEG and you save it *again*?" at={8} promptAt={70} />
      </Sequence>
    </CleanSeq>
  </ReelShell>
);

/** Every analogy preset on one frame, to pick one quickly: npx remotion still src/index.ts AnalogyGallery x.png --frame=59 */
export const AnalogyGallery: React.FC<{ theme?: string }> = ({ theme }) => {
  applyTheme(theme ?? "mint");
  const keys = Object.keys(ANALOGY_ICONS) as AnalogyPreset[];
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: brand.color.bg }}>
        <Background />
        <div style={{ position: "absolute", left: 60, right: 60, top: 120, display: "flex", flexWrap: "wrap", gap: 20 }}>
          {keys.map((k) => (
            <div key={k} style={{ width: 300, height: 300, ...card(0.2), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 10 }}>
              <svg width={190} height={190} viewBox="0 0 24 24" fill="none" stroke={brand.color.accent} strokeWidth={1.5} strokeLinecap="round" strokeLinejoin="round">
                {ANALOGY_ICONS[k].map((d, j) => <path key={j} d={d} />)}
              </svg>
              <Mono size={26} color={brand.color.text}>{k}</Mono>
            </div>
          ))}
        </div>
      </AbsoluteFill>
    </FontsGate>
  );
};
