import React from "react";
import { AbsoluteFill, Audio, Easing, interpolate, staticFile, useCurrentFrame } from "remotion";
import { CTA_TEXT, GOLD, HOOK_A, HOOK_B, HOOK_GOLD, SUBTITLE, SUB_GOLD } from "./config";
import {
  BUBBLE, CAPTIONS, CTA_START, DURATION_S, FIG_S, FPS, GROUND_Y, ROCK_H, ROCK_L, ROCK_R,
  SNAP, TRIES, camera, figureAt, hash01, lanternAt, lanternGlow, rockTop, smooth, toWorld, triesDone, windAt,
} from "./sim";
import type { Cam } from "./sim";
import { StickRig } from "./StickRig";
import { useFonts } from "./useFonts";

const clamp = { extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const };

const Hills: React.FC = () => (
  <g>
    <path d="M -800 980 L -200 780 L 180 860 L 520 700 L 880 820 L 1280 640 L 1700 760 L 2200 680 L 2800 820 L 3300 700 L 3800 800 L 3800 2000 L -800 2000 Z" fill="#0B0C10" />
    <path d="M -800 1180 L -100 980 L 400 1100 L 860 940 L 1300 1080 L 1780 900 L 2300 1040 L 2800 960 L 3300 1060 L 3800 980 L 3800 2000 L -800 2000 Z" fill="#0F1016" />
    <path d="M -800 1380 L 40 1220 L 520 1320 L 900 1240 L 1300 1330 L 1700 1250 L 2100 1330 L 2500 1230 L 2900 1310 L 3400 1250 L 3800 1300 L 3800 2000 L -800 2000 Z" fill="#13141B" />
  </g>
);

const Dawn: React.FC<{ t: number }> = ({ t }) => {
  const k = 0.45 + 0.55 * smooth((t - SNAP) / 6);
  return <ellipse cx={2650} cy={1260} rx={900} ry={520} fill="url(#dawn)" opacity={k} />;
};

const Floor: React.FC = () => {
  const y = GROUND_Y;
  return (
    <g>
      <path d={`M -900 ${y + 80} L 3800 ${y + 40} L 3800 ${y - 70} L -900 ${y - 40} Z`} fill="#1A1A20" />
      <path d={`M -900 ${y + 20} L 3800 ${y - 8} L 3800 ${y - 44} L -900 ${y - 18} Z`} fill="#22222A" />
      <line x1={-900} y1={y - 18} x2={3800} y2={y - 44} stroke="#2A2A32" strokeWidth={3} />
      <path d={`M -900 ${y + 80} L 3800 ${y + 40} L 3800 3200 L -900 3200 Z`} fill="#0C0C10" />
    </g>
  );
};

/** Lamp posts along the road: each one lights up once he has carried the lantern past it. */
const LAMPS = Array.from({ length: 10 }).map((_, i) => 1060 + i * 260);
const Roadside: React.FC<{ t: number }> = ({ t }) => {
  const fx = figureAt(t).x;
  return (
    <g>
      {Array.from({ length: 52 }).map((_, i) => (
        <rect key={`d${i}`} x={-400 + i * 90} y={GROUND_Y - 10} width={36} height={5} rx={1.5} fill="#3E3E48" />
      ))}
      {LAMPS.map((x, i) => {
        const on = t >= SNAP ? smooth((fx - (x - 30)) / 60) : 0;
        return (
          <g key={`l${i}`}>
            <line x1={x} y1={GROUND_Y - 36} x2={x} y2={GROUND_Y - 230} stroke="#4A4A55" strokeWidth={7} strokeLinecap="round" />
            <line x1={x} y1={GROUND_Y - 230} x2={x + 26} y2={GROUND_Y - 237} stroke="#4A4A55" strokeWidth={6} strokeLinecap="round" />
            <circle cx={x + 28} cy={GROUND_Y - 226} r={70} fill="url(#lampGlow)" opacity={on} />
            <circle cx={x + 28} cy={GROUND_Y - 226} r={8} fill={on > 0.05 ? GOLD : "#3A3A44"} opacity={0.35 + 0.65 * on} />
          </g>
        );
      })}
      {Array.from({ length: 40 }).map((_, i) => {
        const x = -140 + i * 95 + (i % 2 === 0 ? -40 : 40);
        if (x > ROCK_L - 60 && x < ROCK_R + 40) return null;
        const s = 10 + (i % 5) * 3;
        const a = ((i * 17) % 40) - 20;
        const yOff = i % 2 === 0 ? 18 : -8;
        return (
          <g key={`r${i}`} transform={`translate(${x}, ${GROUND_Y + yOff}) rotate(${a})`}>
            <ellipse cx={0} cy={6} rx={s * 1.4} ry={5} fill="#000" opacity={0.3} />
            <path d={`M ${-s} 4 L ${-s * 0.6} ${-s * 0.7} L ${s * 0.3} ${-s} L ${s} ${-s * 0.2} L ${s * 0.5} 6 Z`} fill="#2A2A32" stroke="#1C1C22" strokeWidth={1.5} />
          </g>
        );
      })}
    </g>
  );
};

/** The hidden rock: dark in the fog, flashes on each stumble, gold-rimmed once the lantern lights it. */
const Rock: React.FC<{ t: number }> = ({ t }) => {
  const pts: string[] = [];
  for (let i = 0; i <= 24; i++) { const x = ROCK_L + (ROCK_R - ROCK_L) * (i / 24); pts.push(`${x.toFixed(1)} ${(GROUND_Y + 4 - rockTop(x) - (i % 3 === 1 ? 3 : 0)).toFixed(1)}`); }
  const d = `M ${ROCK_L - 6} ${GROUND_Y + 8} L ${pts.join(" L ")} L ${ROCK_R + 6} ${GROUND_Y + 8} Z`;
  let flash = 0;
  for (const tr of TRIES) { const a = t - tr; if (a >= 0 && a < 0.9) flash = Math.max(flash, 1 - a / 0.9); }
  const L = lanternAt(t);
  const near = lanternGlow(t) * smooth(1 - (Math.abs(L.x - (ROCK_L + ROCK_R) / 2) - 120) / 260);
  return (
    <g>
      <ellipse cx={(ROCK_L + ROCK_R) / 2} cy={GROUND_Y + 8} rx={(ROCK_R - ROCK_L) / 2 + 20} ry={9} fill="#000" opacity={0.45} />
      <path d={d} fill="#1E1E25" stroke="#2C2C35" strokeWidth={3} />
      <path d={`M ${ROCK_L + 30} ${GROUND_Y - ROCK_H * 0.55} L ${ROCK_L + 60} ${GROUND_Y - ROCK_H * 0.35} L ${ROCK_L + 52} ${GROUND_Y - 10}`} stroke="#15151B" strokeWidth={3} fill="none" />
      <path d={d} fill="none" stroke="#C9CBD3" strokeWidth={4} opacity={0.8 * flash} />
      <path d={d} fill="none" stroke={GOLD} strokeWidth={4} opacity={0.9 * near} />
    </g>
  );
};

/** Drifting fog banks. Front layer is cut open around the lantern. */
const FogBank: React.FC<{ t: number; seed: number; n: number; y0: number; y1: number; rx: number; op: number; speed: number }> = ({ t, seed, n, y0, y1, rx, op, speed }) => (
  <g>
    {Array.from({ length: n }).map((_, i) => {
      const span = 4600;
      const x = -900 + ((hash01(i + seed) * span + t * speed * (0.6 + 0.8 * hash01(i + seed + 7)) + 0) % span);
      const y = y0 + hash01(i + seed + 3) * (y1 - y0) + Math.sin(t * 0.5 + i) * 14;
      const r = rx * (0.7 + 0.6 * hash01(i + seed + 11));
      return <ellipse key={i} cx={x} cy={y} rx={r} ry={r * 0.32} fill="url(#fogPuff)" opacity={op * (0.7 + 0.3 * hash01(i + seed + 13))} />;
    })}
  </g>
);

const Lantern: React.FC<{ t: number }> = ({ t }) => {
  const L = lanternAt(t);
  const g = lanternGlow(t);
  const swing = L.held ? Math.sin(t * 3.1) * 5 : 0;
  const bx = L.x + swing, by = L.y + 14;
  return (
    <g>
      {g > 0.01 && <circle cx={bx} cy={by + 22} r={300 * (0.6 + 0.4 * g)} fill="url(#lanternGlow)" opacity={Math.min(1, g)} />}
      <path d={`M ${L.x - 10} ${L.y + 14} Q ${L.x} ${L.y - 8} ${L.x + 10} ${L.y + 14}`} stroke="#8A8A96" strokeWidth={4} fill="none" />
      <rect x={bx - 18} y={by} width={36} height={8} rx={3} fill="#3A3A44" />
      <rect x={bx - 15} y={by + 8} width={30} height={34} rx={6} fill={g > 0.05 ? "#FFE7A3" : "#2A2A33"} stroke="#5A5A66" strokeWidth={3} opacity={1} />
      {g > 0.05 && <ellipse cx={bx} cy={by + 26} rx={6 + 1.5 * Math.sin(t * 17)} ry={10} fill={GOLD} filter="url(#goldBloom)" opacity={Math.min(1, g)} />}
      <rect x={bx - 18} y={by + 42} width={36} height={7} rx={3} fill="#3A3A44" />
    </g>
  );
};

/** The patch of road the lantern shows: one step ahead, lit gold. */
const StepLight: React.FC<{ t: number }> = ({ t }) => {
  const g = lanternGlow(t);
  if (g < 0.02 || t < INSPECT_END_LIGHT) return null;
  const L = lanternAt(t);
  const k = smooth((t - INSPECT_END_LIGHT) / 0.8);
  const x = L.x + 40;
  return <ellipse cx={x} cy={GROUND_Y - 4} rx={110} ry={20} fill="url(#stepGlow)" opacity={k * Math.min(1, g)} />;
};
const INSPECT_END_LIGHT = 22.4;

const Scarf: React.FC<{ t: number }> = ({ t }) => {
  const f = figureAt(t);
  const n = toWorld(f, [f.j.neck[0], f.j.neck[1] + 6]);
  const w = Math.max(0.1, windAt(t));
  const L = 70 + 70 * w;
  const seg = (k: number) => ({ x: n.x - L * k * (0.9 + 0.1 * Math.cos(t * 8)), y: n.y + 6 + Math.sin(t * 6 - k * 5) * 12 * w * k + 30 * k * (1.2 - w * 0.6) });
  const p1 = seg(0.5), p2 = seg(1);
  return <path d={`M ${n.x} ${n.y} Q ${p1.x} ${p1.y} ${p2.x} ${p2.y}`} stroke={GOLD} strokeWidth={10} strokeLinecap="round" fill="none" />;
};

const BumpDust: React.FC<{ t: number }> = ({ t }) => (
  <g>
    {TRIES.map((tr, i) => {
      const a = t - tr;
      if (a < 0 || a > 1.1) return null;
      const k = a / 1.1;
      return (
        <g key={i} opacity={0.6 * (1 - k)}>
          {[0, 1, 2, 3, 4, 5, 6].map((m) => (
            <circle key={m} cx={ROCK_L - 10 - m * 16 - k * 90} cy={GROUND_Y - 10 - k * (10 + m * 8)} r={9 + k * 18} fill="#7A7A84" />
          ))}
          {/* impact star where the toe hits */}
          {a < 0.35 && <path d={`M ${ROCK_L - 4} ${GROUND_Y - 46} m -26 0 l 52 0 m -26 -26 l 0 52 m -18 -18 l 36 36 m 0 -36 l -36 36`} stroke="#E4E4E7" strokeWidth={4} strokeLinecap="round" opacity={1 - a / 0.35} />}
        </g>
      );
    })}
  </g>
);

const SnapBurst: React.FC<{ t: number }> = ({ t }) => {
  const a = t - SNAP;
  if (a < 0 || a > 1.0) return null;
  const B = lanternAt(SNAP);
  const k = a / 1.0;
  return (
    <g>
      <circle cx={B.x} cy={B.y + 36} r={30 + k * 260} fill="none" stroke={GOLD} strokeWidth={6} opacity={0.7 * (1 - k)} />
      <circle cx={B.x} cy={B.y + 36} r={50} fill={GOLD} opacity={0.4 * (1 - k)} filter="url(#goldBloom)" />
      {Array.from({ length: 18 }).map((_, i) => {
        const ang = (i / 18) * Math.PI * 2 + hash01(i) * 0.4;
        const sp = 180 + hash01(i + 5) * 240;
        const x = B.x + Math.cos(ang) * sp * a;
        const y = B.y + 36 + Math.sin(ang) * sp * a + 300 * a * a;
        return <circle key={i} cx={x} cy={y} r={5 * (1 - k) + 1} fill={GOLD} opacity={1 - k} />;
      })}
    </g>
  );
};

const Motes: React.FC<{ t: number }> = ({ t }) => {
  const gold = smooth((t - SNAP) / 3);
  return (
    <g>
      {Array.from({ length: 60 }).map((_, i) => {
        const px = -300 + hash01(i + 1) * 3600;
        const py = 700 + hash01(i + 9) * 1100;
        const drift = (t * (14 + hash01(i + 17) * 24) + hash01(i + 23) * 800) % 900;
        const gilded = gold > 0.2 && hash01(i + 41) > 0.65;
        return <circle key={i} cx={px + Math.sin(t * 0.6 + i) * 16} cy={py - drift * 0.3} r={1.4 + hash01(i + 31) * 2.2} fill={gilded ? GOLD : "#D4D4D8"} opacity={0.2 + hash01(i + 47) * 0.3} />;
      })}
    </g>
  );
};

export const World: React.FC<{ t: number; camOverride?: Cam }> = ({ t, camOverride }) => {
  const fig = figureAt(t);
  const cam = camOverride ?? camera(t);
  const tx = 540 - cam.cx * cam.s + cam.shakeX;
  const ty = 960 - cam.cy * cam.s + cam.shakeY;
  const L = lanternAt(t);
  const g = lanternGlow(t);
  const hole = 70 + 230 * Math.min(1.2, g) + 90 * smooth((t - SNAP) / 1.0);
  const fogDen = 1 - 0.15 * smooth((t - SNAP) / 8);
  const wind = 18 + 30 * windAt(t);
  return (
    <div style={{ position: "absolute", inset: 0, transform: `translate(${tx}px, ${ty}px) scale(${cam.s})`, transformOrigin: "0 0" }}>
      <svg width={1080} height={1920} viewBox="0 0 1080 1920" overflow="visible">
        <defs>
          <filter id="rigGlow" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur stdDeviation="2.2" result="b" />
            <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
          </filter>
          <filter id="goldBloom" x="-80%" y="-80%" width="260%" height="260%">
            <feGaussianBlur stdDeviation="10" result="b" />
            <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
          </filter>
          <linearGradient id="skyGrad" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#060709" />
            <stop offset="55%" stopColor="#0C0D12" />
            <stop offset="100%" stopColor="#15151C" />
          </linearGradient>
          <radialGradient id="dawn" cx="50%" cy="50%" r="50%">
            <stop offset="0%" stopColor={GOLD} stopOpacity={0.16} />
            <stop offset="100%" stopColor={GOLD} stopOpacity={0} />
          </radialGradient>
          <radialGradient id="fogPuff" cx="50%" cy="50%" r="50%">
            <stop offset="0%" stopColor="#A9AEBB" stopOpacity={0.55} />
            <stop offset="60%" stopColor="#A9AEBB" stopOpacity={0.25} />
            <stop offset="100%" stopColor="#A9AEBB" stopOpacity={0} />
          </radialGradient>
          <radialGradient id="lanternGlow" cx="50%" cy="50%" r="50%">
            <stop offset="0%" stopColor="#FFD45C" stopOpacity={0.38} />
            <stop offset="35%" stopColor={GOLD} stopOpacity={0.2} />
            <stop offset="100%" stopColor={GOLD} stopOpacity={0} />
          </radialGradient>
          <radialGradient id="lampGlow" cx="50%" cy="50%" r="50%">
            <stop offset="0%" stopColor={GOLD} stopOpacity={0.5} />
            <stop offset="100%" stopColor={GOLD} stopOpacity={0} />
          </radialGradient>
          <radialGradient id="stepGlow" cx="50%" cy="50%" r="50%">
            <stop offset="0%" stopColor={GOLD} stopOpacity={0.75} />
            <stop offset="100%" stopColor={GOLD} stopOpacity={0} />
          </radialGradient>
          <radialGradient id="holeGrad" gradientUnits="userSpaceOnUse" cx={L.x} cy={L.y + 30} r={Math.max(1, hole)}>
            <stop offset="0%" stopColor="#000" />
            <stop offset="55%" stopColor="#000" />
            <stop offset="100%" stopColor="#fff" />
          </radialGradient>
          <mask id="fogHole" maskUnits="userSpaceOnUse" x={-2000} y={-2000} width={8000} height={6000}>
            <rect x={-2000} y={-2000} width={8000} height={6000} fill={g > 0.01 ? "url(#holeGrad)" : "#fff"} />
          </mask>
        </defs>

        {/* Oversized backdrop (150%), extends well past any camera push */}
        <g transform="translate(540 960) scale(1.50) translate(-540 -960)">
          <rect x={-1200} y={-800} width={5000} height={4000} fill="#060709" />
          <rect x={-1200} y={-800} width={5000} height={4000} fill="url(#skyGrad)" />
        </g>
        <Dawn t={t} />
        <Hills />
        {/* distant haze: the fog swallows the hills */}
        <rect x={-1500} y={600} width={6000} height={1200} fill="#8E93A0" opacity={0.07 * fogDen} />
        <FogBank t={t} seed={500} n={16} y0={1150} y1={1520} rx={520} op={0.5 * fogDen} speed={-wind} />
        <Floor />
        <Roadside t={t} />
        <Motes t={t} />
        <Rock t={t} />
        <StepLight t={t} />
        <BumpDust t={t} />
        <ellipse cx={fig.x} cy={GROUND_Y - (t >= SNAP ? rockTop(fig.x) : 0) + 4} rx={40} ry={9} fill="#000" opacity={0.42} />
        <StickRig x={fig.x} y={fig.y} j={fig.j} facing={fig.facing} scale={FIG_S} />
        <Scarf t={t} />
        <Lantern t={t} />
        {/* front fog rolls across the figure; the lantern burns a hole through it */}
        <g mask="url(#fogHole)">
          <FogBank t={t} seed={900} n={14} y0={1380} y1={1720} rx={420} op={0.55 * fogDen} speed={-wind * 1.4} />
          <rect x={-1500} y={1100} width={6000} height={2400} fill="#9EA3AF" opacity={0.05 * fogDen} />
        </g>
        <SnapBurst t={t} />
      </svg>
    </div>
  );
};

// Captions sit with their text bottom ≥ 470px above the frame bottom.
const CAP_TOP = 1270;
const norm = (w: string) => w.replace(/[^A-Z0-9']/gi, "").toUpperCase();

export const GoldWords: React.FC<{ text: string; gold: string[]; style?: React.CSSProperties }> = ({ text, gold, style }) => {
  const g = gold.map(norm);
  const words = text.split(" ");
  return (
    <span style={{ color: "#FFFFFF", ...style }}>
      {words.map((w, i) => (
        <span key={i} style={{ color: g.includes(norm(w)) ? GOLD : "#FFFFFF", textShadow: g.includes(norm(w)) ? "0 0 28px rgba(245,183,0,0.5)" : undefined }}>
          {w}{i < words.length - 1 ? " " : ""}
        </span>
      ))}
    </span>
  );
};

const Caption: React.FC<{ t: number }> = ({ t }) => {
  const c = CAPTIONS.find((x) => t >= x.s && t < x.e);
  if (!c) return null;
  const local = t - c.s;
  const pop = interpolate(local, [0, 0.12, 0.22], [0.84, 1.07, 1], clamp);
  const words = c.text.split(" ");
  const gold = (c.gold ?? []).map(norm);
  const long = c.text.length > 22;
  return (
    <div style={{ position: "absolute", top: CAP_TOP, left: 0, right: 0, height: 170, display: "flex", alignItems: "center", justifyContent: "center" }}>
      <div
        style={{
          fontFamily: "BebasNeue", fontSize: long ? 66 : 88, lineHeight: 1.05, letterSpacing: 1.8, textAlign: "center", maxWidth: 820,
          color: "#FFFFFF", transform: `scale(${pop})`, WebkitTextStroke: "3px #000", paintOrder: "stroke fill",
          textShadow: "0 6px 0 #000, 0 0 26px rgba(0,0,0,0.9)",
        }}
      >
        {words.map((w, i) => (
          <span key={i} style={{ color: gold.includes(norm(w)) ? GOLD : "#FFFFFF" }}>
            {w}{i < words.length - 1 ? " " : ""}
          </span>
        ))}
      </div>
    </div>
  );
};

const TriesHud: React.FC<{ t: number }> = ({ t }) => {
  const n = triesDone(t);
  const appear = interpolate(t, [0.6, 1.0], [0, 1], clamp);
  const fade = interpolate(t, [SNAP + 0.4, SNAP + 1.4], [1, 0], clamp);
  if (fade <= 0.01) return null;
  const bump = TRIES.reduce((acc, x) => (t >= x && t < x + 0.25 ? 1 + 0.12 * (1 - (t - x) / 0.25) : acc), 1);
  return (
    <div style={{ position: "absolute", top: 304, left: 0, right: 0, display: "flex", justifyContent: "center", opacity: appear * fade }}>
      <div style={{ display: "flex", flexDirection: "column", alignItems: "center", padding: "8px 36px 4px", borderRadius: 18, background: "rgba(12,12,16,0.88)", border: "3px solid #2A2A30", boxShadow: "0 8px 20px rgba(0,0,0,0.5)" }}>
        <div style={{ fontFamily: "Montserrat", fontSize: 28, letterSpacing: 8, color: "#A1A1AA", lineHeight: 1 }}>STUMBLES</div>
        <div style={{ fontFamily: "BebasNeue", fontSize: 152, lineHeight: 0.9, letterSpacing: 2, color: "#FFFFFF", transform: `scale(${bump})` }}>
          {`0${n}`}
        </div>
      </div>
    </div>
  );
};

const Callout: React.FC<{ t: number }> = ({ t }) => {
  if (t < BUBBLE.s || t > BUBBLE.e) return null;
  const op = interpolate(t, [BUBBLE.s, BUBBLE.s + 0.25, BUBBLE.e - 0.3, BUBBLE.e], [0, 1, 1, 0], clamp);
  return (
    <div style={{ position: "absolute", top: 640, left: 140, width: 560, display: "flex", justifyContent: "center", opacity: op }}>
      <div style={{ position: "relative", padding: "18px 36px 20px", borderRadius: 22, background: "rgba(8,8,11,0.9)", border: "4px solid #6B6B74", fontFamily: "BebasNeue", fontSize: 80, letterSpacing: 1.5, color: "#E4E4E7", boxShadow: "0 8px 22px rgba(0,0,0,0.6)", textAlign: "center", whiteSpace: "nowrap" }}>
        {BUBBLE.text}
        <div style={{ position: "absolute", left: "50%", bottom: -22, width: 0, height: 0, marginLeft: -16, borderLeft: "16px solid transparent", borderRight: "16px solid transparent", borderTop: "22px solid #6B6B74" }} />
      </div>
    </div>
  );
};

const LightLeak: React.FC<{ t: number }> = ({ t }) => {
  const k = (0.45 + 0.55 * smooth((t - SNAP) / 2.5)) * (0.85 + 0.15 * Math.sin(t * 0.9));
  if (k <= 0.001) return null;
  return <div style={{ position: "absolute", inset: 0, opacity: k, background: "radial-gradient(ellipse 60% 40% at 100% 18%, rgba(245,183,0,0.10), rgba(245,183,0,0) 70%)", pointerEvents: "none" }} />;
};

export const Overlay: React.FC<{ t: number; showHud?: boolean; showCaptions?: boolean; showCta?: boolean }> = ({ t, showHud = true, showCaptions = true, showCta = true }) => (
  <>
    <LightLeak t={t} />
    <div style={{ position: "absolute", top: 72, left: 0, right: 0, display: "flex", flexDirection: "column", alignItems: "center", gap: 4 }}>
      <div style={{ fontFamily: "BebasNeue", fontSize: 100, letterSpacing: 2, lineHeight: 0.92, display: "flex", flexDirection: "column", alignItems: "center" }}>
        <GoldWords text={HOOK_A} gold={HOOK_GOLD} style={{ WebkitTextStroke: "3px #000", paintOrder: "stroke fill" }} />
        <GoldWords text={HOOK_B} gold={HOOK_GOLD} style={{ WebkitTextStroke: "3px #000", paintOrder: "stroke fill" }} />
      </div>
      {t < 3.5 && <div style={{ fontFamily: "Montserrat", fontSize: 28, letterSpacing: 5, color: "#E4E4E7", marginTop: 4 }}><GoldWords text={SUBTITLE} gold={SUB_GOLD} /></div>}
    </div>
    {showHud && <TriesHud t={t} />}
    <Callout t={t} />
    {showCaptions && <Caption t={t} />}
    {showCta && t >= CTA_START && t <= DURATION_S + 0.01 && (
      <div style={{ position: "absolute", top: CAP_TOP + 30, left: 0, right: 0, display: "flex", justifyContent: "center", opacity: interpolate(t, [CTA_START, CTA_START + 0.2], [0, 1], clamp) }}>
        <div style={{ fontFamily: "BebasNeue", fontSize: 76, letterSpacing: 3, color: "#0A0A0D", background: GOLD, padding: "8px 34px 4px", borderRadius: 14, boxShadow: "0 0 24px rgba(245,183,0,0.45)", transform: `scale(${interpolate(t, [CTA_START, CTA_START + 0.15, CTA_START + 0.3], [0.8, 1.06, 1], { ...clamp, easing: Easing.out(Easing.quad) })})` }}>
          {CTA_TEXT}
        </div>
      </div>
    )}
  </>
);

export const LanternShort: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame();
  const t = frame / FPS;
  return (
    <AbsoluteFill style={{ backgroundColor: "#050507" }}>
      <Audio src={staticFile("audio/short09_master.wav")} />
      <World t={t} />
      <Overlay t={t} />
    </AbsoluteFill>
  );
};
