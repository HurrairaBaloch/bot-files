import React from "react";
import { AbsoluteFill, Audio, Easing, interpolate, staticFile, useCurrentFrame } from "remotion";
import { CTA_TEXT, GOLD, HOOK, HOOK_GOLD, SUBTITLE, SUB_GOLD } from "./config";
import {
  BUBBLE, CAPTIONS, CTA_START, DOOR_H, DOOR_L, DOOR_R, DURATION_S, FIG_S, FPS, GROUND_Y, LOOP_D, SNAP, TRIES, WALL_L, WALL_R,
  camera, doorOpen, doorRattle, figureAt, goldLand, hash01, signGlow, smooth, toWorld, triesDone,
} from "./sim";
import type { Cam } from "./sim";
import { StickRig } from "./StickRig";
import { useFonts } from "./useFonts";

const clamp = { extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const };

const Skyline: React.FC = () => (
  <g>
    <path d="M -800 1000 L -300 860 L 200 930 L 640 800 L 1100 900 L 1600 760 L 2100 880 L 2600 780 L 3100 900 L 3800 820 L 3800 2000 L -800 2000 Z" fill="#0C1018" />
    <path d="M -800 1240 L -100 1080 L 420 1180 L 900 1060 L 1400 1170 L 1900 1050 L 2400 1160 L 2900 1080 L 3400 1150 L 3800 1100 L 3800 2000 L -800 2000 Z" fill="#111622" />
  </g>
);

const Floor: React.FC<{ t: number }> = ({ t }) => {
  const y = GROUND_Y;
  const g = goldLand(t);
  return (
    <g>
      <path d={`M -900 ${y + 80} L 3800 ${y + 40} L 3800 ${y - 70} L -900 ${y - 40} Z`} fill="#1A1D26" />
      <path d={`M -900 ${y + 20} L 3800 ${y - 8} L 3800 ${y - 44} L -900 ${y - 18} Z`} fill="#232733" />
      <path d={`M -900 ${y + 80} L 3800 ${y + 40} L 3800 3200 L -900 3200 Z`} fill="#0B0D12" />
      {/* the warm side of the wall */}
      <rect x={WALL_R} y={y - 70} width={3000} height={160} fill="#5A4410" opacity={0.55 * g} />
      <rect x={WALL_R} y={y - 46} width={3000} height={8} fill={GOLD} opacity={0.35 * g} />
      {Array.from({ length: 52 }).map((_, i) => (
        <rect key={`d${i}`} x={-400 + i * 90} y={y - 10} width={36} height={5} rx={1.5} fill={-400 + i * 90 > WALL_R ? "#6A5520" : "#3E4150"} />
      ))}
    </g>
  );
};

/** Gold land behind the first door: a warm sky glow that floods in once the door opens. */
const GoldGlow: React.FC<{ t: number }> = ({ t }) => {
  const g = goldLand(t);
  return (
    <g>
      <ellipse cx={WALL_R + 700} cy={GROUND_Y - 300} rx={1100} ry={700} fill="url(#warmSky)" opacity={0.15 + 0.85 * g} />
      <rect x={WALL_R} y={-1500} width={3000} height={GROUND_Y + 1500 - 60} fill="#2A2208" opacity={0.35 * g} />
    </g>
  );
};

const Bricks: React.FC<{ x0: number; x1: number }> = ({ x0, x1 }) => {
  const rows = [];
  for (let r = 0; r < 34; r++) {
    const y = GROUND_Y - 40 - r * 56;
    rows.push(<line key={`h${r}`} x1={x0} y1={y} x2={x1} y2={y} stroke="#272B37" strokeWidth={3} />);
    for (let c = 0; c < 5; c++) {
      const x = x0 + ((r % 2) * 28) + c * 56;
      if (x > x0 + 4 && x < x1 - 4) rows.push(<line key={`v${r}-${c}`} x1={x} y1={y} x2={x} y2={y - 56} stroke="#272B37" strokeWidth={3} />);
    }
  }
  return <g>{rows}</g>;
};

/** A wall slab with a door. `open` 0..1 swings the panel toward the viewer around its right hinge. */
const WallDoor: React.FC<{ t: number; dx: number; open: number; glow: number; rattle: number; crack: number }> = ({ t, dx, open, glow, rattle, crack }) => {
  const L = DOOR_L + dx, R = DOOR_R + dx, top = GROUND_Y - DOOR_H;
  const w = R - L;
  const a = open * (Math.PI / 2) * 0.92;
  const freeX = R - w * Math.cos(a);
  const grow = 40 * Math.sin(a); // nearer edge looks taller
  const hx = (k: number) => R - (R - (L + 30)) * Math.cos(a) * k; // handle position along the panel
  const handleX = open > 0 ? hx(1) : L + 30 + rattle;
  const plaqueX = open > 0 ? R - (R - (L + 92)) * Math.cos(a) : L + 92 + rattle;
  const pw = 112 * (open > 0 ? Math.max(0.15, Math.cos(a)) : 1);
  return (
    <g>
      <rect x={WALL_L + dx} y={-2200} width={WALL_R - WALL_L} height={GROUND_Y + 2200 + 6} fill="#171A23" stroke="#2C3040" strokeWidth={4} />
      <Bricks x0={WALL_L + dx} x1={WALL_R + dx} />
      {/* door frame */}
      <rect x={L - 12} y={top - 14} width={w + 24} height={DOOR_H + 14} fill="#0E1016" stroke="#3A3F52" strokeWidth={6} />
      {/* light behind the door */}
      <rect x={L} y={top} width={w} height={DOOR_H} fill="url(#doorLight)" opacity={open > 0 ? Math.min(1, open * 1.4) : 0} />
      {/* crack of light under the closed door */}
      <rect x={L + 4} y={GROUND_Y - 8} width={w - 8} height={8} fill={GOLD} opacity={crack * (0.55 + 0.25 * Math.sin(t * 5))} filter="url(#goldBloom)" />
      {/* door panel */}
      <path
        d={`M ${R} ${top} L ${freeX + (open > 0 ? 0 : rattle)} ${top - grow} L ${freeX + (open > 0 ? 0 : rattle)} ${GROUND_Y + grow * 0.3} L ${R} ${GROUND_Y} Z`}
        fill="#4A3424" stroke="#1E140C" strokeWidth={5}
      />
      {open < 0.85 && (
        <>
          <path d={`M ${R - (R - (L + 24)) * Math.cos(a) + (open > 0 ? 0 : rattle)} ${top + 30} L ${R - 22 * Math.cos(a)} ${top + 30} L ${R - 22 * Math.cos(a)} ${top + DOOR_H * 0.4} L ${R - (R - (L + 24)) * Math.cos(a) + (open > 0 ? 0 : rattle)} ${top + DOOR_H * 0.4} Z`} fill="none" stroke="#2E2016" strokeWidth={4} />
          <path d={`M ${R - (R - (L + 24)) * Math.cos(a) + (open > 0 ? 0 : rattle)} ${top + DOOR_H * 0.5} L ${R - 22 * Math.cos(a)} ${top + DOOR_H * 0.5} L ${R - 22 * Math.cos(a)} ${top + DOOR_H - 40} L ${R - (R - (L + 24)) * Math.cos(a) + (open > 0 ? 0 : rattle)} ${top + DOOR_H - 40} Z`} fill="none" stroke="#2E2016" strokeWidth={4} />
          {/* PULL plaque */}
          <g transform={`translate(${plaqueX}, ${top + DOOR_H * 0.45})`}>
            {glow > 0.01 && <rect x={-pw / 2 - 18} y={-34} width={pw + 36} height={68} rx={14} fill={GOLD} opacity={0.35 * glow} filter="url(#goldBloom)" />}
            <rect x={-pw / 2} y={-24} width={pw} height={48} rx={7} fill={glow > 0.05 ? "#1A1306" : "#2B2E36"} stroke={glow > 0.05 ? GOLD : "#5B606C"} strokeWidth={4} />
            {pw > 60 && (
              <text x={0} y={14} textAnchor="middle" fontFamily="BebasNeue" fontSize={40} letterSpacing={3} fill={glow > 0.05 ? GOLD : "#8A8F9C"}>PULL</text>
            )}
          </g>
        </>
      )}
      {/* handle */}
      <rect x={handleX - 9} y={top + DOOR_H * 0.53} width={18} height={44} rx={8} fill={glow > 0.05 ? "#D9A21E" : "#8A8F9C"} stroke="#111" strokeWidth={3} />
    </g>
  );
};

/** Light rays pouring out of the open doorway toward the viewer side. */
const Rays: React.FC<{ t: number }> = ({ t }) => {
  const o = doorOpen(t);
  if (o <= 0.01) return null;
  const top = GROUND_Y - DOOR_H;
  const k = Math.min(1, o) * (0.85 + 0.15 * Math.sin(t * 3.3));
  return (
    <g opacity={k} style={{ mixBlendMode: "screen" }}>
      <path d={`M ${DOOR_L} ${top} L ${DOOR_L - 900} ${GROUND_Y - 120} L ${DOOR_L - 900} ${GROUND_Y + 60} L ${DOOR_L} ${GROUND_Y} Z`} fill="url(#rayGrad)" opacity={0.75} />
      <path d={`M ${DOOR_L} ${GROUND_Y - 4} L ${DOOR_L - 700} ${GROUND_Y + 30} L ${DOOR_L - 700} ${GROUND_Y - 26} Z`} fill={GOLD} opacity={0.35} />
      {[0, 1, 2, 3].map((i) => (
        <path key={i} d={`M ${DOOR_L} ${top + 60 + i * 100} L ${DOOR_L - 800} ${top + 120 + i * 150 + 20 * Math.sin(t * 1.3 + i)} `} stroke={GOLD} strokeWidth={14} opacity={0.12} strokeLinecap="round" />
      ))}
    </g>
  );
};

const Scarf: React.FC<{ t: number }> = ({ t }) => {
  const f = figureAt(t);
  const n = toWorld(f, [f.j.neck[0], f.j.neck[1] + 6]);
  let w = 0.35 + 0.08 * Math.sin(t * 2.3);
  for (const g of TRIES) { const a = t - g; if (a > -0.1 && a < 1.0) w += 0.5 * Math.exp(-Math.pow((a - 0.15) / 0.3, 2)); }
  if (t > SNAP) w += 0.4 * Math.exp(-(t - SNAP) * 1.2);
  const L = 70 + 70 * w;
  const dir = -f.facing;
  const seg = (k: number) => ({ x: n.x + dir * L * k * (0.9 + 0.1 * Math.cos(t * 8)), y: n.y + 6 + Math.sin(t * 6 - k * 5) * 12 * w * k + 30 * k * (1.2 - w * 0.6) });
  const p1 = seg(0.5), p2 = seg(1);
  return <path d={`M ${n.x} ${n.y} Q ${p1.x} ${p1.y} ${p2.x} ${p2.y}`} stroke={GOLD} strokeWidth={10} strokeLinecap="round" fill="none" />;
};

const ShoveFx: React.FC<{ t: number }> = ({ t }) => (
  <g>
    {TRIES.map((tr, i) => {
      const a = t - tr;
      if (a < 0 || a > 1.3) return null;
      const k = a / 1.3;
      const top = GROUND_Y - DOOR_H;
      return (
        <g key={i}>
          {/* dust shaken loose from the frame */}
          {Array.from({ length: 16 }).map((_, m) => (
            <circle key={m} cx={DOOR_L - 20 + hash01(m + i * 30) * 220} cy={top - 10 + a * a * 900 * (0.6 + 0.4 * hash01(m + 7))} r={3 + hash01(m + 3) * 4} fill="#B8BCC8" opacity={0.8 * (1 - k)} />
          ))}
          {[0, 1, 2, 3, 4].map((m) => (
            <circle key={`p${m}`} cx={DOOR_L - 30 - m * 18 - k * 80} cy={GROUND_Y - 12 - k * (12 + m * 9)} r={10 + k * 20} fill="#7A7E8C" opacity={0.5 * (1 - k)} />
          ))}
          {/* impact star where the shoulder hits */}
          {a < 0.4 && <path d={`M ${DOOR_L - 6} ${GROUND_Y - 220} m -34 0 l 68 0 m -34 -34 l 0 68 m -24 -24 l 48 48 m 0 -48 l -48 48`} stroke="#FFFFFF" strokeWidth={6} strokeLinecap="round" opacity={1 - a / 0.4} />}
          {a < 0.4 && <circle cx={DOOR_L - 6} cy={GROUND_Y - 250} r={20 + a * 160} fill="none" stroke="#E4E4E7" strokeWidth={5} opacity={0.7 * (1 - a / 0.4)} />}
        </g>
      );
    })}
  </g>
);

const SnapBurst: React.FC<{ t: number }> = ({ t }) => {
  const a = t - SNAP - 0.25;
  if (a < 0 || a > 1.1) return null;
  const k = a / 1.1;
  const cx = (DOOR_L + DOOR_R) / 2, cy = GROUND_Y - DOOR_H / 2;
  return (
    <g>
      <circle cx={cx} cy={cy} r={60 + k * 520} fill="none" stroke={GOLD} strokeWidth={8} opacity={0.7 * (1 - k)} />
      {Array.from({ length: 22 }).map((_, i) => {
        const ang = Math.PI * (0.5 + hash01(i) * 1.0) + (hash01(i + 2) - 0.5) * 1.2;
        const sp = 220 + hash01(i + 5) * 320;
        return <circle key={i} cx={cx + Math.cos(ang) * sp * a} cy={cy + Math.sin(ang) * sp * a * 0.6 + 260 * a * a} r={6 * (1 - k) + 1.5} fill={GOLD} opacity={1 - k} />;
      })}
    </g>
  );
};

const Motes: React.FC<{ t: number }> = ({ t }) => {
  const g = goldLand(t);
  return (
    <g>
      {Array.from({ length: 70 }).map((_, i) => {
        const px = -300 + hash01(i + 1) * 3800;
        const py = 700 + hash01(i + 9) * 1100;
        const drift = (t * (16 + hash01(i + 17) * 26) + hash01(i + 23) * 800) % 900;
        const gilded = (px > WALL_R && g > 0.2) || hash01(i + 41) > 0.85;
        return <circle key={i} cx={px + Math.sin(t * 0.6 + i) * 18} cy={py - drift * 0.3} r={1.6 + hash01(i + 31) * 2.4} fill={gilded ? GOLD : "#C8CCD6"} opacity={0.25 + hash01(i + 47) * 0.35} />;
      })}
    </g>
  );
};

const FrontTufts: React.FC = () => (
  <g>
    {Array.from({ length: 30 }).map((_, i) => {
      const x = -300 + i * 130 + hash01(i) * 60;
      const h = 30 + hash01(i + 3) * 40;
      return <path key={i} d={`M ${x} ${GROUND_Y + 70} l 8 ${-h} l 6 ${h} l 8 ${-h * 0.7} l 6 ${h * 0.7} Z`} fill="#06070A" />;
    })}
  </g>
);

export const World: React.FC<{ t: number; camOverride?: Cam }> = ({ t, camOverride }) => {
  const fig = figureAt(t);
  const cam = camOverride ?? camera(t);
  const tx = 540 - cam.cx * cam.s + cam.shakeX;
  const ty = 960 - cam.cy * cam.s + cam.shakeY;
  const glow = signGlow(t);
  const open = doorOpen(t);
  const warmFig = goldLand(t);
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
            <stop offset="0%" stopColor="#05070C" />
            <stop offset="60%" stopColor="#0B1019" />
            <stop offset="100%" stopColor="#141A26" />
          </linearGradient>
          <radialGradient id="warmSky" cx="50%" cy="50%" r="50%">
            <stop offset="0%" stopColor={GOLD} stopOpacity={0.38} />
            <stop offset="100%" stopColor={GOLD} stopOpacity={0} />
          </radialGradient>
          <linearGradient id="doorLight" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0%" stopColor="#FFF1C2" />
            <stop offset="100%" stopColor={GOLD} />
          </linearGradient>
          <linearGradient id="rayGrad" x1="1" y1="0" x2="0" y2="0">
            <stop offset="0%" stopColor={GOLD} stopOpacity={0.55} />
            <stop offset="100%" stopColor={GOLD} stopOpacity={0} />
          </linearGradient>
        </defs>
        {/* Oversized backdrop (150%), extends well past any camera push */}
        <g transform="translate(540 960) scale(1.50) translate(-540 -960)">
          <rect x={-1200} y={-1600} width={6000} height={5000} fill="url(#skyGrad)" />
        </g>
        <Skyline />
        <GoldGlow t={t} />
        <Floor t={t} />
        <WallDoor t={t} dx={LOOP_D} open={0} glow={0} rattle={0} crack={0.6} />
        <WallDoor t={t} dx={0} open={open} glow={glow} rattle={doorRattle(t)} crack={1 - smooth((t - SNAP) / 0.4)} />
        <Motes t={t} />
        <Rays t={t} />
        <ShoveFx t={t} />
        <ellipse cx={fig.x} cy={GROUND_Y + 4} rx={42} ry={9} fill="#000" opacity={0.45} />
        <StickRig x={fig.x} y={fig.y} j={fig.j} facing={fig.facing} scale={FIG_S} color={warmFig > 0.5 && fig.x > DOOR_L - 200 ? "#FFF6DD" : "#FFFFFF"} />
        <Scarf t={t} />
        <SnapBurst t={t} />
        <FrontTufts />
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
  const gold = (c.gold ?? []).map(norm);
  const words = c.text.split(" ");
  const long = c.text.length > 22;
  return (
    <div style={{ position: "absolute", top: CAP_TOP, left: 0, right: 0, height: 170, display: "flex", alignItems: "center", justifyContent: "center" }}>
      <div style={{ fontFamily: "BebasNeue", fontSize: long ? 70 : 88, lineHeight: 1.05, letterSpacing: 1.8, textAlign: "center", maxWidth: 820, color: "#FFFFFF", transform: `scale(${pop})`, WebkitTextStroke: "3px #000", paintOrder: "stroke fill", textShadow: "0 6px 0 #000, 0 0 26px rgba(0,0,0,0.9)" }}>
        {words.map((w, i) => (
          <span key={i} style={{ color: gold.includes(norm(w)) ? GOLD : "#FFFFFF" }}>{w}{i < words.length - 1 ? " " : ""}</span>
        ))}
      </div>
    </div>
  );
};

const ShoveHud: React.FC<{ t: number }> = ({ t }) => {
  const n = triesDone(t);
  const appear = interpolate(t, [0.3, 0.6], [0, 1], clamp);
  const fade = interpolate(t, [SNAP + 0.4, SNAP + 1.4], [1, 0], clamp);
  if (fade <= 0.01) return null;
  const bump = TRIES.reduce((acc, x) => (t >= x && t < x + 0.25 ? 1 + 0.14 * (1 - (t - x) / 0.25) : acc), 1);
  return (
    <div style={{ position: "absolute", top: 300, left: 0, right: 0, display: "flex", justifyContent: "center", opacity: appear * fade }}>
      <div style={{ display: "flex", flexDirection: "column", alignItems: "center", padding: "8px 36px 4px", borderRadius: 18, background: "rgba(12,12,16,0.88)", border: "3px solid #2A2A30", boxShadow: "0 8px 20px rgba(0,0,0,0.5)" }}>
        <div style={{ fontFamily: "Montserrat", fontSize: 28, letterSpacing: 8, color: "#A1A1AA", lineHeight: 1 }}>SHOVES</div>
        <div style={{ fontFamily: "BebasNeue", fontSize: 140, lineHeight: 0.9, letterSpacing: 2, color: "#FFFFFF", transform: `scale(${bump})` }}>{`0${n}`}</div>
      </div>
    </div>
  );
};

const Callout: React.FC<{ t: number }> = ({ t }) => {
  if (t < BUBBLE.s || t > BUBBLE.e) return null;
  const op = interpolate(t, [BUBBLE.s, BUBBLE.s + 0.2, BUBBLE.e - 0.25, BUBBLE.e], [0, 1, 1, 0], clamp);
  return (
    <div style={{ position: "absolute", top: 560, left: 120, width: 560, display: "flex", justifyContent: "center", opacity: op }}>
      <div style={{ position: "relative", padding: "18px 36px 20px", borderRadius: 22, background: "rgba(8,8,11,0.9)", border: "4px solid #6B6B74", fontFamily: "BebasNeue", fontSize: 80, letterSpacing: 1.5, color: "#E4E4E7", boxShadow: "0 8px 22px rgba(0,0,0,0.6)", textAlign: "center", whiteSpace: "nowrap" }}>
        {BUBBLE.text}
        <div style={{ position: "absolute", left: "50%", bottom: -22, width: 0, height: 0, marginLeft: -16, borderLeft: "16px solid transparent", borderRight: "16px solid transparent", borderTop: "22px solid #6B6B74" }} />
      </div>
    </div>
  );
};

const LightLeak: React.FC<{ t: number }> = ({ t }) => {
  const k = (0.45 + 0.55 * smooth((t - SNAP) / 2.5)) * (0.85 + 0.15 * Math.sin(t * 0.9));
  return <div style={{ position: "absolute", inset: 0, opacity: k, background: "radial-gradient(ellipse 60% 40% at 100% 18%, rgba(245,183,0,0.10), rgba(245,183,0,0) 70%)", pointerEvents: "none" }} />;
};

export const Overlay: React.FC<{ t: number }> = ({ t }) => (
  <>
    <LightLeak t={t} />
    <div style={{ position: "absolute", top: 80, left: 0, right: 0, display: "flex", flexDirection: "column", alignItems: "center", gap: 4 }}>
      <div style={{ fontFamily: "BebasNeue", fontSize: 112, letterSpacing: 2, lineHeight: 0.95 }}>
        <GoldWords text={HOOK} gold={HOOK_GOLD} style={{ WebkitTextStroke: "3px #000", paintOrder: "stroke fill" }} />
      </div>
      {t < 3.5 && <div style={{ fontFamily: "Montserrat", fontSize: 34, letterSpacing: 5, color: "#E4E4E7", marginTop: 4 }}><GoldWords text={SUBTITLE} gold={SUB_GOLD} /></div>}
    </div>
    <ShoveHud t={t} />
    <Callout t={t} />
    <Caption t={t} />
    {t >= CTA_START && t <= DURATION_S + 0.01 && (
      <div style={{ position: "absolute", top: CAP_TOP + 30, left: 0, right: 0, display: "flex", justifyContent: "center", opacity: interpolate(t, [CTA_START, CTA_START + 0.2], [0, 1], clamp) }}>
        <div style={{ fontFamily: "BebasNeue", fontSize: 72, letterSpacing: 3, color: "#0A0A0D", background: GOLD, padding: "8px 34px 4px", borderRadius: 14, boxShadow: "0 0 24px rgba(245,183,0,0.45)", transform: `scale(${interpolate(t, [CTA_START, CTA_START + 0.15, CTA_START + 0.3], [0.8, 1.06, 1], { ...clamp, easing: Easing.out(Easing.quad) }) * (1 + 0.02 * Math.sin(t * 4))})` }}>
          {CTA_TEXT}
        </div>
      </div>
    )}
  </>
);

export const DoorShort: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame();
  const t = frame / FPS;
  return (
    <AbsoluteFill style={{ backgroundColor: "#05070C" }}>
      <Audio src={staticFile("audio/short10_master.wav")} />
      <World t={t} />
      <Overlay t={t} />
    </AbsoluteFill>
  );
};
