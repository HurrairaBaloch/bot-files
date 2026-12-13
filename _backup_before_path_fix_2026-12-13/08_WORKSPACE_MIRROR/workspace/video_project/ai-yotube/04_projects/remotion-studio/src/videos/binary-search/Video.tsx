import React from "react";
import { AbsoluteFill } from "remotion";
import { applyTheme, brand } from "../../brand";
import { FontsGate } from "../../fonts";
import { Background } from "../../ui";
import { CleanSeq } from "../../shared/Kit";
import { Cue, VideoShell } from "../../shared/VideoShell";
import { Bug, Cta, Fix, Halve, Hook, MathScene, Problem, Real, Recap, Sorted, Trick, Twist } from "./scenes/Scenes";
import { data, wf } from "./timeline";

const cues: Cue[] = [
  { f: wf("hook", "binary"), s: "tick", v: 0.5 },
  { f: wf("hook", "30") - 2, s: "pop" },
  { f: wf("problem", "check") - 2, s: "tick", v: 0.45 },
  { f: wf("problem", "arab") - 4, s: "buzz", v: 0.5 },
  { f: wf("sorted", "sorted") - 4, s: "whoosh", v: 0.35 },
  { f: wf("sorted", "trick") - 4, s: "chime", v: 0.5 },
  { f: wf("trick", "beech") - 4, s: "pop", v: 0.55 },
  { f: wf("trick", "baad") - 4, s: "tick" },
  { f: wf("trick", "gayab") - 4, s: "whoosh", v: 0.4 },
  { f: wf("halve", "50") - 4, s: "tick" },
  { f: wf("halve", "25") - 4, s: "tick" },
  { f: wf("halve", "naam") - 4, s: "chime", v: 0.6 },
  { f: wf("math", "arab") - 4, s: "pop", v: 0.6 },
  { f: wf("math", "step") - 4, s: "chime", v: 0.5 },
  { f: wf("twist", "twist") - 2, s: "pop", v: 0.7 },
  { f: wf("twist", "bug") - 4, s: "buzz", v: 0.55 },
  { f: wf("bug", "21") - 4, s: "tick", v: 0.5 },
  { f: wf("bug", "negative") - 4, s: "buzz", v: 0.6 },
  { f: wf("fix", "fix") - 2, s: "pop", v: 0.6 },
  { f: wf("fix", "jata") - 4, s: "chime", v: 0.6 },
  { f: wf("real", "bisect") - 4, s: "tick", v: 0.5 },
  { f: wf("real", "10") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "sorted") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "beech") - 4, s: "pop", v: 0.7 },
  { f: wf("recap", "aadha") - 6, s: "pop", v: 0.7 },
  { f: wf("recap", "30") - 8, s: "chime", v: 0.6 },
  { f: wf("cta", "comment") - 4, s: "pop" },
  { f: wf("cta", "follow") - 2, s: "chime", v: 0.7 },
];

export const BinarySearchVideo: React.FC<{ theme?: string }> = ({ theme }) => (
  <VideoShell data={data as never} theme={theme} cues={cues}>
    <CleanSeq data={data as never} id="hook"><Hook /></CleanSeq>
    <CleanSeq data={data as never} id="problem"><Problem /></CleanSeq>
    <CleanSeq data={data as never} id="sorted"><Sorted /></CleanSeq>
    <CleanSeq data={data as never} id="trick"><Trick /></CleanSeq>
    <CleanSeq data={data as never} id="halve"><Halve /></CleanSeq>
    <CleanSeq data={data as never} id="math"><MathScene /></CleanSeq>
    <CleanSeq data={data as never} id="twist"><Twist /></CleanSeq>
    <CleanSeq data={data as never} id="bug"><Bug /></CleanSeq>
    <CleanSeq data={data as never} id="fix"><Fix /></CleanSeq>
    <CleanSeq data={data as never} id="real"><Real /></CleanSeq>
    <CleanSeq data={data as never} id="recap"><Recap /></CleanSeq>
    <CleanSeq data={data as never} id="cta"><Cta /></CleanSeq>
  </VideoShell>
);

/** Static cover (1080x1920): same look, big readable title + the hook result. No captions/top bar. */
export const BinarySearchCover: React.FC<{ theme?: string }> = () => {
  applyTheme("magenta");
  const c = brand.color;
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: c.bg }}>
        <Background />
        <div style={{ position: "absolute", left: 70, right: 70, top: 300 }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, letterSpacing: 6, color: c.accent }}>BINARY SEARCH</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 132, letterSpacing: -5, color: c.text, lineHeight: 0.98, marginTop: 24 }}>
            1 arab mein
            <br />
            <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 150 }}>30 steps</span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 860, height: 420, borderRadius: 36, background: brand.t.cardTop, border: `1.5px solid ${brand.t.cardBorder}`, padding: "40px 44px", boxSizing: "border-box", display: "flex", flexDirection: "column", justifyContent: "space-between" }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 30, letterSpacing: 4, color: c.muted }}>1,000,000,000 NAMES</div>
          <div style={{ position: "relative", height: 80, borderRadius: 14, background: "rgba(255,255,255,0.06)" }}>
            <div style={{ position: "absolute", left: "60%", width: 10, top: 0, bottom: 0, borderRadius: 6, background: c.accent, boxShadow: `0 0 30px ${c.accent}` }} />
          </div>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 64, color: c.accent }}>1 naam · 30 steps</div>
        </div>
        <div style={{ position: "absolute", left: 70, right: 70, top: 1340, fontFamily: brand.font.sans, fontWeight: 800, fontSize: 54, color: c.text, letterSpacing: -1 }}>
          Aur Java ka <span style={{ color: c.accent }}>9 saal</span> purana bug
        </div>
      </AbsoluteFill>
    </FontsGate>
  );
};
