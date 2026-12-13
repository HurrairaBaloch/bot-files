import React from "react";
import { AbsoluteFill, Audio, Easing, interpolate, staticFile, useCurrentFrame } from "remotion";
import { CTA_TEXT, GOLD, HOOK_A, HOOK_B, SUBTITLE } from "./config";
import {
  ARRIVE_T, CAPTIONS, CTA_START, DOOR, DURATION_S, FPS, LAND_Y, LOOK_UP,
  N_LOWER, REVEAL_START, RISE, RUN, STEP_POS, TIRED_START, WALL_X,
  camera, figureAt, hash01, stepAt,
} from "./sim";
import { StickRig } from "./StickRig";
import { useFonts } from "./useFonts";

const clamp = { extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const };

const DEPTH = { x: 36, y: -22 };

const stairPath = (x: number, y: number, run: number, rise: number) => {
  const { x: dx, y: dy } = DEPTH;
  // Front-left tread (x,y), front-right (x+run,y), then depth and riser.
  const fl = [x, y], fr = [x + run, y];
  const bl = [x + dx, y + dy], br = [x + run + dx, y + dy];
  const flb = [x, y + rise], frb = [x + run, y + rise];
  const brb = [x + run + dx, y + rise + dy];
  return { fl, fr, bl, br, flb, frb, brb };
};

const Stair: React.FC<{ x: number; y: number; run?: number; rise?: number; lit?: number }> = ({
  x, y, run = RUN, rise = RISE, lit = 0,
}) => {
  const p = stairPath(x, y, run, rise);
  const poly = (...pts: number[][]) => pts.map((q) => q.join(",")).join(" ");
  const tread = lit > 0.02 ? `rgba(245,183,0,${0.06 + lit * 0.18})` : "#2A2A32";
  const treadHi = lit > 0.02 ? `rgba(245,183,0,${0.2 + lit * 0.45})` : "#3A3A44";
  return (
    <g>
      <polygon points={poly(p.fr, p.br, p.brb, p.frb)} fill="#16161C" />
      <polygon points={poly(p.fl, p.fr, p.frb, p.flb)} fill="#1C1C22" />
      <polygon points={poly(p.fl, p.fr, p.br, p.bl)} fill={tread} />
      <line x1={p.fl[0]} y1={p.fl[1]} x2={p.fr[0]} y2={p.fr[1]} stroke={treadHi} strokeWidth={2.4} />
      <line x1={p.fr[0]} y1={p.fr[1]} x2={p.br[0]} y2={p.br[1]} stroke="#2E2E36" strokeWidth={1.4} />
    </g>
  );
};

const Landing: React.FC<{ lit: number }> = ({ lit }) => {
  const y = LAND_Y;
  const x0 = STEP_POS[16].x - 280;
  const x1 = WALL_X + 40;
  const { x: dx, y: dy } = DEPTH;
  const poly = (...pts: number[][]) => pts.map((q) => q.join(",")).join(" ");
  return (
    <g>
      <polygon
        points={poly([x0, y], [x1, y], [x1 + dx, y + dy], [x0 + dx, y + dy])}
        fill={lit > 0.15 ? "#2E2A20" : "#24242C"}
      />
      <line x1={x0} y1={y} x2={x1} y2={y} stroke={lit > 0.15 ? "rgba(245,183,0,0.45)" : "#3A3A44"} strokeWidth={2.6} />
      {/* front lip */}
      <polygon points={poly([x0, y], [x1, y], [x1, y + 16], [x0, y + 16])} fill="#16161C" />
    </g>
  );
};

const Walls: React.FC<{ leak: number }> = ({ leak }) => {
  const y = LAND_Y;
  const { x: dx, y: dy } = DEPTH;
  // Dead-end wall at the right of the landing — what the figure thinks is the top.
  const wx = WALL_X;
  const top = 220;
  return (
    <g>
      {/* shaft left / right dark planes, oversized */}
      <polygon points={`-500,400 -120,260 -120,2600 -500,2800`} fill="#09090C" />
      <polygon points={`1900,180 1500,80 1500,2600 2000,2800`} fill="#0A0A0E" />
      {/* ceiling / upper shaft */}
      <polygon points={`-400,80 1700,-40 1760,260 -340,380`} fill="#08080B" />

      {/* dead-end wall */}
      <polygon
        points={`${wx},${y} ${wx + 90},${y} ${wx + 90 + dx},${y + dy} ${wx + 90 + dx},${top + dy} ${wx + dx},${top + dy} ${wx},${top}`}
        fill="#141418"
      />
      <polygon
        points={`${wx},${y} ${wx + 90},${y} ${wx + 90},${top} ${wx},${top}`}
        fill="#1A1A20"
      />
      <line x1={wx} y1={top} x2={wx} y2={y} stroke="#2A2A32" strokeWidth={3} />
      {/* faint panel lines */}
      {[0, 1, 2, 3, 4].map((i) => (
        <line key={i} x1={wx + 12} y1={top + 80 + i * 200} x2={wx + 78} y2={top + 80 + i * 200} stroke="#24242C" strokeWidth={2} />
      ))}

      {/* gold light leak at the left edge of the landing, hinting at the corner */}
      <rect x={STEP_POS[16].x - 88} y={y - 420} width={6} height={420} fill={GOLD} opacity={0.08 + leak * 0.55} />
      <rect x={STEP_POS[16].x - 100} y={y - 420} width={30} height={420} fill={GOLD} opacity={0.03 + leak * 0.18} />
    </g>
  );
};

const Door: React.FC<{ t: number; appear: number }> = ({ t, appear }) => {
  const { x, y, w, h } = DOOR;
  const pulse = 0.85 + 0.15 * Math.sin(t * 2.2);
  const glow = appear * pulse;
  const cx = x;
  const base = y;
  const top = y - h;
  return (
    <g opacity={appear}>
      <ellipse cx={cx} cy={base - h * 0.45} rx={w * 1.1} ry={h * 0.7} fill={GOLD} opacity={0.16 * glow} filter="url(#goldBloom)" />
      <ellipse cx={cx} cy={base - h * 0.5} rx={w * 0.55} ry={h * 0.42} fill={GOLD} opacity={0.35 * glow} />
      {/* frame */}
      <path
        d={`M ${cx - w / 2} ${base} L ${cx - w / 2} ${top + w / 2} A ${w / 2} ${w / 2} 0 0 1 ${cx + w / 2} ${top + w / 2} L ${cx + w / 2} ${base} Z`}
        fill="#0C0C10"
        stroke={GOLD}
        strokeWidth={7}
      />
      <path
        d={`M ${cx - w / 2 + 14} ${base} L ${cx - w / 2 + 14} ${top + w / 2 + 4} A ${w / 2 - 14} ${w / 2 - 14} 0 0 1 ${cx + w / 2 - 14} ${top + w / 2 + 4} L ${cx + w / 2 - 14} ${base} Z`}
        fill={GOLD}
        opacity={0.55 + 0.25 * pulse}
        filter="url(#goldBloom)"
      />
      {/* inner bright */}
      <path
        d={`M ${cx - w / 2 + 28} ${base} L ${cx - w / 2 + 28} ${top + w / 2 + 14} A ${w / 2 - 28} ${w / 2 - 28} 0 0 1 ${cx + w / 2 - 28} ${top + w / 2 + 14} L ${cx + w / 2 - 28} ${base} Z`}
        fill="#FFF6C8"
        opacity={0.45 + 0.25 * pulse}
      />
      {/* light shaft onto the last steps */}
      <polygon
        points={`${cx - 30},${base} ${cx + 30},${base} ${cx + 160},${base + 80} ${cx - 90},${base + 120}`}
        fill={GOLD}
        opacity={0.12 * glow}
      />
    </g>
  );
};

const Motes: React.FC<{ t: number; gold: number }> = ({ t, gold }) => {
  const n = gold > 0.3 ? 44 : 32;
  return (
    <g>
      {Array.from({ length: n }).map((_, i) => {
        const px = -200 + hash01(i + 1) * 1800;
        const py = 200 + hash01(i + 9) * 2200;
        const sp = 18 + hash01(i + 17) * 36;
        const drift = ((t * sp + hash01(i + 23) * 800) % 900);
        const x = px + Math.sin(t * 0.6 + i) * 16;
        const y = py - drift * 0.35;
        const r = 1.4 + hash01(i + 31) * 2.2;
        const gilded = gold > 0.2 && hash01(i + 41) > 0.55;
        return (
          <circle
            key={i}
            cx={x}
            cy={y}
            r={r}
            fill={gilded ? GOLD : "#D4D4D8"}
            opacity={0.18 + hash01(i + 47) * 0.35 + (gilded ? gold * 0.35 : 0)}
          />
        );
      })}
    </g>
  );
};

export const World: React.FC<{ t: number }> = ({ t }) => {
  const fig = figureAt(t);
  const cam = camera(t);
  const appear = interpolate(t, [REVEAL_START + 0.7, REVEAL_START + 2.3], [0, 1], clamp);
  const leak = interpolate(t, [8, TIRED_START, REVEAL_START, REVEAL_START + 2], [0.15, 0.45, 0.75, 1], clamp);
  const upperLit = appear;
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
            <feGaussianBlur stdDeviation="16" result="b" />
            <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
          </filter>
          <linearGradient id="skyGrad" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#050507" />
            <stop offset="55%" stopColor="#0A0A0E" />
            <stop offset="100%" stopColor="#121018" />
          </linearGradient>
        </defs>

        {/* Oversized backdrop (120%+), extends well past any camera push */}
        <g transform="translate(540 960) scale(1.24) translate(-540 -960)">
          <rect x={-800} y={-800} width={2800} height={4000} fill="#050507" />
          <rect x={-800} y={-800} width={2800} height={4000} fill="url(#skyGrad)" />
        </g>

        <Walls leak={leak} />

        {/* lower flight: draw from the top down so nearer steps sit in front */}
        {Array.from({ length: N_LOWER }).map((_, i) => {
          const n = N_LOWER - i;
          const p = STEP_POS[n];
          return <Stair key={`lo${n}`} x={p.x - RUN * 0.5} y={p.y} run={RUN} rise={RISE} />;
        })}
        {/* ground step under the start */}
        <Stair x={STEP_POS[0].x - RUN * 0.5} y={STEP_POS[0].y} run={RUN} rise={RISE} />

        <Landing lit={appear} />

        {/* upper three steps + door — fade in as the camera comes around the corner */}
        <g opacity={appear}>
          <Door t={t} appear={appear} />
          {[17, 18, 19].map((n) => {
            const p = STEP_POS[n];
            return <Stair key={`up${n}`} x={p.x - 20} y={p.y} run={-62} rise={52} lit={upperLit} />;
          })}
          {/* small top platform in front of the door */}
          <Stair x={STEP_POS[19].x - 90} y={STEP_POS[19].y} run={-120} rise={18} lit={upperLit} />
        </g>

        <Motes t={t} gold={appear} />

        <ellipse cx={fig.x} cy={fig.y + 4} rx={34} ry={8} fill="#000" opacity={0.42} />
        <StickRig
          x={fig.x}
          y={fig.y}
          pose={fig.pose}
          phase={fig.phase}
          facing={fig.facing}
          scale={1.18}
          showHammer={false}
          showCan={false}
        />
      </svg>
    </div>
  );
};

const CAP_TOP = 1350;

const Caption: React.FC<{ t: number }> = ({ t }) => {
  const c = CAPTIONS.find((x) => t >= x.s && t < x.e);
  if (!c) return null;
  const local = t - c.s;
  const pop = interpolate(local, [0, 0.12, 0.22], [0.84, 1.07, 1], clamp);
  const words = c.text.split(" ");
  const long = c.text.length > 26;
  return (
    <div style={{ position: "absolute", top: CAP_TOP, left: 0, right: 0, height: 160, display: "flex", alignItems: "center", justifyContent: "center" }}>
      <div
        style={{
          fontFamily: "BebasNeue",
          fontSize: long ? 62 : 88,
          lineHeight: 1.05,
          letterSpacing: 1.8,
          textAlign: "center",
          color: "#FFFFFF",
          transform: `scale(${pop})`,
          WebkitTextStroke: "3px #000",
          paintOrder: "stroke fill",
          textShadow: "0 6px 0 #000, 0 0 26px rgba(0,0,0,0.9)",
        }}
      >
        {words.map((w, i) => (
          <span key={i} style={{ color: c.gold?.includes(w) ? GOLD : "#FFFFFF" }}>
            {w}{i < words.length - 1 ? " " : ""}
          </span>
        ))}
      </div>
    </div>
  );
};

const StepHud: React.FC<{ t: number }> = ({ t }) => {
  const n = stepAt(t);
  if (n <= 0) return null;
  const appear = interpolate(t, [1.05, 1.45], [0, 1], clamp);
  // Hide the hud shortly after arrival so the payoff typography owns the frame.
  const fade = interpolate(t, [ARRIVE_T + 0.4, ARRIVE_T + 1.4], [1, 0], clamp);
  const late = n >= 16;
  const label = n < 10 ? `0${n}` : String(n);
  return (
    <div style={{ position: "absolute", top: 290, left: 0, right: 0, display: "flex", justifyContent: "center", opacity: appear * fade }}>
      <div
        style={{
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          padding: "8px 36px 4px",
          borderRadius: 18,
          background: "rgba(12,12,16,0.88)",
          border: `3px solid ${late ? "rgba(245,183,0,0.7)" : "#2A2A30"}`,
          boxShadow: late ? "0 0 24px rgba(245,183,0,0.35)" : "0 8px 20px rgba(0,0,0,0.5)",
        }}
      >
        <div style={{ fontFamily: "Montserrat", fontSize: 28, letterSpacing: 8, color: "#A1A1AA", lineHeight: 1 }}>STEP</div>
        <div
          style={{
            fontFamily: "BebasNeue",
            fontSize: 152,
            lineHeight: 0.9,
            letterSpacing: 2,
            color: late ? GOLD : "#FFFFFF",
            textShadow: late ? `0 0 28px ${GOLD}` : "none",
          }}
        >
          {label}
        </div>
      </div>
    </div>
  );
};

const Callout: React.FC<{ t: number }> = ({ t }) => {
  if (t < 17.6 || t > 19.6) return null;
  const op = interpolate(t, [17.6, 17.85, 19.3, 19.6], [0, 1, 1, 0], clamp);
  return (
    <div
      style={{
        position: "absolute",
        top: 620,
        left: 0,
        right: 0,
        display: "flex",
        justifyContent: "center",
        opacity: op,
      }}
    >
      <div
        style={{
          position: "relative",
          padding: "18px 36px 20px",
          borderRadius: 22,
          background: "rgba(8,8,11,0.88)",
          border: "4px solid #6B6B74",
          fontFamily: "BebasNeue",
          fontSize: 80,
          letterSpacing: 1.5,
          color: "#E4E4E7",
          boxShadow: "0 8px 22px rgba(0,0,0,0.6)",
        }}
      >
        I'LL NEVER MAKE IT.
        <div style={{ position: "absolute", left: "50%", bottom: -22, width: 0, height: 0, marginLeft: -16, borderLeft: "16px solid transparent", borderRight: "16px solid transparent", borderTop: "22px solid #6B6B74" }} />
      </div>
    </div>
  );
};

/** All typography lives here — never inside the camera-transformed World. */
export const Overlay: React.FC<{ t: number; showCta?: boolean; showHud?: boolean; showCaptions?: boolean }> = ({
  t, showCta = true, showHud = true, showCaptions = true,
}) => (
  <>
    <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 290, background: "linear-gradient(#050507 78%, rgba(5,5,7,0))", pointerEvents: "none" }} />
    <div style={{ position: "absolute", left: 0, right: 0, top: CAP_TOP - 40, bottom: 0, background: "linear-gradient(rgba(5,5,7,0), rgba(5,5,7,0.92) 22%, #050507 60%)", pointerEvents: "none" }} />
    <div style={{ position: "absolute", top: 72, left: 0, right: 0, display: "flex", flexDirection: "column", alignItems: "center", gap: 4 }}>
      <div style={{ fontFamily: "BebasNeue", fontSize: 96, letterSpacing: 2, lineHeight: 0.92, display: "flex", flexDirection: "column", alignItems: "center" }}>
        <span style={{ color: "#FFFFFF", WebkitTextStroke: "3px #000", paintOrder: "stroke fill" }}>{HOOK_A}</span>
        <span style={{ color: GOLD, textShadow: "0 0 32px rgba(245,183,0,0.55)", WebkitTextStroke: "3px #000", paintOrder: "stroke fill" }}>{HOOK_B}</span>
      </div>
      {t < 3.5 && (
        <div style={{ fontFamily: "Montserrat", fontSize: 26, letterSpacing: 5, color: "#E4E4E7", marginTop: 4 }}>{SUBTITLE}</div>
      )}
    </div>
    {showHud && <StepHud t={t} />}
    <Callout t={t} />
    {showCaptions && <Caption t={t} />}
    {showCta && t >= CTA_START && t <= DURATION_S + 0.01 && (
      <div style={{ position: "absolute", top: CAP_TOP + 100, left: 0, right: 0, display: "flex", justifyContent: "center", opacity: interpolate(t, [CTA_START, CTA_START + 0.2], [0, 1], clamp) }}>
        <div
          style={{
            fontFamily: "BebasNeue",
            fontSize: 64,
            letterSpacing: 3,
            color: "#0A0A0D",
            background: GOLD,
            padding: "8px 28px 4px",
            borderRadius: 14,
            boxShadow: "0 0 28px rgba(245,183,0,0.55)",
            transform: `scale(${interpolate(t, [CTA_START, CTA_START + 0.15, CTA_START + 0.3], [0.8, 1.06, 1], { ...clamp, easing: Easing.out(Easing.quad) })})`,
          }}
        >
          {CTA_TEXT}
        </div>
      </div>
    )}
  </>
);

export const StairsShort: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame();
  const t = frame / FPS;
  return (
    <AbsoluteFill style={{ backgroundColor: "#050507" }}>
      <Audio src={staticFile("audio/short04_master.wav")} />
      <World t={t} />
      <Overlay t={t} />
    </AbsoluteFill>
  );
};
