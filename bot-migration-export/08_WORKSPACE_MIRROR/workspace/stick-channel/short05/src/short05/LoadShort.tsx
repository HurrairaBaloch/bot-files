import React from "react";
import { AbsoluteFill, Audio, Easing, interpolate, staticFile, useCurrentFrame } from "remotion";
import { CTA_TEXT, GOLD, HOOK_A, HOOK_B, SUBTITLE } from "./config";
import {
  ARRIVE_T, BAG_DOWN_T, CAPTIONS, CTA_START, DURATION_S, FPS,
  FREE_WALK, GROUND_Y, TIRED_START,
  bagOnGround, camera, droppedStones, figureAt, hash01, stonesLeft,
} from "./sim";
import { Sack, StickRig, Stone } from "./StickRig";
import { useFonts } from "./useFonts";

const clamp = { extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const };

const Hills: React.FC<{ glow: number }> = ({ glow }) => (
  <g>
    {/* far range */}
    <path d="M -800 980 L -200 780 L 180 860 L 520 700 L 880 820 L 1280 640 L 1700 760 L 2200 680 L 2800 820 L 2800 2000 L -800 2000 Z" fill="#0A0A0E" />
    {/* mid range */}
    <path d="M -800 1180 L -100 980 L 400 1100 L 860 940 L 1300 1080 L 1780 900 L 2300 1040 L 2800 960 L 2800 2000 L -800 2000 Z" fill="#0E0E14" />
    {/* near shoulders, leaving a gap ahead for the clearing */}
    <path d="M -800 1380 L 40 1220 L 520 1320 L 900 1240 L 1180 1340 L 1180 2000 L -800 2000 Z" fill="#12121A" />
    <path d="M 1880 1320 L 2100 1180 L 2500 1280 L 2800 1160 L 2800 2000 L 1880 2000 Z" fill="#12121A" />
    {/* distant pass — gold leak stays very soft */}
    <ellipse cx={1680} cy={1000} rx={160} ry={60} fill={GOLD} opacity={0.025 + glow * 0.05} filter="url(#goldBloom)" />
  </g>
);

const Path: React.FC<{ glow: number }> = ({ glow }) => {
  const y = GROUND_Y;
  const edge = glow > 0.5 ? `rgba(245,183,0,${0.08 + (glow - 0.5) * 0.28})` : "#2A2A32";
  return (
    <g>
      {/* dirt road, oversized */}
      <path
        d={`M -600 ${y + 80} L 3000 ${y + 40} L 3000 ${y - 70} L -600 ${y - 40} Z`}
        fill="#1A1A20"
      />
      <path
        d={`M -600 ${y + 20} L 3000 ${y - 8} L 3000 ${y - 44} L -600 ${y - 18} Z`}
        fill="#22222A"
      />
      <line x1={-600} y1={y - 18} x2={3000} y2={y - 44} stroke={edge} strokeWidth={3} />
      <line x1={-600} y1={y + 80} x2={3000} y2={y + 40} stroke="#141418" strokeWidth={2} />
      {/* earth continuing below the path so the road does not float over a void */}
      <path
        d={`M -600 ${y + 80} L 3000 ${y + 40} L 3000 3200 L -600 3200 Z`}
        fill="#0C0C10"
      />
      {/* pale gold wash on the road after the bag is down — kept soft */}
      <path
        d={`M 1400 ${y + 20} L 2100 ${y + 4} L 2100 ${y - 48} L 1400 ${y - 22} Z`}
        fill={GOLD}
        opacity={glow * 0.05}
      />
    </g>
  );
};

const Roadside: React.FC = () => (
  <g>
    {/* path dashes — scrolling texture so a follow-cam is not a still */}
    {Array.from({ length: 36 }).map((_, i) => {
      const x = -200 + i * 90;
      return <rect key={`d${i}`} x={x} y={GROUND_Y - 10} width={36} height={5} rx={1.5} fill="#2E2E36" />;
    })}
    {/* regular posts along the far shoulder */}
    {Array.from({ length: 22 }).map((_, i) => {
      const x = 40 + i * 130;
      const h = 34 + (i % 3) * 8;
      return (
        <g key={`p${i}`} transform={`translate(${x}, ${GROUND_Y - 36})`}>
          <rect x={-3} y={-h} width={6} height={h} fill="#1A1A22" stroke="#2A2A32" strokeWidth={1} />
        </g>
      );
    })}
    {/* rocks along both shoulders */}
    {Array.from({ length: 28 }).map((_, i) => {
      const x = 60 + i * 95 + (i % 2 === 0 ? -40 : 40);
      const s = 10 + (i % 5) * 3;
      const a = (i * 17) % 40 - 20;
      const yOff = i % 2 === 0 ? 18 : -8;
      return (
        <g key={`r${i}`} transform={`translate(${x}, ${GROUND_Y + yOff}) rotate(${a})`}>
          <ellipse cx={0} cy={6} rx={s * 1.4} ry={5} fill="#000" opacity={0.3} />
          <path
            d={`M ${-s} 4 L ${-s * 0.6} ${-s * 0.7} L ${s * 0.3} ${-s} L ${s} ${-s * 0.2} L ${s * 0.5} 6 Z`}
            fill="#2A2A32"
            stroke="#1C1C22"
            strokeWidth={1.5}
          />
        </g>
      );
    })}
    {/* dead shrubs */}
    <g transform={`translate(560, ${GROUND_Y})`}>
      <line x1={0} y1={0} x2={-8} y2={-46} stroke="#2A2A32" strokeWidth={4} strokeLinecap="round" />
      <line x1={-4} y1={-28} x2={-26} y2={-50} stroke="#2A2A32" strokeWidth={3} strokeLinecap="round" />
      <line x1={-2} y1={-22} x2={16} y2={-44} stroke="#2A2A32" strokeWidth={3} strokeLinecap="round" />
    </g>
    <g transform={`translate(2100, ${GROUND_Y})`}>
      <line x1={0} y1={0} x2={6} y2={-52} stroke="#2A2A32" strokeWidth={4} strokeLinecap="round" />
      <line x1={4} y1={-30} x2={-16} y2={-58} stroke="#2A2A32" strokeWidth={3} strokeLinecap="round" />
      <line x1={4} y1={-24} x2={24} y2={-50} stroke="#2A2A32" strokeWidth={3} strokeLinecap="round" />
    </g>
  </g>
);

const Clearing: React.FC<{ t: number; appear: number }> = ({ t, appear }) => {
  const pulse = 0.9 + 0.1 * Math.sin(t * 1.6);
  const glow = appear * pulse;
  const x = 1680;
  const y = GROUND_Y;
  return (
    <g opacity={appear}>
      {/* soft ground pool and a faint halo — no stacked sky lamps */}
      <ellipse cx={x} cy={y - 8} rx={150} ry={22} fill={GOLD} opacity={0.10 * glow} filter="url(#goldBloom)" />
      <ellipse cx={x + 10} cy={y - 70} rx={90} ry={70} fill={GOLD} opacity={0.05 * glow} />
      {/* weathered standing stones as a soft gate, not a door */}
      <g transform={`translate(${x - 96}, ${y})`}>
        <path d="M -18 0 L -20 -130 L -4 -148 L 16 -128 L 14 0 Z" fill="#1C1C22" stroke="rgba(245,183,0,0.45)" strokeWidth={2} />
      </g>
      <g transform={`translate(${x + 118}, ${y})`}>
        <path d="M -14 0 L -12 -110 L 4 -126 L 16 -108 L 14 0 Z" fill="#1C1C22" stroke="rgba(245,183,0,0.4)" strokeWidth={2} />
      </g>
    </g>
  );
};

const Motes: React.FC<{ t: number; gold: number }> = ({ t, gold }) => {
  const n = gold > 0.3 ? 64 : 52;
  return (
    <g>
      {Array.from({ length: n }).map((_, i) => {
        const px = -200 + hash01(i + 1) * 2600;
        const py = 400 + hash01(i + 9) * 1600;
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
            opacity={0.28 + hash01(i + 47) * 0.4 + (gilded ? gold * 0.35 : 0)}
          />
        );
      })}
    </g>
  );
};

export const World: React.FC<{ t: number }> = ({ t }) => {
  const fig = figureAt(t);
  const cam = camera(t);
  const appear = interpolate(t, [FREE_WALK, FREE_WALK + 2.4], [0, 1], clamp);
  const glow = interpolate(t, [8, TIRED_START, FREE_WALK, ARRIVE_T], [0.12, 0.22, 0.55, 0.85], clamp);
  const tx = 540 - cam.cx * cam.s + cam.shakeX;
  const ty = 960 - cam.cy * cam.s + cam.shakeY;
  const dropped = droppedStones(t);
  const groundBag = bagOnGround(t);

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

        {/* Oversized backdrop (124%+), extends well past any camera push */}
        <g transform="translate(540 960) scale(1.50) translate(-540 -960)">
          <rect x={-800} y={-800} width={3600} height={4000} fill="#050507" />
          <rect x={-800} y={-800} width={3600} height={4000} fill="url(#skyGrad)" />
        </g>

        <Hills glow={glow} />
        <Path glow={glow} />
        <Roadside />
        <Clearing t={t} appear={appear} />
        <Motes t={t} gold={appear} />

        {dropped.map((s, i) => (
          <Stone key={i} x={s.x} y={s.y} angle={s.angle} scale={1.5} glow={interpolate(s.age, [0, 0.4], [1, 0.15], clamp)} />
        ))}

        {groundBag && (
          <Sack x={groundBag.x} y={groundBag.y - 8} angle={groundBag.angle} sag={groundBag.sag} scale={1.15} hangBack={false} />
        )}

        <ellipse cx={fig.x} cy={fig.y + 4} rx={34 + fig.bagSag * 10} ry={8} fill="#000" opacity={0.42} />
        <StickRig
          x={fig.x}
          y={fig.y}
          pose={fig.pose}
          phase={fig.phase}
          facing={fig.facing}
          scale={1.48}
          showBag={fig.showBag}
          bagSag={fig.bagSag}
          showHeldStone={fig.showHeldStone}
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

const StonesHud: React.FC<{ t: number }> = ({ t }) => {
  const n = stonesLeft(t);
  const appear = interpolate(t, [1.05, 1.45], [0, 1], clamp);
  const fade = interpolate(t, [BAG_DOWN_T + 0.2, BAG_DOWN_T + 1.4], [1, 0], clamp);
  if (fade <= 0.01 && t > BAG_DOWN_T) return null;
  const empty = n <= 0;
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
          border: `3px solid ${empty ? "rgba(245,183,0,0.7)" : "#2A2A30"}`,
          boxShadow: empty ? "0 0 24px rgba(245,183,0,0.35)" : "0 8px 20px rgba(0,0,0,0.5)",
        }}
      >
        <div style={{ fontFamily: "Montserrat", fontSize: 28, letterSpacing: 8, color: "#A1A1AA", lineHeight: 1 }}>STONES</div>
        <div
          style={{
            fontFamily: "BebasNeue",
            fontSize: 152,
            lineHeight: 0.9,
            letterSpacing: 2,
            color: empty ? GOLD : "#FFFFFF",
            textShadow: empty ? `0 0 28px ${GOLD}` : "none",
          }}
        >
          {label}
        </div>
      </div>
    </div>
  );
};

const Callout: React.FC<{ t: number }> = ({ t }) => {
  if (t < 14.2 || t > 16.6) return null;
  const op = interpolate(t, [14.2, 14.45, 16.3, 16.6], [0, 1, 1, 0], clamp);
  return (
    <div
      style={{
        position: "absolute",
        top: 540,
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
          textAlign: "center",
        }}
      >
        I CAN'T GO ANY FURTHER.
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
      <div style={{ fontFamily: "BebasNeue", fontSize: 96, letterSpacing: 2, lineHeight: 0.92, display: "flex", flexDirection: "column", alignItems: "center" }}>
        <span style={{ color: "#FFFFFF", WebkitTextStroke: "3px #000", paintOrder: "stroke fill" }}>{HOOK_A}</span>
        <span style={{ color: GOLD, textShadow: "0 0 32px rgba(245,183,0,0.55)", WebkitTextStroke: "3px #000", paintOrder: "stroke fill" }}>{HOOK_B}</span>
      </div>
      {t < 3.5 && (
        <div style={{ fontFamily: "Montserrat", fontSize: 26, letterSpacing: 5, color: "#E4E4E7", marginTop: 4 }}>{SUBTITLE}</div>
      )}
    </div>
    {showHud && <StonesHud t={t} />}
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

export const LoadShort: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame();
  const t = frame / FPS;
  return (
    <AbsoluteFill style={{ backgroundColor: "#050507" }}>
      <Audio src={staticFile("audio/short05_master.wav")} />
      <World t={t} />
      <Overlay t={t} />
    </AbsoluteFill>
  );
};

