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
  | {type: 'typing'; title?: string; cmd: string; cmds?: string[]; out?: string[]; cps?: number; prompt?: string; startAt?: number; hl?: number[]}
  | {type: 'dotwave'; cols?: number; rows?: number; label?: string; match?: {at: number; text: string}}
  | {type: 'counter'; value: number; from?: number; label: string; sub?: string; subAt?: number; sub2?: string; sub2At?: number; dur?: number; decimals?: number; prefix?: string; suffix?: string; maxSize?: number; card?: boolean; countAt?: number; bar?: {max: number; ref?: number; refLabel?: string; refAt?: number}}
  | {type: 'shine'; word: string; items?: string[]; step?: number}
  | {type: 'sphere'; label?: string; nodes?: number}
  // 2026-10-31 21:36 PKT (Waqas via tech expert): CONCEPT-LITERAL motions - the motion IS the concept, not a generic shape
  | {type: 'stack'; items: string[]; step?: number; pops?: number; popAt?: number; label?: string}
  | {type: 'queue'; items: string[]; step?: number; deq?: number; deqAt?: number; label?: string}
  | {type: 'tree'; levels: string[][]; step?: number; label?: string}
  // 2026-11-01 18:51 PKT (tech expert REVISE): hardware concept motions
  | {type: 'ramfill'; cap: number; cap2?: number; capAt?: number; apps: {name: string; gb: number; at: number}[]; label?: string}
  | {type: 'race'; lanes: {name: string; secs: number; c?: 'accent' | 'accent2' | 'ink'}[]; label?: string; startAt?: number; note?: string; noteAt?: number}
  | {type: 'cores'; n: number; step?: number; startAt?: number; label?: string; sub?: string}
  // 2026-11-02 PKT (Nov 3 builds): hub shelf fills with typed tiles; growth bars self-draw with glowing % counters
  | {type: 'shelf'; cols: {name: string; icon?: string; items: string[]; at?: number; hi?: number}[]; step?: number; label?: string; labelAt?: number}
  | {type: 'growbars'; bars: {name: string; value: number; at?: number; skill?: string; c?: 'accent' | 'accent2' | 'ink'}[]; max?: number; dur?: number; suffix?: string; label?: string; base?: {name: string; value: number; at?: number}; hiAt?: number; hi?: number}
  | {type: 'cache'; reqs: {key: string; hit: boolean; at: number}[]; app?: string; cache?: string; db?: string; hitMs?: string; missMs?: string}
);
export const MOTION_TYPES = ['springwords', 'drawgraph', 'typing', 'dotwave', 'counter', 'shine', 'sphere', 'stack', 'queue', 'tree', 'cache', 'ramfill', 'race', 'cores', 'shelf', 'growbars']; // + 'slicezoom' via tr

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
  if (m.cmds) return <TypingMulti m={m} T={T} t={t}/>;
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
  /* 2026-11-03 rev2: `match` = one dot lights up + labelled (local compare is literal) */
  const mk = m.match ? sp(t, m.match.at, 14) : 0; const mx = 50 + Math.round(cx) * gx, my = 30 + Math.round(cy) * gy;
  if (m.match) for (let k = 0; k < dots.length; k++) if (k === Math.round(cy) * cols + Math.round(cx)) dots[k] = <div key={'mt'} style={{position: 'absolute', left: mx - 22 - mk * 14, top: my - 22 - mk * 14, width: 44 + mk * 28, height: 44 + mk * 28, borderRadius: 50, background: mk > 0.05 ? T.accent2 : T.sub + '66', boxShadow: mk > 0.05 ? `0 0 ${40 * mk}px ${T.accent2}` : 'none', border: mk > 0.05 ? `6px solid ${T.ink}` : 'none', boxSizing: 'border-box'}}/>;
  return <div style={{position: 'relative', width: W, height: h}}>{dots}
    {m.match && <div style={{position: 'absolute', left: 0, right: 0, top: my - 150, display: 'flex', justifyContent: 'center', opacity: cl(mk, 0, 0.4), transform: `translateY(${(1 - mk) * 20}px)`}}><div style={{fontFamily: MONO, fontWeight: 800, fontSize: 52, color: T.ink, background: T.card, border: `4px solid ${T.accent2}`, borderRadius: 16, padding: '10px 26px', boxShadow: T.shadow}}>{m.match.text}</div></div>}
    {m.label && <div style={{position: 'absolute', left: 0, right: 0, bottom: 20, textAlign: 'center', fontFamily: MONO, fontSize: 48, fontWeight: 700, color: T.accent, opacity: cl(t, 1.0, 1.4)}}>{m.label}</div>}</div>;
};

// 5. RollingCounter: glowing number rolls up with ease-out cubic; `sub` then types out at 10 chars/s (keeps the hold < 3s)
const RollingCounter: React.FC<{m: Extract<Motion, {type: 'counter'}>; T: Th; t: number}> = ({m, T, t}) => {
  const c0 = m.countAt ?? 0.15; /* 2026-11-02: countAt = roll lands on the spoken number */ const p = cl(t, c0, c0 + (m.dur ?? 1.4)); const e = 1 - Math.pow(1 - p, 3); const v = (m.from ?? 0) + (m.value - (m.from ?? 0)) * e;
  const s = (m.prefix ?? '') + v.toLocaleString('en-US', {minimumFractionDigits: m.decimals ?? 0, maximumFractionDigits: m.decimals ?? 0}) + (m.suffix ?? '');
  const fin = (m.prefix ?? '') + m.value.toLocaleString('en-US') + (m.suffix ?? '');
  const fs = Math.min(m.maxSize ?? 360, Math.floor((W - (m.card ? 140 : 40)) / Math.max(1, fin.length) / 0.62)); const pop = sp(t, 0);
  const ty = (x: string, at: number | undefined, d: number, cps: number) => m.card ? <span style={{opacity: cl(t, at ?? d, (at ?? d) + 0.3), display: 'inline-block', transform: `translateY(${(1 - cl(t, at ?? d, (at ?? d) + 0.3)) * 16}px)`}}>{x}</span> : x.slice(0, Math.floor(Math.max(0, t - (at ?? d)) * cps)); /* 2026-11-02 REVISE: card mode fades whole lines in (no half-typed 'huggingf') */
  const body = <>
    <div style={{fontFamily: SANS, fontWeight: 900, fontSize: fs, lineHeight: 1, color: T.accent, textShadow: `0 0 50px ${T.accent}99`, fontVariantNumeric: 'tabular-nums', letterSpacing: -fs * 0.03, opacity: m.countAt != null ? cl(t, c0 - 0.15, c0 + 0.1) : 1}}>{s}</div>{/* 2026-11-02: no '+0%' parked on screen before the roll */}
    <div style={{marginTop: 26, fontFamily: SANS, fontWeight: 800, fontSize: m.card ? 72 : 60, color: T.ink, opacity: cl(t, 0.5, 0.9), textAlign: 'center'}}>{m.label}</div>
    {m.bar && (() => { const bp = e; const ro = cl(t, m.bar.refAt ?? 0, (m.bar.refAt ?? 0) + 0.3); const f = m.value / m.bar.max; return <div style={{marginTop: 34, width: '100%', position: 'relative', height: 64, borderRadius: 32, background: T.sub + '26'}}>
      <div style={{position: 'absolute', left: 0, top: 0, bottom: 0, width: `${f * bp * 100}%`, borderRadius: 32, background: T.accent, boxShadow: `0 0 34px ${T.accent}`}}/>
      {m.bar.ref != null && <div style={{position: 'absolute', left: `${m.bar.ref / m.bar.max * 100}%`, top: -14, bottom: -14, width: 8, borderRadius: 4, background: T.ink, opacity: ro, transform: `scaleY(${ro})`}}/>}
      {m.bar.refLabel && <div style={{position: 'absolute', left: `${m.bar.ref! / m.bar.max * 100}%`, top: 80, transform: 'translateX(-10%)', fontFamily: SANS, fontWeight: 700, fontSize: 40, color: T.sub, whiteSpace: 'nowrap', opacity: ro}}>{m.bar.refLabel}</div>}
    </div>; })()}
    {m.sub && <div style={{marginTop: m.bar?.refLabel ? 84 : 18, fontFamily: MONO, fontSize: m.card ? 52 : 48, color: T.sub, minHeight: 64, textAlign: 'center'}}>{ty(m.sub, m.subAt, (m.dur ?? 1.4) + 0.2, m.subAt != null ? 14 : 10)}</div>}
    {m.sub2 && <div style={{marginTop: 14, fontFamily: SANS, fontWeight: 800, fontSize: m.card ? 60 : 54, color: T.accent2, minHeight: 70, textAlign: 'center', ...(m.card ? {display: 'inline-flex', alignSelf: 'center', whiteSpace: 'nowrap', width: 'max-content', maxWidth: 'none', gap: 16, padding: '14px 40px', borderRadius: 999, background: T.accent2 + '2E', border: `3px solid ${T.accent2}88`, opacity: cl(t, m.sub2At ?? 99, (m.sub2At ?? 99) + 0.25), transform: `scale(${0.85 + 0.15 * cl(t, m.sub2At ?? 99, (m.sub2At ?? 99) + 0.3)})`} : {})}}>{m.card ? m.sub2.split(' ').map((w, i) => { const a = (m.sub2At ?? 99) + i * 0.15; const q = cl(t, a, a + 0.25); return <span key={i} style={{opacity: q, display: 'inline-block', transform: `translateY(${(1 - q) * 14}px)`}}>{w}</span>; }) : ty(m.sub2, m.sub2At, 99, 14)}</div>}
  </>;
  /* 2026-11-02 REVISE: card mode = full-width 884px card, larger type, optional full-width progress bar (value/max, exact final value only) */
  if (m.card) return <div style={{width: W - 16, boxSizing: 'border-box', padding: '56px 50px', borderRadius: 28, background: T.card, boxShadow: T.shadow, display: 'flex', flexDirection: 'column', alignItems: 'center', transform: `scale(${0.9 + 0.1 * pop})`, opacity: cl(pop, 0, 0.3)}}>{body}</div>;
  return <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', transform: `scale(${0.8 + 0.2 * pop})`, opacity: cl(pop, 0, 0.3)}}>{body}</div>;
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

// 9. Stack: plates DROP onto the pile bottom-up (push), then the TOP one lifts off and leaves (pop) - LIFO, literally
const Stack: React.FC<{m: Extract<Motion, {type: 'stack'}>; T: Th; t: number; h: number}> = ({m, T, t, h}) => {
  const st = m.step ?? 0.55; const n = m.items.length; const pops = m.pops ?? 1; const pa = m.popAt ?? (0.3 + n * st + 0.6);
  const bh = Math.min(130, (h - 260) / Math.max(n, 1) - 16), bw = W - 160; const base = h - 120;
  return <div style={{position: 'relative', width: W, height: h}}>
    <div style={{position: 'absolute', left: 60, top: base + 8, width: W - 120, height: 14, borderRadius: 7, background: T.sub + '88'}}/>
    {m.items.map((it, i) => { const d = sp(t, 0.3 + i * st, 13); const pi = n - 1 - i; const po = pi < pops ? cl(t, pa + pi * 0.6, pa + pi * 0.6 + 0.55) : 0;
      const y = base - (i + 1) * (bh + 16) - (1 - d) * (h * 0.7) - po * 420; const top = i === n - 1 - Math.floor(Math.min(pops, Math.max(0, (t - pa) / 0.6)));
      return <div key={i} style={{position: 'absolute', left: 80, top: y, width: bw, height: bh, borderRadius: 18, background: T.card, boxShadow: T.shadow, boxSizing: 'border-box',
        border: `5px solid ${top && d > 0.9 ? T.accent : T.sub + '55'}`, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: MONO, fontWeight: 800, fontSize: Math.min(60, bh * 0.5), color: T.ink, opacity: cl(d, 0, 0.2) * (1 - po)}}>{it}</div>; })}
    <div style={{position: 'absolute', right: 0, top: 20, fontFamily: MONO, fontSize: 52, fontWeight: 800, color: t >= pa ? T.bad : T.accent, opacity: cl(t, 0.3, 0.6)}}>{t >= pa ? 'pop()' : 'push()'}</div>
    {m.label && <div style={{position: 'absolute', left: 0, right: 0, bottom: 10, textAlign: 'center', fontFamily: MONO, fontSize: 46, fontWeight: 700, color: T.accent, opacity: cl(t, 0.8, 1.2)}}>{m.label}</div>}
  </div>;
};

// 10. Queue: people LINE UP at the back (enqueue, slide in from the right), then the FRONT one leaves left (dequeue) and the line shuffles up - FIFO
const Queue: React.FC<{m: Extract<Motion, {type: 'queue'}>; T: Th; t: number; h: number}> = ({m, T, t, h}) => {
  const st = m.step ?? 0.5; const n = m.items.length; const dq = m.deq ?? 1; const da = m.deqAt ?? (0.3 + n * st + 0.6);
  const bw = Math.min(200, (W - 40) / Math.max(n, 1) - 16), bh = 200; const cy = h / 2 - bh / 2;
  const gone = (j: number) => cl(t, da + j * 0.7, da + j * 0.7 + 0.5); const shift = Array.from({length: dq}).reduce<number>((s, _, j) => s + gone(j), 0);
  return <div style={{position: 'relative', width: W, height: h}}>
    <div style={{position: 'absolute', left: 10, top: cy - 90, fontFamily: MONO, fontSize: 40, fontWeight: 800, color: T.accent2}}>FRONT</div>
    <div style={{position: 'absolute', right: 10, top: cy - 90, fontFamily: MONO, fontSize: 40, fontWeight: 800, color: T.sub}}>BACK</div>
    {m.items.map((it, i) => { const e = sp(t, 0.3 + i * st, 15); const out = i < dq ? gone(i) : 0; const slot = i - (i < dq ? 0 : shift);
      const x = 20 + slot * (bw + 16) + (1 - e) * (W + 100) - out * 500;
      return <div key={i} style={{position: 'absolute', left: x, top: cy, width: bw, height: bh, borderRadius: 18, background: T.card, boxShadow: T.shadow, boxSizing: 'border-box',
        border: `5px solid ${slot < 0.5 && e > 0.9 ? T.accent2 : T.sub + '55'}`, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: MONO, fontWeight: 800, fontSize: Math.min(56, bw * 0.34), color: T.ink, opacity: cl(e, 0, 0.2) * (1 - out)}}>{it}</div>; })}
    <div style={{position: 'absolute', left: 0, right: 0, top: cy + bh + 50, textAlign: 'center', fontFamily: MONO, fontSize: 52, fontWeight: 800, color: t >= da ? T.accent2 : T.accent, opacity: cl(t, 0.3, 0.6)}}>{t >= da ? 'dequeue() ← first in' : 'enqueue() →'}</div>
    {m.label && <div style={{position: 'absolute', left: 0, right: 0, bottom: 10, textAlign: 'center', fontFamily: MONO, fontSize: 46, fontWeight: 700, color: T.accent, opacity: cl(t, 0.8, 1.2)}}>{m.label}</div>}
  </div>;
};

// 11. Tree: root sprouts, branches GROW down (self-drawing edges), children pop in level by level
const Tree: React.FC<{m: Extract<Motion, {type: 'tree'}>; T: Th; t: number; h: number}> = ({m, T, t, h}) => {
  const st = m.step ?? 0.7; const L = m.levels.slice(0, 4); const gy = (h - (m.label ? 200 : 100)) / Math.max(1, L.length - 1 || 1);
  const pos = L.map((lv, li) => lv.map((_, j) => [W * (j + 0.5) / lv.length, 60 + li * gy]));
  const r = Math.min(70, W / Math.max(...L.map(l => l.length)) / 2 - 10);
  return <div style={{position: 'relative', width: W, height: h}}>
    <svg width={W} height={h} style={{position: 'absolute', left: 0, top: 0}}>
      {L.slice(1).map((lv, li) => lv.map((_, j) => { const pj = Math.min(L[li].length - 1, Math.floor(j * L[li].length / lv.length)); const [x1, y1] = pos[li][pj], [x2, y2] = pos[li + 1][j];
        const k = cl(t, 0.3 + li * st + 0.2, 0.3 + (li + 1) * st); const Ln = Math.hypot(x2 - x1, y2 - y1);
        return <line key={li + '_' + j} x1={x1} y1={y1} x2={x2} y2={y2} stroke={T.accent} strokeWidth={10} strokeLinecap="round" strokeDasharray={Ln} strokeDashoffset={Ln * (1 - k)}/>; }))}
    </svg>
    {L.map((lv, li) => lv.map((w, j) => { const s = sp(t, li === 0 ? 0.1 : 0.3 + li * st, 13); const [x, y] = pos[li][j];
      return <div key={li + '-' + j} style={{position: 'absolute', left: x - r, top: y - r, width: 2 * r, height: 2 * r, borderRadius: r, background: li === 0 ? T.accent : T.card, border: `6px solid ${li === 0 ? T.accent : T.accent2}`, boxSizing: 'border-box', boxShadow: T.shadow,
        display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: MONO, fontWeight: 800, fontSize: Math.min(48, r * 0.8), color: li === 0 ? '#fff' : T.ink, transform: `scale(${s})`}}>{w}</div>; }))}
    {m.label && <div style={{position: 'absolute', left: 0, right: 0, bottom: 10, textAlign: 'center', fontFamily: MONO, fontSize: 46, fontWeight: 700, color: T.accent, opacity: cl(t, 0.3 + L.length * st, 0.7 + L.length * st)}}>{m.label}</div>}
  </div>;
};

// 12. Cache: a request packet travels App -> Cache; HIT = bounces straight back (fast, green); MISS = continues to DB and back (slow, red)
const Cache: React.FC<{m: Extract<Motion, {type: 'cache'}>; T: Th; t: number; h: number}> = ({m, T, t, h}) => {
  const ys = [80, h / 2 - 70, h - 240]; const names = [m.app ?? 'App', m.cache ?? 'Cache', m.db ?? 'Database']; const bh = 150;
  const cur = [...m.reqs].reverse().find(r => t >= r.at); const tt = cur ? t - cur.at : -1;
  const go = cur ? (cur.hit ? [ys[0], ys[1], ys[0]] : [ys[0], ys[1], ys[2], ys[1], ys[0]]) : []; const seg = cur ? (cur.hit ? 0.45 : 0.55) : 1;
  const k = Math.max(0, tt) / seg; const i = Math.min(go.length - 2, Math.floor(k)); const f = ease(Math.min(1, k - i)); const py = go.length ? go[i] + (go[i + 1] - go[i]) * f + bh / 2 : 0;
  const done = cur && k >= go.length - 1; const c = cur?.hit ? T.accent2 : T.bad;
  return <div style={{position: 'relative', width: W, height: h}}>
    <div style={{position: 'absolute', left: W / 2 - 4, top: ys[0] + bh, width: 8, height: ys[2] - ys[0] - bh, background: T.sub + '44', borderRadius: 4}}/>
    {names.map((nm, j) => { const s = sp(t, j * 0.2, 15); const lit = cur && ((j === 1 && cur.hit && k > 0.8 && k < 1.6) || (j === 2 && !cur.hit && k > 1.8 && k < 2.6));
      return <div key={j} style={{position: 'absolute', left: 100, top: ys[j], width: W - 200, height: bh, borderRadius: 20, background: T.card, boxShadow: T.shadow, boxSizing: 'border-box', border: `6px solid ${lit ? c : T.sub + '55'}`,
        display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: SANS, fontWeight: 800, fontSize: 60, color: T.ink, transform: `scale(${0.9 + 0.1 * s})`, opacity: cl(s, 0, 0.3)}}>{nm}</div>; })}
    {cur && !done && <div style={{position: 'absolute', left: W / 2 - 34, top: py - 34, width: 68, height: 68, borderRadius: 34, background: c, boxShadow: `0 0 26px ${c}`, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: MONO, fontSize: 26, fontWeight: 800, color: '#fff'}}>{cur.key}</div>}
    {cur && k > (cur.hit ? 0.9 : 1.0) && <div style={{position: 'absolute', right: 0, top: ys[1] + 30, fontFamily: MONO, fontSize: 50, fontWeight: 900, color: c, transform: `scale(${sp(tt, cur.hit ? 0.45 : 0.55)})`}}>{cur.hit ? 'HIT' : 'MISS'}</div>}
    {done && <div style={{position: 'absolute', left: 0, right: 0, top: ys[0] - 70, textAlign: 'center', fontFamily: MONO, fontSize: 52, fontWeight: 800, color: c, opacity: cl(tt, (go.length - 1) * seg, (go.length - 1) * seg + 0.3)}}>{cur!.hit ? (m.hitMs ?? '2 ms') : (m.missMs ?? '120 ms')}</div>}
  </div>;
};

// RamFill: a RAM stick whose memory fills as apps open (one coloured segment per app); over capacity -> red "SWAP / FREEZE"; capAt upgrades to cap2
const RamFill: React.FC<{m: Extract<Motion, {type: 'ramfill'}>; T: Th; t: number}> = ({m, T, t}) => {
  const up = m.cap2 != null && t >= (m.capAt ?? 1e9); const cap = up ? m.cap2! : m.cap; const upP = up ? sp(t, m.capAt!) : 1;
  const used = m.apps.reduce((a, x) => a + x.gb * cl(t, x.at, x.at + 0.5), 0); const over = used > cap + 0.01;
  const sw = W - 16; const pal = [T.accent, T.accent2, '#22c55e', '#e879f9', '#38bdf8', '#facc15'];
  let x0 = 0; const c = over ? T.bad : T.accent;
  return <div style={{width: sw, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 34}}>
    <div style={{fontFamily: SANS, fontWeight: 900, fontSize: 150, lineHeight: 1, color: c, textShadow: `0 0 40px ${c}88`, fontVariantNumeric: 'tabular-nums'}}>{used.toFixed(0)}<span style={{fontSize: 80, color: T.sub}}> / {cap} GB</span></div>
    <div style={{position: 'relative', width: sw, height: 230, borderRadius: 18, background: T.card, boxShadow: T.shadow, border: `6px solid ${over ? T.bad : T.sub + '66'}`, overflow: 'hidden', transform: `scale(${0.92 + 0.08 * upP})`}}>
      {m.apps.map((a, i) => { const k = cl(t, a.at, a.at + 0.5); const w = Math.min(a.gb * k, Math.max(0, cap - x0)) / cap * (sw - 12); const left = x0 / cap * (sw - 12); x0 += a.gb * k;
        return w > 0 && <div key={i} style={{position: 'absolute', left, top: 0, bottom: 52, width: w, background: pal[i % pal.length], borderRight: `4px solid ${T.card}`, display: 'flex', alignItems: 'center', justifyContent: 'center', overflow: 'hidden', fontFamily: SANS, fontWeight: 800, fontSize: 38, color: '#111'}}>{w > 120 ? a.name : ''}</div>; })}
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: 52, display: 'flex', justifyContent: 'space-around', alignItems: 'center', background: T.sub + '22'}}>{Array.from({length: 16}, (_, i) => <div key={i} style={{width: 22, height: 30, borderRadius: 3, background: '#d4a017'}}/>)}</div>
    </div>
    <div style={{fontFamily: SANS, fontWeight: 900, fontSize: 64, color: over ? T.bad : T.ink, transform: `scale(${over ? 1 + 0.06 * Math.sin(t * 12) : 1})`}}>{over ? 'FULL: laptop freezes' : (m.label ?? 'RAM in use')}</div>
  </div>;
};

// Race: load bars racing (SSD vs HDD); each lane fills over its secs, then shows its time
const Race: React.FC<{m: Extract<Motion, {type: 'race'}>; T: Th; t: number}> = ({m, T, t}) => {
  const s0 = m.startAt ?? 0.4; const sw = W - 16;
  return <div style={{width: sw, display: 'flex', flexDirection: 'column', gap: 46}}>
    {m.label && <div style={{fontFamily: SANS, fontWeight: 900, fontSize: 70, color: T.ink, textAlign: 'center'}}>{m.label}</div>}
    {m.lanes.map((l, i) => { const k = cl(t, s0, s0 + l.secs); const c = col(T, l.c ?? (i ? 'ink' : 'accent')); const done = k >= 1;
      return <div key={i} style={{display: 'flex', flexDirection: 'column', gap: 14}}>
        <div style={{display: 'flex', justifyContent: 'space-between', fontFamily: SANS, fontWeight: 900, fontSize: 72, color: c}}><span>{l.name}</span><span style={{fontFamily: MONO, fontSize: 62}}>{done ? `${l.secs.toFixed(1)} s ✓` : `${Math.floor(k * 100)}%`}</span></div>
        <div style={{height: 110, borderRadius: 55, background: T.card, boxShadow: T.shadow, overflow: 'hidden'}}><div style={{height: '100%', width: `${k * 100}%`, background: c, borderRadius: 55, boxShadow: `0 0 30px ${c}`}}/></div>
      </div>; })}
    {m.note && <div style={{fontFamily: SANS, fontWeight: 900, fontSize: 64, color: T.accent, textAlign: 'center', transform: `scale(${sp(t, m.noteAt ?? 9)})`}}>{m.note}</div>}
  </div>;
};

// Cores: CPU die with core tiles lighting up one by one
const Cores: React.FC<{m: Extract<Motion, {type: 'cores'}>; T: Th; t: number}> = ({m, T, t}) => {
  const st = m.step ?? 0.8; const s0 = m.startAt ?? 0.4; const cols = m.n <= 4 ? 2 : 4; const tw = m.n <= 4 ? 330 : 190;
  const lit = Array.from({length: m.n}, (_, i) => cl(t, s0 + i * st, s0 + i * st + 0.3)); const nOn = lit.filter(x => x > 0.5).length;
  return <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 34}}>
    <div style={{padding: 34, borderRadius: 28, background: T.card, boxShadow: T.shadow, border: `6px solid ${T.sub}55`, display: 'grid', gridTemplateColumns: `repeat(${cols}, ${tw}px)`, gap: 26}}>
      {lit.map((k, i) => <div key={i} style={{height: tw * 0.62, borderRadius: 18, background: k > 0 ? T.accent : T.sub + '22', opacity: 0.35 + 0.65 * k, boxShadow: k > 0.5 ? `0 0 40px ${T.accent}` : 'none', display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: MONO, fontWeight: 900, fontSize: 56, color: k > 0.5 ? '#111' : T.sub}}>CORE {i + 1}</div>)}
    </div>
    <div style={{fontFamily: SANS, fontWeight: 900, fontSize: 96, color: T.accent, textShadow: `0 0 30px ${T.accent}88`}}>{nOn} {m.label ?? 'cores'}</div>
    {m.sub && <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 60, color: T.ink, opacity: cl(t, s0 + m.n * st, s0 + m.n * st + 0.4)}}>{m.sub}</div>}
  </div>;
};


// 2026-11-02 PKT: multi-line editor typing (cmds[] typed one after another, line by line; code >=48px, fits 884px)
const TypingMulti: React.FC<{m: Extract<Motion, {type: 'typing'}>; T: Th; t: number}> = ({m, T, t}) => {
  const cps = m.cps ?? 20; const s0 = m.startAt ?? 0.4; const L = m.cmds ?? []; const win = sp(t, 0, 16); const cur = Math.floor(t * 2) % 2 === 0;
  const st: number[] = []; let acc = s0; for (const l of L) { st.push(acc); acc += l.length / cps + 0.25; } const typed = acc;
  const longest = Math.max(...L.map(l => l.length), ...(m.out ?? []).map(o => o.length));
  const fs = Math.max(48, Math.min(60, Math.floor((W - 16 - 40) / longest / 0.61)));
  return <div style={{width: W - 16, borderRadius: 24, background: T.card, boxShadow: T.shadow, overflow: 'hidden', transform: `scale(${0.9 + 0.1 * win}) translateY(${(1 - win) * 60}px)`, opacity: cl(win, 0, 0.4)}}>
    <div style={{height: 76, display: 'flex', alignItems: 'center', gap: 14, padding: '0 28px', background: T.sub + '1F'}}>
      {['#FF5F57', '#FEBC2E', '#28C840'].map(c => <div key={c} style={{width: 22, height: 22, borderRadius: 11, background: c}}/>)}
      <div style={{marginLeft: 18, color: T.sub, fontFamily: MONO, fontSize: 32}}>{m.title ?? 'app.py'}</div></div>
    <div style={{padding: '26px 20px', fontFamily: MONO, fontSize: fs, color: T.ink, lineHeight: 1.4, whiteSpace: 'pre'}}>
      {L.map((l, i) => { const n = Math.floor(Math.max(0, Math.min(l.length, (t - st[i]) * cps))); const active = t >= st[i] && (i === L.length - 1 ? t < typed + 0.4 : t < st[i + 1]);
        const hi = (m.hl ?? []).includes(i) && n >= l.length;
        return <div key={i} style={{minHeight: fs * 1.45, color: hi ? T.accent : T.ink, textShadow: hi ? `0 0 18px ${T.accent}88` : 'none'}}>{l.slice(0, n)}{active && <span style={{display: 'inline-block', width: fs * 0.55, height: fs * 1.05, background: cur ? T.accent : 'transparent', verticalAlign: 'middle', marginLeft: 2}}/>}</div>; })}
      {(m.out ?? []).map((o, i) => { const p = cl(t, typed + 0.3 + i * 0.5, typed + 0.7 + i * 0.5); return <div key={'o' + i} style={{marginTop: i ? 0 : 18, padding: '14px 20px', borderRadius: 14, background: T.accent2 + '2A', opacity: p, transform: `translateY(${(1 - p) * 20}px)`, color: T.accent2, fontWeight: 800}}>{o}</div>; })}
    </div></div>;
};

// Shelf: the Hub as a shelf with labelled columns (Models / Datasets / Spaces); tiles drop in and stack on each column
const Shelf: React.FC<{m: Extract<Motion, {type: 'shelf'}>; T: Th; t: number}> = ({m, T, t}) => {
  const st = m.step ?? 0.35; const cw = Math.floor((W - 16 - 2 * 24) / m.cols.length); const ci = [T.accent, T.accent2, T.ink];
  return <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 34, width: W - 16}}>
    <div style={{display: 'flex', gap: 24, alignItems: 'flex-end'}}>
      {m.cols.map((c, i) => { const c0 = c.at ?? i * 1.2; const hd = 0.35 + 0.65 * sp(t, c0); const C = ci[i % 3]; const fr = cl(t, 0, 0.3); const hk = c.hi != null ? sp(t, c.hi, 14) : 0; const hg = c.hi != null && t >= c.hi ? 1 : 0; /* hi = column named by the voice: header pops, tiles glow */ /* 2026-11-02 REVISE: all shelves + empty slots visible from the start (no lone tile) */
        return <div key={i} style={{width: cw, flexShrink: 0, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 14}}>
          <div style={{display: 'flex', flexDirection: 'column-reverse', gap: 12, width: '100%', minHeight: 3 * 132, position: 'relative', opacity: fr}}>
            {c.items.map((_, j) => <div key={'s' + j} style={{position: 'absolute', left: 0, right: 0, bottom: j * 132, height: 120, borderRadius: 18, border: `4px dashed ${C}55`, boxSizing: 'border-box'}}/>)}
            {c.items.map((it, j) => { const p = sp(t, c0 + 0.3 + j * st, 13); return <div key={j} style={{height: 120, borderRadius: 18, border: `4px solid ${C}`, boxShadow: p > 0.6 ? `0 0 ${22 + 26 * hg}px ${C}${hg ? 'AA' : '66'}` : 'none', background: hg ? C + '33' : T.card,
              display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: MONO, fontWeight: 700, fontSize: 44, color: T.ink, whiteSpace: 'nowrap', overflow: 'hidden',
              transform: `translateY(${(1 - p) * -120}px)`, opacity: cl(p, 0, 0.25), position: 'relative', boxSizing: 'border-box'}}>{it}</div>; })}
          </div>
          <div style={{width: '100%', height: 18, borderRadius: 9, background: C, boxShadow: hd > 0.9 ? `0 0 26px ${C}` : 'none', opacity: fr * hd}}/>
          <div style={{fontFamily: SANS, fontWeight: 900, fontSize: 60, color: C, opacity: fr * hd, transform: `scale(${1 + 0.18 * hk - 0.08 * hk * hg * cl(t, (c.hi ?? 0) + 0.4, (c.hi ?? 0) + 0.8)})`, textShadow: hg ? `0 0 24px ${C}` : 'none'}}>{c.name}</div>
        </div>; })}
    </div>
    {m.label && <div style={{fontFamily: SANS, fontWeight: 900, fontSize: 64, color: T.ink, transform: `scale(${sp(t, m.labelAt ?? 4)})`}}>{m.label}</div>}
  </div>;
};

// GrowBars: projected-growth bars draw upward from a baseline; each bar's % counts up and glows; optional baseline bar (e.g. all jobs)
const GrowBars: React.FC<{m: Extract<Motion, {type: 'growbars'}>; T: Th; t: number; h: number}> = ({m, T, t, h}) => {
  const all = [...(m.base ? [{...m.base, c: 'ink' as const, at: m.base.at ?? 0.2, base: true}] : []), ...m.bars.map((b, i) => ({...b, base: false, at: b.at ?? 0.6 + i * 1.2}))];
  const mx = m.max ?? Math.max(...all.map(b => b.value)) * 1.08; const d = m.dur ?? 1.3; const bw = Math.floor((W - 16 - (all.length - 1) * 30) / all.length);
  const H = h - 330; const suf = m.suffix ?? '%';
  return <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', width: W - 16, gap: 18}}>
    {m.label && <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 48, color: T.sub, opacity: cl(t, 0, 0.4)}}>{m.label}</div>}
    <div style={{display: 'flex', gap: 30, alignItems: 'flex-end', height: H + 110, borderBottom: `8px solid ${T.sub}88`}}>
      {all.map((b, i) => { const k = cl(t, b.at, b.at + d); const v = b.value * k; const c = b.base ? T.sub : col(T, (b as any).c ?? 'accent');
        const isHi = m.hi !== undefined && i === m.hi + (m.base ? 1 : 0) && t >= (m.hiAt ?? 99); const pls = isHi ? 1 + 0.04 * Math.sin((t - (m.hiAt ?? 0)) * 6) : 1;
        return <div key={i} style={{width: bw, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'flex-end', height: '100%'}}>
          <div style={{fontFamily: SANS, fontWeight: 900, fontSize: b.base ? 64 : 92, color: c, textShadow: b.base ? 'none' : `0 0 ${isHi ? 50 : 30}px ${c}`, opacity: cl(t, b.at, b.at + 0.2), fontVariantNumeric: 'tabular-nums', transform: `scale(${pls * (0.6 + 0.4 * sp(t, b.at))})`}}>{b.value}{suf}</div>{/* 2026-11-02 REVISE: label shows the exact source value only (no count-up), bar draws to it */}
          <div style={{width: '100%', height: Math.max(6, H * (b.value / mx) * k), borderRadius: '18px 18px 0 0', background: c, opacity: b.base ? 0.55 : 1, boxShadow: b.base ? 'none' : `0 0 ${isHi ? 46 : 24}px ${c}`, marginTop: 10}}/>
        </div>; })}
    </div>
    <div style={{display: 'flex', gap: 30}}>
      {all.map((b, i) => <div key={i} style={{width: bw, textAlign: 'center', fontFamily: SANS, fontWeight: 800, fontSize: 44, lineHeight: 1.1, color: b.base ? T.sub : T.ink, opacity: cl(t, b.at, b.at + 0.3)}}>{b.name}
        {(b as any).skill && <div style={{marginTop: 8, fontFamily: MONO, fontWeight: 700, fontSize: 32, color: T.accent2}}>{(b as any).skill}</div>}</div>)}
    </div>
  </div>;
};

export const MotionView: React.FC<{m: Motion; T: Th; t: number; h: number}> = ({m, T, t, h}) => {
  switch (m.type) {
    case 'springwords': return <SpringWords m={m} T={T} t={t}/>;
    case 'drawgraph': return <DrawGraph m={m} T={T} t={t} h={h}/>;
    case 'typing': return <TypingTerminal m={m} T={(T as any).code ? {...T, ...(T as any).code} : T} t={t}/>; // 2026-11-04: optional theme.code = dark code card on light themes
    case 'dotwave': return <DotWave m={m} T={T} t={t} h={h}/>;
    case 'counter': return <RollingCounter m={m} T={T} t={t}/>;
    case 'shine': return <ShineText m={m} T={T} t={t}/>;
    case 'sphere': return <DotSphere m={m} T={T} t={t} h={h}/>;
    case 'stack': return <Stack m={m} T={T} t={t} h={h}/>;
    case 'queue': return <Queue m={m} T={T} t={t} h={h}/>;
    case 'tree': return <Tree m={m} T={T} t={t} h={h}/>;
    case 'cache': return <Cache m={m} T={T} t={t} h={h}/>;
    case 'ramfill': return <RamFill m={m} T={T} t={t}/>;
    case 'race': return <Race m={m} T={T} t={t}/>;
    case 'cores': return <Cores m={m} T={T} t={t}/>;
    case 'shelf': return <Shelf m={m} T={T} t={t}/>;
    case 'growbars': return <GrowBars m={m} T={T} t={t} h={h}/>;
  }
  return null;
};

// 8. SliceZoom: entrance transition for ANY block/motion (`tr: 'slice' | 'zoom'`), ~0.25s. Use sparingly (<=2 per Reel).
export const trStyle = (tr: 'slice' | 'zoom' | undefined, tt: number): React.CSSProperties => {
  if (tr === 'zoom') { const z = cl(tt, 0, 0.22); return {transform: `scale(${1.3 - 0.3 * z})`, filter: `blur(${(1 - z) * 10}px)`}; }
  if (tr === 'slice') { const k = cl(tt, 0, 0.25) * 260; return {clipPath: `polygon(-60% 0%, ${k - 60}% 0%, ${k - 160}% 100%, -160% 100%)`}; }
  return {};
};
