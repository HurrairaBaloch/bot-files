import React from "react";
import { AbsoluteFill, Audio, Easing, interpolate, staticFile, useCurrentFrame } from "remotion";
import { CTA_TEXT, GOLD, HOOK_A, HOOK_B, SUBTITLE } from "./config";
import {
  BUBBLE, CAPTIONS, CTA_START, DURATION_S, FIG_S, FPS, GROUND_Y, INSPECT_END, LIMIT_X, PEG_X,
  SLUMP_END, SNAP, TRIES, camera, figureAt, hash01, smooth, toWorld, triesDone,
} from "./sim";
import type { Cam } from "./sim";
import { StickRig } from "./StickRig";
import { useFonts } from "./useFonts";

const clamp = { extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const };
const ROPE = "#CDA77C";
const ROPE_LEN = 330;
const PEG_TOP = { x: PEG_X, y: GROUND_Y - 44 };

const Hills: React.FC = () => (
  <g>
    <path d="M -800 980 L -200 780 L 180 860 L 520 700 L 880 820 L 1280 640 L 1700 760 L 2200 680 L 2800 820 L 3300 700 L 3800 800 L 3800 2000 L -800 2000 Z" fill="#0A0A0E" />
    <path d="M -800 1180 L -100 980 L 400 1100 L 860 940 L 1300 1080 L 1780 900 L 2300 1040 L 2800 960 L 3300 1060 L 3800 980 L 3800 2000 L -800 2000 Z" fill="#0E0E14" />
    <path d="M -800 1380 L 40 1220 L 520 1320 L 900 1240 L 1300 1330 L 1700 1250 L 2100 1330 L 2500 1230 L 2900 1310 L 3400 1250 L 3800 1300 L 3800 2000 L -800 2000 Z" fill="#12121A" />
  </g>
);

const Dawn: React.FC<{ t: number }> = ({ t }) => {
  // Subtle gold light leak from the open road ahead; grows a little after the snap.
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
      {/* worn track: years of pacing between the peg and the limit */}
      <path d={`M ${PEG_X - 30} ${y + 6} L ${LIMIT_X + 20} ${y + 4} L ${LIMIT_X + 20} ${y - 6} L ${PEG_X - 30} ${y - 4} Z`} fill="#141418" />
      {/* the old limit: scratch marks */}
      {[-14, -6, 2, 10].map((d, i) => (
        <line key={i} x1={LIMIT_X + 16 + d} y1={y - 12 + i} x2={LIMIT_X + 6 + d} y2={y + 10} stroke="#3A3A44" strokeWidth={2.5} strokeLinecap="round" />
      ))}
    </g>
  );
};

const Roadside: React.FC = () => (
  <g>
    {Array.from({ length: 52 }).map((_, i) => (
      <rect key={`d${i}`} x={-400 + i * 90} y={GROUND_Y - 10} width={36} height={5} rx={1.5} fill="#3E3E48" />
    ))}
    {/* lamp posts along the open road: the way ahead is lit */}
    {Array.from({ length: 12 }).map((_, i) => {
      const x = 1060 + i * 240;
      return (
        <g key={`l${i}`}>
          <line x1={x} y1={GROUND_Y - 36} x2={x} y2={GROUND_Y - 190} stroke="#4A4A55" strokeWidth={6} strokeLinecap="round" />
          <line x1={x} y1={GROUND_Y - 190} x2={x + 22} y2={GROUND_Y - 196} stroke="#4A4A55" strokeWidth={5} strokeLinecap="round" />
          <circle cx={x + 24} cy={GROUND_Y - 186} r={16} fill={GOLD} opacity={0.14} />
          <circle cx={x + 24} cy={GROUND_Y - 186} r={6} fill={GOLD} opacity={0.85} />
        </g>
      );
    })}
    {Array.from({ length: 40 }).map((_, i) => {
      const x = -140 + i * 95 + (i % 2 === 0 ? -40 : 40);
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
    {/* grass tufts on the open road ahead */}
    {Array.from({ length: 22 }).map((_, i) => {
      const x = 1100 + i * 120 + hash01(i + 3) * 50;
      return <path key={`g${i}`} d={`M ${x} ${GROUND_Y + 30} l -8 -22 M ${x} ${GROUND_Y + 30} l 2 -28 M ${x} ${GROUND_Y + 30} l 10 -20`} stroke="#2C3A2C" strokeWidth={3} strokeLinecap="round" fill="none" />;
    })}
  </g>
);

const Motes: React.FC<{ t: number }> = ({ t }) => {
  const gold = smooth((t - SNAP) / 3);
  return (
    <g>
      {Array.from({ length: 70 }).map((_, i) => {
        const px = -300 + hash01(i + 1) * 3600;
        const py = 400 + hash01(i + 9) * 1600;
        const sp = 18 + hash01(i + 17) * 36;
        const drift = (t * sp + hash01(i + 23) * 800) % 900;
        const x = px + Math.sin(t * 0.6 + i) * 16;
        const y = py - drift * 0.35;
        const r = 1.4 + hash01(i + 31) * 2.2;
        const gilded = gold > 0.2 && hash01(i + 41) > 0.65;
        return <circle key={i} cx={x} cy={y} r={r} fill={gilded ? GOLD : "#D4D4D8"} opacity={0.24 + hash01(i + 47) * 0.34} />;
      })}
    </g>
  );
};

const Peg: React.FC = () => (
  <g transform={`translate(${PEG_X}, ${GROUND_Y})`}>
    <ellipse cx={0} cy={6} rx={34} ry={7} fill="#000" opacity={0.45} />
    <path d="M -11 4 L -10 -50 L 0 -58 L 10 -50 L 11 4 Z" fill="#5A3F2A" stroke="#3A281A" strokeWidth={2.5} />
    <path d="M -6 -44 L -5 -4" stroke="#7A583C" strokeWidth={3} opacity={0.7} />
    <ellipse cx={0} cy={-44} rx={13} ry={4.5} fill="none" stroke={ROPE} strokeWidth={4} />
  </g>
);

type Pt = { x: number; y: number };
const sagPath = (a: Pt, b: Pt, sag: number) => {
  const mx = (a.x + b.x) / 2;
  const my = Math.min(GROUND_Y - 2, (a.y + b.y) / 2 + sag);
  return `M ${a.x.toFixed(1)} ${a.y.toFixed(1)} Q ${mx.toFixed(1)} ${(2 * my - (a.y + b.y) / 2).toFixed(1)} ${b.x.toFixed(1)} ${b.y.toFixed(1)}`;
};
const RopeStroke: React.FC<{ d: string }> = ({ d }) => (
  <g fill="none" strokeLinecap="round">
    <path d={d} stroke="#000" strokeWidth={7} opacity={0.35} />
    <path d={d} stroke={ROPE} strokeWidth={4} />
  </g>
);

const Rope: React.FC<{ t: number }> = ({ t }) => {
  const f = figureAt(t);
  const ankle = toWorld(f, f.j.footB);
  const ank = { x: ankle.x, y: ankle.y - 4 };
  if (t < SNAP) {
    const taut = TRIES.some((x) => t >= x && t < x + 0.45) || t >= INSPECT_END + 0.6;
    const vib = TRIES.reduce((acc, x) => (t >= x && t < x + 0.45 ? Math.sin((t - x) * 70) * 8 * (1 - (t - x) / 0.45) : acc), 0)
      + (t >= INSPECT_END + 0.6 ? Math.sin(t * 55) * 1.6 : 0);
    if (t >= SLUMP_END + 0.9 && t < INSPECT_END + 0.6) {
      // rope lifted through the hand to the eye
      const hand = toWorld(f, f.j.handA);
      return (
        <g>
          <RopeStroke d={sagPath(PEG_TOP, hand, 40)} />
          <RopeStroke d={sagPath(hand, ank, 14)} />
          {/* frayed fibres: it's just a thread */}
          {[0, 1, 2].map((i) => (
            <path key={i} d={`M ${hand.x - 18 - i * 22} ${hand.y + 10 + i * 9} l ${-6 + i * 3} ${-9 - i * 2}`} stroke={ROPE} strokeWidth={1.6} fill="none" opacity={0.85} />
          ))}
        </g>
      );
    }
    const d = Math.hypot(ank.x - PEG_TOP.x, ank.y - PEG_TOP.y);
    const sag = taut ? vib : Math.max(6, (ROPE_LEN - d) * 0.9);
    return <RopeStroke d={sagPath(PEG_TOP, ank, sag)} />;
  }
  // After the snap: the peg end drops and recoils; a short frayed tail drags from the ankle.
  const a = t - SNAP;
  const snapF = figureAt(SNAP - 1e-3);
  const sAnk = toWorld(snapF, snapF.j.footB);
  const B = { x: (PEG_TOP.x + sAnk.x) / 2 + 40, y: (PEG_TOP.y + sAnk.y) / 2 };
  const k = Math.min(1, a / 0.5);
  const E = { x: B.x - 110 * (1 - Math.pow(1 - k, 2)), y: Math.min(GROUND_Y - 3, B.y + 900 * a * a) };
  const tail = { x: ank.x - 70, y: GROUND_Y - 3 };
  return (
    <g>
      <RopeStroke d={sagPath(PEG_TOP, E, 20 * k)} />
      <RopeStroke d={sagPath(ank, tail, 6)} />
    </g>
  );
};

const SnapBurst: React.FC<{ t: number }> = ({ t }) => {
  const a = t - SNAP;
  if (a < 0 || a > 1.0) return null;
  const snapF = figureAt(SNAP - 1e-3);
  const sAnk = toWorld(snapF, snapF.j.footB);
  const B = { x: (PEG_TOP.x + sAnk.x) / 2 + 40, y: (PEG_TOP.y + sAnk.y) / 2 };
  const k = a / 1.0;
  return (
    <g>
      <circle cx={B.x} cy={B.y} r={20 + k * 120} fill="none" stroke={GOLD} strokeWidth={4} opacity={0.6 * (1 - k)} />
      <circle cx={B.x} cy={B.y} r={34} fill={GOLD} opacity={0.35 * (1 - k)} filter="url(#goldBloom)" />
      {Array.from({ length: 14 }).map((_, i) => {
        const ang = (i / 14) * Math.PI * 2 + hash01(i) * 0.4;
        const sp = 160 + hash01(i + 5) * 220;
        const x = B.x + Math.cos(ang) * sp * a;
        const y = B.y + Math.sin(ang) * sp * a + 420 * a * a;
        return <circle key={i} cx={x} cy={y} r={4.5 * (1 - k) + 1} fill={GOLD} opacity={1 - k} />;
      })}
    </g>
  );
};

const YankDust: React.FC<{ t: number }> = ({ t }) => (
  <g>
    {TRIES.map((tr, i) => {
      const a = t - tr;
      if (a < 0 || a > 0.7) return null;
      const k = a / 0.7;
      return (
        <g key={i} opacity={0.5 * (1 - k)}>
          {[0, 1, 2, 3, 4].map((m) => (
            <circle key={m} cx={LIMIT_X - 40 + (m - 2) * 18 - k * 30} cy={GROUND_Y - 6 - k * (10 + m * 6)} r={8 + k * 14} fill="#6B6B74" />
          ))}
        </g>
      );
    })}
  </g>
);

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
            <feGaussianBlur stdDeviation="2.2" result="b" />
            <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
          </filter>
          <filter id="goldBloom" x="-80%" y="-80%" width="260%" height="260%">
            <feGaussianBlur stdDeviation="12" result="b" />
            <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
          </filter>
          <linearGradient id="skyGrad" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#050507" />
            <stop offset="55%" stopColor="#0A0A0E" />
            <stop offset="100%" stopColor="#121018" />
          </linearGradient>
          <radialGradient id="dawn" cx="50%" cy="50%" r="50%">
            <stop offset="0%" stopColor={GOLD} stopOpacity={0.16} />
            <stop offset="100%" stopColor={GOLD} stopOpacity={0} />
          </radialGradient>
        </defs>

        {/* Oversized backdrop (150%), extends well past any camera push */}
        <g transform="translate(540 960) scale(1.50) translate(-540 -960)">
          <rect x={-1200} y={-800} width={5000} height={4000} fill="#050507" />
          <rect x={-1200} y={-800} width={5000} height={4000} fill="url(#skyGrad)" />
        </g>
        <Dawn t={t} />
        <Hills />
        <Floor />
        <Roadside />
        <Motes t={t} />
        <YankDust t={t} />
        <Peg />
        <ellipse cx={fig.x} cy={fig.y + 4} rx={36} ry={8} fill="#000" opacity={0.42} />
        <Rope t={t} />
        <StickRig x={fig.x} y={fig.y} j={fig.j} facing={fig.facing} scale={FIG_S} />
        <SnapBurst t={t} />
      </svg>
    </div>
  );
};

// Captions sit with their text bottom ≥ 470px above the frame bottom.
const CAP_TOP = 1270;
const norm = (w: string) => w.replace(/[^A-Z0-9']/gi, "").toUpperCase();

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
        <div style={{ fontFamily: "Montserrat", fontSize: 28, letterSpacing: 8, color: "#A1A1AA", lineHeight: 1 }}>TRIES</div>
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
    <div style={{ position: "absolute", top: 640, left: 400, width: 560, display: "flex", justifyContent: "center", opacity: op }}>
      <div style={{ position: "relative", padding: "18px 36px 20px", borderRadius: 22, background: "rgba(8,8,11,0.9)", border: "4px solid #6B6B74", fontFamily: "BebasNeue", fontSize: 80, letterSpacing: 1.5, color: "#E4E4E7", boxShadow: "0 8px 22px rgba(0,0,0,0.6)", textAlign: "center", whiteSpace: "nowrap" }}>
        {BUBBLE.text}
        <div style={{ position: "absolute", left: "50%", bottom: -22, width: 0, height: 0, marginLeft: -16, borderLeft: "16px solid transparent", borderRight: "16px solid transparent", borderTop: "22px solid #6B6B74" }} />
      </div>
    </div>
  );
};

const LightLeak: React.FC<{ t: number }> = ({ t }) => {
  const k = smooth((t - SNAP) / 2.5) * (0.85 + 0.15 * Math.sin(t * 0.9));
  if (k <= 0.001) return null;
  return <div style={{ position: "absolute", inset: 0, opacity: k, background: "radial-gradient(ellipse 60% 40% at 100% 18%, rgba(245,183,0,0.10), rgba(245,183,0,0) 70%)", pointerEvents: "none" }} />;
};

export const Overlay: React.FC<{ t: number; showHud?: boolean; showCaptions?: boolean; showCta?: boolean }> = ({ t, showHud = true, showCaptions = true, showCta = true }) => (
  <>
    <LightLeak t={t} />
    <div style={{ position: "absolute", top: 72, left: 0, right: 0, display: "flex", flexDirection: "column", alignItems: "center", gap: 4 }}>
      <div style={{ fontFamily: "BebasNeue", fontSize: 100, letterSpacing: 2, lineHeight: 0.92, display: "flex", flexDirection: "column", alignItems: "center" }}>
        <span style={{ color: "#FFFFFF", WebkitTextStroke: "3px #000", paintOrder: "stroke fill" }}>{HOOK_A}</span>
        <span style={{ color: GOLD, textShadow: "0 0 32px rgba(245,183,0,0.55)", WebkitTextStroke: "3px #000", paintOrder: "stroke fill" }}>{HOOK_B}</span>
      </div>
      {t < 3.5 && <div style={{ fontFamily: "Montserrat", fontSize: 28, letterSpacing: 5, color: "#E4E4E7", marginTop: 4 }}>{SUBTITLE}</div>}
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

export const RopeShort: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame();
  const t = frame / FPS;
  return (
    <AbsoluteFill style={{ backgroundColor: "#050507" }}>
      <Audio src={staticFile("audio/short07_master.wav")} />
      <World t={t} />
      <Overlay t={t} />
    </AbsoluteFill>
  );
};
