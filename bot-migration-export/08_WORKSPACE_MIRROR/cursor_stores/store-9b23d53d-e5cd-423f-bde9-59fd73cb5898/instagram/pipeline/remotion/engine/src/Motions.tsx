// MOTION TOOLKIT (Waqas via tech expert, 2026-10-31 20:00 PKT). Ported from /workspace/scratch/mg_test/src/MG.tsx (reference clip
// mg_test.mp4, Cloud X Berry-style) as reusable, spec-driven, voice-synced components. Pick 2-3 per Reel (soft_motions_2_3).
// Times are SECONDS relative to the item's `at` (voice cue via "@phrase" in spec_src). Paced for narration, not fast cuts.
// Colours come only from the per-topic theme (themes.json). Everything draws inside the SAFE box region given by Blocks.
import React from 'react';
import {interpolate, spring, Easing} from 'remotion';

const FPS = 60;
const W = 900; // SAFE box width (x 40..940)
const SANS = 'Inter, sans-serif', MONO = "'JetBrains Mono','DejaVu Sans Mono',monospace";
const ease = Easing.bezier(0.22, 1, 0.36, 1);
const cl = (v: number, a: number, b: number, o0 = 0, o1 = 1) => interpolate(v, [a, b], [o0, o1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
// springs: damping raised vs the test clip (8-9) so pop-ins settle smoothly at narrated pace (no wobble)
const sp = (t: number, d = 0, damping = 14) => spring({frame: Math.max(0, (t - d) * FPS), fps: FPS, config: {damping, stiffness: 150, mass: 0.8}});
type Th = {bg: string; bgBase?: string; card: string; ink: string; sub: string; accent: string; accent2: string; shadow: string; bad: string};

export type Motion = {at: number; off?: number; top?: number; height?: number; tr?: 'slice' | 'zoom'} & (
  | {type: 'springwords'; words: string[]; accent?: number[]; size?: number; sub?: string; step?: number}
  | {type: 'drawgraph'; lines: {pts: [number, number][]; c?: 'accent' | 'accent2' | 'ink'; at?: number; dur?: number}[]; nodes?: {x: number; y: number; c?: 'accent' | 'accent2' | 'ink'; at?: number}[]; labels?: {x: number; y: number; text: string; c?: 'accent' | 'accent2' | 'ink'; at?: number}[]; caption?: string}
  | {type: 'typing'; title?: string; cmd: string; out?: string[]; cps?: number; prompt?: string; startAt?: number}
  | {type: 'dotwave'; cols?: number; rows?: number; label?: string}
  | {type: 'counter'; value: number; from?: number; label: string; sub?: string; dur?: number; decimals?: number; prefix?: string; suffix?: string}
  | {type: 'shine'; word: string; items?: string[]; step?: number}
  | {type: 'sphere'; label?: string; nodes?: number}
);
export const MOTION_TYPES = ['springwords', 'drawgraph', 'typing', 'dotwave', 'counter', 'shine', 'sphere']; // + 'slicezoom' via tr

const col = (T: Th, c?: string) => c === 'accent2' ? T.accent2 : c === 'ink' ? T.ink : T.accent;

// 1. SpringWords: staggered spring word pop-ins (the "HOW GIT WORKS" title)
const SpringWords: React.FC<{m: Extract<Motion, {type: 'springwords'}>; T: Th; t: number}> = ({m, T, t}) => {
  const st = m.step ?? 0.15; const size = m.size ?? Math.min(170, Math.floor((W - 40) / Math.max(...m.words.map(w => w.length)) / 0.62));
  return <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10}}>
    {m.words.map((w, i) => { const p = sp(t, i * st); const acc = (m.accent ?? [1]).includes(i);
      return <div key={i} style={{fontFamily: SANS, fontWeight: 900, fontSize: size, lineHeight: 1.02, letterSpacing: -size * 0.04, color: acc ? T.accent : T.ink,
        transform: `translateY(${(1 - p) * 110}px) scale(${0.55 + 0.45 * p})`, opacity: cl(p, 0, 0.3)}}>{w}</div>; })}
    {m.sub && <div style={{marginTop: 30, fontFamily: MONO, fontSize: 44, color: T.sub, opacity: cl(t, m.words.length * st + 0.3, m.words.length * st + 0.6)}}>{m.sub}</div>}
  </div>;
};

// 2. DrawGraph: self-drawing polylines with a tracing dot; nodes spring in; pts normalised 0..1 inside the box
const DrawGraph: React.FC<{m: Extract<Motion, {type: 'drawgraph'}>; T: Th; t: number; h: number}> = ({m, T, t, h}) => {
  const bw = W - 40, bh = h - (m.caption ? 110 : 20); const P = (p: [number, number]) => [20 + p[0] * (bw - 40), 20 + p[1] * (bh - 40)];
  const len = (a: number[][]) => a.slice(1).reduce((s, p, i) => s + Math.hypot(p[0] - a[i][0], p[1] - a[i][1]), 0);
  const at = (a: number[][], k: number, L: number) => { let need = k * L; for (let i = 1; i < a.length; i++) { const s = Math.hypot(a[i][0] - a[i - 1][0], a[i][1] - a[i - 1][1]); if (need <= s) { const q = s ? need / s : 0; return [a[i - 1][0] + (a[i][0] - a[i - 1][0]) * q, a[i - 1][1] + (a[i][1] - a[i - 1][1]) * q]; } need -= s; } return a[a.length - 1]; };
  return <div style={{position: 'relative', width: bw, height: h}}>
    <svg width={bw} height={bh} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
      {m.lines.map((l, i) => { const a = l.pts.map(P); const L = len(a); const s0 = l.at ?? i * 0.8; const k = cl(t, s0, s0 + (l.dur ?? 1.6)); const d = at(a, k, L); const c = col(T, l.c ?? (i ? 'accent' : 'ink'));
        return <g key={i}><path d={'M' + a.map(p => p.join(' ')).join(' L')} stroke={c} strokeWidth={14} fill="none" strokeDasharray={L} strokeDashoffset={L * (1 - k)} strokeLinecap="round" strokeLinejoin="round"/>
          {k > 0 && k < 1 && <circle cx={d[0]} cy={d[1]} r={18} fill={c} style={{filter: `drop-shadow(0 0 12px ${c})`}}/>}</g>; })}
      {(m.nodes ?? []).map((n, i) => { const [x, y] = P([n.x, n.y]); const s = sp(t, n.at ?? 0.3 + i * 0.25); const c = col(T, n.c ?? 'ink');
        return <circle key={i} cx={x} cy={y} r={32 * s} fill={T.card} stroke={c} strokeWidth={10}/>; })}
    </svg>
    {(m.labels ?? []).map((l, i) => { const [x, y] = P([l.x, l.y]); const s = sp(t, l.at ?? 0.5 + i * 0.3);
      return <div key={i} style={{position: 'absolute', left: x, top: y - 28, fontFamily: MONO, fontWeight: 700, fontSize: 48, color: col(T, l.c ?? 'ink'), transform: `scale(${s})`, transformOrigin: 'left center', whiteSpace: 'nowrap'}}>{l.text}</div>; })}
    {m.caption && <div style={{position: 'absolute', left: 0, right: 0, bottom: 10, textAlign: 'center', fontFamily: MONO, fontSize: 44, color: T.accent, opacity: cl(t, 1.6, 2.0)}}>{m.caption}</div>}
  </div>;
};

// 3. TypingTerminal: window springs in, command types letter by letter, blinking cursor, output lines fade up
const TypingTerminal: React.FC<{m: Extract<Motion, {type: 'typing'}>; T: Th; t: number}> = ({m, T, t}) => {
  const cps = m.cps ?? 18; const s0 = m.startAt ?? 0.4; const n = Math.floor(Math.max(0, Math.min(m.cmd.length, (t - s0) * cps)));
  const typed = s0 + m.cmd.length / cps; const win = sp(t, 0, 16); const cur = Math.floor(t * 2) % 2 === 0;
  const fs = Math.max(48, Math.min(56, Math.floor((W - 120) / ((m.prompt ?? '$ ').length + Math.max(m.cmd.length, ...(m.out ?? []).map(o => o.length)) ) / 0.6)));
  return <div style={{width: W - 16, borderRadius: 24, background: T.card, boxShadow: T.shadow, overflow: 'hidden', transform: `scale(${0.9 + 0.1 * win}) translateY(${(1 - win) * 60}px)`, opacity: cl(win, 0, 0.4)}}>
    <div style={{height: 76, display: 'flex', alignItems: 'center', gap: 14, padding: '0 28px', background: T.sub + '1F'}}>
      {['#FF5F57', '#FEBC2E', '#28C840'].map(c => <div key={c} style={{width: 22, height: 22, borderRadius: 11, background: c}}/>)}
      <div style={{marginLeft: 18, color: T.sub, fontFamily: MONO, fontSize: 32}}>{m.title ?? '~/app — zsh'}</div></div>
    <div style={{padding: '34px 36px', fontFamily: MONO, fontSize: fs, color: T.ink, lineHeight: 1.5, whiteSpace: 'pre-wrap', wordBreak: 'break-all'}}>
      <div><span style={{color: T.accent}}>{m.prompt ?? '$ '}</span>{m.cmd.slice(0, n)}{t < typed + 0.4 && <span style={{display: 'inline-block', width: fs * 0.55, height: fs * 1.1, background: cur ? T.accent : 'transparent', verticalAlign: 'middle', marginLeft: 4}}/>}</div>
      {(m.out ?? []).map((o, i) => { const p = cl(t, typed + 0.3 + i * 0.5, typed + 0.7 + i * 0.5); return <div key={i} style={{opacity: p, transform: `translateY(${(1 - p) * 20}px)`, color: i === 0 ? T.accent2 : T.sub}}>{o}</div>; })}
    </div></div>;
};

// 4. DotWave: dot grid ripples out from the centre into a wave; lit dots glow in accent
const DotWave: React.FC<{m: Extract<Motion, {type: 'dotwave'}>; T: Th; t: number; h: number}> = ({m, T, t, h}) => {
  const cols = m.cols ?? 13, rows = m.rows ?? 13; const gx = (W - 100) / (cols - 1), gy = Math.min(gx, (h - (m.label ? 160 : 60)) / (rows - 1));
  const cx = (cols - 1) / 2, cy = (rows - 1) / 2; const amp = cl(t, 0.2, 1.2); const ds = Math.min(22, gx * 0.32);
  const dots = []; for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
    const d = Math.hypot(c - cx, r - cy); const wave = Math.sin(d * 0.9 - t * 4.5) * amp; const lit = t > 0.3 + d * 0.07 && wave > 0.2; const s = cl(t, d * 0.05, d * 0.05 + 0.4);
    dots.push(<div key={r * cols + c} style={{position: 'absolute', left: 50 + c * gx - ds / 2, top: 30 + r * gy - ds / 2 + wave * 12, width: ds, height: ds * (1 + Math.max(0, wave) * 0.7), borderRadius: ds / 2,
      background: lit ? T.accent : T.sub + '66', transform: `rotate(${wave * 30}deg) scale(${s})`, boxShadow: lit ? `0 0 14px ${T.accent}` : 'none'}}/>);
  }
  return <div style={{position: 'relative', width: W, height: h}}>{dots}
    {m.label && <div style={{position: 'absolute', left: 0, right: 0, bottom: 20, textAlign: 'center', fontFamily: MONO, fontSize: 48, fontWeight: 700, color: T.accent, opacity: cl(t, 1.0, 1.4)}}>{m.label}</div>}</div>;
};

// 5. RollingCounter: glowing number rolls up with ease-out cubic; `sub` then types out at 10 chars/s (keeps the hold < 3s)
const RollingCounter: React.FC<{m: Extract<Motion, {type: 'counter'}>; T: Th; t: number}> = ({m, T, t}) => {
  const p = cl(t, 0.15, 0.15 + (m.dur ?? 1.4)); const e = 1 - Math.pow(1 - p, 3); const v = (m.from ?? 0) + (m.value - (m.from ?? 0)) * e;
  const s = (m.prefix ?? '') + v.toLocaleString('en-US', {minimumFractionDigits: m.decimals ?? 0, maximumFractionDigits: m.decimals ?? 0}) + (m.suffix ?? '');
  const fs = Math.min(360, Math.floor((W - 40) / Math.max(1, s.length) / 0.62)); const pop = sp(t, 0);
  return <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', transform: `scale(${0.8 + 0.2 * pop})`, opacity: cl(pop, 0, 0.3)}}>
    <div style={{fontFamily: SANS, fontWeight: 900, fontSize: fs, lineHeight: 1, color: T.accent, textShadow: `0 0 50px ${T.accent}99`, fontVariantNumeric: 'tabular-nums', letterSpacing: -fs * 0.03}}>{s}</div>
    <div style={{marginTop: 26, fontFamily: SANS, fontWeight: 800, fontSize: 60, color: T.ink, opacity: cl(t, 0.5, 0.9)}}>{m.label}</div>
    {m.sub && <div style={{marginTop: 18, fontFamily: MONO, fontSize: 48, color: T.sub, minHeight: 60}}>{m.sub.slice(0, Math.floor(Math.max(0, t - (m.dur ?? 1.4) - 0.2) * 10))}</div>}
  </div>;
};

// 6. ShineText: metallic recap keyword with a sweeping highlight; optional recap items spring in below
const ShineText: React.FC<{m: Extract<Motion, {type: 'shine'}>; T: Th; t: number}> = ({m, T, t}) => {
  const s = sp(t, 0, 12); const shine = cl(t, 0.2, 1.6, -60, 160); const fs = Math.min(280, Math.floor((W - 40) / m.word.length / 0.66));
  return <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 14}}>
    <div style={{fontFamily: SANS, fontWeight: 900, fontSize: fs, letterSpacing: -fs * 0.035, lineHeight: 1.05, transform: `scale(${s})`, color: 'transparent', WebkitBackgroundClip: 'text', backgroundClip: 'text',
      backgroundImage: `linear-gradient(110deg, transparent ${shine - 18}%, rgba(255,255,255,0.95) ${shine}%, transparent ${shine + 18}%), linear-gradient(180deg,#ffffff 0%,#c9ccd3 38%,#6b6f78 52%,#e9ebef 70%,#9aa0aa 100%)`,
      filter: `drop-shadow(0 0 18px ${T.accent}88)`}}>{m.word}</div>
    {(m.items ?? []).map((w, i) => { const p = sp(t, 0.5 + i * (m.step ?? 0.3)); return <div key={i} style={{fontFamily: SANS, fontWeight: 900, fontSize: 76, color: i % 2 ? T.accent : T.ink, transform: `translateY(${(1 - p) * 70}px) scale(${p})`, opacity: cl(p, 0, 0.3)}}>{w}</div>; })}
  </div>;
};

// 7. DotSphere: rotating 3D dot sphere (lat/long), equator in accent, orbiting glow nodes
const DotSphere: React.FC<{m: Extract<Motion, {type: 'sphere'}>; T: Th; t: number; h: number}> = ({m, T, t, h}) => {
  const R = Math.min(340, (h - (m.label ? 180 : 60)) / 2); const cx = W / 2, cy = R + 30; const rot = t * 0.9, tilt = 0.4; const g = sp(t, 0, 16);
  const dots = []; for (let la = -80; la <= 80; la += 20) for (let lo = 0; lo < 360; lo += 12) {
    const a = la * Math.PI / 180, b = lo * Math.PI / 180 + rot; const x = Math.cos(a) * Math.sin(b), y = Math.sin(a), z = Math.cos(a) * Math.cos(b);
    const y2 = y * Math.cos(tilt) - z * Math.sin(tilt), z2 = y * Math.sin(tilt) + z * Math.cos(tilt); const s = (z2 + 1.6) / 2.6;
    dots.push(<div key={la + '_' + lo} style={{position: 'absolute', left: cx + x * R * g - 6, top: cy + y2 * R * g - 6, width: 12 * s, height: 12 * s, borderRadius: 6, background: la === 0 ? T.accent : T.ink, opacity: (0.2 + 0.8 * s) * cl(t, 0, 0.4)}}/>);
  }
  const nodes = Array.from({length: m.nodes ?? 5}).map((_, i) => { const b = i * (2 * Math.PI / (m.nodes ?? 5)) + rot; return [cx + Math.sin(b) * R * g, cy, Math.cos(b)]; });
  return <div style={{position: 'relative', width: W, height: h}}>
    <div style={{position: 'absolute', left: cx - R * 1.2, top: cy - R * 1.2, width: R * 2.4, height: R * 2.4, borderRadius: R * 1.2, background: `radial-gradient(circle, ${T.accent}55 0%, ${T.accent}00 65%)`}}/>
    {dots}
    {nodes.map((n, i) => <div key={i} style={{position: 'absolute', left: n[0] - 22, top: n[1] - 22, width: 44, height: 44, borderRadius: 22, background: T.accent2, boxShadow: `0 0 26px ${T.accent2}`, opacity: n[2] > -0.2 ? 1 : 0.3, transform: `scale(${sp(t, 0.4 + i * 0.12)})`}}/>)}
    {m.label && <div style={{position: 'absolute', left: 0, right: 0, top: cy + R + 60, textAlign: 'center', fontFamily: MONO, fontSize: 46, fontWeight: 700, color: T.ink, opacity: cl(t, 0.8, 1.2)}}>{m.label}</div>}
  </div>;
};

export const MotionView: React.FC<{m: Motion; T: Th; t: number; h: number}> = ({m, T, t, h}) => {
  switch (m.type) {
    case 'springwords': return <SpringWords m={m} T={T} t={t}/>;
    case 'drawgraph': return <DrawGraph m={m} T={T} t={t} h={h}/>;
    case 'typing': return <TypingTerminal m={m} T={T} t={t}/>;
    case 'dotwave': return <DotWave m={m} T={T} t={t} h={h}/>;
    case 'counter': return <RollingCounter m={m} T={T} t={t}/>;
    case 'shine': return <ShineText m={m} T={T} t={t}/>;
    case 'sphere': return <DotSphere m={m} T={T} t={t} h={h}/>;
  }
  return null;
};

// 8. SliceZoom: entrance transition for ANY block/motion (`tr: 'slice' | 'zoom'`), ~0.25s. Use sparingly (<=2 per Reel).
export const trStyle = (tr: 'slice' | 'zoom' | undefined, tt: number): React.CSSProperties => {
  if (tr === 'zoom') { const z = cl(tt, 0, 0.22); return {transform: `scale(${1.3 - 0.3 * z})`, filter: `blur(${(1 - z) * 10}px)`}; }
  if (tr === 'slice') { const k = cl(tt, 0, 0.25) * 260; return {clipPath: `polygon(-60% 0%, ${k - 60}% 0%, ${k - 160}% 100%, -160% 100%)`}; }
  return {};
};
