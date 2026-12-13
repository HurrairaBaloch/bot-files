import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { fmt, lerp, pop, prog } from "../../../lib";
import { Mono, card } from "../../../ui";
import { CtaScene, Headline } from "../../../shared/Kit";
import { AnalogyCard, Camera, CliffhangerCard, PushIn, SaveForInterview } from "../../../shared/ReelUpgrades";
import { InterviewSayThis, StampSlam } from "../../../shared/styles";
import { Chip, I, Node, RedTag, Svg } from "../Parts";
import { sceneOf, wf } from "../timeline";

const c = brand.color;
const m1 = (x: number) => Math.min(1, x);
const ROW = { s1: 445, s2: 1345, s3: 2245, tw: 3145, s4: 4045 };
type WFn = (sc: string, word: string, n?: number) => number;
type BP = { f: number; w: WFn };

const KEYS = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160];
const TARGET = 70;
const HALVES = [100_000_000, 50_000_000, 25_000_000, 12_500_000, 6_250_000, 3_125_000, 1_562_500, 781_250];

/* -------------------------------------------------------------- hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const t100 = wf("hook", "100");
  const t27 = wf("hook", "27");
  const land27 = f < t27 ? 0 : Math.max(0, 1 - Math.abs(f - t27 - 6) / 16);
  const land100 = f < t100 ? 0 : Math.max(0, 1 - Math.abs(f - t100 - 6) / 16);
  const mid = Math.floor(((f / 18) % 8));
  const lo = [0, 0, 4, 4, 4, 6, 6, 6][mid];
  const hi = [15, 7, 15, 11, 7, 11, 9, 7][mid];
  const midI = Math.floor((lo + hi) / 2);
  const bump = 0.07 * Math.max(0, 1 - Math.abs(f - t27 - 3) / 10);
  const caret = Math.floor(f / 8) % 2 === 0;
  const sweep = ((f + 12) % 75) / 75;
  return (
    <PushIn from={1.06} to={1} start={-12} dur={66}>
      <div style={{ position: "absolute", left: 60, right: 60, top: 248 }}>
        <div style={{ display: "inline-flex", alignItems: "center", gap: 10, padding: "6px 14px", borderRadius: 10, background: "rgba(0,0,0,0.6)", border: `1.5px solid ${alpha(c.accent, 0.6)}` }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, letterSpacing: 4, color: c.accent }}>INTERVIEWER ASKED:</span>
          <span style={{ width: 4, height: 26, background: caret ? c.accent : "transparent" }} />
        </div>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 72, letterSpacing: -2, color: c.text, lineHeight: 0.98, marginTop: 12 }}>
          How a database<br />
          <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 84, letterSpacing: -1 }}>index works</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 500, height: 190, ...card(0.55), display: "flex", alignItems: "center", gap: 30, padding: "0 34px", boxSizing: "border-box", overflow: "hidden" }}>
        <div style={{ position: "absolute", top: 0, bottom: 0, width: 160, left: lerp(-200, 1000, sweep), background: `linear-gradient(90deg, transparent, ${alpha(c.accent, 0.12)}, transparent)`, transform: "skewX(-18deg)" }} />
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 130, letterSpacing: -6, color: c.accent, lineHeight: 1, transform: `scale(${1 + bump})`, transformOrigin: "left center", whiteSpace: "nowrap" }}>27</div>
        <div>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, letterSpacing: 3, color: c.muted }}>STEPS TO FIND 1 ROW</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 52, color: c.text, letterSpacing: -2, lineHeight: 1.1, whiteSpace: "nowrap" }}>in 100 million</div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 500, height: 190, borderRadius: 26, pointerEvents: "none", border: `3px solid ${alpha(c.accent, 0.9 * land27)}`, boxShadow: `0 0 ${50 * land27}px ${alpha(c.accent, 0.55 * land27)}, inset 0 0 ${40 * land27}px ${alpha(c.accent, 0.25 * land27)}` }} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 720, height: 500, ...card(0.25), overflow: "hidden", padding: "28px 30px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={24} color={c.muted} weight={700} spacing={3}>SORTED KEYS · ALREADY MOVING</Mono>
          <Chip text="100 MILLION ROWS" p={Math.max(0.45, land100)} solid={land100 > 0.4} size={24} />
        </div>
        <div style={{ display: "flex", gap: 6, marginTop: 22, justifyContent: "center" }}>
          {KEYS.map((k, i) => {
            const live = i >= lo && i <= hi;
            const isMid = i === midI;
            const hit = k === TARGET && mid === 7;
            return (
              <div key={k} style={{
                width: 44, height: 78, borderRadius: 10, display: "flex", alignItems: "center", justifyContent: "center",
                fontFamily: brand.font.mono, fontWeight: 700, fontSize: 20,
                color: hit || isMid ? c.bg : live ? c.text : c.muted,
                background: hit ? c.accent : isMid ? c.accent : live ? alpha(c.accent, 0.16) : ink(0.06),
                border: `2px solid ${hit || isMid ? c.accent : live ? alpha(c.accent, 0.45) : ink(0.12)}`,
                opacity: live ? 1 : 0.35, transform: `scale(${isMid || hit ? 1.08 : 1})`,
                boxShadow: isMid || hit ? `0 0 18px ${alpha(c.accent, 0.55)}` : undefined,
              }}>{k}</div>
            );
          })}
        </div>
        <div style={{ marginTop: 36, display: "flex", gap: 14, alignItems: "center" }}>
          <Chip text="FIND KEY 70" p={0.7 + 0.3 * Math.sin(f / 8)} size={26} />
          <Mono size={24} color={c.muted} weight={700} spacing={2}>each step drops half the keys</Mono>
        </div>
        <div style={{ marginTop: 16, height: 16, borderRadius: 8, background: ink(0.1), overflow: "hidden", position: "relative" }}>
          <div style={{ position: "absolute", left: `${(lo / 16) * 100}%`, width: `${((hi - lo + 1) / 16) * 100}%`, top: 0, bottom: 0, background: c.accent, borderRadius: 8, boxShadow: `0 0 12px ${alpha(c.accent, 0.6)}` }} />
        </div>
        <div style={{ marginTop: 14, opacity: Math.max(0.45, m1(pop(f, t27 - 2, 200, 13))) }}>
          <Chip text="≈ 27 STEPS · NOT 100 MILLION READS" p={Math.max(0.5, pop(f, t27 - 2, 200, 13))} solid={f >= t27} size={24} />
        </div>
      </div>
    </PushIn>
  );
};

/* ------------------------------------------------------------- intro */
export const Intro: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("problem").startFrame;
  const t = (sc: string, word: string, n = 0) => wf(sc, word, n) - s0;
  const qS = sceneOf("question").startFrame - s0;
  const tScan = t("problem", "one", 1);
  const tSlow = t("problem", "slow");
  const tIdx = t("question", "index");
  const t27 = t("question", "27");
  const h1 = Math.min(prog(f, 0, 8), 1 - prog(f, qS - 5, 4));
  const h2 = prog(f, qS - 1, 6);
  const ghost = prog(f, 0, 10);
  // rows-checked starts at a real mid-scan value, never 0
  const checked = 8_240_000 + Math.min(1_600_000, Math.floor(f * 2200));
  return (
    <>
      <Headline kicker="THE PROBLEM" title="Scan every" accent="row?" p={h1} />
      <Headline kicker="THE PUZZLE" title="About 27" accent="steps?" p={h2} />
      <Camera keys={[{ at: 0, x: 540, y: 445 }, { at: t("problem", "slow") - 8, x: 540, y: 435, zoom: 1.02 }, { at: qS - 8, x: 540, y: 1345 }]}>
        <div style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 890 }}>
          <div style={{ position: "absolute", left: 60, top: 40, width: 960, height: 780, ...card(0.2), overflow: "hidden", opacity: Math.max(0.5, ghost) }}>
            <div style={{ padding: "24px 30px", display: "flex", justifyContent: "space-between", alignItems: "center" }}>
              <Mono size={24} color={c.muted} weight={700} spacing={3}>TABLE · USERS</Mono>
              <Chip text="100,000,000 ROWS" p={1} size={24} />
            </div>
            {Array.from({ length: 8 }).map((_, i) => {
              const y = 100 + ((i * 62 + f * 1.6) % (8 * 62));
              const on = f >= tScan && i === Math.floor((f / 6) % 8);
              return (
                <div key={i} style={{ position: "absolute", left: 30, right: 30, top: y, height: 52, borderRadius: 10, background: on ? alpha(c.red, 0.22) : ink(0.06), border: `2px solid ${on ? c.red : ink(0.1)}`, display: "flex", alignItems: "center", padding: "0 20px", gap: 24, opacity: y > 90 && y < 700 ? 1 : 0 }}>
                  <Mono size={22} color={on ? c.red : c.muted} weight={700}>id {10200 + i * 17}</Mono>
                  <span style={{ fontFamily: brand.font.sans, fontWeight: 700, fontSize: 28, color: c.text }}>user_{1400 + i}…</span>
                  <Mono size={20} color={c.muted} style={{ marginLeft: "auto" }}>{on ? "CHECKING…" : "unread"}</Mono>
                </div>
              );
            })}
            <div style={{ position: "absolute", left: 30, right: 30, bottom: 24, display: "flex", gap: 12, alignItems: "center" }}>
              <Chip text={`CHECKED ${fmt(checked)}`} p={1} size={24} />
              <RedTag text="ONE BY ONE · TOO SLOW" p={Math.max(0.35, pop(f, tSlow - 3, 200, 12))} size={22} />
            </div>
          </div>
        </div>
        <div style={{ position: "absolute", left: 0, top: 900, width: 1080, height: 890 }}>
          <div style={{ position: "absolute", left: 60, top: 40, width: 960, height: 780, ...card(0.25), padding: "36px 40px", boxSizing: "border-box" }}>
            <Mono size={24} color={c.accent} weight={700} spacing={3}>THE PUZZLE</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: c.text, letterSpacing: -2, lineHeight: 1.1, marginTop: 16 }}>
              How does an <span style={{ color: c.accent, fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400 }}>index</span> do this?
            </div>
            <div style={{ display: "flex", gap: 20, marginTop: 40 }}>
              {[
                { n: "01", t: "BOOK INDEX", on: tIdx },
                { n: "02", t: "CUT IN HALF", on: t27 - 20 },
                { n: "03", t: "POINT TO ROW", on: t27 - 10 },
                { n: "04", t: "B-TREE PAGES", on: t27 },
              ].map((it, k) => {
                const p = pop(f, it.on - 2, 200, 13);
                return (
                  <div key={it.n} style={{ flex: 1, height: 220, ...card(0.2 * m1(p)), padding: 20, boxSizing: "border-box", opacity: Math.max(0.4, m1(p)), transform: `translateY(${(1 - m1(p)) * 18}px)` }}>
                    <Mono size={22} color={c.accent} weight={700}>{it.n}</Mono>
                    <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 32, color: c.text, letterSpacing: -1, marginTop: 16, lineHeight: 1.15 }}>{it.t}</div>
                  </div>
                );
              })}
            </div>
            <div style={{ marginTop: 36 }}>
              <Chip text="ABOUT 27 STEPS" p={Math.max(0.4, pop(f, t27 - 2, 200, 12))} solid={f >= t27} size={28} />
            </div>
          </div>
        </div>
      </Camera>
    </>
  );
};

/* ------------------------------------------------------------- steps */
export const Steps: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("step1").startFrame;
  const S = (id: string) => sceneOf(id).startFrame - s0;
  const w = (sc: string, word: string, n = 0) => wf(sc, word, n) - s0;
  const cam = (sc: string, word: string) => w(sc, word) - 8;
  const keys = [
    { at: 0, x: 540, y: ROW.s1 },
    { at: w("step1", "jump") - 6, x: 540, y: ROW.s1 + 8, zoom: 1.02 },
    { at: w("step1", "page", 1) - 4, x: 540, y: ROW.s1 - 6, zoom: 1.03 },
    { at: w("step1", "database") - 4, x: 540, y: ROW.s1 + 6, zoom: 1.02 },
    { at: cam("step2", "step"), x: 540, y: ROW.s2 },
    { at: w("step2", "middle") - 6, x: 540, y: ROW.s2 - 8, zoom: 1.03 },
    { at: cam("step3", "step"), x: 540, y: ROW.s3 },
    { at: w("step3", "27") - 6, x: 540, y: ROW.s3, zoom: 1.02 },
    { at: cam("twist", "but"), x: 540, y: ROW.tw },
    { at: w("twist", "disk") - 6, x: 540, y: ROW.tw - 8, zoom: 1.03 },
    { at: cam("step4", "step"), x: 540, y: ROW.s4 },
    { at: w("step4", "3") - 6, x: 540, y: ROW.s4, zoom: 1.02 },
  ];
  const vis = (from: number, to: number) => Math.min(prog(f, from - 1, 6), 1 - prog(f, to - 5, 4));
  const H = [vis(-6, S("step2")), vis(S("step2"), S("step3")), vis(S("step3"), S("twist")), vis(S("twist"), S("step4")), prog(f, S("step4") - 1, 6)];
  return (
    <>
      <Headline kicker="STEP 1" title="Use a" accent="book's index" p={H[0]} />
      <Headline kicker="STEP 2" title="Keep keys" accent="sorted" p={H[1]} />
      <Headline kicker="STEP 3" title="Cut the work in" accent="half" p={H[2]} />
      <Headline kicker="THE CATCH" title="27 disk reads are" accent="still slow" p={H[3]} />
      <Headline kicker="STEP 4" title="Pack keys in a" accent="B-tree" p={H[4]} />
      <Camera keys={keys}>
        <Step1 f={f} w={w} />
        <Step2 f={f} w={w} />
        <Step3 f={f} w={w} />
        <Twist f={f} w={w} />
        <Step4 f={f} w={w} />
      </Camera>
      <StampSlam text="FOUND ✓" at={w("step4", "row") - 2} rotate={-7} top={1205} />
    </>
  );
};

const Step1: React.FC<BP> = ({ f, w }) => {
  const at = w("step1", "step") + 2;
  const tPage = w("step1", "page");
  const tJump = w("step1", "jump");
  const tRows = w("step1", "rows");
  const ghost = prog(f, 0, 10);
  const jump = pop(f, tJump - 3, 200, 13);
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s1 - 445, width: 1080, height: 890 }}>
      <AnalogyCard preset="phonebook" label="REAL-LIFE ANALOGY: BOOK INDEX" real="Open a *book's index*, then jump to the page" tech="A *database index* does the same for rows" at={Math.min(at, 0)} techAt={tRows - 8} top={20} />
      <div style={{ position: "absolute", left: 60, top: 430, width: 960, height: 420, display: "flex", gap: 20, opacity: Math.max(0.45 * ghost, 1) }}>
        <div style={{ flex: 1, ...card(0.15), padding: 24, boxSizing: "border-box", opacity: f >= tPage ? 0.55 : 1 }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>READ EVERY PAGE</Mono>
          {Array.from({ length: 6 }).map((_, i) => (
            <div key={i} style={{ height: 36, marginTop: 10, borderRadius: 8, background: ink(0.08), display: "flex", alignItems: "center", padding: "0 12px" }}>
              <Mono size={20} color={c.muted}>page {i + 1} · ……</Mono>
            </div>
          ))}
          <div style={{ marginTop: 14 }}><RedTag text="TOO SLOW" p={pop(f, tPage - 2, 200, 12)} size={20} /></div>
        </div>
        <div style={{ flex: 1, ...card(0.2 + 0.35 * m1(jump)), padding: 24, boxSizing: "border-box", transform: `scale(${lerp(0.97, 1, m1(jump))})` }}>
          <Mono size={22} color={c.accent} weight={700} spacing={2}>INDEX → JUMP</Mono>
          <div style={{ marginTop: 16, display: "flex", flexDirection: "column", gap: 10 }}>
            {["database …… 12", "index ………… 47", "row …………… 81"].map((line, i) => (
              <div key={line} style={{ ...card(i === 1 ? 0.4 * m1(jump) : 0.08), padding: "12px 16px", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, color: i === 1 && jump > 0.4 ? c.accent : c.text }}>
                {line}
              </div>
            ))}
          </div>
          <div style={{ marginTop: 18, display: "flex", alignItems: "center", gap: 12, opacity: m1(jump) }}>
            <Svg d={I.pointer} col={c.accent} size={40} />
            <Chip text="JUMP TO PAGE 47" p={jump} solid size={24} />
          </div>
        </div>
      </div>
    </div>
  );
};

const Step2: React.FC<BP> = ({ f, w }) => {
  const tSorted = w("step2", "sorted");
  const tMid = w("step2", "middle");
  const tRight = w("step2", "right");
  const tLeft = w("step2", "left");
  const tHalf = w("step2", "half", 1);
  const ghost = prog(f, w("step2", "step") - 20, 12);
  const stage = f >= tLeft ? 2 : f >= tRight ? 1 : 0;
  const lo = stage === 0 ? 0 : stage === 1 ? 0 : 4;
  const hi = stage === 0 ? 15 : stage === 1 ? 7 : 6;
  const midNow = stage === 0 ? 7 : stage === 1 ? 3 : 5;
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s2 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 800, ...card(0.2), padding: "28px 30px", boxSizing: "border-box", opacity: Math.max(0.5, ghost) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Chip text="SORTED ORDER" p={Math.max(0.45, pop(f, tSorted - 2, 200, 12))} solid={f >= tSorted} size={26} />
          <Chip text="FIND 70" p={0.8} size={26} />
        </div>
        <div style={{ display: "flex", gap: 8, marginTop: 36, justifyContent: "center", flexWrap: "wrap" }}>
          {KEYS.map((k, i) => {
            const live = i >= lo && i <= hi;
            const isMid = i === midNow && f >= tMid;
            const dropped = !live && f >= tRight;
            const hit = k === TARGET && stage === 2;
            return (
              <div key={k} style={{
                width: 100, height: 90, borderRadius: 14, display: "flex", alignItems: "center", justifyContent: "center",
                fontFamily: brand.font.mono, fontWeight: 800, fontSize: 32,
                color: hit || isMid ? c.bg : dropped ? c.muted : c.text,
                background: hit ? c.accent : isMid ? c.accent : dropped ? ink(0.04) : alpha(c.accent, 0.14),
                border: `2px solid ${hit || isMid ? c.accent : dropped ? ink(0.1) : alpha(c.accent, 0.4)}`,
                opacity: dropped ? 0.28 : 1, transform: `scale(${isMid || hit ? 1.08 : 1})`,
                boxShadow: isMid || hit ? `0 0 20px ${alpha(c.accent, 0.5)}` : undefined,
              }}>{k}</div>
            );
          })}
        </div>
        <div style={{ marginTop: 36, display: "flex", gap: 12, flexWrap: "wrap" }}>
          <Chip text="LOOK IN THE MIDDLE" p={Math.max(0.35, pop(f, tMid - 2, 200, 12))} size={24} solid={f >= tMid} />
          <Chip text="DROP THE RIGHT HALF" p={pop(f, tRight - 2, 200, 12)} size={24} col={c.amber} />
          <Chip text="THEN DROP THE LEFT" p={pop(f, tLeft - 2, 200, 12)} size={24} col={c.amber} />
          <Chip text="EACH STEP CUTS THE WORK IN HALF" p={pop(f, tHalf - 2, 200, 12)} solid={f >= tHalf} size={24} />
        </div>
      </div>
    </div>
  );
};

const Step3: React.FC<BP> = ({ f, w }) => {
  const t100 = w("step3", "100");
  const tCut = w("step3", "cut");
  const bump100 = 0.06 * Math.max(0, 1 - Math.abs(f - t100 - 4) / 10);
  const t27 = w("step3", "27");
  const tOne = w("step3", "one");
  const tBin = w("step3", "binary");
  const tPts = w("step3", "points");
  const ghost = prog(f, w("step3", "step") - 20, 12);
  const steps = f < tCut ? 0 : Math.min(7, Math.floor((f - tCut) / 10) + 1);
  const done = f >= tOne || f >= t27 + 8;
  const remaining = done ? 1 : HALVES[Math.min(HALVES.length - 1, Math.max(0, steps))];
  // first real value is 100,000,000 from the start of the step (never a 0 or a dash)
  const showN = true;
  const stepN = done || f >= t27 ? 27 : f >= tCut ? Math.max(1, Math.min(26, steps)) : 0;
  const hiChip = done ? HALVES.length : Math.min(HALVES.length - 1, steps);
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s3 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 20, width: 960, height: 820, ...card(0.2), padding: "28px 32px", boxSizing: "border-box", opacity: Math.max(0.5, ghost) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline" }}>
          <Mono size={24} color={c.muted} weight={700} spacing={3}>KEYS LEFT</Mono>
          {stepN > 0 ? <Chip text={`STEP ${stepN} / 27`} p={1} size={24} solid={stepN === 27} /> : <Chip text="READY" p={0.6} size={24} />}
        </div>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 120, color: c.accent, letterSpacing: -5, lineHeight: 1, marginTop: 8, opacity: 1, transform: `scale(${1 + bump100})`, transformOrigin: "left center" }}>
          {showN ? fmt(remaining) : "—"}
        </div>
        <div style={{ display: "flex", gap: 8, marginTop: 10, flexWrap: "wrap" }}>
          {HALVES.map((n, i) => (
            <span key={n} style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 18, color: !done && i === hiChip ? c.bg : c.muted, background: !done && i === hiChip ? c.accent : ink(0.08), borderRadius: 8, padding: "4px 8px" }}>{n >= 1_000_000 ? `${n / 1_000_000}M` : fmt(n)}</span>
          ))}
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 18, color: done ? c.bg : c.muted, background: done ? c.accent : ink(0.08), borderRadius: 8, padding: "4px 8px" }}>… 1</span>
        </div>
        <div style={{ marginTop: 22, ...card(0.15), padding: "18px 22px", opacity: Math.max(0.55, pop(f, t27 - 12, 200, 13)) }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>CHECKABLE MATH</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: c.text, letterSpacing: -1, marginTop: 6 }}>
            log₂(100,000,000) ≈ 26.6 <span style={{ color: c.accent }}>→ 27 steps</span>
          </div>
          <Mono size={22} color={c.muted} style={{ marginTop: 4 }}>binary search · at most ceil(log₂ n) comparisons</Mono>
        </div>
        <div style={{ marginTop: 18, display: "flex", alignItems: "center", gap: 14, flexWrap: "nowrap", opacity: Math.max(0.5, m1(pop(f, tPts - 8, 200, 13))) }}>
          <Chip text="KEY 70" p={Math.max(0.5, pop(f, tBin - 2, 200, 12))} solid={f >= tBin} size={24} />
          <Svg d={I.pointer} col={c.accent} size={40} />
          <Chip text="ROW 70 · USERS" p={Math.max(0.5, pop(f, tPts - 8, 200, 12))} solid={f >= tPts} size={24} />
        </div>
      </div>
    </div>
  );
};

const Twist: React.FC<BP> = ({ f, w }) => {
  const t27 = w("twist", "27");
  const tDisk = w("twist", "disk");
  const tTimes = w("twist", "times");
  const ghost = prog(f, w("twist", "but") - 16, 12);
  const n = f >= t27 ? Math.min(27, 1 + Math.floor((f - t27) / 2)) : 0;
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.tw - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 800, ...card(0.2, c.red), padding: "28px 32px", boxSizing: "border-box", opacity: Math.max(0.5, ghost) }}>
        <RedTag text="THE CATCH" p={1} size={24} />
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 56, color: c.text, letterSpacing: -2, lineHeight: 1.15, marginTop: 18 }}>
          27 steps can still mean<br /><span style={{ color: c.red }}>27 disk reads</span>
        </div>
        <div style={{ display: "flex", flexWrap: "wrap", gap: 10, marginTop: 28 }}>
          {Array.from({ length: 27 }).map((_, i) => (
            <div key={i} style={{ width: 86, height: 70, borderRadius: 12, background: i < n ? alpha(c.red, 0.25) : ink(0.06), border: `2px solid ${i < n ? c.red : ink(0.12)}`, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", opacity: i < n ? 1 : 0.4 }}>
              <Svg d={I.disk} col={i < n ? c.red : c.muted} size={28} sw={2} />
              <Mono size={16} color={i < n ? c.red : c.muted}>{i + 1}</Mono>
            </div>
          ))}
        </div>
        <div style={{ marginTop: 28, display: "flex", gap: 12 }}>
          <RedTag text="27 TRIPS TO DISK" p={pop(f, tDisk - 2, 200, 12)} size={24} />
          <RedTag text="YOU STILL WAIT 27 TIMES" p={pop(f, tTimes - 2, 200, 12)} size={24} col={c.amber} />
        </div>
      </div>
    </div>
  );
};

const Step4: React.FC<BP> = ({ f, w }) => {
  const tTree = w("step4", "btree");
  const tPage = w("step4", "page");
  const t3 = w("step4", "3");
  const t4 = w("step4", "4");
  const ghost = prog(f, w("step4", "step") - 20, 12);
  const reads = f >= t4 ? 4 : f >= t3 ? 3 : f >= tPage ? 2 : f >= tTree ? 1 : 0;
  const nodes: { label: string; keys: string; y: number; x: number; n: number }[] = [
    { label: "ROOT PAGE", keys: "40   80   120", y: 40, x: 300, n: 1 },
    { label: "INNER PAGE", keys: "60   70   75", y: 200, x: 180, n: 2 },
    { label: "LEAF PAGE", keys: "68  70  72", y: 360, x: 120, n: 3 },
    { label: "TABLE ROW", keys: "ROW 70 · users", y: 520, x: 80, n: 4 },
  ];
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s4 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 10, width: 960, height: 840, ...card(0.2), padding: "22px 28px", boxSizing: "border-box", opacity: Math.max(0.5, ghost) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Chip text="B-TREE  ·  MANY KEYS PER PAGE" p={Math.max(0.45, pop(f, tTree - 2, 200, 12))} solid={f >= tTree} size={24} />
          <Chip text={reads > 0 ? `${Math.min(reads, 4)} PAGE READS` : "SHORT TREE"} p={Math.max(0.4, pop(f, t3 - 2, 200, 12))} solid={reads >= 3} size={24} />
        </div>
        <div style={{ position: "relative", height: 640, marginTop: 8 }}>
          {nodes.map((nd, i) => {
            const on = reads >= nd.n;
            return (
              <div key={nd.label} style={{ position: "absolute", left: nd.x, top: nd.y, width: 960 - nd.x - 20, ...card(on ? 0.4 : 0.08), padding: "14px 22px", display: "flex", alignItems: "center", gap: 22, opacity: on ? 1 : 0.45, transform: `scale(${on ? 1 : 0.98})`, border: on ? `2px solid ${c.accent}` : undefined }}>
                <div style={{ width: 44, height: 44, borderRadius: 12, background: on ? c.accent : ink(0.1), color: on ? c.bg : c.muted, fontFamily: brand.font.mono, fontWeight: 800, fontSize: 24, display: "flex", alignItems: "center", justifyContent: "center" }}>{nd.n}</div>
                <div>
                  <Mono size={20} color={on ? c.accent : c.muted} weight={700} spacing={2}>{nd.label}</Mono>
                  <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 32, color: c.text, marginTop: 2 }}>{nd.keys}</div>
                </div>
              </div>
            );
          })}
        </div>
        <div style={{ position: "absolute", left: 28, right: 28, bottom: 18, display: "flex", gap: 12, alignItems: "center" }}>
          <Chip text="OFTEN 3 OR 4 PAGE READS" p={pop(f, t3 - 2, 200, 12)} solid={f >= t3} size={24} />
          <Mono size={22} color={c.muted} weight={700}>one row, in 100 million</Mono>
        </div>
      </div>
    </div>
  );
};

/* -------------------------------------------------------------- save */
export const Save: React.FC = () => {
  const s0 = sceneOf("save").startFrame - 16;
  return <SaveForInterview at={wf("save", "save") - s0 - 8} />;
};

/* ------------------------------------------------------------- recap */
export const Recap: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("recap").startFrame - 14;
  const t = (word: string, n = 0) => wf("recap", word, n) - s0;
  const tFour = t("four");
  const bar = pop(f, 6, 180, 14);
  const ok = pop(f, tFour - 4, 220, 11);
  const pulse = Math.max(0, 1 - Math.abs(f - t("thats") - 4) / 10, 0.35 + 0.15 * Math.sin(f / 9));
  return (
    <>
      <InterviewSayThis
        items={[
          { title: "1. Like a book's index", sub: "don't read every page — jump", at: Math.min(t("books") - 6, 2) },
          { title: "2. Stay sorted, cut in half", sub: "binary search · about 27 steps", at: Math.min(t("sorted") - 6, 6) },
          { title: "3. The key points to the row", sub: "the index entry holds a pointer", at: Math.min(t("points") - 6, 10) },
          { title: "4. A B-tree packs many keys", sub: "often just 3 or 4 page reads", at: Math.min(t("btree") - 6, 14) },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1010, height: 190, ...card(0.1 + m1(ok) * 0.5), padding: "20px 32px", boxSizing: "border-box", opacity: m1(bar), transform: `scale(${lerp(0.94, 1, m1(bar))})`, display: "flex", alignItems: "center", gap: 26 }}>
        <div style={{ transform: `scale(${1 + 0.12 * pulse})`, filter: `drop-shadow(0 0 ${8 + 18 * pulse}px ${c.accent})` }}><Svg d={I.tree} col={c.accent} size={110} sw={2} /></div>
        <div style={{ display: "flex", alignItems: "center", gap: 14, opacity: lerp(0.45, 1, m1(ok)) }}>
          <Svg d={I.check} col={c.accent} size={44} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 42, color: c.text, lineHeight: 1.1 }}>Four steps,<br /><span style={{ color: c.accent }}>and that's a database index</span></span>
        </div>
        <div style={{ display: "flex", gap: 10 }}>
          {["books", "sorted", "points", "btree"].map((wd, k) => {
            const p = pop(f, t(wd) - 2, 220, 12);
            return <div key={wd} style={{ width: 40, height: 40, borderRadius: 10, display: "flex", alignItems: "center", justifyContent: "center", background: p > 0.5 ? c.accent : "transparent", border: `2px solid ${p > 0.5 ? c.accent : ink(0.2)}`, transform: `scale(${lerp(0.8, 1, m1(p))})`, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, color: p > 0.5 ? c.bg : c.muted }}>{k + 1}</div>;
          })}
        </div>
      </div>
    </>
  );
};

/* -------------------------------------------------------------- edge */
export const Edge: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("edge").startFrame;
  const tWhat = wf("edge", "what") - s0, tNo = wf("edge", "no") - s0, tC = wf("edge", "comment") - s0;
  const vis = pop(f, tWhat - 4, 200, 13);
  const clash = pop(f, tNo - 3, 220, 12);
  const on = clash > 0.5;
  const shake = on && f < tNo + 14 ? Math.sin(f * 2.2) * 5 : 0;
  return (
    <>
      <CliffhangerCard question="What if you search a column that has *no index*?" at={0} promptAt={tC - 2} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 960, height: 290, ...card(0.1 + 0.35 * (on ? 1 : 0), c.red), overflow: "hidden", opacity: Math.max(0.35, m1(vis)), transform: `translateX(${shake}px)`, padding: "24px 28px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Chip text="SELECT * WHERE email = ?" p={Math.max(0.5, vis)} size={24} />
          <RedTag text="NO INDEX ON EMAIL" p={Math.max(0.35, clash)} size={22} />
        </div>
        <div style={{ marginTop: 22, display: "flex", gap: 14, alignItems: "center" }}>
          <Node d={I.table} label="USERS" size={110} col={on ? c.red : c.muted} glow={on ? 0.5 : 0} />
          <div>
            <Mono size={22} color={c.muted} weight={700} spacing={2}>WITHOUT AN INDEX</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: on ? c.red : c.text, letterSpacing: -1, marginTop: 6 }}>the database may scan the table</div>
          </div>
        </div>
      </div>
    </>
  );
};

/* --------------------------------------------------------------- cta */
export const Cta: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("cta").startFrame - 20;
  const tC = wf("cta", "comment") - s0;
  const tF = wf("cta", "follow") - s0;
  const tEnd = wf("cta", "more") - s0 + 34;
  const ghosts = [
    { l: "SAVE", d: "M6 3h12v18l-6-4-6 4z", at: tC + 10 },
    { l: "SHARE", d: "M22 2L11 13M22 2l-7 20-4-9-9-4z", at: tC + 22 },
    { l: "FOLLOW", d: "M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM19 8v6M22 11h-6", at: tF - 2 },
  ];
  return (
    <>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1000, display: "flex", justifyContent: "center", gap: 70 }}>
        {ghosts.map((g) => (
          <div key={g.l} style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 16, opacity: 0.4 * (1 - prog(f, g.at, 6)) * prog(f, 0, 8) }}>
            <div style={{ width: 150, height: 150, ...card(0), borderStyle: "dashed", display: "flex", alignItems: "center", justifyContent: "center", borderRadius: 38 }}>
              <Svg d={g.d} col={c.muted} size={70} />
            </div>
            <Mono size={28} color={c.muted} weight={700} spacing={4}>{g.l}</Mono>
          </div>
        ))}
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 640, height: 230, borderRadius: 26, overflow: "hidden", pointerEvents: "none", zIndex: 2 }}>
        <div style={{ position: "absolute", top: 0, bottom: 0, width: 180, left: lerp(-220, 1000, prog(f, tEnd, 24, (x) => x)), background: `linear-gradient(90deg, transparent, ${alpha(c.accent, 0.22)}, transparent)`, transform: "skewX(-18deg)", opacity: f >= tEnd ? 1 : 0 }} />
      </div>
      <CtaScene kicker="YOUR TURN" line1="Could you explain" accent="a database index?" typedText="book, halves, B-tree" tComment={tC} tFollow={tF} />
    </>
  );
};
