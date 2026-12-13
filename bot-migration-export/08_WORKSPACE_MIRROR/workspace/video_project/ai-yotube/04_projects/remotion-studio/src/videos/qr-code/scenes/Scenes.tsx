import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { CtaScene, Headline } from "../../../shared/Kit";
import { InterviewSayThis, StampSlam } from "../../../shared/styles";
import { sceneOf, wf } from "../timeline";
import { QB, QN, QR_ROWS, TEAR_ROWS } from "../qrdata";

const c = brand.color;

/* ------------------------------------------------------------------ icons */
export const Svg: React.FC<{ d: string; col: string; size?: number; sw?: number }> = ({ d, col, size = 64, sw = 1.8 }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={col} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>
);
export const I = {
  phone: "M7 2h10a2 2 0 0 1 2 2v16a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2zM11 18h2",
  camera: "M3 7h4l2-3h6l2 3h4v13H3zM12 17a4 4 0 1 0 0-8 4 4 0 0 0 0 8z",
  link: "M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7",
  shield: "M12 2l8 4v6c0 5-3.5 8.5-8 10-4.5-1.5-8-5-8-10V6z",
  target: "M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zM12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zM12 11v2",
  rotate: "M21 12a9 9 0 1 1-3-6.7M21 4v5h-5",
  bits: "M4 4h6v6H4zM14 14h6v6h-6zM14 4h6v6h-6z",
  check: "M5 12l5 5L20 7",
  x: "M6 6l12 12M18 6L6 18",
  arrow: "M5 12h14M13 6l6 6-6 6",
  down: "M12 5v14M6 13l6 6 6-6",
};

/** Dark plate so red / amber type always has contrast. */
const plate = (col: string): React.CSSProperties => ({ background: alpha("#000000", 0.72), border: `2px solid ${col}`, borderRadius: 14, padding: "8px 18px" });

const Chip: React.FC<{ text: string; col: string; p: number; solid?: boolean; dark?: boolean; size?: number }> = ({ text, col, p, solid, dark, size = 26 }) => (
  <span
    style={{
      fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, letterSpacing: 1, whiteSpace: "nowrap",
      color: solid ? c.bg : col, background: solid ? col : dark ? alpha("#000000", 0.72) : alpha(col, 0.12),
      border: `2px solid ${col}`, borderRadius: 12, padding: "8px 14px", opacity: Math.min(1, p),
      transform: `scale(${lerp(0.8, 1, Math.min(1, p))})`, display: "inline-block",
    }}
  >
    {text}
  </span>
);

/* ------------------------------------------------------------ the QR code */
const PAPER = "#EEF5F1";
const INK = "#0B1014";
const M = QN + 2 * QB; // grid incl. quiet zone
const dark = (X: number, Y: number) => {
  const x = X - QB, y = Y - QB;
  return x >= 0 && y >= 0 && x < QN && y < QN && QR_ROWS[y][x] === "1";
};
const torn = (X: number, Y: number) => TEAR_ROWS[Y][X] === "1";
const sq = (x: number, y: number) => `M${x} ${y}h1v1h-1z`;
const build = (pred: (X: number, Y: number) => boolean) => {
  let d = "";
  for (let Y = 0; Y < M; Y++) for (let X = 0; X < M; X++) if (pred(X, Y)) d += sq(X, Y);
  return d;
};
const P = {
  paperAll: `M0 0h${M}v${M}h-${M}z`,
  paperKeep: build((X, Y) => !torn(X, Y)),
  paperTorn: build((X, Y) => torn(X, Y)),
  darkAll: build((X, Y) => dark(X, Y)),
  darkKeep: build((X, Y) => dark(X, Y) && !torn(X, Y)),
  darkTorn: build((X, Y) => dark(X, Y) && torn(X, Y)),
};
const FINDERS = [
  [QB, QB],
  [QB + QN - 7, QB],
  [QB, QB + QN - 7],
];
const HOLE = 11; // centre modules cleared for a logo (verified: still decodes)
const H0 = QB + (QN - HOLE) / 2;

const QR: React.FC<{
  size: number;
  /** 0 = whole, 1 = torn piece gone */
  tear?: number;
  /** torn cells repainted (accent-tinted) 0..1 */
  fix?: number;
  finder?: number;
  hole?: number;
  /** scan line position 0..1, or null */
  scan?: number | null;
  /** damage overlay share of the symbol (0..0.3) */
  damage?: number;
  style?: React.CSSProperties;
}> = ({ size, tear = 0, fix = 0, finder = 0, hole = 0, scan = null, damage = 0, style }) => {
  const f = useCurrentFrame();
  const t = tear > 0.5;
  const dmgW = damage > 0 ? Math.sqrt(damage * QN * QN * 1.0) : 0;
  return (
    <svg width={size} height={size} viewBox={`0 0 ${M} ${M}`} shapeRendering="crispEdges" style={{ display: "block", overflow: "visible", ...style }}>
      <path d={t ? P.paperKeep : P.paperAll} fill={PAPER} />
      <path d={t ? P.darkKeep : P.darkAll} fill={INK} />
      {t && fix > 0 ? (
        <g opacity={fix}>
          <path d={P.paperTorn} fill={alpha(c.accent, 0.35)} />
          <path d={P.paperTorn} fill={PAPER} opacity={0.75} />
          <path d={P.darkTorn} fill={INK} />
          <path d={P.darkTorn} fill={c.accent} opacity={0.45} />
        </g>
      ) : null}
      {damage > 0 ? (
        <g>
          <rect x={QB + QN - dmgW} y={QB + QN - dmgW} width={dmgW} height={dmgW} fill={alpha("#000000", 0.78)} stroke={c.amber} strokeWidth={0.25} strokeDasharray="0.7 0.5" />
        </g>
      ) : null}
      {hole > 0 ? (
        <g opacity={hole}>
          <rect x={H0} y={H0} width={HOLE} height={HOLE} fill={PAPER} />
          <rect x={H0 + 1} y={H0 + 1} width={HOLE - 2} height={HOLE - 2} rx={1.6} fill={c.bg} />
          <text x={H0 + HOLE / 2} y={H0 + HOLE / 2 + 2.3} textAnchor="middle" fontFamily={brand.font.sans} fontWeight={800} fontSize={6.6} fill={c.accent} shapeRendering="geometricPrecision">B</text>
        </g>
      ) : null}
      {finder > 0
        ? FINDERS.map(([x, y], i) => (
            <rect key={i} x={x - 0.6} y={y - 0.6} width={8.2} height={8.2} rx={1} fill="none" stroke={c.accent} strokeWidth={0.55 + 0.25 * Math.sin(f / 4 + i)} opacity={finder} shapeRendering="geometricPrecision" />
          ))
        : null}
      {scan !== null ? (
        <g opacity={scan > 0 && scan < 1 ? 1 : 0}>
          <rect x={-0.5} y={scan * M - 0.25} width={M + 1} height={0.5} fill={c.accent} shapeRendering="geometricPrecision" />
          <rect x={-0.5} y={scan * M - 3} width={M + 1} height={3} fill={alpha(c.accent, 0.18)} />
        </g>
      ) : null}
    </svg>
  );
};
/** The torn-off strip, as a separate floating piece. */
const TornPiece: React.FC<{ size: number; style?: React.CSSProperties }> = ({ size, style }) => (
  <svg width={size} height={size} viewBox={`0 0 ${M} ${M}`} shapeRendering="crispEdges" style={{ position: "absolute", overflow: "visible", ...style }}>
    <path d={P.paperTorn} fill={PAPER} opacity={0.9} />
    <path d={P.darkTorn} fill={INK} />
  </svg>
);
/** Corner brackets of a phone camera view. */
const Viewfinder: React.FC<{ w: number; h: number; col: string; pulse?: number }> = ({ w, h, col, pulse = 0 }) => {
  const L = 60;
  const s: React.CSSProperties = { position: "absolute", width: L, height: L, borderColor: col, borderStyle: "solid", borderWidth: 0 };
  const o = -8 - 6 * pulse;
  return (
    <div style={{ position: "absolute", left: 0, top: 0, width: w, height: h, pointerEvents: "none" }}>
      <div style={{ ...s, left: o, top: o, borderTopWidth: 6, borderLeftWidth: 6, borderTopLeftRadius: 18 }} />
      <div style={{ ...s, right: o, top: o, borderTopWidth: 6, borderRightWidth: 6, borderTopRightRadius: 18 }} />
      <div style={{ ...s, left: o, bottom: o, borderBottomWidth: 6, borderLeftWidth: 6, borderBottomLeftRadius: 18 }} />
      <div style={{ ...s, right: o, bottom: o, borderBottomWidth: 6, borderRightWidth: 6, borderBottomRightRadius: 18 }} />
    </div>
  );
};

const LINK = "instagram.com/bytecodemedia";

/* ---------------------------------------------------------------- 01 hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("hook").startFrame;
  const t30 = wf("hook", "30%") - s0;
  const tScans = wf("hook", "scans") - s0;
  const big = 1 + 0.07 * Math.max(0, 1 - Math.abs(f - t30 - 3) / 10);
  const ok = prog(f, tScans - 3, 8);
  const scanY = ((f % 40) / 40);
  const QS = 450;
  return (
    <>
      <Headline kicker="01 / ONE TORN CODE" title="How QR codes" accent="work" p={1} />
      {/* the big number, on screen from frame 0 */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 430, height: 170, ...card(0.55), display: "flex", alignItems: "center", gap: 30, padding: "0 36px", boxSizing: "border-box" }}>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 132, letterSpacing: -5, color: c.accent, lineHeight: 1, transform: `scale(${big})`, transformOrigin: "left center" }}>30%</div>
        <div>
          <Mono size={24} color={c.muted} weight={700} spacing={4}>UP TO</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 46, color: c.text, letterSpacing: -1, lineHeight: 1.1 }}>can be torn off</div>
        </div>
      </div>
      {/* the torn QR code + the piece that came off */}
      <div style={{ position: "absolute", left: 150, top: 630, width: QS, height: QS }}>
        <QR size={QS} tear={1} scan={ok > 0.5 ? null : scanY} />
        <TornPiece size={QS} style={{ left: 0, top: 0, transform: `translate(${118 + 4 * Math.sin(f / 9)}px, ${26 + 5 * Math.sin(f / 11)}px) rotate(9deg)`, transformOrigin: "80% 50%", opacity: 0.85 }} />
        <Viewfinder w={QS} h={QS} col={ok > 0.5 ? c.accent : ink(0.55)} pulse={ok} />
      </div>
      <div style={{ position: "absolute", left: 760, top: 650 }}>
        <span style={{ ...plate(c.red), fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, color: c.red, display: "inline-block" }}>TORN ✗</span>
      </div>
      {/* scan result: dim from frame 0, lights on "scans" */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 1112, height: 112, ...card(ok * 0.7), display: "flex", alignItems: "center", gap: 18, padding: "0 28px", boxSizing: "border-box" }}>
        <Svg d={I.phone} col={ok > 0.5 ? c.accent : c.muted} size={44} />
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 32, color: ok > 0.5 ? c.text : ink(0.45), whiteSpace: "nowrap" }}>
          {ok > 0.5 ? LINK : `SCANNING${".".repeat(1 + (Math.floor(f / 6) % 3))}`}
        </span>
        {ok > 0.5 ? <span style={{ marginLeft: "auto" }}><Svg d={I.check} col={c.accent} size={44} sw={3} /></span> : null}
      </div>
      <StampSlam text="STILL SCANS ✓" at={tScans - 3} rotate={-7} top={790} />
    </>
  );
};

/* ------------------------------------------------------------- 02 problem */
export const Problem: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("problem").startFrame;
  const tLetters = wf("problem", "letters") - s0;
  const tDark = wf("problem", "dark") - s0;
  const tLight = wf("problem", "light") - s0;
  const tLink = wf("problem", "link") - s0;
  const tSecond = wf("problem", "second") - s0;
  const box = pop(f, -4, 200, 14);
  const no = pop(f, tLetters - 3, 220, 13);
  const dk = prog(f, tDark - 3, 8);
  const lt = prog(f, tLight - 3, 8);
  const lk = prog(f, tLink - 3, 8);
  const typed = Math.floor(Math.max(0, f - (tLink - 3)) * 2.2);
  const qr = prog(f, tSecond - 3, 8);
  const rows = [
    { p: dk, sw: INK, l: "DARK", s: "square" },
    { p: lt, sw: PAPER, l: "LIGHT", s: "square" },
  ];
  return (
    <>
      <Headline kicker="02 / THE MYSTERY" title="Only" accent="squares" p={prog(f, -4, 10)} />
      <div style={{ position: "absolute", left: 60, top: 430, width: 400, height: 400, opacity: Math.min(1, box), transform: `scale(${lerp(0.95, 1, Math.min(1, box))})` }}>
        <QR size={400} />
      </div>
      <div style={{ position: "absolute", left: 500, right: 60, top: 430, height: 400, display: "flex", flexDirection: "column", gap: 16 }}>
        <div style={{ height: 120, ...card(0.1, c.red), display: "flex", alignItems: "center", gap: 18, padding: "0 24px", opacity: Math.min(1, box) }}>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 54, color: ink(0.5), textDecoration: no > 0.5 ? `line-through ${c.red} 6px` : "none" }}>ABC</span>
          <span style={{ ...plate(c.red), fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, color: c.red, opacity: Math.min(1, no), transform: `scale(${lerp(0.85, 1, Math.min(1, no))})`, display: "inline-block", whiteSpace: "nowrap" }}>NO LETTERS ✗</span>
        </div>
        {rows.map((r) => (
          <div key={r.l} style={{ height: 120, ...card(r.p * 0.5), display: "flex", alignItems: "center", gap: 22, padding: "0 24px", opacity: Math.min(1, box) * lerp(0.5, 1, r.p) }}>
            <div style={{ width: 72, height: 72, borderRadius: 8, background: r.sw, border: `3px solid ${r.p > 0.5 ? c.accent : ink(0.25)}` }} />
            <div>
              <Mono size={30} color={r.p > 0.5 ? c.accent : c.muted} weight={700} spacing={4}>{r.l}</Mono>
              <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 34, color: c.text }}>{r.s}</div>
            </div>
          </div>
        ))}
      </div>
      {/* phone reads it: card in from frame 0, fills on "link" */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 870, height: 360, ...card(lk * 0.5), padding: "26px 30px", boxSizing: "border-box", opacity: Math.min(1, box) }}>
        <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
          <Svg d={I.camera} col={lk > 0.5 ? c.accent : c.muted} size={38} />
          <Mono size={24} color={lk > 0.5 ? c.accent : c.muted} weight={700} spacing={4}>YOUR PHONE READS</Mono>
        </div>
        <div style={{ marginTop: 22, height: 96, borderRadius: 18, background: brand.t.code, border: `2px solid ${alpha(c.accent, 0.2 + 0.8 * lk)}`, display: "flex", alignItems: "center", gap: 14, padding: "0 22px" }}>
          <Svg d={I.link} col={lk > 0.5 ? c.accent : ink(0.3)} size={40} />
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 38, color: c.text, whiteSpace: "nowrap" }}>
            {lk > 0 ? LINK.slice(0, Math.min(LINK.length, typed)) : <span style={{ color: ink(0.3) }}>· · ·</span>}
          </span>
        </div>
        <div style={{ marginTop: 26, display: "flex", alignItems: "center", gap: 16, opacity: Math.max(0.35, qr) }}>
          <Chip text="QR = QUICK RESPONSE" col={c.accent} p={Math.max(0.6, qr)} solid={qr > 0.5} size={28} />
        </div>
      </div>
    </>
  );
};

/* ------------------------------------------------------------ 03 question */
export const Question: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("question").startFrame;
  const tHold = wf("question", "hold") - s0;
  const tSurv = wf("question", "survive") - s0;
  const tLets = wf("question", "lets") - s0;
  const box = pop(f, -4, 200, 14);
  const q1 = prog(f, tHold - 3, 8);
  const q2 = prog(f, tSurv - 3, 8);
  const go = prog(f, tLets - 3, 10);
  const G = 21; // a small empty grid to fill
  const fillUpTo = go > 0 ? Math.floor((f - (tLets - 3)) * 22) : 0;
  return (
    <>
      <Headline kicker="03 / THE PUZZLE" title="Squares hold a" accent="link?" p={prog(f, -4, 10)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 430, height: 330, ...card(0.15), display: "flex", alignItems: "center", gap: 30, padding: "0 30px", boxSizing: "border-box", opacity: Math.min(1, box) }}>
        <QR size={270} tear={1} />
        <div style={{ flex: 1, display: "flex", flexDirection: "column", gap: 22 }}>
          {[
            { n: "1", t: "Hold a link?", p: q1 },
            { n: "2", t: "Survive damage?", p: q2 },
          ].map((r) => (
            <div key={r.n} style={{ display: "flex", alignItems: "center", gap: 16, opacity: lerp(0.4, 1, r.p) }}>
              <div style={{ width: 52, height: 52, borderRadius: 14, background: r.p > 0.5 ? c.accent : brand.t.code, color: r.p > 0.5 ? c.bg : c.muted, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28 }}>?</div>
              <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: r.p > 0.5 ? c.text : ink(0.5), letterSpacing: -1, whiteSpace: "nowrap" }}>{r.t}</span>
            </div>
          ))}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 790, height: 440, ...card(go * 0.5), padding: "24px 30px", boxSizing: "border-box", opacity: Math.min(1, box) * lerp(0.6, 1, go), display: "flex", gap: 30, alignItems: "center" }}>
        <div style={{ display: "grid", gridTemplateColumns: `repeat(${G}, 16px)`, gap: 2 }}>
          {Array.from({ length: G * G }).map((_, i) => {
            const x = i % G, y = Math.floor(i / G);
            const on = i < fillUpTo && QR_ROWS[y + 6][x + 6] === "1";
            return <div key={i} style={{ width: 16, height: 16, borderRadius: 2, background: on ? c.accent : alpha(c.accent, 0.06), border: on ? "none" : `1px solid ${ink(0.08)}` }} />;
          })}
        </div>
        <div style={{ flex: 1 }}>
          <Mono size={24} color={go > 0.5 ? c.accent : c.muted} weight={700} spacing={4}>LET'S BUILD ONE</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 52, color: c.text, letterSpacing: -1.5, lineHeight: 1.05, marginTop: 14 }}>
            in <span style={{ color: c.accent }}>4</span> steps
          </div>
        </div>
      </div>
    </>
  );
};

/* ------------------------------------------------- 04-06 steps one to three */
const ROW = [430, 682, 934];
const ROW_H = 240;
const BITS = "01101001"; // "i" in 8 bits (ASCII 105), the first letter of the link
export const Steps: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("bits").startFrame;
  const fS = sceneOf("finder").startFrame - s0;
  const bS = sceneOf("backup").startFrame - s0;
  const w = (sc: string, word: string, n = 0) => wf(sc, word, n) - s0;
  const tOnes = w("bits", "ones");
  const tDark = w("bits", "dark");
  const tLight = w("bits", "light");
  const tCorners = w("finder", "corners");
  const tFinder = w("finder", "finder");
  const tWhere = w("finder", "where");
  const tUp = w("finder", "up");
  const tBackup = w("backup", "backup");
  const tError = w("backup", "error");
  const tReed = w("backup", "reedsolomon");
  const tRebuild = w("backup", "rebuild");
  const h1 = Math.min(prog(f, -4, 10), 1 - prog(f, fS - 8, 6));
  const h2 = Math.min(prog(f, fS, 8), 1 - prog(f, bS - 8, 6));
  const h3 = prog(f, bS, 8);
  const ghost = (i: number) => pop(f, -4 + i * 2, 200, 15);
  const act = [prog(f, -2, 8), prog(f, fS - 2, 8), prog(f, bS - 2, 8)];
  const dim = [1 - 0.35 * prog(f, fS, 10), 1 - 0.35 * prog(f, bS, 10), 1];
  const rowStyle = (i: number): React.CSSProperties => ({
    position: "absolute", left: 60, right: 60, top: ROW[i], height: ROW_H, boxSizing: "border-box",
    ...card(act[i] * 0.45 * dim[i]), border: `2px solid ${act[i] > 0.5 ? alpha(c.accent, 0.4 + 0.5 * dim[i]) : ink(0.1)}`,
    padding: "18px 26px", opacity: Math.min(1, ghost(i)) * lerp(0.42, 1, act[i]) * (act[i] > 0.5 ? lerp(0.62, 1, dim[i]) : 1),
    transform: `scale(${lerp(0.97, 1, Math.min(1, ghost(i)))})`,
  });
  const label = (i: number, text: string, d: string) => (
    <div style={{ display: "flex", alignItems: "center", gap: 12, marginBottom: 12 }}>
      <div style={{ width: 40, height: 40, borderRadius: 12, background: act[i] > 0.5 ? c.accent : brand.t.code, color: act[i] > 0.5 ? c.bg : c.muted, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24 }}>{i + 1}</div>
      <Svg d={d} col={act[i] > 0.5 ? c.accent : c.muted} size={32} />
      <Mono size={22} color={act[i] > 0.5 ? c.accent : c.muted} weight={700} spacing={4}>{text}</Mono>
    </div>
  );
  // row 1
  const onesP = prog(f, tOnes - 3, 8);
  const dkP = prog(f, tDark - 3, 8);
  const ltP = prog(f, tLight - 3, 8);
  // row 2
  const corn = prog(f, tCorners - 3, 8);
  const fin = pop(f, tFinder - 3, 220, 12);
  const wh = prog(f, tWhere - 3, 8);
  const up = prog(f, tUp - 3, 8);
  const spin = f < tUp - 3 ? 0 : Math.min(1, (f - (tUp - 3)) / 14);
  // row 3
  const bkP = prog(f, tBackup - 3, 10);
  const ecP = pop(f, tError - 3, 220, 12);
  const rsP = pop(f, tReed - 3, 220, 12);
  const broke = f >= tReed - 10 && f < tRebuild + 2;
  const healed = prog(f, tRebuild - 1, 8);
  const BROKEN = [2, 3, 6];
  return (
    <>
      <Headline kicker="04 / STEP 1" title="Link becomes" accent="bits" p={h1} />
      <Headline kicker="05 / STEP 2" title="Three" accent="corners" p={h2} />
      <Headline kicker="06 / STEP 3" title="Add" accent="backup" p={h3} />

      {/* STEP 1: letters -> ones and zeros -> squares */}
      <div style={rowStyle(0)}>
        {label(0, "LINK → BITS", I.bits)}
        <div style={{ position: "absolute", right: 26, top: 18, opacity: Math.min(1, onesP) }}>
          <Chip text="ONES & ZEROS" col={c.accent} p={onesP} solid size={22} />
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
          <div style={{ width: 84, height: 84, borderRadius: 16, border: `2px solid ${c.accent}`, background: alpha(c.accent, 0.12), display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 56, color: c.accent }}>i</div>
          <Svg d={I.arrow} col={onesP > 0.5 ? c.accent : ink(0.3)} size={40} sw={2.4} />
          <div style={{ display: "flex", gap: 8 }}>
            {BITS.split("").map((b, i) => {
              const p = prog(f, tOnes - 3 + i * 2, 6);
              const one = b === "1";
              const hl = one ? dkP : ltP;
              return (
                <div key={i} style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 6 }}>
                  <div style={{ width: 62, height: 62, borderRadius: 6, background: p > 0.5 ? (one ? INK : PAPER) : alpha(c.accent, 0.05), border: `3px solid ${hl > 0.5 ? c.accent : ink(0.18)}`, transform: `scale(${1 + 0.1 * hl * Math.max(0, 1 - Math.abs(f - (one ? tDark : tLight)) / 8)})` }} />
                  <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28, color: hl > 0.5 ? c.accent : p > 0.5 ? c.text : ink(0.25) }}>{b}</span>
                </div>
              );
            })}
          </div>
        </div>
        <div style={{ position: "absolute", right: 26, bottom: 16, display: "flex", gap: 10 }}>
          <span style={{ opacity: lerp(0.0, 1, dkP) }}><Chip text="DARK = 1" col={c.accent} p={dkP} size={20} /></span>
          <span style={{ opacity: lerp(0.0, 1, ltP) }}><Chip text="LIGHT = 0" col={c.accent} p={ltP} size={20} /></span>
        </div>
      </div>

      {/* STEP 2: finder patterns */}
      <div style={rowStyle(1)}>
        {label(1, "FINDER PATTERNS", I.target)}
        <div style={{ position: "absolute", left: 26, bottom: 16 }}>
          <QR size={150} finder={corn} />
        </div>
        <div style={{ position: "absolute", left: 210, top: 78, right: 26, display: "flex", flexDirection: "column", gap: 12 }}>
          <div style={{ opacity: Math.max(0.3, Math.min(1, fin)) }}>
            <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 38, color: fin > 0.5 ? c.text : ink(0.45) }}>3 big squares = <span style={{ color: c.accent }}>finders</span></span>
          </div>
          <div style={{ display: "flex", gap: 12, alignItems: "center" }}>
            <span style={{ opacity: Math.max(0.3, wh) }}><Chip text="WHERE IT IS ✓" col={c.accent} p={Math.max(0.6, wh)} solid={wh > 0.5} size={22} /></span>
            <span style={{ opacity: Math.max(0.3, up) }}><Chip text="WHICH WAY IS UP ✓" col={c.accent} p={Math.max(0.6, up)} solid={up > 0.5} size={22} /></span>
          </div>
        </div>
        <div style={{ position: "absolute", right: 26, top: 16, transform: `rotate(${spin * 360}deg)`, opacity: Math.max(0.3, up) }}>
          <Svg d={I.rotate} col={up > 0.5 ? c.accent : c.muted} size={44} sw={2.2} />
        </div>
      </div>

      {/* STEP 3: backup data (error correction) */}
      <div style={rowStyle(2)}>
        {label(2, "ERROR CORRECTION", I.shield)}
        <div style={{ position: "absolute", right: 26, top: 18, opacity: Math.min(1, rsP) }}>
          <Chip text="REED-SOLOMON" col={c.accent} p={rsP} solid size={22} />
        </div>
        <div style={{ position: "absolute", right: 26, top: 18, opacity: Math.min(1, ecP) * (1 - Math.min(1, rsP)) }}>
          <Chip text="BACKUP DATA" col={c.accent} p={1} size={22} />
        </div>
        <div style={{ display: "flex", gap: 4, marginTop: 6 }}>
          {Array.from({ length: 25 }).map((_, i) => {
            const isData = i < 9;
            const p = isData ? 1 : prog(f, tBackup - 3 + (i - 9), 6);
            const br = isData && BROKEN.includes(i) && broke;
            const fixd = isData && BROKEN.includes(i) && healed > 0.5;
            const bg = br ? alpha("#000000", 0.75) : isData ? (fixd ? c.accent : c.text) : alpha(c.accent, 0.25 + 0.5 * p);
            return (
              <div key={i} style={{ width: 32, height: 62, borderRadius: 6, background: p > 0.02 ? bg : alpha(c.accent, 0.04), border: br ? `2px solid ${c.red}` : `1px solid ${ink(0.1)}`, display: "flex", alignItems: "center", justifyContent: "center", opacity: isData ? 1 : Math.max(0.25, p) }}>
                {br ? <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, color: c.red }}>✗</span> : null}
              </div>
            );
          })}
        </div>
        <div style={{ display: "flex", gap: 4, marginTop: 10 }}>
          <div style={{ width: 9 * 36 - 4 }}><Mono size={20} color={c.text} weight={700} spacing={3}>DATA</Mono></div>
          <div style={{ opacity: Math.max(0.3, bkP) }}><Mono size={20} color={c.accent} weight={700} spacing={3}>BACKUP · REBUILDS LOST PIECES</Mono></div>
        </div>
      </div>
    </>
  );
};

/* -------------------------------------------------------------- 07 twist */
const LEVELS = [
  { k: "L", v: 7 },
  { k: "M", v: 15 },
  { k: "Q", v: 25 },
  { k: "H", v: 30 },
];
export const Twist: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("twist").startFrame;
  const tFour = wf("twist", "four") - s0;
  const at = LEVELS.map((l) => wf("twist", l.k) - s0);
  const tLogo = wf("twist", "logo") - s0;
  const box = pop(f, -4, 200, 14);
  let lvl = -1;
  at.forEach((t, i) => {
    if (f >= t - 3) lvl = i;
  });
  const cur = lvl >= 0 ? LEVELS[lvl] : null;
  const logo = prog(f, tLogo - 3, 10);
  const bump = lvl >= 0 ? 1 + 0.08 * Math.max(0, 1 - (f - (at[lvl] - 3)) / 8) : 1;
  const fourP = prog(f, tFour - 3, 8);
  return (
    <>
      <Headline kicker="07 / THE TWIST" title="How much can it" accent="lose?" p={prog(f, -4, 10)} />
      <div style={{ position: "absolute", left: 60, top: 430, width: 430, height: 430, opacity: Math.min(1, box) }}>
        <QR size={430} damage={cur ? (cur.v / 100) * (1 - logo) : 0} hole={logo} />
      </div>
      {/* right: the counter (starts on the first real value) + logo card */}
      <div style={{ position: "absolute", left: 520, right: 60, top: 430, height: 250, ...card(0.25 + (cur ? 0.4 : 0)), padding: "22px 28px", boxSizing: "border-box", opacity: Math.min(1, box) }}>
        <Mono size={22} color={c.muted} weight={700} spacing={4}>{cur ? `LEVEL ${cur.k} CAN LOSE` : "IT CAN LOSE"}</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 120, letterSpacing: -4, lineHeight: 1.1, color: cur ? c.accent : c.text, transform: `scale(${bump})`, transformOrigin: "left center" }}>
          {cur ? `${lvl === 3 ? "≤" : ""}${cur.v}%` : <>?<span style={{ color: c.amber }}>%</span></>}
        </div>
      </div>
      <div style={{ position: "absolute", left: 520, right: 60, top: 700, height: 160, ...card(logo * 0.6), padding: "20px 28px", boxSizing: "border-box", opacity: Math.min(1, box) * lerp(0.45, 1, logo), display: "flex", alignItems: "center", gap: 18 }}>
        <div style={{ width: 84, height: 84, borderRadius: 18, background: c.bg, border: `3px solid ${logo > 0.5 ? c.accent : ink(0.2)}`, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.sans, fontWeight: 800, fontSize: 52, color: logo > 0.5 ? c.accent : ink(0.3) }}>B</div>
        <div>
          <Mono size={22} color={logo > 0.5 ? c.accent : c.muted} weight={700} spacing={3}>{logo > 0.5 ? "LOGO FITS ✓" : "A LOGO?"}</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 34, color: logo > 0.5 ? c.text : ink(0.45), marginTop: 4 }}>in the middle</div>
        </div>
      </div>
      {/* the four levels as bars: outlines from frame 0, fill on each letter */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 890, height: 340, ...card(0.1), padding: "22px 40px 18px", boxSizing: "border-box", opacity: Math.min(1, box) }}>
        <Mono size={22} color={fourP > 0.5 ? c.accent : c.muted} weight={700} spacing={4}>4 LEVELS · HOW MUCH IT CAN FIX</Mono>
        <div style={{ display: "flex", justifyContent: "space-around", alignItems: "flex-end", height: 200, marginTop: 14 }}>
          {LEVELS.map((l, i) => {
            const p = prog(f, at[i] - 3, 10);
            const hMax = 200 * (l.v / 30);
            const hot = lvl === i && logo < 0.5;
            return (
              <div key={l.k} style={{ width: 150, height: hMax, borderRadius: 14, border: `2px ${p > 0.02 ? "solid" : "dashed"} ${p > 0.02 ? c.accent : ink(0.2)}`, position: "relative", overflow: "hidden", boxShadow: hot ? `0 0 30px ${alpha(c.accent, 0.5)}` : "none" }}>
                <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: `${p * 100}%`, background: hot || (i === 3 && p > 0.5) ? c.accent : alpha(c.accent, 0.45) }} />
              </div>
            );
          })}
        </div>
        <div style={{ display: "flex", justifyContent: "space-around", marginTop: 10 }}>
          {LEVELS.map((l, i) => {
            const p = prog(f, at[i] - 3, 8);
            return (
              <div key={l.k} style={{ width: 150, textAlign: "center" }}>
                <Mono size={26} color={p > 0.5 ? c.text : ink(0.35)} weight={700}>{l.k} · {l.v}%</Mono>
              </div>
            );
          })}
        </div>
      </div>
    </>
  );
};

/* ------------------------------------------------------------ 08 step 4 scan */
export const Scan: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("scan").startFrame;
  const tCorners = wf("scan", "corners") - s0;
  const tNever = wf("scan", "never") - s0;
  const tReads = wf("scan", "reads") - s0;
  const tFixes = wf("scan", "fixes") - s0;
  const tOpens = wf("scan", "opens") - s0;
  const box = pop(f, -4, 200, 14);
  const corn = prog(f, tCorners - 3, 8);
  const nev = pop(f, tNever - 3, 220, 13);
  const sweep = f < tReads - 3 ? null : Math.min(1.01, (f - (tReads - 3)) / 30);
  const fix = prog(f, tFixes - 3, 12);
  const open = prog(f, tOpens - 3, 8);
  const QS = 410;
  return (
    <>
      <Headline kicker="08 / STEP 4" title="Scan and" accent="fix" p={prog(f, -4, 10)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 430, height: 560, ...card(0.12), opacity: Math.min(1, box) }}>
        <div style={{ position: "absolute", left: (960 - QS) / 2, top: 34, width: QS, height: QS }}>
          <QR size={QS} tear={1} fix={fix} finder={corn} scan={sweep} />
          <Viewfinder w={QS} h={QS} col={corn > 0.5 ? c.accent : ink(0.5)} pulse={open} />
        </div>
        <div style={{ position: "absolute", left: 0, right: 0, bottom: 22, display: "flex", justifyContent: "center", gap: 14 }}>
          <span style={{ ...plate(c.red), fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, color: c.red, opacity: Math.max(0.0, Math.min(1, nev)) * (1 - fix), transform: `scale(${lerp(0.85, 1, Math.min(1, nev))})`, display: "inline-block", whiteSpace: "nowrap" }}>NEVER COVER THE 3 CORNERS ✗</span>
        </div>
        <div style={{ position: "absolute", left: 0, right: 0, bottom: 22, display: "flex", justifyContent: "center", opacity: fix }}>
          <Chip text="BROKEN SQUARES FIXED ✓" col={c.accent} p={fix} solid size={24} />
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1020, height: 200, ...card(open * 0.7), padding: "24px 30px", boxSizing: "border-box", opacity: Math.min(1, box) }}>
        <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
          <Svg d={I.phone} col={open > 0.5 ? c.accent : c.muted} size={36} />
          <Mono size={22} color={open > 0.5 ? c.accent : c.muted} weight={700} spacing={4}>{open > 0.5 ? "LINK OPENED ✓" : "FIND · READ · FIX · OPEN"}</Mono>
        </div>
        <div style={{ marginTop: 16, display: "flex", alignItems: "center", gap: 14 }}>
          <Svg d={I.link} col={open > 0.5 ? c.accent : ink(0.3)} size={40} />
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 38, color: open > 0.5 ? c.text : ink(0.3), whiteSpace: "nowrap" }}>{LINK}</span>
        </div>
      </div>
    </>
  );
};

/* -------------------------------------------------------------- 09 recap */
export const Recap: React.FC = () => {
  const f = useCurrentFrame();
  // rendered 14 frames ahead (Video.tsx) so the say-this card + first row are already in on the first recap frame
  const s0 = sceneOf("recap").startFrame - 14;
  const tBits = wf("recap", "bits") - s0;
  const tFinder = wf("recap", "finder") - s0;
  const tBackup = wf("recap", "backup") - s0;
  const tScan = wf("recap", "scan") - s0;
  const tOne = wf("recap", "one") - s0;
  const bar = pop(f, 4, 180, 14);
  const ok = pop(f, tOne - 4, 220, 11);
  return (
    <>
      <InterviewSayThis
        items={[
          { title: "1. Turn the link into bits", sub: "dark square = 1, light = 0", at: Math.min(tBits - 6, 8) },
          { title: "2. Add 3 finder squares", sub: "where it is, which way is up", at: tFinder - 6 },
          { title: "3. Add backup data", sub: "Reed-Solomon error correction", at: tBackup - 6 },
          { title: "4. Scan and fix", sub: "up to 30% lost, still opens", at: tScan - 6 },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1000, height: 200, ...card(0.1 + Math.min(1, ok) * 0.5), padding: "20px 32px", boxSizing: "border-box", opacity: Math.min(1, bar), transform: `scale(${lerp(0.94, 1, Math.min(1, bar))})`, display: "flex", alignItems: "center", gap: 26 }}>
        <QR size={150} tear={1} fix={1} />
        <div style={{ display: "flex", alignItems: "center", gap: 14, opacity: lerp(0.45, 1, Math.min(1, ok)) }}>
          <Svg d={I.check} col={c.accent} size={44} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: c.text, lineHeight: 1.1 }}>Four steps,<br /><span style={{ color: c.accent }}>one QR code</span></span>
        </div>
      </div>
    </>
  );
};

/* ---------------------------------------------------------------- 10 cta */
export const Cta: React.FC = () => {
  // rendered 20 frames ahead (Video.tsx) so the title + comment box are already in on the first CTA frame
  const f = useCurrentFrame();
  const s0 = sceneOf("cta").startFrame - 20;
  const tC = wf("cta", "comment") - s0;
  const tF = wf("cta", "follow") - s0;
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
      <CtaScene kicker="10 / YOUR TURN" line1="Could you explain" accent="QR codes?" typedText="bits, corners, backup" tComment={tC} tFollow={tF} />
    </>
  );
};

export { QR, TornPiece, Viewfinder, PAPER, INK };
