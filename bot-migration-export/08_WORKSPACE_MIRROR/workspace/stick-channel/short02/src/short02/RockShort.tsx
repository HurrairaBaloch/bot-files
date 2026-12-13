import React from "react";
import { AbsoluteFill, Audio, Easing, interpolate, staticFile, useCurrentFrame } from "remotion";
import { CTA_TEXT, GOLD, HOOK_A, HOOK_B, SUBTITLE } from "./config";
import { Hammer, StickRig } from "./StickRig";
import { useFonts } from "./useFonts";
import {
  CAPTIONS, CTA_START, DURATION_S, FINAL_T, FPS, GROUND_Y, HAIRLINE_T,
  camera, damageAt, figureAt, hash01, lastStrike, strikeCount,
} from "./sim";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

type P = [number, number];

// Jagged crack (top to bottom) and the two rock silhouettes.
const CRACK: P[] = [
  [748, 548],
  [732, 630],
  [760, 708],
  [738, 800],
  [766, 890],
  [744, 980],
  [758, 1070],
  [740, 1180],
];
const LEFT: P[] = [
  [740, 1180],
  [528, 1180],
  [506, 1132],
  [524, 1048],
  [548, 1008],
  [536, 938],
  [510, 858],
  [530, 758],
  [506, 678],
  [538, 598],
  [592, 548],
  [668, 536],
  [748, 548],
];
const RIGHT: P[] = [
  [748, 548],
  [822, 536],
  [906, 558],
  [962, 624],
  [986, 722],
  [958, 838],
  [994, 958],
  [972, 1074],
  [1002, 1158],
  [978, 1180],
  [740, 1180],
];

const dPoly = (pts: P[]) => "M " + pts.map((p) => `${p[0]} ${p[1]}`).join(" L ") + " Z";
const leftPath = dPoly([...LEFT, ...CRACK.slice(1)]);
const rightPath = dPoly([...RIGHT, ...[...CRACK].reverse().slice(1, -1)]);
// Single silhouette used until the rock actually splits, so there is no pre-drawn seam.
const intactPath = dPoly([...LEFT.slice(1), ...RIGHT.slice(1)]);

const IMPACT: P = [566, 1008];

const offsetCrack = (dx: number): P[] => CRACK.map(([x, y]) => [x + dx, y]);
const leftInner = dPoly([...CRACK, ...offsetCrack(-16).reverse()]);
const rightInner = dPoly([...CRACK, ...offsetCrack(16).reverse()]);

const Dust: React.FC<{ t: number }> = ({ t }) => {
  const last = lastStrike(t);
  if (!last) return null;
  const dt = t - last.t;
  if (dt < 0 || dt > 0.55) return null;
  const life = 1 - dt / 0.55;
  const burst = last.n === 100 ? 22 : last.n <= 3 ? 14 : 10;
  const chips = [];
  for (let i = 0; i < burst; i++) {
    const a = -2.5 + hash01(last.n * 20 + i) * 2.2;
    const sp = 80 + hash01(last.n * 20 + i + 3) * (last.n === 100 ? 280 : 160);
    const x = IMPACT[0] + Math.cos(a) * sp * dt * 1.7;
    const y = IMPACT[1] + Math.sin(a) * sp * dt * 1.7 + 420 * dt * dt;
    const r = 2 + hash01(last.n + i + 9) * (last.n === 100 ? 8 : 4);
    chips.push(<circle key={i} cx={x} cy={y} r={r} fill={i % 3 === 0 ? "#C4C4CC" : "#6A6A72"} opacity={life} />);
  }
  const puff = 20 + dt * 90;
  return (
    <g>
      <ellipse cx={IMPACT[0]} cy={IMPACT[1]} rx={puff} ry={puff * 0.6} fill="#D4D4D8" opacity={0.22 * life} />
      {chips}
    </g>
  );
};

const Motes: React.FC<{ t: number }> = ({ t }) => {
  const dots = [];
  for (let i = 0; i < 20; i++) {
    const x = 80 + hash01(i + 1) * 920;
    const y0 = hash01(i + 40) * 1400;
    const speed = 12 + hash01(i + 70) * 28;
    const y = ((y0 + t * speed) % 1500);
    const r = 1.1 + hash01(i + 90) * 2.2;
    dots.push(<circle key={i} cx={x} cy={200 + y} r={r} fill="#F5B700" opacity={0.12 + hash01(i + 5) * 0.22} />);
  }
  return <g>{dots}</g>;
};

const RockMarks: React.FC<{ scratches: number; chips: number; clipId: string; side: "left" | "right" | "intact" }> = ({ scratches, chips, clipId, side }) => {
  const pits = [];
  const nPits = Math.floor(chips * 16);
  for (let i = 0; i < nPits; i++) {
    const px = 520 + hash01(i + 2) * 200;
    const py = 620 + hash01(i + 11) * 520;
    if (side === "right" && px < 760) continue;
    if (side === "left" && px > 760) continue;
    pits.push(
      <ellipse key={i} cx={px} cy={py} rx={4 + hash01(i + 21) * 8} ry={3 + hash01(i + 27) * 5} fill="#1A1A1E" opacity={0.55 + hash01(i) * 0.3} />
    );
  }
  const scratchLines = [];
  if (side !== "right") {
    const nS = Math.floor(scratches * 7);
    for (let i = 0; i < nS; i++) {
      const x = IMPACT[0] - 6 + hash01(i + 50) * 22;
      const y = IMPACT[1] - 16 + hash01(i + 60) * 30;
      const a = -35 + hash01(i + 70) * 70;
      const len = 8 + hash01(i + 80) * 12;
      const rad = (a * Math.PI) / 180;
      scratchLines.push(
        <line key={i} x1={x} y1={y} x2={x + Math.cos(rad) * len} y2={y + Math.sin(rad) * len} stroke="#C8C8D0" strokeWidth={1.5} opacity={0.4} />
      );
    }
  }
  return <g clipPath={`url(#${clipId})`}>{pits}{scratchLines}</g>;
};

const RockHalf: React.FC<{
  d: string;
  side: "left" | "right";
  scratches: number;
  chips: number;
  split: number;
  clipId: string;
}> = ({ d, side, scratches, chips, split, clipId }) => (
  <g>
    <path d={d} fill="#3A3A42" stroke="#1C1C22" strokeWidth={side === "left" ? 3 : 3} />
    {side === "left" && (
      <path d="M 548 1008 L 536 938 L 510 858 L 530 758 L 548 1008 Z" fill="#2A2A30" opacity={0.35} />
    )}
    {side === "right" && (
      <path d="M 906 558 L 962 624 L 986 722 L 958 838 L 822 536 Z" fill="#2E2E36" opacity={0.35} />
    )}
    <RockMarks scratches={scratches} chips={chips} clipId={clipId} side={side} />
    {split > 0.02 && (
      <path d={side === "left" ? leftInner : rightInner} fill={GOLD} opacity={0.4 + 0.4 * split} />
    )}
  </g>
);

const Cracks: React.FC<{ hairline: number; branches: number; split: number }> = ({ hairline, branches, split }) => {
  if (split > 0.15 || hairline <= 0) return null;
  const crackD = "M " + CRACK.map((p) => `${p[0]} ${p[1]}`).join(" L ");
  const b1 = "M 744 980 L 700 1004 L 678 1040";
  const b2 = "M 758 1070 L 800 1088 L 822 1130";
  const b3 = "M 738 800 L 700 820 L 688 860";
  return (
    <g opacity={1 - split * 4}>
      <path d={crackD} fill="none" stroke="#0A0A0C" strokeWidth={2.4 + hairline * 3} strokeLinecap="round" opacity={0.9 * hairline} />
      <path d={crackD} fill="none" stroke={GOLD} strokeWidth={1.2 + hairline * 1.6} strokeLinecap="round" opacity={0.55 * hairline} filter="url(#goldGlow)" />
      {branches > 0 && (
        <g opacity={branches}>
          <path d={b1} fill="none" stroke="#0A0A0C" strokeWidth={2} />
          <path d={b1} fill="none" stroke={GOLD} strokeWidth={1.2} opacity={0.6} />
          <path d={b2} fill="none" stroke="#0A0A0C" strokeWidth={2} />
          <path d={b2} fill="none" stroke={GOLD} strokeWidth={1.2} opacity={0.6} />
          <path d={b3} fill="none" stroke="#0A0A0C" strokeWidth={1.8} />
          <path d={b3} fill="none" stroke={GOLD} strokeWidth={1} opacity={0.5} />
        </g>
      )}
    </g>
  );
};

const Passage: React.FC<{ split: number }> = ({ split }) => {
  const w = 24 + split * 170;
  return (
    <g>
      <defs>
        <radialGradient id="passGlow" cx="50%" cy="38%" r="70%">
          <stop offset="0%" stopColor="#FFF6C8" stopOpacity={0.15 + split * 0.95} />
          <stop offset="40%" stopColor={GOLD} stopOpacity={0.08 + split * 0.75} />
          <stop offset="100%" stopColor={GOLD} stopOpacity="0" />
        </radialGradient>
        <linearGradient id="passCore" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stopColor={GOLD} stopOpacity="0" />
          <stop offset="50%" stopColor="#FFF4C2" stopOpacity={0.15 + split * 0.9} />
          <stop offset="100%" stopColor={GOLD} stopOpacity="0" />
        </linearGradient>
      </defs>
      <ellipse cx={748} cy={820} rx={90 + split * 160} ry={420 + split * 80} fill="url(#passGlow)" />
      {split > 0.04 && (
        <>
          <rect x={748 - w / 2} y={460} width={w} height={720} fill="url(#passCore)" filter="url(#goldBloom)" />
          <ellipse cx={748} cy={1180} rx={70 + split * 150} ry={22 + split * 26} fill={GOLD} opacity={0.4 * split} filter="url(#goldBloom)" />
        </>
      )}
    </g>
  );
};

export const World: React.FC<{ t: number }> = ({ t }) => {
  const fig = figureAt(t);
  const dmg = damageAt(t);
  const cam = camera(t);
  const tx = 540 - cam.cx * cam.s + cam.shakeX;
  const ty = 960 - cam.cy * cam.s + cam.shakeY;
  const sp = dmg.split;
  const leftX = -72 * sp;
  const rightX = 78 * sp;
  const leftRot = -7.5 * sp;
  const rightRot = 9 * sp;

  return (
    <div style={{ position: "absolute", inset: 0, transform: `translate(${tx}px, ${ty}px) scale(${cam.s})`, transformOrigin: "0 0" }}>
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <defs>
          <filter id="rigGlow" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur stdDeviation="2.2" result="b" />
            <feMerge>
              <feMergeNode in="b" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>
          <filter id="goldGlow" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur stdDeviation="2.5" result="b" />
            <feMerge>
              <feMergeNode in="b" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>
          <filter id="goldBloom" x="-80%" y="-80%" width="260%" height="260%">
            <feGaussianBlur stdDeviation="18" result="b" />
            <feMerge>
              <feMergeNode in="b" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>
          <linearGradient id="groundGrad" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#1A1A1E" />
            <stop offset="100%" stopColor="#0A0A0C" />
          </linearGradient>
          <radialGradient id="backGlow" cx="70%" cy="45%" r="55%">
            <stop offset="0%" stopColor={GOLD} stopOpacity={0.18 + sp * 0.45} />
            <stop offset="55%" stopColor={GOLD} stopOpacity={0.04 + sp * 0.12} />
            <stop offset="100%" stopColor="#050507" stopOpacity="0" />
          </radialGradient>
          <clipPath id="clipIntact"><path d={intactPath} /></clipPath>
          <clipPath id="clipLeft"><path d={leftPath} /></clipPath>
          <clipPath id="clipRight"><path d={rightPath} /></clipPath>
        </defs>

        <rect x={0} y={0} width={1080} height={1920} fill="#050507" />
        <rect x={0} y={0} width={1080} height={1920} fill="url(#backGlow)" />

        {/* distant canyon walls */}
        <path d="M 0 700 L 90 640 L 140 800 L 80 1180 L 0 1180 Z" fill="#0C0C10" />
        <path d="M 1080 620 L 1000 580 L 960 860 L 1020 1180 L 1080 1180 Z" fill="#0C0C10" />

        <Passage split={sp} />

        {/* ground */}
        <rect x={0} y={1180} width={1080} height={400} fill="url(#groundGrad)" />
        <path d="M 0 1180 L 1080 1180" stroke="#2A2A30" strokeWidth={3} />
        <path d="M 80 1180 L 200 1180 L 280 1192 L 80 1192 Z" fill="#222226" />
        {/* small stones */}
        <ellipse cx={220} cy={1192} rx={16} ry={7} fill="#2A2A30" />
        <ellipse cx={980} cy={1196} rx={22} ry={8} fill="#2A2A30" />
        <ellipse cx={160} cy={1200} rx={10} ry={5} fill="#333338" />

        {/* Intact rock until the split, so the seam is not visible early. */}
        {sp <= 0.02 ? (
          <g>
            <path d={intactPath} fill="#3A3A42" stroke="#1C1C22" strokeWidth={3} />
            <path d="M 548 1008 L 536 938 L 510 858 L 530 758 L 548 1008 Z" fill="#2A2A30" opacity={0.32} />
            <path d="M 906 558 L 962 624 L 986 722 L 958 838 L 822 536 Z" fill="#2E2E36" opacity={0.3} />
            <RockMarks scratches={dmg.scratches} chips={dmg.chips} clipId="clipIntact" side="intact" />
            <Cracks hairline={dmg.hairline} branches={dmg.branches} split={0} />
          </g>
        ) : (
          <>
            <g transform={`translate(${leftX}, ${8 * sp}) rotate(${leftRot}, 740, 1180)`}>
              <RockHalf d={leftPath} side="left" scratches={dmg.scratches} chips={dmg.chips} split={sp} clipId="clipLeft" />
            </g>
            <g transform={`translate(${rightX}, ${12 * sp}) rotate(${rightRot}, 740, 1180)`}>
              <RockHalf d={rightPath} side="right" scratches={0} chips={dmg.chips * 0.4} split={sp} clipId="clipRight" />
            </g>
          </>
        )}

        <Dust t={t} />
        <Motes t={t} />

        {/* dropped hammer lives in world space */}
        {fig.hammer !== "held" && (
          <Hammer x={fig.hammerX} y={fig.hammerY} angle={fig.hammerAngle} scale={1.15} />
        )}

        <StickRig
          x={fig.x}
          y={fig.y}
          pose={fig.pose}
          phase={fig.phase}
          facing={fig.facing}
          scale={1.15}
          showHammer={fig.hammer === "held"}
        />

        {/* soft ground shadow under the figure */}
        <ellipse cx={fig.x} cy={GROUND_Y + 4} rx={36} ry={8} fill="#000" opacity={0.45} />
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
  const long = c.text.length > 22;
  return (
    <div style={{ position: "absolute", top: CAP_TOP, left: 70, right: 150, height: 160, display: "flex", alignItems: "center", justifyContent: "center" }}>
      <div
        style={{
          fontFamily: "BebasNeue",
          fontSize: long ? 68 : 88,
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

const StrikeHud: React.FC<{ t: number }> = ({ t }) => {
  const n = strikeCount(t);
  if (n <= 0 && t < 3.2) return null;
  const last = lastStrike(t);
  const pop = last && t - last.t >= 0 && t - last.t < 0.22
    ? interpolate(t - last.t, [0, 0.08, 0.22], [1.22, 1.06, 1], clamp)
    : 1;
  const label = n <= 0 ? "00" : n < 100 ? String(n).padStart(2, "0") : "100";
  const hot = n === 50 || n === 70 || n >= 100 || (n >= 86 && n <= 99);
  const appear = interpolate(t, [3.2, 3.7], [0, 1], clamp);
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
          border: `3px solid ${hot ? "rgba(245,183,0,0.7)" : "#2A2A30"}`,
          boxShadow: hot ? "0 0 24px rgba(245,183,0,0.35)" : "0 8px 20px rgba(0,0,0,0.5)",
          transform: `scale(${pop})`,
        }}
      >
        <div style={{ fontFamily: "Montserrat", fontSize: 28, letterSpacing: 8, color: "#A1A1AA", lineHeight: 1 }}>STRIKE</div>
        <div
          style={{
            fontFamily: "BebasNeue",
            fontSize: 152,
            lineHeight: 0.9,
            letterSpacing: 2,
            color: hot ? GOLD : "#FFFFFF",
            textShadow: hot ? `0 0 28px ${GOLD}` : "none",
          }}
        >
          {label}
        </div>
      </div>
    </div>
  );
};

const Callout: React.FC<{ t: number }> = ({ t }) => {
  if (t < 7.5 || t > 9.55) return null;
  const op = interpolate(t, [7.5, 7.7, 9.2, 9.55], [0, 1, 1, 0], clamp);
  return (
    <div
      style={{
        position: "absolute",
        top: 620,
        left: 70,
        padding: "10px 20px 12px",
        borderRadius: 16,
        background: "rgba(8,8,11,0.88)",
        border: "3px solid #6B6B74",
        fontFamily: "BebasNeue",
        fontSize: 40,
        letterSpacing: 1,
        color: "#E4E4E7",
        opacity: op,
        boxShadow: "0 6px 18px rgba(0,0,0,0.6)",
      }}
    >
      THIS IS USELESS.
      <div style={{ position: "absolute", left: 28, bottom: -14, width: 0, height: 0, borderLeft: "10px solid transparent", borderRight: "10px solid transparent", borderTop: "14px solid #6B6B74" }} />
    </div>
  );
};

export const Chrome: React.FC<{ t: number; showCta?: boolean }> = ({ t, showCta = true }) => (
  <>
    <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 290, background: "linear-gradient(#050507 78%, rgba(5,5,7,0))" }} />
    <div style={{ position: "absolute", left: 0, right: 0, top: CAP_TOP - 40, bottom: 0, background: "linear-gradient(rgba(5,5,7,0), rgba(5,5,7,0.92) 22%, #050507 60%)" }} />
    <div style={{ position: "absolute", top: 72, left: 0, right: 0, display: "flex", flexDirection: "column", alignItems: "center", gap: 4 }}>
      <div style={{ fontFamily: "BebasNeue", fontSize: 96, letterSpacing: 2, lineHeight: 0.92, display: "flex", flexDirection: "column", alignItems: "center" }}>
        <span style={{ color: "#FFFFFF", WebkitTextStroke: "3px #000", paintOrder: "stroke fill" }}>{HOOK_A}</span>
        <span style={{ color: GOLD, textShadow: "0 0 32px rgba(245,183,0,0.55)", WebkitTextStroke: "3px #000", paintOrder: "stroke fill" }}>{HOOK_B}</span>
      </div>
      {t < 3.2 && (
        <div style={{ fontFamily: "Montserrat", fontSize: 26, letterSpacing: 5, color: "#8A8A93", marginTop: 4 }}>{SUBTITLE}</div>
      )}
    </div>
    <StrikeHud t={t} />
    <Callout t={t} />
    <Caption t={t} />
    {showCta && t >= CTA_START && t <= DURATION_S + 0.01 && (
      <div style={{ position: "absolute", top: CAP_TOP + 100, left: 0, right: 150, display: "flex", justifyContent: "center", opacity: interpolate(t, [CTA_START, CTA_START + 0.2], [0, 1], clamp) }}>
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

export const RockShort: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame();
  const t = frame / FPS;
  return (
    <AbsoluteFill style={{ backgroundColor: "#050507" }}>
      <Audio src={staticFile("audio/short02_master.wav")} />
      <World t={t} />
      <Chrome t={t} />
    </AbsoluteFill>
  );
};
