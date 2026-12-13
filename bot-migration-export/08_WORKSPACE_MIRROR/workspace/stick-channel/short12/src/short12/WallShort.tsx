import React from "react";
import { AbsoluteFill, Audio, Easing, interpolate, staticFile, useCurrentFrame } from "remotion";
import { CTA_A, CTA_B, GOLD, HOOK_A, HOOK_B, HOOK_GOLD, SUBTITLE, SUB_GOLD } from "./config";
import {
  ALL_JUMPS, BUBBLE, CAPTIONS, CTA_START, DROP_END, FIG_S, FPS, GRAB, GROUND_Y, JX, LOOP_D, PEAK, SPRINT0, SUN_X, SUN_Y, TAKEOFF, TOP,
  TRIES, WALL_H, WALL_L, WALL_TOP, WALL_W, DURATION_S,
  camera, figureAt, goldLand, hash01, sunSink, triesDone,
} from "./sim";
import type { Cam } from "./sim";
import { StickRig } from "./StickRig";
import { useFonts } from "./useFonts";

const clamp = { extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const };
const G = GROUND_Y;
const SLAP_Y = G - PEAK - 170 * FIG_S; // where the fingertips hit the wall face

const Ridge: React.FC = () => (
  <g>
    <path d="M -1400 1150 L -1000 900 L -700 1010 L -300 820 L 100 980 L 500 860 L 900 1000 L 1300 840 L 1700 960 L 2100 800 L 2500 950 L 2900 860 L 3300 990 L 3700 830 L 4300 960 L 4300 2000 L -1400 2000 Z" fill="#0D121C" />
    <path d="M -1400 1300 L -900 1180 L -400 1260 L 200 1150 L 700 1240 L 1200 1140 L 1800 1230 L 2400 1150 L 3000 1250 L 3600 1160 L 4300 1240 L 4300 2000 L -1400 2000 Z" fill="#111722" />
    {Array.from({ length: 30 }).map((_, i) => {
      const x = -1200 + i * 190 + hash01(i) * 60; const h = 120 + hash01(i + 4) * 200; const w = 50 + hash01(i + 9) * 60; const b = G - 60;
      return <rect key={i} x={x} y={b - h} width={w} height={h} fill={i % 2 ? "#131A26" : "#151C29"} />;
    })}
  </g>
);

const Floor: React.FC<{ t: number }> = ({ t }) => {
  const g = goldLand(t);
  return (
    <g>
      <path d={`M -1400 ${G + 80} L 4300 ${G + 40} L 4300 ${G - 70} L -1400 ${G - 40} Z`} fill="#1A1E25" />
      <path d={`M -1400 ${G + 20} L 4300 ${G - 8} L 4300 ${G - 44} L -1400 ${G - 18} Z`} fill="#22272F" />
      <path d={`M -1400 ${G + 80} L 4300 ${G + 40} L 4300 3400 L -1400 3400 Z`} fill="#0B0D12" />
      <ellipse cx={SUN_X} cy={G - 30} rx={320} ry={34} fill={GOLD} opacity={0.10 * g} />
      {Array.from({ length: 70 }).map((_, i) => <rect key={i} x={-1000 + i * 80} y={G - 10} width={30} height={5} rx={1.5} fill="#3A3F4A" />)}
    </g>
  );
};

/** Sunrise behind the wall: a faint glow over the top at first, floods out when he stands on it. A twin sits behind the loop wall. */
const Sun: React.FC<{ t: number }> = ({ t }) => {
  const g = goldLand(t);
  const k = sunSink(t), sy = SUN_Y + 190 * k;
  return (
    <g>
      <g opacity={1 - k}>
      <ellipse cx={SUN_X} cy={sy} rx={190} ry={200} fill="url(#warmSky)" opacity={0.55 + 0.45 * g} />
      <circle cx={SUN_X} cy={sy} r={58 + 18 * g} fill="#FFE7A0" opacity={0.45 + 0.55 * g} filter="url(#goldBloom)" />
      </g>
      <ellipse cx={SUN_X + LOOP_D} cy={SUN_Y} rx={190} ry={200} fill="url(#warmSky)" opacity={0.55} />
      <circle cx={SUN_X + LOOP_D} cy={SUN_Y} r={58} fill="#FFE7A0" opacity={0.45} filter="url(#goldBloom)" />
    </g>
  );
};

const Rays: React.FC<{ t: number }> = ({ t }) => {
  const g = goldLand(t);
  if (g < 0.01) return null;
  return (
    <g opacity={g * (0.8 + 0.2 * Math.sin(t * 2.7))}>
      {[0, 1, 2, 3, 4].map((i) => {
        // fan only up and up-right, away from the figure
        const a = (-84 + i * 17) * Math.PI / 180 + 0.04 * Math.sin(t * 0.8 + i);
        const L = 950;
        const x2 = SUN_X + Math.cos(a - 0.05) * L, y2 = SUN_Y + Math.sin(a - 0.05) * L;
        const x3 = SUN_X + Math.cos(a + 0.05) * L, y3 = SUN_Y + Math.sin(a + 0.05) * L;
        return <path key={i} d={`M ${SUN_X} ${SUN_Y} L ${x2} ${y2} L ${x3} ${y3} Z`} fill="url(#rayGrad)" opacity={0.55} />;
      })}
    </g>
  );
};

/** The wall: dark stone block with brick courses; chalky finger-scrapes appear where he slid down. */
const Wall: React.FC<{ t: number; dx: number; scrapes: boolean }> = ({ t, dx, scrapes }) => {
  const L = WALL_L + dx, R = L + WALL_W, T = WALL_TOP;
  const g = dx === 0 ? goldLand(t) : 0;
  const rows = 11;
  return (
    <g>
      <rect x={L} y={T} width={WALL_W} height={WALL_H + 6} fill="#2E3442" stroke="#0E1016" strokeWidth={6} />
      {Array.from({ length: rows }).map((_, r) => {
        const y = T + 22 + r * ((WALL_H - 22) / rows);
        return (
          <g key={r}>
            <line x1={L + 3} y1={y} x2={R - 3} y2={y} stroke="#1C212B" strokeWidth={4} />
            {Array.from({ length: 5 }).map((_, c) => {
              const x = L + ((r % 2 ? 38 : 76) + c * 76);
              return x < R - 6 ? <line key={c} x1={x} y1={y} x2={x} y2={y + (WALL_H - 22) / rows} stroke="#1A1E27" strokeWidth={4} /> : null;
            })}
          </g>
        );
      })}
      <rect x={L - 10} y={T - 4} width={WALL_W + 20} height={26} fill="#4A5163" stroke="#0E1016" strokeWidth={5} />
      <rect x={L + 230} y={T - 4} width={WALL_W - 222} height={5} fill={GOLD} opacity={0.75 * g} />
      {scrapes && TRIES.map((tr, i) => {
        const a = t - tr - 0.15;
        if (a <= 0) return null;
        const f = Math.min(1, a / 0.4);
        const y0 = SLAP_Y + 8, y1 = y0 + (G - PEAK - 6 - 140 * FIG_S - y0 + 160) * f * f + 4;
        return (
          <g key={i} opacity={0.75}>
            {[0, 1, 2].map((m) => (
              <path key={m} d={`M ${L + 6 + m * 9 + i * 4} ${y0 + m * 6} L ${L + 4 + m * 9 + i * 4} ${y1}`} stroke="#C9CED8" strokeWidth={3} strokeLinecap="round" />
            ))}
          </g>
        );
      })}
    </g>
  );
};

/** White impact at the fingertips + crumbs, and landing dust, for every failed jump. */
const JumpFx: React.FC<{ t: number }> = ({ t }) => (
  <g>
    {TRIES.map((tr, i) => {
      const a = t - tr;
      const land = t - tr - 0.55;
      return (
        <g key={i}>
          {a >= 0 && a < 0.35 && <path d={`M ${WALL_L} ${SLAP_Y} m -36 0 l 72 0 m -36 -36 l 0 72 m -26 -26 l 52 52 m 0 -52 l -52 52`} stroke="#FFFFFF" strokeWidth={6} strokeLinecap="round" opacity={1 - a / 0.35} />}
          {a >= 0 && a < 0.4 && <circle cx={WALL_L} cy={SLAP_Y} r={20 + a * 180} fill="none" stroke="#E4E4E7" strokeWidth={5} opacity={0.7 * (1 - a / 0.4)} />}
          {a >= 0 && a < 1.2 && Array.from({ length: 9 }).map((_, m) => {
            const vx = -(60 + hash01(m + i * 9) * 160), vy = -(80 + hash01(m + 3) * 160);
            return <rect key={m} x={WALL_L + vx * a} y={SLAP_Y + vy * a + 900 * a * a} width={8} height={6} fill="#8B909C" opacity={1 - a / 1.2} />;
          })}
          {land >= 0 && land < 1.0 && Array.from({ length: 8 }).map((_, m) => (
            <circle key={`d${m}`} cx={JX - 30 + (m - 3.5) * 26 + (m - 3.5) * 60 * land} cy={G - 12 - land * (30 + hash01(m + 5) * 50)} r={18 + land * 50 * (0.6 + hash01(m + 8))} fill="#6E7280" opacity={0.55 * (1 - land)} />
          ))}
        </g>
      );
    })}
  </g>
);

/** Sprint: white speed streaks behind him and dust kicked up by every stride. */
const SprintFx: React.FC<{ t: number }> = ({ t }) => {
  if (t < SPRINT0 + 0.15 || t > GRAB + 0.25) return null;
  const f = figureAt(t);
  const k = Math.min(1, (t - SPRINT0 - 0.15) / 0.3) * (t > TAKEOFF ? Math.max(0, 1 - (t - TAKEOFF) / 0.6) : 1);
  return (
    <g opacity={k}>
      {Array.from({ length: 9 }).map((_, i) => {
        const y = f.y - 40 - i * 40 - hash01(i) * 20;
        const len = 140 + hash01(i + 2) * 180;
        const off = ((t * 900 + hash01(i + 7) * 400) % 300);
        return <path key={i} d={`M ${f.x - 70 - off} ${y} l ${-len} 0`} stroke="#FFFFFF" strokeWidth={4} strokeLinecap="round" opacity={0.55} />;
      })}
      {t < TAKEOFF && Array.from({ length: 10 }).map((_, i) => {
        const age = ((t - SPRINT0) * 2.4 + i / 10) % 1;
        const x0 = f.x - age * 260 - 20;
        return <circle key={`k${i}`} cx={x0} cy={G - 10 - age * 50 * (0.5 + hash01(i))} r={10 + age * 30} fill="#6E7280" opacity={0.5 * (1 - age)} />;
      })}
    </g>
  );
};

/** The catch and the top: white burst at the ledge, pebbles, a white shockwave when he stands up. */
const ClimbFx: React.FC<{ t: number }> = ({ t }) => {
  const a = t - GRAB, b = t - TOP;
  return (
    <g>
      {a >= 0 && a < 0.4 && <path d={`M ${WALL_L} ${WALL_TOP} m -44 0 l 88 0 m -44 -44 l 0 88 m -32 -32 l 64 64 m 0 -64 l -64 64`} stroke="#FFFFFF" strokeWidth={7} strokeLinecap="round" opacity={1 - a / 0.4} />}
      {a >= 0 && a < 1.4 && Array.from({ length: 12 }).map((_, m) => {
        const vx = -(20 + hash01(m + 40) * 140), vy = -(60 + hash01(m + 41) * 200);
        return <rect key={m} x={WALL_L + vx * a} y={WALL_TOP + vy * a + 900 * a * a} width={9} height={7} fill="#8B909C" opacity={1 - a / 1.4} />;
      })}
      {b >= 0 && b < 0.7 && <circle cx={WALL_L + 120} cy={WALL_TOP} r={30 + b * 520} fill="none" stroke="#FFFFFF" strokeWidth={8 * (1 - b / 0.7)} opacity={0.8 * (1 - b / 0.7)} />}
      {DROP_END - t < 0 && t - DROP_END < 0.9 && Array.from({ length: 8 }).map((_, m) => {
        const l = t - DROP_END;
        return <circle key={`dd${m}`} cx={WALL_L + WALL_W + 170 + (m - 3.5) * 30 + (m - 3.5) * 70 * l} cy={G - 12 - l * (30 + hash01(m + 15) * 60)} r={18 + l * 55} fill="#6E7280" opacity={0.55 * (1 - l / 0.9)} />;
      })}
    </g>
  );
};

const Motes: React.FC<{ t: number; tight?: boolean }> = ({ t, tight }) => {
  const g = goldLand(t);
  return (
    <g>
      {Array.from({ length: 80 }).map((_, i) => {
        const px = -800 + hash01(i + 1) * 4600;
        const py = 650 + hash01(i + 9) * 950;
        const drift = (t * (16 + hash01(i + 17) * 26) + hash01(i + 23) * 800) % 900;
        const gilded = (tight ? px > SUN_X - 90 && px < SUN_X + 260 : Math.abs(px - SUN_X) < 260) && py < 1150 && g > 0.2;
        return <circle key={i} cx={px + Math.sin(t * 0.6 + i) * 18} cy={py - drift * 0.3} r={1.6 + hash01(i + 31) * 2.4} fill={gilded ? GOLD : "#C8CCD6"} opacity={0.25 + hash01(i + 47) * 0.35} />;
      })}
    </g>
  );
};

const FrontTufts: React.FC = () => (
  <g>
    {Array.from({ length: 50 }).map((_, i) => {
      const x = -1000 + i * 120 + hash01(i) * 60;
      const h = 30 + hash01(i + 3) * 40;
      return <path key={i} d={`M ${x} ${G + 70} l 8 ${-h} l 6 ${h} l 8 ${-h * 0.7} l 6 ${h * 0.7} Z`} fill="#06070A" />;
    })}
  </g>
);

const Shadow: React.FC<{ x: number; y: number }> = ({ x, y }) => {
  const onTop = x > WALL_L - 10 && x < WALL_L + WALL_W + 10 && y <= WALL_TOP + 2;
  const surf = onTop ? WALL_TOP : G;
  const h = Math.max(0, surf - y);
  const k = Math.max(0, 1 - h / 260);
  if (k <= 0) return null;
  return <ellipse cx={x} cy={surf + 4} rx={50 * (0.6 + 0.4 * k)} ry={10} fill="#000" opacity={0.45 * k} />;
};

export const World: React.FC<{ t: number; camOverride?: Cam; tightMotes?: boolean }> = ({ t, camOverride, tightMotes }) => {
  const fig = figureAt(t);
  const cam = camOverride ?? camera(t);
  const tx = 540 - cam.cx * cam.s + cam.shakeX;
  const ty = 960 - cam.cy * cam.s + cam.shakeY;
  return (
    <div style={{ position: "absolute", inset: 0, transform: `translate(${tx}px, ${ty}px) scale(${cam.s})`, transformOrigin: "0 0" }}>
      <svg width={1080} height={1920} viewBox="0 0 1080 1920" overflow="visible">
        <defs>
          <filter id="rigGlow" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur stdDeviation="1.6" result="b" />
            <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
          </filter>
          <filter id="goldBloom" x="-80%" y="-80%" width="260%" height="260%">
            <feGaussianBlur stdDeviation="14" result="b" />
            <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
          </filter>
          <linearGradient id="skyGrad" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#070A12" />
            <stop offset="55%" stopColor="#121A2B" />
            <stop offset="100%" stopColor="#243049" />
          </linearGradient>
          <radialGradient id="warmSky" cx="50%" cy="50%" r="50%">
            <stop offset="0%" stopColor={GOLD} stopOpacity={0.62} />
            <stop offset="100%" stopColor={GOLD} stopOpacity={0} />
          </radialGradient>
          <linearGradient id="rayGrad" x1="0" y1="1" x2="0" y2="0">
            <stop offset="0%" stopColor={GOLD} stopOpacity={0.5} />
            <stop offset="100%" stopColor={GOLD} stopOpacity={0} />
          </linearGradient>
        </defs>
        {/* Oversized backdrop (150%), extends well past any camera push */}
        <g transform="translate(540 960) scale(1.50) translate(-540 -960)">
          <rect x={-1600} y={-1800} width={7600} height={5400} fill="url(#skyGrad)" />
        </g>
        <Ridge />
        <Sun t={t} />
        <Rays t={t} />
        <Floor t={t} />
        <Wall t={t} dx={0} scrapes />
        <Wall t={t} dx={LOOP_D} scrapes={false} />
        <Motes t={t} tight={tightMotes} />
        <JumpFx t={t} />
        <SprintFx t={t} />
        <Shadow x={fig.x} y={fig.y} />
        <StickRig x={fig.x} y={fig.y} j={fig.j} facing={fig.facing} scale={FIG_S} />
        <ClimbFx t={t} />
        <FrontTufts />
      </svg>
    </div>
  );
};

// Captions sit with their text bottom ≥ 470px above the frame bottom.
const CAP_TOP = 1270;
const norm = (w: string) => w.replace(/[^A-Z0-9'-]/gi, "").toUpperCase();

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
      <div style={{ fontFamily: "BebasNeue", fontSize: long ? 78 : 90, lineHeight: 1.05, letterSpacing: 1.8, textAlign: "center", maxWidth: 840, color: "#FFFFFF", transform: `scale(${pop})`, WebkitTextStroke: "3px #000", paintOrder: "stroke fill", textShadow: "0 6px 0 #000, 0 0 26px rgba(0,0,0,0.9)" }}>
        {words.map((w, i) => (
          <span key={i} style={{ color: gold.includes(norm(w)) ? GOLD : "#FFFFFF" }}>{w}{i < words.length - 1 ? " " : ""}</span>
        ))}
      </div>
    </div>
  );
};

const JumpHud: React.FC<{ t: number }> = ({ t }) => {
  const n = triesDone(t);
  const appear = interpolate(t, [0.05, 0.25], [0, 1], clamp);
  const fade = interpolate(t, [13.7, 14.1], [1, 0], clamp);
  if (fade <= 0.01 || appear <= 0.01) return null;
  const bump = ALL_JUMPS.reduce((acc, x) => (t >= x && t < x + 0.25 ? 1 + 0.14 * (1 - (t - x) / 0.25) : acc), 1);
  return (
    <div style={{ position: "absolute", top: 330, left: 0, right: 0, display: "flex", justifyContent: "center", opacity: appear * fade }}>
      <div style={{ display: "flex", flexDirection: "column", alignItems: "center", padding: "8px 36px 4px", borderRadius: 18, background: "rgba(12,12,16,0.9)", border: "3px solid #3A3A42", boxShadow: "0 8px 20px rgba(0,0,0,0.5)" }}>
        <div style={{ fontFamily: "Montserrat", fontSize: 28, letterSpacing: 8, color: "#D4D4D8", lineHeight: 1 }}>JUMPS</div>
        <div style={{ fontFamily: "BebasNeue", fontSize: 120, lineHeight: 0.9, letterSpacing: 2, color: "#FFFFFF", transform: `scale(${bump})` }}>{`0${n}`}</div>
      </div>
    </div>
  );
};

const Callout: React.FC<{ t: number }> = ({ t }) => {
  if (t < BUBBLE.s || t > BUBBLE.e) return null;
  const op = interpolate(t, [BUBBLE.s, BUBBLE.s + 0.15, BUBBLE.e - 0.2, BUBBLE.e], [0, 1, 1, 0], clamp);
  return (
    <div style={{ position: "absolute", top: 640, left: 40, width: 560, display: "flex", justifyContent: "center", opacity: op }}>
      <div style={{ position: "relative", padding: "16px 36px 14px", borderRadius: 22, background: "rgba(6,6,9,0.95)", border: "4px solid #FFFFFF", fontFamily: "BebasNeue", fontSize: 80, letterSpacing: 1.5, color: "#FFFFFF", boxShadow: "0 8px 22px rgba(0,0,0,0.6)", textAlign: "center", whiteSpace: "nowrap" }}>
        {BUBBLE.text}
        <div style={{ position: "absolute", left: "50%", bottom: -24, width: 0, height: 0, marginLeft: -16, borderLeft: "16px solid transparent", borderRight: "16px solid transparent", borderTop: "24px solid #FFFFFF" }} />
      </div>
    </div>
  );
};

const LightLeak: React.FC<{ t: number }> = ({ t }) => {
  const k = (0.5 + 0.5 * goldLand(t)) * (0.85 + 0.15 * Math.sin(t * 0.9));
  return <div style={{ position: "absolute", inset: 0, opacity: k, background: "radial-gradient(ellipse 50% 26% at 100% 8%, rgba(245,183,0,0.11), rgba(245,183,0,0) 70%)", pointerEvents: "none" }} />;
};

export const Overlay: React.FC<{ t: number }> = ({ t }) => (
  <>
    <LightLeak t={t} />
    <div style={{ position: "absolute", top: 70, left: 0, right: 0, display: "flex", flexDirection: "column", alignItems: "center", gap: 0 }}>
      <div style={{ fontFamily: "BebasNeue", fontSize: 112, letterSpacing: 2, lineHeight: 0.92, textAlign: "center", textShadow: "0 0 22px rgba(0,0,0,0.8)" }}>
        <div><GoldWords text={HOOK_A} gold={HOOK_GOLD} style={{ WebkitTextStroke: "3px #000", paintOrder: "stroke fill" }} /></div>
        <div><GoldWords text={HOOK_B} gold={HOOK_GOLD} style={{ WebkitTextStroke: "3px #000", paintOrder: "stroke fill" }} /></div>
      </div>
      {t < 3.5 && <div style={{ fontFamily: "Montserrat", fontSize: 36, letterSpacing: 4, color: "#FFFFFF", marginTop: 8, textShadow: "0 3px 0 #000, 0 0 14px rgba(0,0,0,0.95)" }}><GoldWords text={SUBTITLE} gold={SUB_GOLD} /></div>}
    </div>
    <JumpHud t={t} />
    <Callout t={t} />
    <Caption t={t} />
    {t >= CTA_START && t <= DURATION_S + 0.01 && (
      <div style={{ position: "absolute", top: CAP_TOP + 30, left: 0, right: 0, display: "flex", justifyContent: "center", opacity: interpolate(t, [CTA_START, CTA_START + 0.2], [0, 1], clamp) }}>
        <div style={{ fontFamily: "BebasNeue", fontSize: 68, lineHeight: 1.0, textAlign: "center", letterSpacing: 3, color: "#0A0A0D", background: GOLD, padding: "12px 38px 6px", borderRadius: 14, boxShadow: "0 6px 16px rgba(0,0,0,0.6)", transform: `scale(${interpolate(t, [CTA_START, CTA_START + 0.15, CTA_START + 0.3], [0.8, 1.06, 1], { ...clamp, easing: Easing.out(Easing.quad) }) * (1 + 0.02 * Math.sin(t * 4))})` }}>
          <div>{CTA_A}</div><div>{CTA_B}</div>
        </div>
      </div>
    )}
  </>
);

export const WallShort: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame();
  const t = frame / FPS;
  return (
    <AbsoluteFill style={{ backgroundColor: "#05070C" }}>
      <Audio src={staticFile("audio/short12_master.wav")} />
      <World t={t} />
      <Overlay t={t} />
    </AbsoluteFill>
  );
};
void TOP;
