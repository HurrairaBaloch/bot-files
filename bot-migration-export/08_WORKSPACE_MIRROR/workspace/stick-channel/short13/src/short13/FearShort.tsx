import React from "react";
import { AbsoluteFill, Audio, Easing, interpolate, staticFile, useCurrentFrame } from "remotion";
import { CTA_A, CTA_B, GOLD, HOOK_A, HOOK_B, HOOK_GOLD, SUBTITLE, SUB_GOLD } from "./config";
import {
  BUBBLE, CAPTIONS, CTA_START, DURATION_S, FIG_S, FPS, GROUND_Y, POOF, STEPS, TRIP,
  camera, dawn, fearAt, figureAt, hash01, loopPeriod, Pd, rain, scroll, stepsDone,
} from "./sim";
import type { Cam, Fear } from "./sim";
import { StickRig } from "./StickRig";
import { useFonts } from "./useFonts";

const clamp = { extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const };
const G = GROUND_Y;
const SUN_X = 1010, SUN_Y = G - 120;
const mod = (a: number, p: number) => ((a % p) + p) % p;

/** Far skyline + mid towers, scrolling with parallax, periods tile the full loop exactly. */
const Skyline: React.FC<{ t: number; f: number; p0: number; n: number; seed: number; h0: number; h1: number; fill: string; win: boolean }> = ({ t, f, p0, n, seed, h0, h1, fill, win }) => {
  const P = loopPeriod(p0, f);
  const off = mod(scroll(t) * f, P);
  const w = P / n;
  return (
    <g>
      {[-2, -1, 0, 1, 2, 3].map((rep) => (
        <g key={rep} transform={`translate(${rep * P - off} 0)`}>
          {Array.from({ length: n }).map((_, i) => {
            const h = h0 + hash01(i + seed) * (h1 - h0), bw = w * (0.7 + 0.3 * hash01(i + seed + 5));
            const x = i * w, y = G - 30 - h;
            return (
              <g key={i}>
                <rect x={x} y={y} width={bw} height={h + 40} fill={fill} />
                {win && Array.from({ length: 6 }).map((_, m) => hash01(i * 7 + m + seed) > 0.55 ? (
                  <rect key={m} x={x + 14 + (m % 2) * (bw / 2 - 10)} y={y + 24 + Math.floor(m / 2) * 46} width={12} height={18} fill="#9FB4D8" opacity={0.28} />
                ) : null)}
              </g>
            );
          })}
        </g>
      ))}
    </g>
  );
};

/** Dawn far right, behind the skyline (gold = environment only, kept well away from him). */
const Dawn: React.FC<{ t: number }> = ({ t }) => {
  const d = dawn(t);
  return (
    <g>
      <ellipse cx={SUN_X} cy={SUN_Y} rx={260} ry={230} fill="url(#warmSky)" opacity={d} />
      <circle cx={SUN_X} cy={SUN_Y + 40} r={58 + 20 * d} fill="#FFE7A0" opacity={0.25 + 0.6 * d} filter="url(#goldBloom)" />
      <g opacity={Math.max(0, (d - 0.3) / 0.7) * (0.8 + 0.2 * Pd(t, 9))}>
        {[0, 1, 2, 3].map((i) => {
          const a = (-112 + i * 16) * Math.PI / 180 + 0.04 * Pd(t, 3, i);
          const L = 900;
          return <path key={i} d={`M ${SUN_X} ${SUN_Y} L ${SUN_X + Math.cos(a - 0.05) * L} ${SUN_Y + Math.sin(a - 0.05) * L} L ${SUN_X + Math.cos(a + 0.05) * L} ${SUN_Y + Math.sin(a + 0.05) * L} Z`} fill="url(#rayGrad)" opacity={0.5} />;
        })}
      </g>
    </g>
  );
};

const Floor: React.FC<{ t: number }> = ({ t }) => {
  const P = loopPeriod(140, 1);
  const off = mod(scroll(t), P);
  return (
    <g>
      <rect x={-1400} y={G - 2} width={4000} height={1400} fill="url(#floorGrad)" />
      <rect x={-1400} y={G - 4} width={4000} height={6} fill="#3A4256" />
      {Array.from({ length: 30 }).map((_, i) => <rect key={i} x={-1200 + i * P - off} y={G + 26} width={70} height={4} rx={2} fill="#2A3142" />)}
      {Array.from({ length: 16 }).map((_, i) => <rect key={`b${i}`} x={-1200 + i * P * 2 - off * 1.0} y={G + 110} width={120} height={5} rx={2} fill="#1E2433" />)}
    </g>
  );
};

/** The fear: a smoky shadow beast with red eyes. Drawn at k=1 ≈ 330 px tall. */
const Beast: React.FC<{ t: number; f: Fear }> = ({ t, f }) => {
  if (f.k < 0.02 || f.on <= 0.01) return null;
  const w = (i: number) => 7 * Math.sin(t * 5.5 + i * 1.3);
  const sq = 1 - 0.15 * f.flinch;
  const body = `M -120 0 C ${-150 + w(1)} -90 ${-140 + w(2)} -200 ${-100 + w(3)} -270 C -70 -330 10 -350 ${50 + w(4)} -300 C 80 -270 90 -230 80 -200 C 100 -140 ${110 + w(5)} -70 120 0 C 80 ${10 + w(6)} 40 -8 0 4 C -40 ${-6 + w(7)} -80 8 -120 0 Z`;
  const arm = (y0: number, ph: number) => {
    const r = Math.sin(t * 3 + ph) * 12;
    return `M 60 ${y0} C 120 ${y0 - 10 + r} 160 ${y0 + 10} 200 ${y0 + 20 + r}`;
  };
  return (
    <g transform={`translate(${f.x} ${G}) skewX(${-f.lean * 20}) scale(${f.k * sq} ${f.k / sq})`} opacity={f.on}>
      <ellipse cx={0} cy={-170} rx={240} ry={260} fill="url(#fearAura)" />
      {[0, 1].map((a) => (
        <g key={a}>
          <path d={arm(a ? -150 : -200, a * 2)} stroke="#07050A" strokeWidth={30} strokeLinecap="round" fill="none" />
          {[0, 1, 2].map((c) => <path key={c} d={`M 196 ${(a ? -150 : -200) + 20} l ${26 + c * 4} ${-14 + c * 14}`} stroke="#07050A" strokeWidth={10} strokeLinecap="round" />)}
        </g>
      ))}
      <path d={body} fill="#07050A" stroke="#7A1424" strokeWidth={3} vectorEffect="non-scaling-stroke" />
      {Array.from({ length: 8 }).map((_, i) => {
        const a = mod(t * 0.9 + hash01(i + 70), 1);
        return <circle key={i} cx={-100 + hash01(i + 71) * 200 + Math.sin(t * 2 + i) * 10} cy={-260 - a * 160} r={20 * (1 - a) + 6} fill="#0B0810" opacity={0.7 * (1 - a)} />;
      })}
      <ellipse cx={12} cy={-262} rx={13} ry={8 + 2 * Math.sin(t * 7)} fill="#FF2B3D" filter="url(#redGlow)" />
      <ellipse cx={52} cy={-254} rx={11} ry={7 + 2 * Math.sin(t * 7)} fill="#FF2B3D" filter="url(#redGlow)" />
    </g>
  );
};

/** Rain: streaks loop exactly over 26 s; splash rings on the wet floor. */
const Rain: React.FC<{ t: number }> = ({ t }) => {
  const r = rain(t);
  const H = 2400;
  return (
    <g opacity={0.55 * r + 0.1}>
      {Array.from({ length: 110 }).map((_, i) => {
        const sp = 40 + Math.floor(hash01(i + 3) * 30); // whole cycles per 26 s
        const y = mod((t * sp * H) / DURATION_S + hash01(i + 5) * H, H) - 600;
        const x = -500 + hash01(i + 1) * 2100 - (y + 600) * 0.12;
        if (i > 40 + 70 * r) return null;
        return <path key={i} d={`M ${x} ${y} l -9 64`} stroke="#C9D3E6" strokeWidth={2.4} strokeLinecap="round" opacity={0.35 + hash01(i + 9) * 0.4} />;
      })}
      {Array.from({ length: 22 }).map((_, i) => {
        const a = mod((t * (13 + (i % 4))) / DURATION_S * 1 + hash01(i + 30), 1) ;
        const ph = mod(a * 13, 1);
        return <ellipse key={`s${i}`} cx={-300 + hash01(i + 31 + Math.floor(a * 13)) * 1700} cy={G + 20 + hash01(i + 33) * 360} rx={8 + ph * 46} ry={2 + ph * 8} fill="none" stroke="#8A96AE" strokeWidth={2} opacity={0.5 * (1 - ph) * r} />;
      })}
    </g>
  );
};

/** Run splashes, fall splash, stomp shockwaves, the swat poof. All white/grey. */
const Fx: React.FC<{ t: number }> = ({ t }) => {
  const fig = figureAt(t);
  const running = t < TRIP - 0.2 || t > CTA_START + 0.3;
  return (
    <g>
      {running && Array.from({ length: 8 }).map((_, i) => {
        const age = mod(t * 2.2 + i / 8, 1);
        return <circle key={i} cx={fig.x - 20 * fig.facing - age * 240 * fig.facing} cy={G - 6 - age * 40 * (0.5 + hash01(i))} r={6 + age * 16} fill="#AEB8CC" opacity={0.45 * (1 - age)} />;
      })}
      {running && Array.from({ length: 7 }).map((_, i) => {
        const y = fig.y - 60 - i * 55 - hash01(i) * 20;
        const off = mod(t * 900 + hash01(i + 7) * 400, 300);
        return <path key={`l${i}`} d={`M ${fig.x - 90 - off} ${y} l ${-(120 + hash01(i + 2) * 140)} 0`} stroke="#FFFFFF" strokeWidth={4} strokeLinecap="round" opacity={0.4} />;
      })}
      {t >= TRIP && t < TRIP + 1 && Array.from({ length: 12 }).map((_, m) => {
        const a = t - TRIP;
        const vx = (hash01(m + 3) - 0.3) * 420, vy = -(160 + hash01(m + 4) * 320);
        return <circle key={`f${m}`} cx={700 + vx * a} cy={G - 10 + vy * a + 1100 * a * a} r={5 + hash01(m) * 5} fill="#C9D3E6" opacity={Math.max(0, 1 - a)} />;
      })}
      {STEPS.map((s, i) => {
        const a = t - s;
        if (a < 0 || a > 0.7) return null;
        const fx = 720 - (i + 1) * 70 - 34 * FIG_S;
        return (
          <g key={`st${i}`}>
            <ellipse cx={fx} cy={G + 4} rx={30 + a * 520} ry={6 + a * 60} fill="none" stroke="#FFFFFF" strokeWidth={7 * (1 - a / 0.7)} opacity={0.85 * (1 - a / 0.7)} />
            {Array.from({ length: 8 }).map((_, m) => {
              const vx = (hash01(m + i * 9) - 0.5) * 500, vy = -(200 + hash01(m + 2 + i) * 300);
              return <circle key={m} cx={fx + vx * a} cy={G + vy * a + 1300 * a * a} r={5} fill="#C9D3E6" opacity={1 - a / 0.7} />;
            })}
          </g>
        );
      })}
      {(() => {
        const a = t - POOF;
        if (a < 0 || a > 1.2) return null;
        const cx = 440 - 84 * FIG_S - 40, cy = G - 70;
        return (
          <g>
            {a < 0.35 && <path d={`M ${cx} ${cy} m -50 0 l 100 0 m -50 -50 l 0 100 m -36 -36 l 72 72 m 0 -72 l -72 72`} stroke="#FFFFFF" strokeWidth={8} strokeLinecap="round" opacity={1 - a / 0.35} />}
            <circle cx={cx} cy={cy} r={30 + a * 700} fill="none" stroke="#FFFFFF" strokeWidth={10 * Math.max(0, 1 - a / 0.8)} opacity={0.8 * Math.max(0, 1 - a / 0.8)} />
            {Array.from({ length: 14 }).map((_, m) => {
              const ang = (m / 14) * Math.PI * 2, sp = 200 + hash01(m + 50) * 260;
              return <circle key={m} cx={cx - 60 * a + Math.cos(ang) * sp * a} cy={cy + Math.sin(ang) * sp * a - 80 * a} r={14 + a * 30} fill="#2A2233" opacity={0.6 * (1 - a / 1.2)} />;
            })}
          </g>
        );
      })()}
    </g>
  );
};

const Motes: React.FC<{ t: number }> = ({ t }) => (
  <g>
    {Array.from({ length: 50 }).map((_, i) => {
      const px = -500 + hash01(i + 1) * 2100, py = 300 + hash01(i + 9) * 800;
      const g = Math.abs(px - SUN_X) < 220 && py < SUN_Y && dawn(t) > 0.5;
      return <circle key={i} cx={px + 20 * Pd(t, 1 + (i % 3), i)} cy={py + 16 * Pd(t, 2, i)} r={1.6 + hash01(i + 31) * 2.4} fill={g ? GOLD : "#C8CCD6"} opacity={0.2 + hash01(i + 47) * 0.3} />;
    })}
  </g>
);

const Scene: React.FC<{ t: number }> = ({ t }) => {
  const fig = figureAt(t);
  const fear = fearAt(t);
  return (
    <g>
      <Beast t={t} f={fear} />
      <ellipse cx={fig.x} cy={G + 4} rx={60} ry={10} fill="#000" opacity={0.5} />
      <StickRig x={fig.x} y={fig.y} j={fig.j} facing={fig.facing} scale={FIG_S} />
    </g>
  );
};

export const World: React.FC<{ t: number; camOverride?: Cam }> = ({ t, camOverride }) => {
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
          <filter id="redGlow" x="-200%" y="-200%" width="500%" height="500%">
            <feGaussianBlur stdDeviation="5" result="b" />
            <feMerge><feMergeNode in="b" /><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
          </filter>
          <filter id="reflBlur"><feGaussianBlur stdDeviation="4 9" /></filter>
          <linearGradient id="skyGrad" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#05060C" />
            <stop offset="55%" stopColor="#10142A" />
            <stop offset="100%" stopColor="#1E2440" />
          </linearGradient>
          <linearGradient id="floorGrad" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#141927" />
            <stop offset="100%" stopColor="#07080D" />
          </linearGradient>
          <linearGradient id="reflFade" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#fff" stopOpacity={1} />
            <stop offset="100%" stopColor="#fff" stopOpacity={0} />
          </linearGradient>
          <mask id="reflMask" maskUnits="userSpaceOnUse" x={-1400} y={G} width={4000} height={700}>
            <rect x={-1400} y={G} width={4000} height={700} fill="url(#reflFade)" />
          </mask>
          <radialGradient id="warmSky" cx="50%" cy="50%" r="50%">
            <stop offset="0%" stopColor={GOLD} stopOpacity={0.6} />
            <stop offset="100%" stopColor={GOLD} stopOpacity={0} />
          </radialGradient>
          <radialGradient id="fearAura" cx="50%" cy="50%" r="50%">
            <stop offset="0%" stopColor="#5A0A16" stopOpacity={0.45} />
            <stop offset="100%" stopColor="#5A0A16" stopOpacity={0} />
          </radialGradient>
          <linearGradient id="rayGrad" x1="0" y1="1" x2="0" y2="0">
            <stop offset="0%" stopColor={GOLD} stopOpacity={0.45} />
            <stop offset="100%" stopColor={GOLD} stopOpacity={0} />
          </linearGradient>
        </defs>
        {/* Oversized backdrop (115%), extends well past any camera push */}
        <g transform="translate(540 960) scale(1.15) translate(-540 -960)">
          <rect x={-1600} y={-1800} width={7600} height={5400} fill="url(#skyGrad)" />
          <Dawn t={t} />
          <Skyline t={t} f={0.15} p0={900} n={7} seed={11} h0={200} h1={520} fill="#0B0E1A" win={false} />
          <Skyline t={t} f={0.4} p0={1200} n={6} seed={23} h0={140} h1={380} fill="#0E1220" win />
        </g>
        <Floor t={t} />
        <g mask="url(#reflMask)" opacity={0.36}>
          <g transform={`translate(0 ${2 * G}) scale(1 -1)`} filter="url(#reflBlur)"><Scene t={t} /></g>
        </g>
        <Motes t={t} />
        <Scene t={t} />
        <Fx t={t} />
        <Rain t={t} />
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
        <span key={i} style={{ color: g.includes(norm(w)) ? GOLD : "#FFFFFF" }}>{w}{i < words.length - 1 ? " " : ""}</span>
      ))}
    </span>
  );
};

const Caption: React.FC<{ t: number }> = ({ t }) => {
  const c = CAPTIONS.find((x) => t >= x.s && t < x.e);
  if (!c) return null;
  const pop = interpolate(t - c.s, [0, 0.12, 0.22], [0.84, 1.07, 1], clamp);
  const long = c.text.length > 22;
  return (
    <div style={{ position: "absolute", top: CAP_TOP, left: 0, right: 0, height: 170, display: "flex", alignItems: "center", justifyContent: "center" }}>
      <div style={{ fontFamily: "BebasNeue", fontSize: long ? 80 : 92, lineHeight: 1.05, letterSpacing: 1.8, textAlign: "center", maxWidth: 840, transform: `scale(${pop})`, WebkitTextStroke: "3px #000", paintOrder: "stroke fill", textShadow: "0 6px 0 #000, 0 0 26px rgba(0,0,0,0.9)" }}>
        <GoldWords text={c.text} gold={c.gold ?? []} />
      </div>
    </div>
  );
};

const StepHud: React.FC<{ t: number }> = ({ t }) => {
  const n = stepsDone(t);
  const op = interpolate(t, [7.95, 8.15, 13.9, 14.2], [0, 1, 1, 0], clamp);
  if (op <= 0.01) return null;
  const bump = STEPS.reduce((acc, x) => (t >= x && t < x + 0.25 ? 1 + 0.14 * (1 - (t - x) / 0.25) : acc), 1);
  return (
    <div style={{ position: "absolute", top: 340, left: 0, right: 0, display: "flex", justifyContent: "center", opacity: op }}>
      <div style={{ display: "flex", flexDirection: "column", alignItems: "center", padding: "8px 36px 4px", borderRadius: 18, background: "rgba(12,12,16,0.9)", border: "3px solid #3A3A42" }}>
        <div style={{ fontFamily: "Montserrat", fontSize: 28, letterSpacing: 8, color: "#D4D4D8", lineHeight: 1 }}>STEPS</div>
        <div style={{ fontFamily: "BebasNeue", fontSize: 120, lineHeight: 0.9, letterSpacing: 2, color: "#FFFFFF", transform: `scale(${bump})` }}>{`0${n}`}</div>
      </div>
    </div>
  );
};

const Callout: React.FC<{ t: number }> = ({ t }) => {
  if (t < BUBBLE.s || t > BUBBLE.e) return null;
  const op = interpolate(t, [BUBBLE.s, BUBBLE.s + 0.15, BUBBLE.e - 0.2, BUBBLE.e], [0, 1, 1, 0], clamp);
  return (
    <div style={{ position: "absolute", top: 560, left: 330, width: 640, display: "flex", justifyContent: "center", opacity: op }}>
      <div style={{ position: "relative", padding: "16px 36px 14px", borderRadius: 22, background: "rgba(6,6,9,0.95)", border: "4px solid #FFFFFF", fontFamily: "BebasNeue", fontSize: 80, letterSpacing: 1.5, color: "#FFFFFF", textAlign: "center", whiteSpace: "nowrap" }}>
        {BUBBLE.text}
        <div style={{ position: "absolute", left: "50%", bottom: -24, width: 0, height: 0, marginLeft: -16, borderLeft: "16px solid transparent", borderRight: "16px solid transparent", borderTop: "24px solid #FFFFFF" }} />
      </div>
    </div>
  );
};

const LightLeak: React.FC<{ t: number }> = ({ t }) => {
  const k = (0.55 + 0.45 * (dawn(t) - 0.3) / 0.7) * (0.85 + 0.15 * Pd(t, 3));
  return <div style={{ position: "absolute", inset: 0, opacity: k, background: "radial-gradient(ellipse 50% 26% at 100% 8%, rgba(245,183,0,0.11), rgba(245,183,0,0) 70%)", pointerEvents: "none" }} />;
};

export const Overlay: React.FC<{ t: number }> = ({ t }) => (
  <>
    <LightLeak t={t} />
    <div style={{ position: "absolute", top: 70, left: 0, right: 0, display: "flex", flexDirection: "column", alignItems: "center" }}>
      <div style={{ fontFamily: "BebasNeue", fontSize: 112, letterSpacing: 2, lineHeight: 0.92, textAlign: "center", textShadow: "0 0 22px rgba(0,0,0,0.8)" }}>
        <div><GoldWords text={HOOK_A} gold={HOOK_GOLD} style={{ WebkitTextStroke: "3px #000", paintOrder: "stroke fill" }} /></div>
        <div><GoldWords text={HOOK_B} gold={HOOK_GOLD} style={{ WebkitTextStroke: "3px #000", paintOrder: "stroke fill" }} /></div>
      </div>
      {t < 3.5 && <div style={{ fontFamily: "Montserrat", fontSize: 38, letterSpacing: 4, color: "#FFFFFF", marginTop: 8, textShadow: "0 3px 0 #000, 0 0 14px rgba(0,0,0,0.95)" }}><GoldWords text={SUBTITLE} gold={SUB_GOLD} /></div>}
    </div>
    <StepHud t={t} />
    <Callout t={t} />
    <Caption t={t} />
    {t >= CTA_START && (
      <div style={{ position: "absolute", top: CAP_TOP + 30, left: 0, right: 0, display: "flex", justifyContent: "center", opacity: interpolate(t, [CTA_START, CTA_START + 0.2], [0, 1], clamp) }}>
        <div style={{ fontFamily: "BebasNeue", fontSize: 66, lineHeight: 1.0, textAlign: "center", letterSpacing: 3, color: "#0A0A0D", background: GOLD, padding: "12px 38px 6px", borderRadius: 14, boxShadow: "0 6px 16px rgba(0,0,0,0.6)", transform: `scale(${interpolate(t, [CTA_START, CTA_START + 0.15, CTA_START + 0.3], [0.8, 1.06, 1], { ...clamp, easing: Easing.out(Easing.quad) }) * (1 + 0.02 * Math.sin(t * 4))})` }}>
          <div>{CTA_A}</div><div>{CTA_B}</div>
        </div>
      </div>
    )}
  </>
);

export const FearShort: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame();
  const t = frame / FPS;
  return (
    <AbsoluteFill style={{ backgroundColor: "#05060C" }}>
      <Audio src={staticFile("audio/short13_master.wav")} />
      <World t={t} />
      <Overlay t={t} />
    </AbsoluteFill>
  );
};
