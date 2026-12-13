import React from "react";
import { AbsoluteFill, Audio, Easing, interpolate, staticFile, useCurrentFrame } from "remotion";
import { CTA_TEXT, GOLD, HOOK, HOOK_GOLD, SUBTITLE, SUB_GOLD } from "./config";
import {
  ALL_CHOPS, BUBBLE, CAPTIONS, CTA_START, DURATION_S, FALL_END, FIG_S, FINAL, FPS, GROUND_Y, INSPECT_END, LOOP_D, NOTCH_Y, SHARPEN_END,
  STONE_X, TREE_L, TREE_X, TRIES, TRUNK_W,
  camera, fallAngle, figureAt, gleam, goldLand, hash01, notch, sharpness, smooth, toWorld, treeShake, triesDone,
} from "./sim";
import type { Cam } from "./sim";
import { StickRig, axeTip } from "./StickRig";
import { useFonts } from "./useFonts";

const clamp = { extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const };
const SUN_X = TREE_X + 90, SUN_Y = GROUND_Y - 640;

const Forest: React.FC = () => (
  <g>
    <path d="M -900 1080 L -500 980 L -100 1040 L 400 940 L 900 1020 L 1500 930 L 2100 1010 L 2700 940 L 3300 1020 L 4000 960 L 4000 2000 L -900 2000 Z" fill="#0C1018" />
    {Array.from({ length: 44 }).map((_, i) => {
      const x = -900 + i * 112 + hash01(i) * 50; const h = 260 + hash01(i + 4) * 220; const b = GROUND_Y - 70;
      return <path key={i} d={`M ${x} ${b} L ${x + 44} ${b - h} L ${x + 88} ${b} Z`} fill={i % 2 ? "#0F141E" : "#121826"} />;
    })}
  </g>
);

const Floor: React.FC<{ t: number }> = ({ t }) => {
  const y = GROUND_Y;
  const g = goldLand(t);
  return (
    <g>
      <path d={`M -900 ${y + 80} L 4000 ${y + 40} L 4000 ${y - 70} L -900 ${y - 40} Z`} fill="#1A1E25" />
      <path d={`M -900 ${y + 20} L 4000 ${y - 8} L 4000 ${y - 44} L -900 ${y - 18} Z`} fill="#22272F" />
      <path d={`M -900 ${y + 80} L 4000 ${y + 40} L 4000 3200 L -900 3200 Z`} fill="#0B0D12" />
      <ellipse cx={SUN_X + 220} cy={y - 30} rx={260} ry={34} fill={GOLD} opacity={0.12 * g} />
      {Array.from({ length: 56 }).map((_, i) => (
        <rect key={`d${i}`} x={-400 + i * 80} y={y - 10} width={30} height={5} rx={1.5} fill="#3A3F4A" />
      ))}
    </g>
  );
};

/** Sunrise hidden behind the first tree (faint leak at first, floods out when the tree falls). A twin sits behind the loop tree. */
const Sun: React.FC<{ t: number }> = ({ t }) => {
  const g = goldLand(t);
  return (
    <g>
      <ellipse cx={SUN_X} cy={SUN_Y} rx={300} ry={250} fill="url(#warmSky)" opacity={0.22 + 0.78 * g} />
      <circle cx={SUN_X} cy={SUN_Y} r={62 + 18 * g} fill="#FFE7A0" opacity={0.10 + 0.8 * g} filter="url(#goldBloom)" />
      <ellipse cx={SUN_X + LOOP_D} cy={SUN_Y} rx={300} ry={250} fill="url(#warmSky)" opacity={0.22} />
      <circle cx={SUN_X + LOOP_D} cy={SUN_Y} r={62} fill="#FFE7A0" opacity={0.10} filter="url(#goldBloom)" />
    </g>
  );
};

const Rays: React.FC<{ t: number }> = ({ t }) => {
  const g = goldLand(t);
  if (g < 0.01) return null;
  return (
    <g opacity={g * (0.8 + 0.2 * Math.sin(t * 2.7))} style={{ mixBlendMode: "screen" }}>
      {[0, 1, 2, 3, 4, 5].map((i) => {
        const a = -Math.PI / 2 + (i - 2.5) * 0.28 + 0.04 * Math.sin(t * 0.8 + i);
        const L = 900;
        const x2 = SUN_X + Math.cos(a - 0.05) * L, y2 = SUN_Y + Math.sin(a - 0.05) * L;
        const x3 = SUN_X + Math.cos(a + 0.05) * L, y3 = SUN_Y + Math.sin(a + 0.05) * L;
        return <path key={i} d={`M ${SUN_X} ${SUN_Y} L ${x2} ${y2} L ${x3} ${y3} Z`} fill="url(#rayGrad)" opacity={0.5} />;
      })}
    </g>
  );
};

const Stone: React.FC<{ x: number; t: number; sparks?: boolean }> = ({ x, t, sparks }) => (
  <g>
    <path d={`M ${x - 40} ${GROUND_Y + 4} Q ${x - 42} ${GROUND_Y - 34} ${x - 6} ${GROUND_Y - 38} Q ${x + 36} ${GROUND_Y - 38} ${x + 40} ${GROUND_Y + 4} Z`} fill="#4B505C" stroke="#1C1F26" strokeWidth={4} />
    <path d={`M ${x - 26} ${GROUND_Y - 28} Q ${x} ${GROUND_Y - 34} ${x + 24} ${GROUND_Y - 28}`} stroke="#6E7482" strokeWidth={4} fill="none" strokeLinecap="round" />
    {sparks && t > INSPECT_END + 0.4 && t < SHARPEN_END &&
      Array.from({ length: 14 }).map((_, i) => {
        const cyc = (t * 3.82 + hash01(i) ) % 1; // 2 strokes / cycle of the sharpen rhythm
        const ang = -Math.PI * (0.15 + hash01(i + 3) * 0.55);
        const sp = 90 + hash01(i + 9) * 120;
        return <circle key={i} cx={x + 30 + Math.cos(ang) * sp * cyc} cy={GROUND_Y - 40 + Math.sin(ang) * sp * cyc + 120 * cyc * cyc} r={3.2 * (1 - cyc) + 1} fill="#E6F0FF" opacity={1 - cyc} />;
      })}
  </g>
);

const Canopy: React.FC<{ top: number; shake: number; dx: number }> = ({ top, shake, dx }) => (
  <g transform={`translate(${shake + dx}, 0)`}>
    {[[-150, 60, 150], [140, 70, 150], [0, -40, 200], [-70, 130, 130], [80, 140, 140], [0, 90, 170]].map(([dx, dy, r], i) => (
      <circle key={i} cx={TREE_X + dx} cy={top + dy} r={r} fill={i % 2 ? "#17241E" : "#1C2C24"} stroke="#0B120E" strokeWidth={5} />
    ))}
    {[[-60, 20], [50, 60], [-110, 110], [110, 120], [10, -60]].map(([dx, dy], i) => (
      <path key={`l${i}`} d={`M ${TREE_X + dx - 30} ${top + dy} q 30 -24 60 0`} stroke="#2E4638" strokeWidth={6} fill="none" strokeLinecap="round" />
    ))}
  </g>
);

/** A tree. `fall` rotates the part above the cut around the cut's right edge. */
const Tree: React.FC<{ t: number; dx: number; fall: number; depth: number; shake: number }> = ({ t, dx, fall, depth, shake }) => {
  const L = TREE_L + dx, R = L + TRUNK_W, top = GROUND_Y - 760;
  const cy = NOTCH_Y;
  void t;
  return (
    <g>
      {/* stump below the cut */}
      <rect x={L} y={cy} width={TRUNK_W} height={GROUND_Y - cy + 4} fill="#3A2F28" stroke="#15100C" strokeWidth={5} />
      <path d={`M ${L + 18} ${cy + 30} L ${L + 22} ${GROUND_Y - 20}`} stroke="#2A221D" strokeWidth={5} />
      {fall > 0.02 && <ellipse cx={L + TRUNK_W / 2} cy={cy} rx={TRUNK_W / 2} ry={8} fill="#A89C8C" stroke="#15100C" strokeWidth={3} />}
      <g transform={`rotate(${(fall * 180) / Math.PI} ${R} ${cy})`}>
        <rect x={L} y={top + 120} width={TRUNK_W} height={cy - top - 120} fill="#3A2F28" stroke="#15100C" strokeWidth={5} />
        <path d={`M ${L + 50} ${top + 220} L ${L + 46} ${cy - 40}`} stroke="#2A221D" strokeWidth={5} />
        <Canopy top={top} shake={fall > 0 ? 0 : shake} dx={dx} />
      </g>
      {/* the notch: barely a dent from a dull blade, a deep bite from a sharp one */}
      {fall < 0.02 && <rect x={L + 3} y={cy - 6} width={TRUNK_W - 6} height={12} fill="#3A2F28" />}
      {depth > 0 && fall < 0.02 && (
        <path d={`M ${L - 3} ${cy - depth * 0.7} L ${L + depth} ${cy} L ${L - 3} ${cy + depth * 0.5} Z`} fill="#0A0806" stroke="#8C7F70" strokeWidth={2} />
      )}
    </g>
  );
};

const ChopFx: React.FC<{ t: number }> = ({ t }) => (
  <g>
    {ALL_CHOPS.map((tr, i) => {
      const a = t - tr;
      if (a < 0 || a > 1.6) return null;
      const k = a / 1.6;
      const big = tr === FINAL ? 1.8 : 1;
      return (
        <g key={i}>
          {/* wood chips fly back off the trunk */}
          {Array.from({ length: Math.round(8 * big) }).map((_, m) => {
            const ang = Math.PI * (0.85 + hash01(m + i * 13) * 0.4);
            const sp = (180 + hash01(m + 5) * 260) * big;
            const tt = Math.min(a, 0.9);
            return <rect key={m} x={TREE_L + Math.cos(ang) * sp * tt} y={NOTCH_Y + Math.sin(ang) * sp * tt + 700 * tt * tt} width={9} height={5} transform={`rotate(${a * 600 + m * 40} ${TREE_L + Math.cos(ang) * sp * tt} ${NOTCH_Y + Math.sin(ang) * sp * tt + 700 * tt * tt})`} fill="#B5AFA6" opacity={a < 0.9 ? 1 : 1 - (a - 0.9) / 0.7} />;
          })}
          {/* leaves shaken loose */}
          {Array.from({ length: 10 }).map((_, m) => (
            <ellipse key={`f${m}`} cx={TREE_X - 180 + hash01(m + i * 7) * 360 + Math.sin(a * 4 + m) * 22} cy={GROUND_Y - 760 + hash01(m + 2) * 200 + a * a * 260 + a * 160} rx={7} ry={4} fill="#3E5A48" opacity={0.9 * (1 - k)} />
          ))}
          {/* impact flash (white) where the blade bites */}
          {a < 0.35 && <path d={`M ${TREE_L - 4} ${NOTCH_Y} m -34 0 l 68 0 m -34 -34 l 0 68 m -24 -24 l 48 48 m 0 -48 l -48 48`} stroke="#FFFFFF" strokeWidth={6} strokeLinecap="round" opacity={1 - a / 0.35} />}
          {a < 0.4 && <circle cx={TREE_L - 4} cy={NOTCH_Y} r={20 + a * 170 * big} fill="none" stroke="#E4E4E7" strokeWidth={5} opacity={0.7 * (1 - a / 0.4)} />}
        </g>
      );
    })}
  </g>
);

/** Dust + leaves when the tree crashes down. */
const CrashFx: React.FC<{ t: number }> = ({ t }) => {
  const a = t - FALL_END;
  if (a < -0.05 || a > 2.0) return null;
  const k = Math.max(0, a) / 2.0;
  const R = TREE_L + TRUNK_W;
  const land = R + 640;
  return (
    <g>
      {Array.from({ length: 16 }).map((_, m) => (
        <circle key={m} cx={R + 80 + hash01(m) * (land - R + 120) + (hash01(m + 3) - 0.5) * 200 * k} cy={GROUND_Y - 20 - k * (40 + hash01(m + 6) * 120)} r={24 + k * 70 * (0.6 + hash01(m + 8))} fill="#6E7280" opacity={0.55 * (1 - k)} />
      ))}
      {Array.from({ length: 18 }).map((_, m) => (
        <ellipse key={`lf${m}`} cx={land - 200 + hash01(m + 21) * 400 + Math.sin(a * 3 + m) * 30} cy={GROUND_Y - 260 * Math.sin(Math.PI * Math.min(1, k * 1.6)) * hash01(m + 4) - 10} rx={7} ry={4} fill="#3E5A48" opacity={1 - k} />
      ))}
    </g>
  );
};

const Motes: React.FC<{ t: number }> = ({ t }) => {
  const g = goldLand(t);
  return (
    <g>
      {Array.from({ length: 70 }).map((_, i) => {
        const px = -300 + hash01(i + 1) * 4200;
        const py = 700 + hash01(i + 9) * 900;
        const drift = (t * (16 + hash01(i + 17) * 26) + hash01(i + 23) * 800) % 900;
        const gilded = Math.abs(px - SUN_X) < 300 && py < 1150 && g > 0.2;
        return <circle key={i} cx={px + Math.sin(t * 0.6 + i) * 18} cy={py - drift * 0.3} r={1.6 + hash01(i + 31) * 2.4} fill={gilded ? GOLD : "#C8CCD6"} opacity={0.25 + hash01(i + 47) * 0.35} />;
      })}
    </g>
  );
};

const FrontTufts: React.FC = () => (
  <g>
    {Array.from({ length: 36 }).map((_, i) => {
      const x = -300 + i * 130 + hash01(i) * 60;
      const h = 30 + hash01(i + 3) * 40;
      return <path key={i} d={`M ${x} ${GROUND_Y + 70} l 8 ${-h} l 6 ${h} l 8 ${-h * 0.7} l 6 ${h * 0.7} Z`} fill="#06070A" />;
    })}
  </g>
);

/** Glint on the freshly sharpened edge (white). */
const Gleam: React.FC<{ t: number }> = ({ t }) => {
  const g = gleam(t);
  if (g <= 0) return null;
  const f = figureAt(t);
  const tip = axeTip(f.j);
  const p = toWorld(f, [tip[0], tip[1] + 8]);
  return (
    <g opacity={g}>
      <path d={`M ${p.x} ${p.y} m -46 0 l 92 0 m -46 -46 l 0 92`} stroke="#FFFFFF" strokeWidth={5} strokeLinecap="round" />
      <circle cx={p.x} cy={p.y} r={14} fill="#FFFFFF" />
    </g>
  );
};

export const World: React.FC<{ t: number; camOverride?: Cam }> = ({ t, camOverride }) => {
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
            <stop offset="0%" stopColor="#05070C" />
            <stop offset="60%" stopColor="#0B1019" />
            <stop offset="100%" stopColor="#151B27" />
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
          <rect x={-1400} y={-1600} width={7000} height={5000} fill="url(#skyGrad)" />
        </g>
        <Sun t={t} />
        <Rays t={t} />
        <Forest />
        <Floor t={t} />
        <Stone x={STONE_X} t={t} sparks />
        <Stone x={STONE_X + LOOP_D} t={t} />
        <Tree t={t} dx={LOOP_D} fall={0} depth={0} shake={0} />
        <Tree t={t} dx={0} fall={fallAngle(t)} depth={notch(t)} shake={treeShake(t)} />
        <Motes t={t} />
        <CrashFx t={t} />
        <ellipse cx={fig.x} cy={GROUND_Y + 4} rx={50} ry={10} fill="#000" opacity={0.45} />
        <StickRig x={fig.x} y={fig.y} j={fig.j} facing={fig.facing} scale={FIG_S} sharp={sharpness(t)} />
        <ChopFx t={t} />
        <Gleam t={t} />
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
      <div style={{ fontFamily: "BebasNeue", fontSize: long ? 76 : 88, lineHeight: 1.05, letterSpacing: 1.8, textAlign: "center", maxWidth: 840, color: "#FFFFFF", transform: `scale(${pop})`, WebkitTextStroke: "3px #000", paintOrder: "stroke fill", textShadow: "0 6px 0 #000, 0 0 26px rgba(0,0,0,0.9)" }}>
        {words.map((w, i) => (
          <span key={i} style={{ color: gold.includes(norm(w)) ? GOLD : "#FFFFFF" }}>{w}{i < words.length - 1 ? " " : ""}</span>
        ))}
      </div>
    </div>
  );
};

const ChopHud: React.FC<{ t: number }> = ({ t }) => {
  const n = triesDone(t);
  const appear = interpolate(t, [0.2, 0.45], [0, 1], clamp);
  const fade = interpolate(t, [15.9, 16.5], [1, 0], clamp);
  if (fade <= 0.01 || appear <= 0.01) return null;
  const bump = ALL_CHOPS.reduce((acc, x) => (t >= x && t < x + 0.25 ? 1 + 0.14 * (1 - (t - x) / 0.25) : acc), 1);
  return (
    <div style={{ position: "absolute", top: 330, left: 0, right: 0, display: "flex", justifyContent: "center", opacity: appear * fade }}>
      <div style={{ display: "flex", flexDirection: "column", alignItems: "center", padding: "8px 36px 4px", borderRadius: 18, background: "rgba(12,12,16,0.88)", border: "3px solid #2A2A30", boxShadow: "0 8px 20px rgba(0,0,0,0.5)" }}>
        <div style={{ fontFamily: "Montserrat", fontSize: 28, letterSpacing: 8, color: "#A1A1AA", lineHeight: 1 }}>CHOPS</div>
        <div style={{ fontFamily: "BebasNeue", fontSize: 130, lineHeight: 0.9, letterSpacing: 2, color: "#FFFFFF", transform: `scale(${bump})` }}>{`0${n}`}</div>
      </div>
    </div>
  );
};

const Callout: React.FC<{ t: number }> = ({ t }) => {
  if (t < BUBBLE.s || t > BUBBLE.e) return null;
  const op = interpolate(t, [BUBBLE.s, BUBBLE.s + 0.2, BUBBLE.e - 0.25, BUBBLE.e], [0, 1, 1, 0], clamp);
  return (
    <div style={{ position: "absolute", top: 600, left: 40, width: 560, display: "flex", justifyContent: "center", opacity: op }}>
      <div style={{ position: "relative", padding: "18px 36px 20px", borderRadius: 22, background: "rgba(8,8,11,0.9)", border: "4px solid #6B6B74", fontFamily: "BebasNeue", fontSize: 80, letterSpacing: 1.5, color: "#E4E4E7", boxShadow: "0 8px 22px rgba(0,0,0,0.6)", textAlign: "center", whiteSpace: "nowrap" }}>
        {BUBBLE.text}
        <div style={{ position: "absolute", left: "50%", bottom: -22, width: 0, height: 0, marginLeft: -16, borderLeft: "16px solid transparent", borderRight: "16px solid transparent", borderTop: "22px solid #6B6B74" }} />
      </div>
    </div>
  );
};

const LightLeak: React.FC<{ t: number }> = ({ t }) => {
  const k = (0.5 + 0.5 * goldLand(t)) * (0.85 + 0.15 * Math.sin(t * 0.9));
  return <div style={{ position: "absolute", inset: 0, opacity: k, background: "radial-gradient(ellipse 50% 26% at 100% 8%, rgba(245,183,0,0.11), rgba(245,183,0,0) 70%)", pointerEvents: "none" }} />;
};

const [HOOK_A, HOOK_B] = HOOK.split(/(?<=\.) /);

export const Overlay: React.FC<{ t: number }> = ({ t }) => (
  <>
    <LightLeak t={t} />
    <div style={{ position: "absolute", top: 70, left: 0, right: 0, display: "flex", flexDirection: "column", alignItems: "center", gap: 0 }}>
      <div style={{ fontFamily: "BebasNeue", fontSize: 112, letterSpacing: 2, lineHeight: 0.92, textAlign: "center" }}>
        <div><GoldWords text={HOOK_A} gold={HOOK_GOLD} style={{ WebkitTextStroke: "3px #000", paintOrder: "stroke fill" }} /></div>
        <div><GoldWords text={HOOK_B} gold={HOOK_GOLD} style={{ WebkitTextStroke: "3px #000", paintOrder: "stroke fill" }} /></div>
      </div>
      {t < 3.5 && <div style={{ fontFamily: "Montserrat", fontSize: 34, letterSpacing: 5, color: "#E4E4E7", marginTop: 6 }}><GoldWords text={SUBTITLE} gold={SUB_GOLD} /></div>}
    </div>
    <ChopHud t={t} />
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

export const AxeShort: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame();
  const t = frame / FPS;
  return (
    <AbsoluteFill style={{ backgroundColor: "#05070C" }}>
      <Audio src={staticFile("audio/short11_master.wav")} />
      <World t={t} />
      <Overlay t={t} />
    </AbsoluteFill>
  );
};
void TRIES; void FALL_END; void smooth;
