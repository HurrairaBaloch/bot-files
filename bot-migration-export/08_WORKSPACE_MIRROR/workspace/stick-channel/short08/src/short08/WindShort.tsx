import React from "react";
import { AbsoluteFill, Audio, Easing, interpolate, staticFile, useCurrentFrame } from "remotion";
import { CTA_TEXT, GOLD, HOOK_A, HOOK_B, HOOK_GOLD, SUBTITLE, SUB_GOLD } from "./config";
import {
  BUBBLE, CAPTIONS, CTA_START, DURATION_S, FIG_S, FPS, FRONT_X, GROUND_Y, INSPECT_END, REED_X, SLUMP_END,
  SNAP, TRIES, camera, figureAt, hash01, smooth, toWorld, triesDone, windAt,
} from "./sim";
import type { Cam } from "./sim";
import { StickRig } from "./StickRig";
import { useFonts } from "./useFonts";

const clamp = { extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const };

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

const Reeds: React.FC<{ t: number }> = ({ t }) => {
  const w = windAt(t);
  const f = figureAt(t);
  const held = t >= SLUMP_END + 0.9 && t < INSPECT_END + 0.5;
  const stalks = [-46, -22, 0, 24, 50, 74];
  return (
    <g fill="none" strokeLinecap="round">
      {stalks.map((dx, i) => {
        const bx = REED_X + dx, h = 190 + hash01(i + 60) * 70;
        const flutter = Math.sin(t * (3 + i * 0.7) + i) * 10 * w;
        let tx = bx - (70 * w) + flutter, ty = GROUND_Y - h * (1 - 0.08 * w);
        if (held && i === 2) { const hd = toWorld(f, f.j.handA); tx = hd.x; ty = hd.y; }
        const d = `M ${bx} ${GROUND_Y + 4} Q ${bx - 8 * w} ${(GROUND_Y + ty) / 2} ${tx} ${ty}`;
        return (
          <g key={i}>
            <path d={d} stroke="#000" strokeWidth={9} opacity={0.3} />
            <path d={d} stroke="#6E8E5E" strokeWidth={5.5} />
            <ellipse cx={tx} cy={ty} rx={6} ry={16} fill="#8A6B4A" transform={`rotate(${-30 - 40 * w} ${tx} ${ty})`} />
          </g>
        );
      })}
    </g>
  );
};

const WindStreaks: React.FC<{ t: number }> = ({ t }) => {
  const w = Math.max(0, windAt(t));
  const A = 4200;
  return (
    <g stroke="#E4E4E7" strokeLinecap="round">
      {Array.from({ length: 46 }).map((_, i) => {
        const y = 760 + hash01(i + 100) * 1000;
        const sp = 900 + hash01(i + 120) * 900;
        const x0 = hash01(i + 140) * A;
        const x = 2600 - ((x0 + t * sp * (0.6 + 0.6 * w)) % A) + 0;
        const len = 90 + hash01(i + 160) * 200 * (0.4 + w);
        return <line key={i} x1={x} y1={y} x2={x + len} y2={y + (i % 3) * 2} strokeWidth={2 + hash01(i + 180) * 2.5} opacity={Math.min(0.5, 0.1 + 0.28 * w) * (0.5 + hash01(i + 200) * 0.5)} />;
      })}
      {Array.from({ length: 14 }).map((_, i) => {
        const y = 1250 + hash01(i + 300) * 400;
        const sp = 700 + hash01(i + 320) * 600;
        const x = 2600 - ((hash01(i + 340) * A + t * sp * (0.6 + 0.6 * w)) % A);
        return <ellipse key={`l${i}`} cx={x} cy={y + Math.sin(t * 4 + i) * 20} rx={9} ry={4} fill="#6E8E5E" stroke="none" opacity={0.6} transform={`rotate(${t * 260 + i * 40} ${x} ${y})`} />;
      })}
    </g>
  );
};

const Scarf: React.FC<{ t: number }> = ({ t }) => {
  const f = figureAt(t);
  const n = toWorld(f, [f.j.neck[0], f.j.neck[1] + 6]);
  const w = Math.max(0.1, windAt(t));
  const L = 70 + 70 * w;
  const seg = (k: number) => ({ x: n.x - f.facing * 0 - L * k * (0.9 + 0.1 * Math.cos(t * 8)), y: n.y + 6 + Math.sin(t * 9 - k * 5) * 12 * w * k + 16 * k * (1.2 - w * 0.6) });
  const p1 = seg(0.5), p2 = seg(1);
  return <path d={`M ${n.x} ${n.y} Q ${p1.x} ${p1.y} ${p2.x} ${p2.y}`} stroke={GOLD} strokeWidth={9} strokeLinecap="round" fill="none" />;
};

const GustDust: React.FC<{ t: number }> = ({ t }) => (
  <g>
    {TRIES.map((tr, i) => {
      const a = t - tr;
      if (a < 0 || a > 1.1) return null;
      const k = a / 1.1;
      const f = figureAt(tr + Math.min(a, 0.9));
      return (
        <g key={i} opacity={0.55 * (1 - k)}>
          {[0, 1, 2, 3, 4, 5].map((m) => (
            <circle key={m} cx={f.x + 20 + m * 14 - k * 70} cy={GROUND_Y - 6 - k * (8 + m * 7)} r={8 + k * 16} fill="#6B6B74" />
          ))}
        </g>
      );
    })}
  </g>
);

const SnapBurst: React.FC<{ t: number }> = ({ t }) => {
  const a = t - SNAP;
  if (a < 0 || a > 1.0) return null;
  const sf = figureAt(SNAP + 0.1);
  const B = { x: sf.x + 90, y: GROUND_Y - 110 };
  const k = a / 1.0;
  return (
    <g>
      <circle cx={B.x} cy={B.y} r={20 + k * 160} fill="none" stroke={GOLD} strokeWidth={5} opacity={0.65 * (1 - k)} />
      <circle cx={B.x} cy={B.y} r={36} fill={GOLD} opacity={0.35 * (1 - k)} filter="url(#goldBloom)" />
      {Array.from({ length: 16 }).map((_, i) => {
        const ang = (i / 16) * Math.PI * 2 + hash01(i) * 0.4;
        const sp = 160 + hash01(i + 5) * 220;
        const x = B.x + Math.cos(ang) * sp * a;
        const y = B.y + Math.sin(ang) * sp * a + 300 * a * a;
        return <circle key={i} cx={x} cy={y} r={4.5 * (1 - k) + 1} fill={GOLD} opacity={1 - k} />;
      })}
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
        <Reeds t={t} />
        <GustDust t={t} />
        <ellipse cx={fig.x} cy={fig.y + 4} rx={36} ry={8} fill="#000" opacity={0.42} />
        <StickRig x={fig.x} y={fig.y} j={fig.j} facing={fig.facing} scale={FIG_S} />
        <Scarf t={t} />
        <WindStreaks t={t} />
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
        <div style={{ fontFamily: "Montserrat", fontSize: 28, letterSpacing: 8, color: "#A1A1AA", lineHeight: 1 }}>BLOWN BACK</div>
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

export const WindShort: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame();
  const t = frame / FPS;
  return (
    <AbsoluteFill style={{ backgroundColor: "#050507" }}>
      <Audio src={staticFile("audio/short08_master.wav")} />
      <World t={t} />
      <Overlay t={t} />
    </AbsoluteFill>
  );
};
