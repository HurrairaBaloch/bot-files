import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { fmt, lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { CtaScene, Headline } from "../../../shared/Kit";
import { InterviewSayThis, StampSlam } from "../../../shared/styles";
import { sceneOf, wf } from "../timeline";

const c = brand.color;

/* ------------------------------------------------------------------ icons */
export const Svg: React.FC<{ d: string; col: string; size?: number; sw?: number }> = ({ d, col, size = 64, sw = 1.8 }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={col} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>
);
export const I = {
  file: "M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8zM14 2v6h6M8 13h8M8 17h6",
  zip: "M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8zM14 2v6h6M10 4h2M10 7h2M10 10h2M10 13h2v4h-2z",
  brain: "M9 3a3 3 0 0 0-3 3 3 3 0 0 0-2 5 3 3 0 0 0 2 5 3 3 0 0 0 6 2V5a2 2 0 0 0-3-2zM15 3a3 3 0 0 1 3 3 3 3 0 0 1 2 5 3 3 0 0 1-2 5 3 3 0 0 1-6 2",
  check: "M5 12l5 5L20 7",
  x: "M6 6l12 12M18 6L6 18",
  arrow: "M5 12h14M13 6l6 6-6 6",
};

/** Dark plate so red / amber type always has contrast. */
const plate = (col: string): React.CSSProperties => ({ background: alpha("#000000", 0.66), border: `2px solid ${col}`, borderRadius: 14, padding: "6px 16px" });

const Chip: React.FC<{ text: string; col: string; p: number; solid?: boolean; dark?: boolean; size?: number }> = ({ text, col, p, solid, dark, size = 26 }) => (
  <span
    style={{
      fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, letterSpacing: 1, whiteSpace: "nowrap",
      color: solid ? c.bg : col, background: solid ? col : dark ? alpha("#000000", 0.66) : alpha(col, 0.12),
      border: `2px solid ${col}`, borderRadius: 12, padding: "8px 14px", opacity: Math.min(1, p),
      transform: `scale(${lerp(0.8, 1, Math.min(1, p))})`, display: "inline-block",
    }}
  >
    {text}
  </span>
);

/* ------------------------------------------------- shared: 1 GB -> 1 MB tiles */
const SizeTiles: React.FC<{ f: number; tGb: number; tMb: number; top?: number; q?: boolean }> = ({ f, tGb, tMb, top = 430, q }) => {
  const bGb = 1 + 0.06 * Math.max(0, 1 - Math.abs(f - tGb - 3) / 8);
  const bMb = 1 + 0.08 * Math.max(0, 1 - Math.abs(f - tMb - 3) / 8);
  const lit = prog(f, tMb - 3, 8);
  return (
    <div style={{ position: "absolute", left: 60, right: 60, top, height: 150, display: "flex", alignItems: "center", gap: 22 }}>
      <div style={{ flex: 1, height: 150, ...card(0.12), padding: "18px 28px", boxSizing: "border-box", transform: `scale(${bGb})` }}>
        <Mono size={22} color={c.muted} weight={700} spacing={4}>BEFORE</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 80, color: c.text, letterSpacing: -3, lineHeight: 1.1 }}>1 GB</div>
      </div>
      <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 6 }}>
        <Svg d={I.arrow} col={c.accent} size={58} sw={2.6} />
        <Mono size={20} color={c.accent} weight={700} spacing={3}>ZIP</Mono>
      </div>
      <div style={{ flex: 1, height: 150, ...card(0.25 + lit * 0.5), border: `2px solid ${alpha(c.accent, 0.5 + lit * 0.5)}`, padding: "18px 28px", boxSizing: "border-box", transform: `scale(${bMb})`, position: "relative" }}>
        <Mono size={22} color={c.accent} weight={700} spacing={4}>AFTER</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 80, color: c.accent, letterSpacing: -3, lineHeight: 1.1 }}>
          1 MB{q ? <span style={{ color: c.amber }}>?</span> : null}
        </div>
      </div>
    </div>
  );
};

/** 32 x 32 = 1,024 squares (1 GB, each square 1 MB). `collapse` 0..1 fades all but one. */
const GRID = 32;
const MbGrid: React.FC<{ f: number; top: number; collapse: number; warn?: number }> = ({ f, top, collapse, warn = 0 }) => {
  const S = 17;
  const G = 3;
  const W = GRID * (S + G) - G;
  const keep = 16 * GRID + 15;
  const pulse = 1 + 0.15 * Math.max(0, Math.sin(f / 4));
  return (
    <div style={{ position: "absolute", left: (1080 - W) / 2, top, width: W, height: W }}>
      <svg width={W} height={W}>
        {Array.from({ length: GRID * GRID }).map((_, k) => {
          const x = (k % GRID) * (S + G);
          const y = Math.floor(k / GRID) * (S + G);
          const isKeep = k === keep;
          const fade = isKeep ? 1 : 1 - collapse * (0.9 + 0.1 * ((k * 37) % 11) / 11);
          const col = warn > 0.5 && !isKeep ? c.amber : c.accent;
          const op = isKeep ? 0.55 + 0.45 * collapse : 0.42 * Math.max(0.06, fade);
          const g = isKeep ? collapse * 5 * pulse : 0;
          return <rect key={k} x={x - g} y={y - g} width={S + 2 * g} height={S + 2 * g} rx={3 + g / 2} fill={col} opacity={op} />;
        })}
      </svg>
    </div>
  );
};

/* ---------------------------------------------------------------- 01 hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("hook").startFrame;
  const tGb = wf("hook", "gb") - s0;
  const tMb = wf("hook", "mb") - s0;
  const collapse = prog(f, tMb - 4, 12);
  return (
    <>
      <Headline kicker="01 / SQUEEZE TEST" title="How ZIP" accent="works" p={1} />
      <SizeTiles f={f} tGb={tGb} tMb={tMb} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 600, textAlign: "center" }}>
        <Mono size={22} color={c.muted} weight={700} spacing={3}>1,024 SQUARES = 1 GB · ONE SQUARE = 1 MB</Mono>
      </div>
      <MbGrid f={f} top={640} collapse={collapse} />
      <div style={{ position: "absolute", left: 0, right: 0, top: 1060, display: "flex", justifyContent: "center", opacity: collapse }}>
        <Chip text="≈ 1,000× SMALLER" col={c.accent} p={collapse} solid size={30} />
      </div>
    </>
  );
};

/* ------------------------------------------------------------- 02 problem */
const DOC: string[][] = [
  ["the", "cat", "sat", "on", "the", "mat"],
  ["the", "dog", "sat", "on", "the", "log"],
  ['<div class="row">'],
  ['<div class="row">'],
  ['<div class="row">'],
  ["the", "end"],
];
const REPEAT: boolean[][] = (() => {
  const seen = new Set<string>();
  return DOC.map((ln) => ln.map((w) => { const r = seen.has(w); seen.add(w); return r; }));
})();
export const Problem: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("problem").startFrame;
  const tRep = wf("problem", "repeats") - s0;
  const tAgain = wf("problem", "again") - s0;
  const tWaste = wf("problem", "wastes") - s0;
  const box = pop(f, -4, 200, 14);
  const waste = prog(f, tWaste - 3, 8);
  let n = 0;
  const total = DOC.flat().length;
  const reps = REPEAT.flat().filter(Boolean).length;
  return (
    <>
      <Headline kicker="02 / WHY FILES SHRINK" title="Full of" accent="repeats" p={prog(f, -4, 10)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 620, ...card(0.15), padding: "30px 34px", boxSizing: "border-box", opacity: Math.min(1, box), transform: `scale(${lerp(0.95, 1, Math.min(1, box))})` }}>
        <div style={{ display: "flex", gap: 10, alignItems: "center", marginBottom: 22 }}>
          {[c.red, c.amber, c.alt].map((col, i) => <div key={i} style={{ width: 18, height: 18, borderRadius: 18, background: alpha(col, 0.7) }} />)}
          <Mono size={22} color={c.muted} weight={700} spacing={3} style={{ marginLeft: 14 }}>notes.txt</Mono>
        </div>
        {DOC.map((ln, li) => (
          <div key={li} style={{ display: "flex", gap: 14, alignItems: "center", height: 82 }}>
            <Mono size={22} color={ink(0.3)} style={{ width: 30 }}>{li + 1}</Mono>
            {ln.map((w, wi) => {
              const k = n++;
              const isRep = REPEAT[li][wi];
              const lit = isRep ? prog(f, tRep - 4 + k * 0.9, 6) : 0;
              const red = isRep ? waste : 0;
              const col = red > 0.5 ? c.red : c.accent;
              return (
                <span key={wi} style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 38, color: lit > 0.5 ? c.text : ink(0.75), background: lit > 0.5 ? (red > 0.5 ? alpha("#000000", 0.6) : alpha(col, 0.22)) : "transparent", border: `2px solid ${lit > 0.5 ? col : "transparent"}`, borderRadius: 10, padding: "2px 8px", textDecoration: red > 0.5 ? "line-through" : "none", textDecorationColor: c.red }}>
                  {w}
                </span>
              );
            })}
          </div>
        ))}
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1100, display: "flex", justifyContent: "center", gap: 20, alignItems: "center" }}>
        {waste > 0.02 ? (
          <span style={{ ...plate(c.red), fontFamily: brand.font.mono, fontWeight: 700, fontSize: 30, color: c.red, opacity: waste, transform: `scale(${lerp(0.85, 1, waste)})`, display: "inline-block" }}>WASTED SPACE ✗</span>
        ) : (
          <Chip text={`${reps} OF ${total} WORDS ARE REPEATS`} col={c.accent} p={Math.max(prog(f, -4, 8) * 0.6, prog(f, tAgain - 6, 8))} />
        )}
      </div>
    </>
  );
};

/* ------------------------------------------------------------ 03 question */
const LINE = "TO BE OR NOT TO BE";
export const Question: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("question").startFrame;
  const tSmall = wf("question", "smaller") - s0;
  const tSingle = wf("question", "single") - s0;
  const tLine = wf("question", "line") - s0;
  const tLets = wf("question", "lets") - s0;
  const a = pop(f, -4, 200, 14);
  const b = pop(f, -2, 200, 14);
  const shrink = prog(f, tSmall - 4, 12);
  const ok = prog(f, tSingle - 3, 8);
  const lineP = pop(f, tLets - 4, 200, 14);
  return (
    <>
      <Headline kicker="03 / THE PUZZLE" title="Smaller, but" accent="exact?" p={prog(f, -4, 10)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 330, display: "flex", alignItems: "center", justifyContent: "space-between" }}>
        <div style={{ width: 380, height: 330, ...card(0.12), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 10, opacity: Math.min(1, a), transform: `scale(${lerp(0.94, 1, Math.min(1, a))})` }}>
          <Svg d={I.file} col={c.text} size={130} sw={1.4} />
          <Mono size={28} color={c.text} weight={700}>notes.txt</Mono>
          <Mono size={22} color={c.muted}>every letter</Mono>
        </div>
        <Svg d={I.arrow} col={c.accent} size={70} sw={2.4} />
        <div style={{ width: 380, height: 330, ...card(0.2 + shrink * 0.4), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 10, opacity: Math.min(1, b), transform: `scale(${lerp(0.94, 1, Math.min(1, b))})` }}>
          <div style={{ transform: `scale(${lerp(1, 0.62, shrink)})`, height: 130, display: "flex", alignItems: "center" }}>
            <Svg d={I.zip} col={c.accent} size={130} sw={1.4} />
          </div>
          <Mono size={28} color={c.accent} weight={700}>notes.zip</Mono>
          <Mono size={22} color={c.muted}>smaller</Mono>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 810, display: "flex", justifyContent: "center" }}>
        <div style={{ display: "flex", alignItems: "center", gap: 16, ...card(ok * 0.4), padding: "16px 28px", opacity: lerp(0.45, 1, ok) }}>
          <Svg d={ok > 0.5 ? I.check : I.x} col={ok > 0.5 ? c.accent : c.muted} size={40} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: c.text }}>Unzip = the exact same file</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 960, height: 150, ...card(lineP * 0.4), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 6, opacity: Math.max(0.35, Math.min(1, lineP)), transform: `scale(${lerp(0.95, 1, Math.min(1, lineP))})` }}>
        <Mono size={22} color={c.muted} weight={700} spacing={4}>{f >= tLine - 6 ? "LET'S ZIP THIS LINE" : "ONE LINE"}</Mono>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 56, color: c.text, letterSpacing: 4 }}>{LINE}</div>
      </div>
    </>
  );
};

/* ------------------------------------------------ 04 + 05 window & pointer */
const ROWS = ["TO BE OR ", "NOT TO BE"];
const CELL = 92;
const CGAP = 10;
const ROW_W = 9 * CELL + 8 * CGAP;
const ROW_L = (1080 - ROW_W) / 2;
const ROW_Y = [440, 616];
const cellX = (i: number) => ROW_L + (i % 9) * (CELL + CGAP);
const cellY = (i: number) => ROW_Y[Math.floor(i / 9)];
const SRC = [0, 1, 2, 3, 4];
const REP = [13, 14, 15, 16, 17];

export const Steps: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("window").startFrame;
  const W = (w: string, n = 0) => wf("window", w, n) - s0;
  const P = (w: string, n = 0) => wf("pointer", w, n) - s0;
  const tReads = W("reads");
  const t32 = W("32");
  const tStep2 = P("step");
  const tSecond = P("second");
  const tRepeat = P("repeat");
  const tDoesnt = P("doesnt");
  const tNote = P("note");
  const tBack = P("back");
  const t13 = P("13");
  const tCopy = P("copy");
  const t5 = P("5");
  const tPtr = P("pointer");

  const h1 = 1 - prog(f, tStep2 - 7, 6, (t) => t);
  const h2 = prog(f, tStep2 - 1, 8);
  // read head sweeps all 18 letters while "reads your file and remembers"
  const readN = 18 * prog(f, tReads - 4, Math.max(20, t32 - tReads), (t) => t);
  const repLit = prog(f, tSecond - 3, 8);
  const srcLit = prog(f, tRepeat - 3, 8);
  const drop = prog(f, tDoesnt - 2, 10);
  const arrow = prog(f, tBack - 3, 12);
  const backN = Math.min(13, Math.floor(13 * prog(f, tBack - 2, Math.max(8, t13 - tBack + 4), (t) => t)) + (f >= tBack - 2 ? 1 : 0));
  const copyN = Math.min(5, f < tCopy - 2 ? 0 : 1 + Math.floor(5 * prog(f, tCopy - 2, Math.max(8, t5 - tCopy + 6), (t) => t)));

  // bottom card: A (memory) -> B (found a repeat) -> C (what ZIP writes)
  const box = pop(f, -4, 200, 14);
  const aOp = 1 - prog(f, tStep2 - 6, 5, (t) => t);
  const bOp = prog(f, tStep2, 6) * (1 - prog(f, tNote - 9, 5, (t) => t));
  const cOp = prog(f, tNote - 4, 6);
  const memP = pop(f, t32 - 4, 220, 13);
  const memSweep = (f * 3) % 600;

  const cellState = (i: number) => {
    const isSrc = SRC.includes(i);
    const isRep = REP.includes(i);
    const inMem = i < readN && f < tStep2;
    const head = f < tStep2 && Math.floor(readN) === i;
    let tone = ink(0.16);
    let bg = brand.t.cardTop;
    let op = 1;
    if (inMem) { tone = alpha(c.accent, 0.55); bg = alpha(c.accent, 0.1); }
    if (head) { tone = c.accent; bg = alpha(c.accent, 0.3); }
    if (f >= tStep2 - 2) {
      if (isRep && repLit > 0) { tone = c.accent; bg = alpha(c.accent, 0.2 * repLit); }
      if (isSrc && srcLit > 0) { tone = c.alt; bg = alpha(c.alt, 0.18 * srcLit); }
      const k = 12 - i; // counting back from the repeat
      if (!isSrc && !isRep && f >= tBack - 2 && f < tCopy - 2 && k >= 0 && k < backN - 1) { tone = c.amber; bg = alpha(c.amber, 0.14); }
      if (isSrc && f >= tCopy - 2 && i < copyN) { tone = c.alt; bg = alpha(c.alt, 0.42); }
      if (isRep) op = lerp(1, 0.28, drop);
    }
    return { tone, bg, op };
  };

  // arrow from the repeat (row 2, cols 4-8) back to the first copy (row 1, cols 0-4)
  const ax0 = cellX(15) + CELL / 2;
  const ay0 = ROW_Y[1] - 6;
  const ax1 = cellX(2) + CELL / 2;
  const ay1 = ROW_Y[0] + CELL + 6;
  const len = Math.hypot(ax1 - ax0, ay1 - ay0);

  return (
    <>
      <Headline kicker="04 / STEP 1" title="A short" accent="memory" p={h1 * prog(f, -4, 10)} />
      <Headline kicker="05 / STEP 2 · THE TRICK" title="Write a" accent="pointer" p={h2} />
      {/* the line, as letters */}
      {Array.from({ length: 18 }).map((_, i) => {
        const ch = (ROWS[0] + ROWS[1])[i];
        const st = cellState(i);
        const p = Math.min(1, pop(f, -6 + i, 220, 15));
        return (
          <div key={i} style={{ position: "absolute", left: cellX(i), top: cellY(i), width: CELL, height: CELL, borderRadius: 18, border: `2.5px solid ${st.tone}`, background: st.bg, boxSizing: "border-box", display: "flex", alignItems: "center", justifyContent: "center", opacity: p * st.op, transform: `scale(${lerp(0.85, 1, p)})` }}>
            <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 50, color: ch === " " ? ink(0.28) : c.text }}>{ch === " " ? "·" : ch}</span>
            <span style={{ position: "absolute", bottom: 3, right: 7, fontFamily: brand.font.mono, fontSize: 15, color: ink(0.35) }}>{i + 1}</span>
          </div>
        );
      })}
      {/* labels over the two copies */}
      <div style={{ position: "absolute", left: cellX(0), width: 5 * CELL + 4 * CGAP, top: ROW_Y[0] + CELL + 10, textAlign: "center", opacity: srcLit * (f >= tStep2 ? 1 : 0) * (1 - arrow) }}>
        <Mono size={22} color={c.alt} weight={700} spacing={3}>FIRST TIME</Mono>
      </div>
      <div style={{ position: "absolute", left: cellX(13), width: 5 * CELL + 4 * CGAP, top: ROW_Y[1] + CELL + 10, textAlign: "center", opacity: repLit * (f >= tStep2 ? 1 : 0) }}>
        <Mono size={22} color={c.accent} weight={700} spacing={3}>{drop > 0.5 ? "NOT WRITTEN AGAIN" : "REPEAT"}</Mono>
      </div>
      {/* back-arrow */}
      <svg width={1080} height={1920} style={{ position: "absolute", left: 0, top: 0, pointerEvents: "none" }}>
        <line x1={ax0} y1={ay0} x2={ax1} y2={ay1} stroke={c.amber} strokeWidth={6} strokeLinecap="round" strokeDasharray={len} strokeDashoffset={len * (1 - arrow)} opacity={arrow > 0 ? 1 : 0} />
        {arrow > 0.9 ? <path d={`M${ax1 - 4} ${ay1 + 26} L${ax1} ${ay1} L${ax1 + 24} ${ay1 + 14}`} stroke={c.amber} strokeWidth={6} fill="none" strokeLinecap="round" strokeLinejoin="round" /> : null}
      </svg>
      {arrow > 0.3 ? (
        <div style={{ position: "absolute", left: (ax0 + ax1) / 2 + 30, top: (ay0 + ay1) / 2 - 24, opacity: arrow }}>
          <span style={{ ...plate(c.amber), fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28, color: c.amber, whiteSpace: "nowrap" }}>back {backN}{f >= tCopy - 2 ? `, copy ${copyN}` : ""}</span>
        </div>
      ) : null}

      {/* bottom card */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 770, height: 350, ...card(0.15), boxSizing: "border-box", opacity: Math.min(1, box), transform: `scale(${lerp(0.95, 1, Math.min(1, box))})`, overflow: "hidden" }}>
        {aOp > 0 ? (
          <div style={{ position: "absolute", inset: 0, padding: "26px 34px", opacity: aOp }}>
            <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
              <Svg d={I.brain} col={c.accent} size={42} />
              <Mono size={24} color={c.muted} weight={700} spacing={4}>ZIP'S MEMORY</Mono>
            </div>
            <div style={{ display: "flex", alignItems: "baseline", gap: 22, marginTop: 8, opacity: lerp(0.35, 1, Math.min(1, memP)) }}>
              <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 104, color: c.accent, letterSpacing: -4, lineHeight: 1.05, transform: `scale(${lerp(0.9, 1, Math.min(1, memP))})`, display: "inline-block", transformOrigin: "left center" }}>32 KB</span>
              <Mono size={26} color={c.text}>≈ the last 32,768 letters</Mono>
            </div>
            {/* a long file with the memory window sliding along it */}
            <div style={{ position: "relative", marginTop: 18, height: 40, borderRadius: 10, background: brand.t.code, overflow: "hidden" }}>
              {Array.from({ length: 60 }).map((_, k) => (
                <div key={k} style={{ position: "absolute", left: 8 + k * 15.4, top: 10, width: 9, height: 20, borderRadius: 3, background: ink(0.18) }} />
              ))}
              <div style={{ position: "absolute", top: 3, left: 20 + (memSweep % 520), width: 300, height: 34, borderRadius: 8, border: `3px solid ${c.accent}`, background: alpha(c.accent, 0.15) }} />
            </div>
            <div style={{ marginTop: 16 }}>
              <Mono size={24} color={c.text} weight={700}>read <span style={{ color: c.accent }}>{Math.max(1, Math.min(18, Math.ceil(readN)))}</span> of 18 letters · all kept in memory</Mono>
            </div>
          </div>
        ) : null}
        {bOp > 0 ? (
          <div style={{ position: "absolute", inset: 0, padding: "30px 34px", opacity: bOp, display: "flex", flexDirection: "column", justifyContent: "center", gap: 22 }}>
            <Mono size={24} color={c.muted} weight={700} spacing={4}>{repLit > 0.5 ? "FOUND IN MEMORY" : "LOOKING FOR REPEATS…"}</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: c.text, letterSpacing: -2 }}>
              "<span style={{ color: c.accent }}>TO BE</span>" {srcLit > 0.5 ? "seen before" : "…"}
            </div>
            <div style={{ display: "flex", gap: 14, opacity: drop }}>
              <span style={{ ...plate(c.red), fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, color: c.red }}>✗ write it again</span>
            </div>
          </div>
        ) : null}
        {cOp > 0 ? (
          <div style={{ position: "absolute", inset: 0, padding: "26px 34px", opacity: cOp }}>
            <Mono size={24} color={c.muted} weight={700} spacing={4}>WHAT ZIP WRITES</Mono>
            <div style={{ display: "flex", alignItems: "center", flexWrap: "wrap", gap: 6, marginTop: 20 }}>
              {"TO BE OR NOT ".split("").map((ch, k) => (
                <span key={k} style={{ width: 44, height: 58, borderRadius: 8, background: brand.t.code, display: "inline-flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 32, color: ch === " " ? ink(0.3) : c.text }}>{ch === " " ? "·" : ch}</span>
              ))}
            </div>
            <div style={{ display: "flex", alignItems: "center", gap: 20, marginTop: 22 }}>
              <span style={{ background: c.accent, color: c.bg, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, padding: "10px 22px", borderRadius: 14, opacity: lerp(0.4, 1, prog(f, t13 - 3, 6)) }}>
                back 13{f >= t5 - 3 ? ", copy 5" : f >= tCopy - 2 ? ", copy …" : ""}
              </span>
              <Mono size={24} color={c.muted}>= the 2nd "TO BE"</Mono>
            </div>
            <div style={{ marginTop: 18, opacity: prog(f, t5 - 2, 8) }}>
              <Mono size={24} color={c.text} weight={700}>18 letters → <span style={{ color: c.accent }}>13 letters + 1 tiny note</span></Mono>
            </div>
          </div>
        ) : null}
      </div>
      <StampSlam text="POINTER" at={tPtr - 4} rotate={-6} top={1150} />
    </>
  );
};

/* ------------------------------------------------------------- 06 huffman */
const TABLE = [
  { ch: "·", name: "space", n: 5, code: "10" },
  { ch: "O", name: "", n: 4, code: "01" },
  { ch: "T", name: "", n: 3, code: "111" },
  { ch: "B", name: "", n: 2, code: "000" },
  { ch: "E", name: "", n: 2, code: "001" },
  { ch: "R", name: "", n: 1, code: "1100" },
  { ch: "N", name: "", n: 1, code: "1101" },
];
export const Huffman: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("huffman").startFrame;
  const tShort = wf("huffman", "short") - s0;
  const tLonger = wf("huffman", "longer") - s0;
  const tMorse = wf("huffman", "morse") - s0;
  const tDot = wf("huffman", "dot") - s0;
  const tHuff = wf("huffman", "huffman") - s0;
  const common = prog(f, tShort - 4, 8);
  const rare = prog(f, tLonger - 4, 8);
  const morse = prog(f, tMorse - 4, 8);
  const dot = pop(f, tDot - 4, 220, 12);
  const huff = prog(f, tHuff - 4, 8);
  const bar = pop(f, -2, 200, 14);
  return (
    <>
      <Headline kicker="06 / STEP 3" title="Short" accent="codes" p={prog(f, -4, 10)} />
      <div style={{ position: "absolute", left: 90, right: 90, top: 412, display: "flex", justifyContent: "space-between" }}>
        <Mono size={20} color={c.muted} weight={700} spacing={3}>LETTER · HOW OFTEN</Mono>
        <Mono size={20} color={c.muted} weight={700} spacing={3}>CODE (BITS)</Mono>
      </div>
      {TABLE.map((r, i) => {
        const p = Math.min(1, pop(f, -6 + i * 2, 210, 15));
        const isCommon = i < 2;
        const isRare = i >= 5;
        const lit = isCommon ? common : isRare ? rare : 0;
        const tone = isRare && rare > 0.5 ? c.amber : c.accent;
        return (
          <div key={r.ch + i} style={{ position: "absolute", left: 60, right: 60, top: 450 + i * 74, height: 64, ...card(lit * 0.45, tone), border: `2px solid ${lit > 0.5 ? alpha(tone, 0.75) : ink(0.1)}`, display: "flex", alignItems: "center", gap: 20, padding: "0 22px", boxSizing: "border-box", opacity: p, transform: `translateX(${(1 - p) * -40}px)` }}>
            <span style={{ width: 52, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: r.ch === "·" ? ink(0.5) : c.text, textAlign: "center" }}>{r.ch}</span>
            <div style={{ display: "flex", gap: 6, width: 260 }}>
              {Array.from({ length: r.n }).map((_, k) => <div key={k} style={{ width: 40, height: 18, borderRadius: 5, background: alpha(c.alt, 0.65) }} />)}
            </div>
            <Mono size={20} color={c.muted} style={{ flex: 1 }}>{r.name ? `${r.name} · ` : ""}×{r.n}</Mono>
            <div style={{ display: "flex", gap: 6 }}>
              {r.code.split("").map((b, k) => (
                <span key={k} style={{ width: 40, height: 46, borderRadius: 8, background: lit > 0.5 ? alpha(tone, 0.22) : brand.t.code, border: `2px solid ${lit > 0.5 ? tone : ink(0.12)}`, display: "inline-flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28, color: c.text }}>{b}</span>
              ))}
            </div>
          </div>
        );
      })}
      {/* Morse card */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 990, height: 100, ...card(morse * 0.35, c.alt), display: "flex", alignItems: "center", gap: 26, padding: "0 30px", boxSizing: "border-box", opacity: Math.min(1, bar) * lerp(0.55, 1, morse) }}>
        <Mono size={22} color={c.alt} weight={700} spacing={3}>MORSE CODE</Mono>
        <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: c.text }}>E =</span>
        <span style={{ display: "inline-block", width: 24, height: 24, borderRadius: 24, background: c.alt, transform: `scale(${lerp(0.6, 1.25, Math.min(1, dot))})`, boxShadow: dot > 0.5 ? `0 0 20px ${c.alt}` : "none" }} />
        <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: c.muted, marginLeft: 22 }}>Q =</span>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: c.muted, letterSpacing: 4 }}>– – • –</span>
      </div>
      {/* total */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 1110, height: 110, borderRadius: 24, background: huff > 0.5 ? c.accent : brand.t.cardTop, border: `2px solid ${huff > 0.5 ? c.accent : ink(0.12)}`, display: "flex", alignItems: "center", justifyContent: "center", gap: 22, opacity: Math.min(1, bar), transform: `scale(${lerp(0.96, 1, huff)})` }}>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, color: huff > 0.5 ? c.bg : c.muted, letterSpacing: 2 }}>{huff > 0.5 ? "HUFFMAN" : "8 BITS EACH"}</span>
        <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 52, color: huff > 0.5 ? c.bg : c.text, letterSpacing: -1 }}>
          {huff > 0.5 ? "144 → 47 bits" : "18 letters = 144 bits"}
        </span>
      </div>
    </>
  );
};

/* -------------------------------------------------------------- 07 twist */
const TOTAL_PTRS = 4161790; // 1,073,741,824 bytes / 258
export const Twist: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("twist").startFrame;
  const T = (w: string, n = 0) => wf("twist", w, n) - s0;
  const tGb = T("gb");
  const tMb = T("mb");
  const tThat = T("that");
  const tRep = T("repeated");
  const tWrites = T("writes");
  const tOver = T("over");
  const tBack = T("back");
  const t258 = T("258");
  const tEach = T("each");
  const t2 = T("2");
  const aOut = 1 - prog(f, tThat - 5, 5, (t) => t);
  const bIn = prog(f, tThat, 6);
  const strip = (f * 5) % 102;
  const letterP = pop(f, tThat - 2, 210, 14);
  const repP = prog(f, tRep - 3, 10);
  const firstPtr = pop(f, tWrites - 3, 210, 13);
  const many = prog(f, tOver - 3, Math.max(12, t258 - tOver));
  const count = Math.max(1, Math.round(Math.pow(TOTAL_PTRS, prog(f, tOver - 3, Math.max(20, t258 - tOver + 6), (t) => t))));
  const hiFirst = prog(f, tBack - 3, 8);
  const bits = pop(f, t2 - 4, 210, 12);
  const each = prog(f, tEach - 4, 8);
  return (
    <>
      {aOut > 0 ? (
        <div style={{ opacity: aOut }}>
          <Headline kicker="07 / BUT WAIT" title="1 GB to" accent="1 MB?" p={prog(f, -4, 8)} />
          <SizeTiles f={f} tGb={tGb} tMb={tMb} q />
          <div style={{ position: "absolute", left: 60, right: 60, top: 600, textAlign: "center" }}>
            <Mono size={22} color={c.muted} weight={700} spacing={3}>BUT TEXT ONLY SHRINKS A LITTLE…?</Mono>
          </div>
          <MbGrid f={f} top={640} collapse={prog(f, tMb - 4, 12)} />
        </div>
      ) : null}
      {bIn > 0 ? (
        <div style={{ opacity: bIn }}>
          <Headline kicker="07 / THE TRICK" title="One letter," accent="repeated" p={1} />
          {/* the 1 GB file: the letter a, over and over */}
          <div style={{ position: "absolute", left: 60, right: 60, top: 430, height: 150, ...card(0.15), padding: "18px 0 0 28px", boxSizing: "border-box", overflow: "hidden" }}>
            <Mono size={22} color={c.muted} weight={700} spacing={3}>THE 1 GB FILE · 1,073,741,824 × "a"</Mono>
            <div style={{ position: "absolute", top: 62, left: 28 - strip, display: "flex", gap: 10, opacity: Math.min(1, letterP) }}>
              {Array.from({ length: 12 }).map((_, k) => (
                <span key={k} style={{ width: 92, height: 68, borderRadius: 12, background: k === 0 && strip < 30 ? alpha(c.accent, 0.3) : brand.t.code, border: `2px solid ${alpha(c.accent, 0.25 + repP * 0.35)}`, display: "inline-flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 44, color: c.text }}>a</span>
              ))}
            </div>
          </div>
          {/* what ZIP writes: one letter, then the same pointer again and again */}
          <div style={{ position: "absolute", left: 60, right: 60, top: 610, height: 300, ...card(0.12), padding: "20px 28px", boxSizing: "border-box", overflow: "hidden" }}>
            <Mono size={22} color={c.muted} weight={700} spacing={3}>WHAT ZIP WRITES</Mono>
            <div style={{ display: "flex", flexWrap: "wrap", gap: 10, marginTop: 16 }}>
              <span style={{ width: 64, height: 56, borderRadius: 10, background: alpha(c.alt, 0.3), border: `2px solid ${c.alt}`, display: "inline-flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 36, color: c.text, opacity: Math.min(1, letterP) }}>a</span>
              {Array.from({ length: 11 }).map((_, k) => {
                const p = k === 0 ? Math.min(1, firstPtr) : prog(f, tOver - 3 + k * 2, 6) * (many > 0 ? 1 : 0);
                const hi = k === 0 ? hiFirst : 0;
                return (
                  <span key={k} style={{ height: 56, borderRadius: 10, padding: "0 16px", background: hi > 0.5 ? c.accent : alpha(c.accent, 0.18), border: `2px solid ${c.accent}`, display: "inline-flex", alignItems: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28, color: hi > 0.5 ? c.bg : c.text, opacity: p, transform: `scale(${lerp(0.8, 1, p)})` }}>
                    {k === 0 && hi > 0.5 ? "back 1, copy 258" : "1, 258"}
                  </span>
                );
              })}
            </div>
          </div>
          {/* counter + bits */}
          <div style={{ position: "absolute", left: 60, right: 60, top: 940, height: 150, display: "flex", gap: 22 }}>
            <div style={{ flex: 1.3, ...card(0.15), padding: "18px 26px", boxSizing: "border-box" }}>
              <Mono size={20} color={c.muted} weight={700} spacing={3}>POINTERS WRITTEN</Mono>
              <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 62, color: c.text, letterSpacing: -2, lineHeight: 1.2 }}>{fmt(count)}</div>
            </div>
            <div style={{ flex: 1, ...card(Math.min(1, bits) * 0.6), border: `2px solid ${alpha(c.accent, 0.3 + each * 0.6)}`, padding: "18px 26px", boxSizing: "border-box", opacity: lerp(0.5, 1, each) }}>
              <Mono size={20} color={c.accent} weight={700} spacing={3}>EACH POINTER</Mono>
              <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 62, color: c.accent, letterSpacing: -2, lineHeight: 1.2, transform: `scale(${lerp(0.9, 1, Math.min(1, bits))})`, transformOrigin: "left center" }}>{bits > 0.3 ? "≈ 2 bits" : "? bits"}</div>
            </div>
          </div>
          <div style={{ position: "absolute", left: 60, right: 60, top: 1120, display: "flex", justifyContent: "center" }}>
            {bits > 0.3 ? (
              <Chip text="4.16 MILLION × 2 BITS ≈ 1 MB ✓" col={c.accent} p={Math.min(1, bits)} solid size={30} />
            ) : (
              <Chip text="1 GB ÷ 258 = 4.16 MILLION POINTERS" col={c.accent} p={lerp(0.5, 1, many)} size={28} />
            )}
          </div>
        </div>
      ) : null}
    </>
  );
};

/* --------------------------------------------------------------- 08 real */
const REAL = [
  { t: "1 GB of one letter", from: "1 GB", to: "1 MB", frac: 0.001, note: "1,000× smaller", w: "real" },
  { t: "Text file (GPL license)", from: "35 KB", to: "12 KB", frac: 0.345, note: "about a third", w: "text" },
  { t: "Video file (.mp4)", from: "13.7 MB", to: "13.6 MB", frac: 0.99, note: "barely shrinks", w: "photos" },
];
export const Real: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("real").startFrame;
  return (
    <>
      <Headline kicker="08 / REAL FILES" title="Most shrink" accent="less" p={prog(f, -4, 10)} />
      {REAL.map((r, i) => {
        const enter = Math.min(1, pop(f, -5 + i * 2, 210, 15));
        const t = wf("real", r.w) - s0;
        const lit = i === 0 ? 1 : prog(f, t - 4, 8);
        const fill = lerp(1, r.frac, prog(f, (i === 0 ? 0 : t - 4), 16));
        const tone = i === 2 ? c.amber : c.accent;
        return (
          <div key={r.t} style={{ position: "absolute", left: 60, right: 60, top: 440 + i * 200, height: 176, ...card(lit * 0.35, tone), border: `2px solid ${lit > 0.5 ? alpha(tone, 0.6) : ink(0.1)}`, padding: "22px 30px", boxSizing: "border-box", opacity: enter * lerp(0.55, 1, lit), transform: `translateX(${(1 - enter) * -50}px)` }}>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline" }}>
              <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 42, color: c.text, letterSpacing: -1 }}>{r.t}</span>
              <Mono size={24} color={tone} weight={700}>{r.note}</Mono>
            </div>
            <div style={{ position: "relative", marginTop: 20, height: 34, borderRadius: 10, background: brand.t.code, overflow: "hidden" }}>
              <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: `${Math.max(0.6, fill * 100)}%`, background: alpha(tone, 0.75), borderRadius: 10 }} />
            </div>
            <div style={{ marginTop: 10 }}>
              <Mono size={22} color={c.muted}>{r.from} → {lit > 0.5 ? r.to : "…"}</Mono>
            </div>
          </div>
        );
      })}
      <div style={{ position: "absolute", left: 60, right: 60, top: 1060, textAlign: "center", opacity: prog(f, 4, 10) }}>
        <Mono size={22} color={c.muted} weight={700} spacing={2}>measured with gzip -9 · same Deflate method ZIP uses</Mono>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1110, display: "flex", justifyContent: "center", opacity: prog(f, wf("real", "barely") - s0 - 4, 8) }}>
        <Chip text="PHOTOS + VIDEOS ARE ALREADY SQUEEZED" col={c.amber} p={1} dark />
      </div>
    </>
  );
};

/* -------------------------------------------------------------- 09 recap */
export const Recap: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("recap").startFrame;
  const tRem = wf("recap", "remember") - s0;
  const tPtr = wf("recap", "pointers") - s0;
  const tShort = wf("recap", "short") - s0;
  const tNothing = wf("recap", "nothing") - s0;
  const bar = pop(f, 4, 180, 14);
  const ok = pop(f, tNothing - 4, 220, 11);
  return (
    <>
      <InterviewSayThis
        items={[
          { title: "1. Remember what you read", sub: "a 32 KB memory window", at: Math.min(tRem - 4, 8) },
          { title: "2. Repeats → pointers", sub: "\"go back 13, copy 5\"", at: tPtr - 6 },
          { title: "3. Short codes for common letters", sub: "Huffman coding", at: tShort - 8 },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 880, height: 300, ...card(0.1 + Math.min(1, ok) * 0.5), padding: "26px 32px", boxSizing: "border-box", opacity: Math.min(1, bar), transform: `scale(${lerp(0.94, 1, Math.min(1, bar))})` }}>
        <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between" }}>
          {[{ d: I.file, l: "notes.txt", col: c.text }, { d: I.zip, l: "notes.zip", col: c.accent }, { d: I.file, l: "notes.txt", col: c.text }].map((x, i) => (
            <React.Fragment key={i}>
              {i > 0 ? <Svg d={I.arrow} col={c.accent} size={48} sw={2.4} /> : null}
              <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 6 }}>
                <Svg d={x.d} col={x.col} size={i === 1 ? 70 : 96} sw={1.5} />
                <Mono size={22} color={x.col} weight={700}>{x.l}</Mono>
              </div>
            </React.Fragment>
          ))}
        </div>
        <div style={{ marginTop: 20, display: "flex", alignItems: "center", justifyContent: "center", gap: 14, opacity: lerp(0.35, 1, Math.min(1, ok)) }}>
          <Svg d={I.check} col={c.accent} size={40} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 42, color: c.text }}>Smaller file, <span style={{ color: c.accent }}>nothing lost</span></span>
        </div>
      </div>
    </>
  );
};

/* ---------------------------------------------------------------- 10 cta */
export const Cta: React.FC = () => {
  // rendered 20 frames ahead (Video.tsx) so the title + comment box are already in on the first CTA frame
  const s0 = sceneOf("cta").startFrame - 20;
  return <CtaScene kicker="10 / YOUR TURN" line1="Could you explain" accent="ZIP?" typedText="memory, pointers, codes" tComment={wf("cta", "comment") - s0} tFollow={wf("cta", "follow") - s0} />;
};
