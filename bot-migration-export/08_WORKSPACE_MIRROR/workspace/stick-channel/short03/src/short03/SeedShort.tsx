import React from "react";
import { AbsoluteFill, Audio, Easing, interpolate, staticFile, useCurrentFrame } from "remotion";
import { CTA_TEXT, GOLD, HOOK_A, HOOK_B, SUBTITLE } from "./config";
import { StickRig, WateringCan } from "./StickRig";
import { useFonts } from "./useFonts";
import {
  CAPTIONS, CTA_START, DURATION_S, FPS, SEED_X, SEED_Y, SPROUT_T, SURFACE_Y,
  camera, dayAt, figureAt, hash01, rootGrowth, sproutGrow,
} from "./sim";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
type P = [number, number];

const ROOTS: P[][] = [
  [[0, 0], [8, 50], [2, 110], [14, 180], [4, 260], [16, 360], [6, 470]],
  [[0, 8], [-30, 55], [-62, 110], [-96, 175], [-84, 250], [-120, 340], [-100, 420]],
  [[0, 12], [34, 58], [68, 118], [104, 180], [90, 260], [128, 350], [110, 430]],
  [[0, 36], [-22, 80], [-54, 125], [-46, 190], [-78, 250], [-66, 320]],
  [[0, 44], [26, 88], [58, 135], [48, 198], [82, 260], [70, 330]],
  [[0, 70], [-44, 130], [-26, 190], [-60, 250], [-48, 320]],
  [[0, 78], [46, 138], [28, 198], [64, 260], [50, 330]],
  [[0, 130], [-30, 200], [-12, 265], [-44, 340], [-20, 400]],
  [[0, 140], [34, 210], [16, 275], [48, 350], [22, 410]],
  [[0, 200], [-50, 270], [-30, 330], [-62, 390]],
  [[0, 210], [54, 280], [32, 340], [66, 400]],
];

const pathLen = (pts: P[]) => {
  let n = 0;
  for (let i = 1; i < pts.length; i++) n += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
  return n;
};

const partialPts = (pts: P[], g: number): P[] => {
  if (g <= 0) return [pts[0]];
  if (g >= 1) return pts;
  const total = pathLen(pts);
  const target = total * g;
  const out: P[] = [pts[0]];
  let acc = 0;
  for (let i = 1; i < pts.length; i++) {
    const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
    if (acc + d >= target) {
      const k = (target - acc) / d;
      out.push([pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * k, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * k]);
      return out;
    }
    out.push(pts[i]);
    acc += d;
  }
  return out;
};

const dLine = (pts: P[]) => "M " + pts.map((p) => `${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join(" L ");

const Roots: React.FC<{ growth: number; t: number }> = ({ growth, t }) => {
  if (growth <= 0.01) return null;
  const late = t > 35.2 ? Math.min(0.08, (t - 35.2) / 80) : 0;
  return (
    <g transform={`translate(${SEED_X}, ${SEED_Y})`} filter="url(#goldGlow)">
      {ROOTS.map((branch, i) => {
        const delay = i * 0.04;
        const g = Math.max(0, Math.min(1, (growth + late - delay) / (1 - delay)));
        if (g <= 0.02) return null;
        const pts = partialPts(branch, g);
        const thick = 6.4 - i * 0.32;
        const pulse = 0.88 + 0.12 * Math.sin(t * 2.1 + i * 0.6);
        return (
          <path
            key={i}
            d={dLine(pts)}
            fill="none"
            stroke={GOLD}
            strokeWidth={Math.max(1.6, thick * (0.45 + 0.55 * g) * (0.94 + 0.08 * Math.sin(t * 2.1 + i)))}
            strokeLinecap="round"
            strokeLinejoin="round"
            opacity={(0.55 + 0.45 * g) * pulse}
          />
        );
      })}
    </g>
  );
};

const Sprout: React.FC<{ grow: number; t: number }> = ({ grow, t }) => {
  if (grow <= 0) return null;
  const stem = 30 + grow * 168; // seed is ~32px below the surface
  const topY = SEED_Y - stem;
  const leaf = Math.max(0, (grow - 0.22) / 0.78);
  // Second leaf grows through the ending (from ~0:38), so the plant keeps changing.
  const leaf2 = t < 38 ? 0 : Math.max(0, Math.min(1, (t - 38) / 6));
  const sway = Math.sin((t - 35.2) * 1.7) * 4.2;
  return (
    <g transform={`rotate(${sway}, ${SEED_X}, ${980})`}>
      <path
        d={`M ${SEED_X} ${SEED_Y} Q ${SEED_X + 6} ${SEED_Y - stem * 0.45}, ${SEED_X} ${topY}`}
        fill="none"
        stroke="#7CBA3A"
        strokeWidth={4 + grow * 2.4}
        strokeLinecap="round"
      />
      {leaf > 0 && (
        <>
          <ellipse cx={SEED_X - 22 * leaf} cy={topY + 18} rx={20 * leaf} ry={9 * leaf} fill="#9FD44A" transform={`rotate(-28 ${SEED_X} ${topY + 14})`} />
          <ellipse cx={SEED_X + 24 * leaf} cy={topY + 22} rx={22 * leaf} ry={10 * leaf} fill="#B6E85A" transform={`rotate(32 ${SEED_X} ${topY + 18})`} />
        </>
      )}
      {leaf2 > 0 && (
        <ellipse cx={SEED_X + 2} cy={topY - 6 * leaf2} rx={15 * leaf2} ry={8 * leaf2} fill="#C8F06A" transform={`rotate(8 ${SEED_X} ${topY})`} />
      )}
      {grow > 0.15 && (
        <circle cx={SEED_X} cy={topY} r={3 + grow * 4} fill={GOLD} opacity={0.35 + grow * 0.4} filter="url(#goldBloom)" />
      )}
    </g>
  );
};

const Seed: React.FC<{ planted: number }> = ({ planted }) => {
  if (planted <= 0) return null;
  return (
    <g opacity={planted} transform={`translate(${SEED_X}, ${SEED_Y})`}>
      <ellipse cx={0} cy={0} rx={9} ry={6} fill="#6B4A24" stroke="#3A2810" strokeWidth={1.5} />
      <ellipse cx={-2} cy={-1.5} rx={3} ry={2} fill="#C68B4E" opacity={0.5} />
    </g>
  );
};

const Water: React.FC<{ pour: number; t: number }> = ({ pour, t }) => {
  if (pour < 0.15) return null;
  // Approximate spout world pos when the can is tipped (figure at STAND_X, scale 1.15).
  const x0 = 480;
  const y0 = 900;
  const x1 = 540;
  const y1 = SURFACE_Y - 4;
  const drops = [];
  const n = 7;
  for (let i = 0; i < n; i++) {
    const k = ((t * 2.8 + i / n) % 1);
    const x = x0 + (x1 - x0) * k + Math.sin(t * 20 + i) * 3;
    const y = y0 + (y1 - y0) * k * k;
    drops.push(<circle key={i} cx={x} cy={y} r={3.2 - k * 0.8} fill="#7EC8FF" opacity={0.35 + pour * 0.55} />);
  }
  return (
    <g opacity={pour}>
      <path d={`M ${x0} ${y0} Q ${(x0 + x1) / 2 - 10} ${(y0 + y1) / 2}, ${x1} ${y1}`} fill="none" stroke="#7EC8FF" strokeWidth={3} opacity={0.35 * pour} />
      {drops}
      <ellipse cx={x1} cy={SURFACE_Y + 2} rx={28 + pour * 16} ry={6} fill="#1A1410" opacity={0.35 * pour} />
    </g>
  );
};

const Motes: React.FC<{ t: number }> = ({ t }) => {
  const dots = [];
  const n = t >= 38 ? 34 : 24;
  for (let i = 0; i < n; i++) {
    const x = -200 + hash01(i + 1) * 1480;
    const y0 = hash01(i + 40) * 1800;
    const speed = 14 + hash01(i + 70) * 32;
    const y = (y0 + t * speed) % 1800;
    const r = 1.3 + hash01(i + 90) * 2.6;
    const boost = t >= 38 ? 1.35 : 1;
    dots.push(<circle key={i} cx={x} cy={100 + y} r={r} fill={GOLD} opacity={(0.16 + hash01(i + 5) * 0.28) * boost} />);
  }
  return <g>{dots}</g>;
};

export const World: React.FC<{ t: number }> = ({ t }) => {
  const fig = figureAt(t);
  const cam = camera(t);
  const day = dayAt(t);
  const roots = rootGrowth(t);
  const sprout = sproutGrow(t);
  const planted = interpolate(t, [2.4, 3.1], [0, 1], clamp);
  // Camera transform. Background is already 120% and oversized, so a 1.14 push never shows edges.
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
          <filter id="goldGlow" x="-40%" y="-40%" width="180%" height="180%">
            <feGaussianBlur stdDeviation="2.4" result="b" />
            <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
          </filter>
          <filter id="goldBloom" x="-80%" y="-80%" width="260%" height="260%">
            <feGaussianBlur stdDeviation="14" result="b" />
            <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
          </filter>
          <linearGradient id="skyGrad" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#050507" />
            <stop offset="70%" stopColor="#0A0A0E" />
            <stop offset="100%" stopColor="#141018" />
          </linearGradient>
          <linearGradient id="soilGrad" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#3A2A1C" />
            <stop offset="18%" stopColor="#2A1C12" />
            <stop offset="100%" stopColor="#120C08" />
          </linearGradient>
          <radialGradient id="underGlow" cx="50%" cy="20%" r="75%">
            <stop offset="0%" stopColor={GOLD} stopOpacity={0.08 + roots * 0.28 + sprout * 0.25} />
            <stop offset="100%" stopColor={GOLD} stopOpacity="0" />
          </radialGradient>
        </defs>

        {/* Oversized backdrop (120%+), extends well past any camera push */}
        <g transform="translate(540 960) scale(1.22) translate(-540 -960)">
          <rect x={-600} y={-500} width={2280} height={3000} fill="#050507" />
          <rect x={-600} y={-500} width={2280} height={3000} fill="url(#skyGrad)" />
        </g>

        {/* distant canyon / garden walls, also oversized */}
        <path d="M -200 700 L 80 620 L 140 900 L 60 980 L -200 980 Z" fill="#0C0C10" />
        <path d="M 1280 640 L 1020 580 L 980 900 L 1060 980 L 1280 980 Z" fill="#0C0C10" />

        {/* Full-width cutaway: the figure stands on the same surface we can see under. */}
        <rect x={-600} y={980} width={2280} height={1200} fill="url(#soilGrad)" />
        <ellipse cx={SEED_X} cy={1240} rx={420} ry={380} fill="url(#underGlow)" />
        {/* surface crust, full width, flush under the figure's feet */}
        <rect x={-600} y={972} width={2280} height={14} fill="#4A3422" />
        <rect x={-600} y={968} width={2280} height={6} fill="#5A4330" />
        {/* a shallow tilled plot around the seed — flush, not a pit */}
        <ellipse cx={SEED_X} cy={980} rx={90} ry={10} fill="#2A1C12" opacity={0.7} />
        {/* thin front-edge lip so the cut reads as a diagram, not a cliff */}
        <rect x={-600} y={980} width={2280} height={6} fill="#C68B4E" opacity={0.35} />

        {/* pebbles in the soil */}
        {[0, 1, 2, 3, 4, 5, 6, 7].map((i) => (
          <ellipse
            key={i}
            cx={430 + hash01(i + 2) * 520}
            cy={1080 + hash01(i + 11) * 420}
            rx={5 + hash01(i + 21) * 8}
            ry={3 + hash01(i + 27) * 4}
            fill="#1A120C"
            opacity={0.7}
          />
        ))}

        <Roots growth={roots} t={t} />
        <Seed planted={planted} />
        <Sprout grow={sprout} t={t} />
        <Water pour={fig.pour} t={t} />
        <Motes t={t} />

        {fig.can !== "held" && (
          <WateringCan x={fig.canX} y={fig.canY} angle={fig.canAngle} scale={1.15} />
        )}

        <StickRig
          x={fig.x}
          y={fig.y}
          pose={fig.pose}
          phase={fig.phase}
          facing={fig.facing}
          scale={1.15}
          showHammer={false}
          showCan={fig.can === "held"}
        />
        <ellipse cx={fig.x} cy={SURFACE_Y + 4} rx={36} ry={8} fill="#000" opacity={0.4} />

        {/* sprout burst dust at the break */}
        {t >= SPROUT_T && t < SPROUT_T + 0.7 && (
          <g>
            {Array.from({ length: 12 }).map((_, i) => {
              const dt = t - SPROUT_T;
              const a = -2.6 + hash01(i + 3) * 2.0;
              const sp = 60 + hash01(i + 8) * 120;
              return (
                <circle
                  key={i}
                  cx={SEED_X + Math.cos(a) * sp * dt}
                  cy={SURFACE_Y + Math.sin(a) * sp * dt - 20 * dt}
                  r={2 + hash01(i) * 3}
                  fill="#6A4A28"
                  opacity={1 - dt / 0.7}
                />
              );
            })}
          </g>
        )}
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

const DayHud: React.FC<{ t: number }> = ({ t }) => {
  const n = dayAt(t);
  if (n <= 0) return null;
  const prev = n === 1 ? 3.5 : n;
  // pop when the day flips
  // find time since this day started via a cheap sample of caption/day
  const appear = interpolate(t, [3.5, 3.9], [0, 1], clamp);
  const mid = n === 15 || n === 29 || n === 30;
  const label = n < 10 ? `0${n}` : String(n);
  return (
    <div style={{ position: "absolute", top: 268, left: 0, width: 860, display: "flex", justifyContent: "center", opacity: appear }}>
      <div
        style={{
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          padding: "8px 36px 4px",
          borderRadius: 18,
          background: "rgba(12,12,16,0.88)",
          border: `3px solid ${mid ? "rgba(245,183,0,0.7)" : "#2A2A30"}`,
          boxShadow: mid ? "0 0 24px rgba(245,183,0,0.35)" : "0 8px 20px rgba(0,0,0,0.5)",
        }}
      >
        <div style={{ fontFamily: "Montserrat", fontSize: 28, letterSpacing: 8, color: "#A1A1AA", lineHeight: 1 }}>DAY</div>
        <div
          style={{
            fontFamily: "BebasNeue",
            fontSize: 152,
            lineHeight: 0.9,
            letterSpacing: 2,
            color: mid ? GOLD : "#FFFFFF",
            textShadow: mid ? `0 0 28px ${GOLD}` : "none",
          }}
        >
          {label}
        </div>
      </div>
    </div>
  );
};

const Callout: React.FC<{ t: number }> = ({ t }) => {
  // Doubt during the montage, well before the underground reveal, ≥1s
  if (t < 17.2 || t > 19.0) return null;
  const op = interpolate(t, [17.2, 17.4, 18.7, 19.0], [0, 1, 1, 0], clamp);
  return (
    <div
      style={{
        position: "absolute",
        top: 620,
        left: 70,
        padding: "18px 36px 20px",
        borderRadius: 22,
        background: "rgba(8,8,11,0.88)",
        border: "4px solid #6B6B74",
        fontFamily: "BebasNeue",
        fontSize: 80,
        letterSpacing: 1.5,
        color: "#E4E4E7",
        opacity: op,
        boxShadow: "0 8px 22px rgba(0,0,0,0.6)",
      }}
    >
      IT'S DEAD.
      <div style={{ position: "absolute", left: 40, bottom: -22, width: 0, height: 0, borderLeft: "16px solid transparent", borderRight: "16px solid transparent", borderTop: "22px solid #6B6B74" }} />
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
    {showHud && <DayHud t={t} />}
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

export const SeedShort: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame();
  const t = frame / FPS;
  return (
    <AbsoluteFill style={{ backgroundColor: "#050507" }}>
      <Audio src={staticFile("audio/short03_master.wav")} />
      <World t={t} />
      <Overlay t={t} />
    </AbsoluteFill>
  );
};
