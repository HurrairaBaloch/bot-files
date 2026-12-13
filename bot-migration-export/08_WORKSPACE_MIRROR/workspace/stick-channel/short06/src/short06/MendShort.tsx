import React from "react";
import { AbsoluteFill, Audio, Easing, interpolate, staticFile, useCurrentFrame } from "remotion";
import { CTA_TEXT, GOLD, HOOK_A, HOOK_B, SUBTITLE } from "./config";
import {
  CAPTIONS, CRACKS, CTA_START, DURATION_S, FIG_S, FPS, FLICKS, GROUND_Y, KNEEL_START,
  N_SEAMS, POT_S, POT_X, SEAM_LAG, SEAM_ORDER, STAND_UP,
  camera, figureAt, globAt, hash01, potGlow, potLift, seamProgress, seamsDone, smooth,
} from "./sim";
import type { Cam } from "./sim";
import { StickRig } from "./StickRig";
import { useFonts } from "./useFonts";

const clamp = { extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const };

const Hills: React.FC = () => (
  <g>
    <path d="M -800 980 L -200 780 L 180 860 L 520 700 L 880 820 L 1280 640 L 1700 760 L 2200 680 L 2800 820 L 2800 2000 L -800 2000 Z" fill="#0A0A0E" />
    <path d="M -800 1180 L -100 980 L 400 1100 L 860 940 L 1300 1080 L 1780 900 L 2300 1040 L 2800 960 L 2800 2000 L -800 2000 Z" fill="#0E0E14" />
    <path d="M -800 1380 L 40 1220 L 520 1320 L 900 1240 L 1300 1330 L 1700 1250 L 2100 1330 L 2500 1230 L 2800 1300 L 2800 2000 L -800 2000 Z" fill="#12121A" />
  </g>
);

const Floor: React.FC<{ glow: number }> = ({ glow }) => {
  const y = GROUND_Y;
  return (
    <g>
      <path d={`M -600 ${y + 80} L 3000 ${y + 40} L 3000 ${y - 70} L -600 ${y - 40} Z`} fill="#1A1A20" />
      <path d={`M -600 ${y + 20} L 3000 ${y - 8} L 3000 ${y - 44} L -600 ${y - 18} Z`} fill="#22222A" />
      <line x1={-600} y1={y - 18} x2={3000} y2={y - 44} stroke={glow > 0.4 ? `rgba(245,183,0,${0.05 + glow * 0.10})` : "#2A2A32"} strokeWidth={3} />
      <line x1={-600} y1={y + 80} x2={3000} y2={y + 40} stroke="#141418" strokeWidth={2} />
      <path d={`M -600 ${y + 80} L 3000 ${y + 40} L 3000 3200 L -600 3200 Z`} fill="#0C0C10" />
    </g>
  );
};

const Roadside: React.FC = () => (
  <g>
    {Array.from({ length: 36 }).map((_, i) => (
      <rect key={`d${i}`} x={-200 + i * 90} y={GROUND_Y - 10} width={36} height={5} rx={1.5} fill="#2E2E36" />
    ))}
    {Array.from({ length: 28 }).map((_, i) => {
      const x = 60 + i * 95 + (i % 2 === 0 ? -40 : 40);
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
    {/* a few old clay jars along the shoulder, far from the hero pot */}
    {[120, 520, 2050, 2380].map((x, i) => (
      <g key={`j${i}`} transform={`translate(${x}, ${GROUND_Y - 30}) scale(${0.55 + (i % 2) * 0.12})`} opacity={0.8}>
        <path d="M -22 0 C -36 -22 -38 -52 -24 -70 L -14 -78 L 14 -78 L 24 -70 C 38 -52 36 -22 22 0 Z" fill="#1E1A1C" stroke="#2A2428" strokeWidth={2} />
      </g>
    ))}
  </g>
);

const Motes: React.FC<{ t: number; gold: number }> = ({ t, gold }) => {
  const n = gold > 0.3 ? 64 : 52;
  return (
    <g>
      {Array.from({ length: n }).map((_, i) => {
        const px = -200 + hash01(i + 1) * 2600;
        const py = 400 + hash01(i + 9) * 1600;
        const sp = 18 + hash01(i + 17) * 36;
        const drift = (t * sp + hash01(i + 23) * 800) % 900;
        const x = px + Math.sin(t * 0.6 + i) * 16;
        const y = py - drift * 0.35;
        const r = 1.4 + hash01(i + 31) * 2.2;
        const gilded = gold > 0.2 && hash01(i + 41) > 0.6;
        return <circle key={i} cx={x} cy={y} r={r} fill={gilded ? GOLD : "#D4D4D8"} opacity={0.26 + hash01(i + 47) * 0.36 + (gilded ? gold * 0.25 : 0)} />;
      })}
    </g>
  );
};

const Crucible: React.FC<{ x: number; t: number; show: number }> = ({ x, t, show }) => {
  const pulse = 0.9 + 0.1 * Math.sin(t * 3.1);
  return (
    <g transform={`translate(${x}, ${GROUND_Y - 2})`} opacity={show}>
      <ellipse cx={0} cy={4} rx={44} ry={8} fill="#000" opacity={0.4} />
      <ellipse cx={0} cy={-40} rx={46} ry={26} fill={GOLD} opacity={0.12 * pulse} filter="url(#goldBloom)" />
      <path d="M -30 -34 L -24 0 L 24 0 L 30 -34 Z" fill="#2A2A32" stroke="#3C3C46" strokeWidth={2.5} />
      <ellipse cx={0} cy={-34} rx={30} ry={8} fill="#1C1C22" stroke="#3C3C46" strokeWidth={2.5} />
      <ellipse cx={0} cy={-34} rx={24} ry={5.5} fill={GOLD} opacity={0.85 * pulse} />
    </g>
  );
};

const Pot: React.FC<{ t: number }> = ({ t }) => {
  const lift = potLift(t);
  const glow = potGlow(t);
  const lantern = smooth((t - STAND_UP) / 4);
  return (
    <g>
      {/* soft lantern halo + beam, kept subtle */}
      <g opacity={lantern}>
        <ellipse cx={POT_X} cy={GROUND_Y - 150 * POT_S - lift} rx={260} ry={300} fill="url(#potHalo)" />
        <path
          d={`M ${POT_X - 60} ${GROUND_Y - 200 * POT_S - lift} L ${POT_X - 230} ${GROUND_Y - 1100} L ${POT_X + 230} ${GROUND_Y - 1100} L ${POT_X + 60} ${GROUND_Y - 200 * POT_S - lift} Z`}
          fill="url(#beam)"
          opacity={0.55 + 0.1 * Math.sin(t * 1.4)}
        />
      </g>
      {/* plinth */}
      <g transform={`translate(${POT_X}, ${GROUND_Y})`}>
        <ellipse cx={0} cy={6} rx={120} ry={14} fill="#000" opacity={0.45} />
        <path d="M -96 6 L -86 -18 L 86 -18 L 96 6 Z" fill="#26262E" stroke="#34343E" strokeWidth={2.5} />
      </g>
      {/* the pot */}
      <g transform={`translate(${POT_X}, ${GROUND_Y - 18 - lift}) scale(${POT_S})`}>
        <path
          d="M -48 0 C -78 -40 -88 -100 -60 -140 L -34 -158 L -34 -172 L 34 -172 L 34 -158 L 60 -140 C 88 -100 78 -40 48 0 Z"
          fill="#7C4C33"
          stroke="#432616"
          strokeWidth={3}
        />
        <path d="M -52 -60 C -62 -96 -52 -122 -36 -146" fill="none" stroke="#9A6444" strokeWidth={5} opacity={0.5} />
        <ellipse cx={0} cy={-172} rx={36} ry={7} fill="#2A160C" stroke="#432616" strokeWidth={3} />
        {/* dark open cracks */}
        {CRACKS.map((c, i) => (
          <polyline key={`c${i}`} points={c.map((p) => p.join(",")).join(" ")} fill="none" stroke="#120904" strokeWidth={5.5} strokeLinecap="round" strokeLinejoin="round" />
        ))}
        {/* gold seams, swept in one by one */}
        {SEAM_ORDER.map((ci, i) => {
          const p = seamProgress(t, i);
          if (p <= 0) return null;
          const c = CRACKS[ci];
          const settle = 0.85 + 0.15 * Math.sin(t * 2.2 + i);
          return (
            <g key={`s${i}`}>
              <polyline
                points={c.map((q) => q.join(",")).join(" ")}
                pathLength={1}
                strokeDasharray="1 1"
                strokeDashoffset={1 - p}
                fill="none"
                stroke={GOLD}
                strokeWidth={9}
                strokeLinecap="round"
                strokeLinejoin="round"
                opacity={0.22 * settle}
                filter="url(#goldBloom)"
              />
              <polyline
                points={c.map((q) => q.join(",")).join(" ")}
                pathLength={1}
                strokeDasharray="1 1"
                strokeDashoffset={1 - p}
                fill="none"
                stroke={GOLD}
                strokeWidth={5}
                strokeLinecap="round"
                strokeLinejoin="round"
              />
            </g>
          );
        })}
        <ellipse cx={0} cy={-90} rx={70} ry={90} fill={GOLD} opacity={0.05 * glow} filter="url(#goldBloom)" />
      </g>
    </g>
  );
};

const Glob: React.FC<{ t: number }> = ({ t }) => {
  const g = globAt(t);
  if (!g) return null;
  return (
    <g>
      <circle cx={g.x} cy={g.y} r={26} fill={GOLD} opacity={0.18} filter="url(#goldBloom)" />
      <circle cx={g.x} cy={g.y} r={10} fill={GOLD} />
    </g>
  );
};

const Impact: React.FC<{ t: number }> = ({ t }) => (
  <g>
    {FLICKS.map((f, i) => {
      const a = t - (f + SEAM_LAG);
      if (a < 0 || a > 0.6) return null;
      const c = CRACKS[SEAM_ORDER[i]][0];
      const k = a / 0.6;
      return (
        <circle key={i} cx={POT_X + c[0] * POT_S} cy={GROUND_Y - 18 + c[1] * POT_S} r={14 + k * 56} fill="none" stroke={GOLD} strokeWidth={3} opacity={0.5 * (1 - k)} />
      );
    })}
  </g>
);

export const World: React.FC<{ t: number; camOverride?: Cam }> = ({ t, camOverride }) => {
  const fig = figureAt(t);
  const cam = camOverride ?? camera(t);
  const glow = potGlow(t);
  const crucibleShow = interpolate(t, [KNEEL_START - 0.4, KNEEL_START + 0.4, STAND_UP - 0.2, STAND_UP + 0.6], [0, 1, 1, 0], clamp);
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
          <radialGradient id="potHalo" cx="50%" cy="50%" r="50%">
            <stop offset="0%" stopColor={GOLD} stopOpacity={0.10} />
            <stop offset="100%" stopColor={GOLD} stopOpacity={0} />
          </radialGradient>
          <linearGradient id="beam" x1="0" y1="1" x2="0" y2="0">
            <stop offset="0%" stopColor={GOLD} stopOpacity={0.07} />
            <stop offset="100%" stopColor={GOLD} stopOpacity={0} />
          </linearGradient>
        </defs>

        {/* Oversized backdrop (150%), extends well past any camera push */}
        <g transform="translate(540 960) scale(1.50) translate(-540 -960)">
          <rect x={-800} y={-800} width={3600} height={4000} fill="#050507" />
          <rect x={-800} y={-800} width={3600} height={4000} fill="url(#skyGrad)" />
        </g>

        <Hills />
        <Floor glow={glow} />
        <Roadside />
        <Motes t={t} gold={glow} />
        <Pot t={t} />
        <Impact t={t} />
        <Crucible x={fig.x + 66} t={t} show={crucibleShow} />
        <Glob t={t} />

        <ellipse cx={fig.x} cy={fig.y + 4} rx={36} ry={8} fill="#000" opacity={0.42} />
        <StickRig
          x={fig.x}
          y={fig.y}
          pose={fig.pose}
          phase={fig.phase}
          facing={fig.facing}
          scale={FIG_S}
          showHeldStone={fig.showGlob}
          heldRender={(s) => (
            <g>
              <circle cx={s.x} cy={s.y} r={16} fill={GOLD} opacity={0.2} />
              <circle cx={s.x} cy={s.y} r={7.5} fill={GOLD} />
            </g>
          )}
        />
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
          fontFamily: "BebasNeue",
          fontSize: long ? 66 : 88,
          lineHeight: 1.05,
          letterSpacing: 1.8,
          textAlign: "center",
          maxWidth: 820,
          color: "#FFFFFF",
          transform: `scale(${pop})`,
          WebkitTextStroke: "3px #000",
          paintOrder: "stroke fill",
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

const SeamsHud: React.FC<{ t: number }> = ({ t }) => {
  const n = seamsDone(t);
  const appear = interpolate(t, [1.05, 1.45], [0, 1], clamp);
  const fade = interpolate(t, [STAND_UP + 0.4, STAND_UP + 1.6], [1, 0], clamp);
  if (fade <= 0.01 && t > STAND_UP) return null;
  const full = n >= N_SEAMS;
  const label = n < 10 ? `0${n}` : String(n);
  return (
    <div style={{ position: "absolute", top: 304, left: 0, right: 0, display: "flex", justifyContent: "center", opacity: appear * fade }}>
      <div
        style={{
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          padding: "8px 36px 4px",
          borderRadius: 18,
          background: "rgba(12,12,16,0.88)",
          border: `3px solid ${full ? "rgba(245,183,0,0.7)" : "#2A2A30"}`,
          boxShadow: full ? "0 0 24px rgba(245,183,0,0.3)" : "0 8px 20px rgba(0,0,0,0.5)",
        }}
      >
        <div style={{ fontFamily: "Montserrat", fontSize: 28, letterSpacing: 8, color: "#A1A1AA", lineHeight: 1 }}>GOLD SEAMS</div>
        <div style={{ fontFamily: "BebasNeue", fontSize: 152, lineHeight: 0.9, letterSpacing: 2, color: full ? GOLD : "#FFFFFF", textShadow: full ? `0 0 24px ${GOLD}` : "none" }}>
          {label}
        </div>
      </div>
    </div>
  );
};

const BUBBLE = { s: 8.2, e: 10.4, text: "IT'S RUINED." };
const Callout: React.FC<{ t: number }> = ({ t }) => {
  if (t < BUBBLE.s || t > BUBBLE.e) return null;
  const op = interpolate(t, [BUBBLE.s, BUBBLE.s + 0.25, BUBBLE.e - 0.3, BUBBLE.e], [0, 1, 1, 0], clamp);
  return (
    <div style={{ position: "absolute", top: 640, left: 80, width: 520, display: "flex", justifyContent: "center", opacity: op }}>
      <div
        style={{
          position: "relative",
          padding: "18px 36px 20px",
          borderRadius: 22,
          background: "rgba(8,8,11,0.9)",
          border: "4px solid #6B6B74",
          fontFamily: "BebasNeue",
          fontSize: 80,
          letterSpacing: 1.5,
          color: "#E4E4E7",
          boxShadow: "0 8px 22px rgba(0,0,0,0.6)",
          textAlign: "center",
          whiteSpace: "nowrap",
        }}
      >
        {BUBBLE.text}
        <div style={{ position: "absolute", left: "50%", bottom: -22, width: 0, height: 0, marginLeft: -16, borderLeft: "16px solid transparent", borderRight: "16px solid transparent", borderTop: "22px solid #6B6B74" }} />
      </div>
    </div>
  );
};

export const Overlay: React.FC<{ t: number; showHud?: boolean; showCaptions?: boolean; showCta?: boolean }> = ({
  t, showHud = true, showCaptions = true, showCta = true,
}) => (
  <>
    <div style={{ position: "absolute", top: 72, left: 0, right: 0, display: "flex", flexDirection: "column", alignItems: "center", gap: 4 }}>
      <div style={{ fontFamily: "BebasNeue", fontSize: 100, letterSpacing: 2, lineHeight: 0.92, display: "flex", flexDirection: "column", alignItems: "center" }}>
        <span style={{ color: "#FFFFFF", WebkitTextStroke: "3px #000", paintOrder: "stroke fill" }}>{HOOK_A}</span>
        <span style={{ color: GOLD, textShadow: "0 0 32px rgba(245,183,0,0.55)", WebkitTextStroke: "3px #000", paintOrder: "stroke fill" }}>{HOOK_B}</span>
      </div>
      {t < 3.5 && (
        <div style={{ fontFamily: "Montserrat", fontSize: 28, letterSpacing: 5, color: "#E4E4E7", marginTop: 4 }}>{SUBTITLE}</div>
      )}
    </div>
    {showHud && <SeamsHud t={t} />}
    <Callout t={t} />
    {showCaptions && <Caption t={t} />}
    {showCta && t >= CTA_START && t <= DURATION_S + 0.01 && (
      <div style={{ position: "absolute", top: CAP_TOP + 100, left: 0, right: 0, display: "flex", justifyContent: "center", opacity: interpolate(t, [CTA_START, CTA_START + 0.2], [0, 1], clamp) }}>
        <div
          style={{
            fontFamily: "BebasNeue",
            fontSize: 68,
            letterSpacing: 3,
            color: "#0A0A0D",
            background: GOLD,
            padding: "8px 30px 4px",
            borderRadius: 14,
            boxShadow: "0 0 24px rgba(245,183,0,0.45)",
            transform: `scale(${interpolate(t, [CTA_START, CTA_START + 0.15, CTA_START + 0.3], [0.8, 1.06, 1], { ...clamp, easing: Easing.out(Easing.quad) })})`,
          }}
        >
          {CTA_TEXT}
        </div>
      </div>
    )}
  </>
);

export const MendShort: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame();
  const t = frame / FPS;
  return (
    <AbsoluteFill style={{ backgroundColor: "#050507" }}>
      <Audio src={staticFile("audio/short06_master.wav")} />
      <World t={t} />
      <Overlay t={t} />
    </AbsoluteFill>
  );
};
