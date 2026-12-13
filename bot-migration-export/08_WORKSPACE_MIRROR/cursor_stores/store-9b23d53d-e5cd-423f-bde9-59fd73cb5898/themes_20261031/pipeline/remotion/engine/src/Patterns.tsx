// PRESENTATION PATTERNS (Waqas via tech expert, 2026-10-31 02:47 PKT). Reusable spec node types, drawn in SCREEN space
// inside the SAFE box with a STATIC camera: elements pop / slide / grow in place, never pan. Font, 60fps ease-out unchanged.
// Use 2-4 kinds per Reel; arrow flow (spec.arrows) at most once. Make visuals big: each block fills its box.
import React from 'react';
import {AbsoluteFill, useCurrentFrame, interpolate, Easing} from 'remotion';
import * as L from 'lucide-react';

export const SAFE = {x0: 40, y0: 285, x1: 940, y1: 1635};
const ease = Easing.bezier(0.22, 1, 0.36, 1);
const pr = (t: number, s: number, d = 0.5) => interpolate(t, [s, s + d], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
const pop = (p: number) => `scale(${0.85 + 0.15 * p}) translateY(${(1 - p) * 30}px)`;
type Th = {bg: string; bgBase?: string; id?: string; card: string; ink: string; sub: string; accent: string; accent2: string; shadow: string; bad: string; bgGrid?: string};
const Ico: React.FC<{n?: string; c: string; s?: number}> = ({n, c, s = 60}) => { const C = n ? (L as any)[n] : null; return C ? <C size={s} color={c} strokeWidth={2.2}/> : null; };
const MONO = "'JetBrains Mono','DejaVu Sans Mono',monospace";

export type Block = {at: number; off?: number; top?: number; height?: number} & (
  | {type: 'strike'; wrong: string; right: string; icon?: string; swapAt?: number; note?: string}
  | {type: 'bignum'; value: number; unit: string; from?: number; decimals?: number; prefix?: string; suffix?: string; countDur?: number}
  | {type: 'dots'; count: number; cols?: number; hi?: number; label?: string; hiLabel?: string}
  | {type: 'equation'; a: string; b: string; result: string; aIcon?: string; bIcon?: string; rIcon?: string; revealAt?: number}
  | {type: 'checklist'; items: string[]; counterLabel?: string; step?: number}
  | {type: 'table'; cols: string[]; rows: string[][]; key: number; keyAt?: number}
  | {type: 'rail'; items: {title: string; sub?: string; icon?: string}[]; step?: number}
  | {type: 'code'; title?: string; bad: string[]; good: string[]; key: number; swapAt: number}
);
export const PATTERN_TYPES = ['strike', 'bignum', 'dots', 'equation', 'checklist', 'table', 'rail', 'code'];

const Card: React.FC<{T: Th; style?: React.CSSProperties; children: React.ReactNode}> = ({T, style, children}) =>
  <div style={{background: T.card, borderRadius: 18, boxShadow: T.shadow, boxSizing: 'border-box', ...style}}>{children}</div>;

const BlockView: React.FC<{b: Block; T: Th; t: number}> = ({b, T, t}) => {
  const tt = t - b.at; const W = SAFE.x1 - SAFE.x0;
  switch (b.type) {
    case 'strike': { const sw = b.swapAt ?? 1.0; const p = pr(tt, 0); const line = pr(tt, sw * 0.45, 0.35); const r = pr(tt, sw);
      return <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 50}}>
        <Card T={T} style={{padding: '40px 60px', display: 'flex', alignItems: 'center', gap: 30, opacity: p * (1 - 0.2 * r), transform: pop(p) + ` scale(${1 - 0.08 * r})`, position: 'relative'}}>
          {b.icon && <Ico n={b.icon} c={T.bad} s={96}/>}
          <div style={{fontSize: 84, fontWeight: 800, color: T.ink, textDecorationColor: T.bad}}>{b.wrong}</div>
          <div style={{position: 'absolute', left: 30, top: '50%', height: 12, borderRadius: 6, background: T.bad, width: `calc(${line * 100}% - 60px)`, transform: 'rotate(-4deg)'}}/>
          <div style={{position: 'absolute', right: -24, top: -24, width: 64, height: 64, borderRadius: 32, background: T.bad, opacity: line, display: 'flex', alignItems: 'center', justifyContent: 'center'}}><Ico n="X" c="#fff" s={40}/></div>
        </Card>
        <Card T={T} style={{padding: '44px 64px', display: 'flex', alignItems: 'center', gap: 30, opacity: r, transform: pop(r), outline: `5px solid ${T.accent2}`}}>
          <Ico n="Check" c={T.accent2} s={96}/><div style={{fontSize: 92, fontWeight: 800, color: T.ink}}>{b.right}</div>
        </Card>
        {b.note && <div style={{fontSize: 40, color: T.sub, fontWeight: 600, opacity: pr(tt, sw + 0.3)}}>{b.note}</div>}
      </div>; }
    case 'bignum': { const d = b.countDur ?? 1.2; const v = interpolate(tt, [0.1, 0.1 + d], [b.from ?? 0, b.value], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease}); const p = pr(tt, 0);
      return <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', opacity: p, transform: pop(p)}}>
        <div style={{fontFamily: MONO, fontSize: 280, fontWeight: 800, color: T.accent, letterSpacing: -10, lineHeight: 1}}>{b.prefix ?? ''}{v.toLocaleString('en-US', {minimumFractionDigits: b.decimals ?? 0, maximumFractionDigits: b.decimals ?? 0})}{b.suffix ?? ''}</div>
        <div style={{marginTop: 20, fontFamily: MONO, fontSize: 46, fontWeight: 700, color: T.sub, letterSpacing: 6, textTransform: 'uppercase'}}>{b.unit}</div>
      </div>; }
    case 'dots': { const cols = b.cols ?? 10; const gap = 14; const s = Math.min(70, (W - 80 - gap * (cols - 1)) / cols); const per = Math.min(0.03, 1.2 / b.count);
      const shown = b.count; const hiP = pr(tt, 0.4 + b.count * per);
      return <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 36}}>
        <div style={{display: 'grid', gridTemplateColumns: `repeat(${cols}, ${s}px)`, gap}}>
          {Array.from({length: shown}).map((_, i) => { const p = pr(tt, i * per, 0.3); const hi = i < (b.hi ?? 0); return <div key={i} style={{width: s, height: s, borderRadius: s / 2, background: hi ? interpolate(hiP, [0, 1], [0, 1]) > 0.5 ? T.accent : T.sub + '55' : T.sub + '55', transform: `scale(${p})`}}/>; })}
        </div>
        <div style={{fontSize: 48, fontWeight: 700, color: T.ink, opacity: hiP}}>{b.hi !== undefined && <span style={{fontFamily: MONO, color: T.accent, fontSize: 64}}>{b.hi}</span>} {b.hiLabel ?? b.label}</div>
      </div>; }
    case 'equation': { const ra = b.revealAt ?? 1.6; const tile = (txt: string, ic: string | undefined, c: string, s: number, q = false) => {
        const p = pr(tt, s); return <Card T={T} style={{width: W - 160, padding: '30px 40px', display: 'flex', alignItems: 'center', gap: 28, opacity: p, transform: pop(p), outline: q ? `4px dashed ${c}` : undefined}}>
          {ic && <div style={{width: 110, height: 110, borderRadius: 16, background: c, display: 'flex', alignItems: 'center', justifyContent: 'center'}}><Ico n={ic} c="#fff" s={70}/></div>}
          <div style={{fontSize: 64, fontWeight: 800, color: q ? c : T.ink, fontFamily: q ? MONO : undefined}}>{txt}</div></Card>; };
      const op = (s: string, at: number) => <div style={{fontSize: 90, fontWeight: 900, color: T.sub, opacity: pr(tt, at), lineHeight: 1}}>{s}</div>;
      return <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 22}}>
        {tile(b.a, b.aIcon, T.accent, 0)}{op('+', 0.3)}{tt < ra ? tile('?', 'HelpCircle', T.bad, 0.5, true) : tile(b.b, b.bIcon, T.accent2, ra)}{op('=', 0.8)}{tile(b.result, b.rIcon, T.ink, 1.0)}
      </div>; }
    case 'checklist': { const st = b.step ?? 0.6; const n = Math.min(b.items.length, Math.max(0, Math.floor((tt - 0.4) / st) + 1)); const p = pr(tt, 0);
      return <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 34, opacity: p}}>
        <div style={{display: 'flex', alignItems: 'baseline', gap: 20}}><div style={{fontFamily: MONO, fontSize: 200, fontWeight: 800, color: T.accent, lineHeight: 1, transform: `scale(${1 + 0.08 * (1 - pr(tt, 0.4 + (n - 1) * st, 0.25))})`}}>{n}</div><div style={{fontFamily: MONO, fontSize: 44, color: T.sub, fontWeight: 700, letterSpacing: 4}}>/ {b.items.length} {b.counterLabel ?? ''}</div></div>
        <Card T={T} style={{width: W - 80, padding: '24px 40px'}}>
          {b.items.map((it, i) => { const q = pr(tt, 0.4 + i * st, 0.3); const on = i < n; return <div key={i} style={{display: 'flex', alignItems: 'center', gap: 26, padding: '16px 0', opacity: 0.35 + 0.65 * q}}>
            <div style={{width: 64, height: 64, borderRadius: 14, background: on ? T.accent2 : 'transparent', border: `4px solid ${on ? T.accent2 : T.sub + '66'}`, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${0.8 + 0.2 * q})`}}>{on && <Ico n="Check" c="#fff" s={44}/>}</div>
            <div style={{fontSize: 52, fontWeight: 700, color: T.ink}}>{it}</div></div>; })}
        </Card></div>; }
    case 'table': { const kp = pr(tt, b.keyAt ?? 1.0); const cw = (W - 40) / b.cols.length;
      return <Card T={T} style={{width: W - 40, overflow: 'hidden', position: 'relative'}}>
        <div style={{position: 'absolute', left: cw * b.key, top: 0, width: cw, height: '100%', background: T.accent + '22', outline: `4px solid ${T.accent}`, outlineOffset: -4, opacity: kp, borderRadius: 12}}/>
        {[b.cols, ...b.rows].map((r, ri) => { const p = pr(tt, ri * 0.15, 0.35); return <div key={ri} style={{display: 'flex', borderBottom: ri < b.rows.length ? `2px solid ${T.sub}22` : undefined, background: ri === 0 ? T.sub + '14' : undefined, opacity: p, transform: `translateY(${(1 - p) * 20}px)`}}>
          {r.map((c, ci) => <div key={ci} style={{width: cw, padding: '26px 20px', boxSizing: 'border-box', fontSize: ri === 0 ? 34 : 40, fontWeight: ri === 0 || ci === b.key ? 800 : 500, color: ri === 0 ? T.sub : ci === b.key ? T.accent : T.ink, fontFamily: ri === 0 ? MONO : undefined, textTransform: ri === 0 ? 'uppercase' : undefined, position: 'relative'}}>{c}</div>)}
        </div>; })}
      </Card>; }
    case 'rail': { const st = b.step ?? 0.5;
      return <div style={{position: 'relative', width: W - 40, display: 'flex', flexDirection: 'column', gap: 28}}>
        <div style={{position: 'absolute', left: 44, top: 20, bottom: 20, width: 8, borderRadius: 4, background: T.sub + '33'}}/>
        <div style={{position: 'absolute', left: 44, top: 20, width: 8, borderRadius: 4, background: T.accent, height: `${pr(tt, 0, st * b.items.length) * 100}%`, maxHeight: 'calc(100% - 40px)'}}/>
        {b.items.map((it, i) => { const p = pr(tt, 0.2 + i * st, 0.5); return <div key={i} style={{display: 'flex', alignItems: 'center', gap: 30}}>
          <div style={{width: 96, height: 96, borderRadius: 48, background: p > 0.3 ? T.accent : T.card, color: '#fff', fontFamily: MONO, fontSize: 48, fontWeight: 800, display: 'flex', alignItems: 'center', justifyContent: 'center', zIndex: 1, boxShadow: T.shadow, transform: `scale(${0.7 + 0.3 * p})`}}>{i + 1}</div>
          <Card T={T} style={{flex: 1, padding: '28px 34px', display: 'flex', alignItems: 'center', gap: 26, opacity: p, transform: `translateX(${(1 - p) * 220}px)`}}>
            {it.icon && <div style={{width: 96, height: 96, borderRadius: 16, background: T.accent2, display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0}}><Ico n={it.icon} c="#fff" s={60}/></div>}
            <div><div style={{fontSize: 50, fontWeight: 800, color: T.ink}}>{it.title}</div>{it.sub && <div style={{fontSize: 34, color: T.sub, fontWeight: 500, marginTop: 6}}>{it.sub}</div>}</div>
          </Card></div>; })}
      </div>; }
    case 'code': { const sw = pr(tt, b.swapAt, 0.45); const good = tt >= b.swapAt + 0.22; const lines = good ? b.good : b.bad; const c = good ? T.accent2 : T.bad; const p = pr(tt, 0);
      const flip = Math.abs(Math.cos(sw * Math.PI)); const mx = Math.max(...b.bad.concat(b.good).map(l => l.length)) + 3; const fs = Math.min(44, Math.floor((W - 40 - 80) / (mx * 0.66)));
      return <Card T={T} style={{width: W - 40, overflow: 'hidden', opacity: p, transform: pop(p) + ` scaleY(${0.15 + 0.85 * flip})`}}>
        <div style={{height: 70, display: 'flex', alignItems: 'center', gap: 12, padding: '0 26px', background: T.sub + '14'}}>
          {['#F87171', '#FBBF24', '#34D399'].map(k => <div key={k} style={{width: 18, height: 18, borderRadius: 9, background: k}}/>)}
          <div style={{marginLeft: 14, fontSize: 30, fontWeight: 600, color: T.sub, fontFamily: MONO}}>{b.title ?? 'app.js'}</div>
          <div style={{marginLeft: 'auto', fontSize: 30, fontWeight: 800, color: '#fff', background: c, borderRadius: 10, padding: '6px 16px'}}>{good ? 'GOOD' : 'BAD'}</div>
        </div>
        <div style={{padding: '24px 0', fontFamily: MONO, fontSize: fs, lineHeight: (b as any).lh ?? 1.55}}>
          {lines.slice(0, 8).map((l, i) => <div key={i} style={{padding: '2px 30px', whiteSpace: 'pre', color: i === b.key ? T.ink : T.sub, fontWeight: i === b.key ? 800 : 500, background: i === b.key ? c + '26' : undefined, borderLeft: `8px solid ${i === b.key ? c : 'transparent'}`}}><span style={{opacity: 0.4, marginRight: 24}}>{i + 1}</span>{l}</div>)}
        </div></Card>; }
  }
  return null;
};

// Renders active blocks (at <= t < off) centred in their region of the SAFE box. Default region = below the top caption.
export const Blocks: React.FC<{blocks: Block[]; T: Th; t: number}> = ({blocks, T, t}) => <>
  {blocks.map((b, i) => { if (t < b.at || t >= (b.off ?? 1e9) + 0.3) return null; const out = 1 - pr(t, b.off ?? 1e9, 0.3);
    const top = b.top ?? SAFE.y0 + 230, h = b.height ?? SAFE.y1 - 40 - top;
    return <div key={i} style={{position: 'absolute', left: SAFE.x0, top, width: SAFE.x1 - SAFE.x0, height: h, display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: out}}><BlockView b={b} T={T} t={t}/></div>; })}
</>;

// One top caption, 4-7 words, 1-2 accent keywords: "Where is the *C drive*?" (asterisks mark accent words)
export const TopCaption: React.FC<{text: string; T: Th; t: number; at: number}> = ({text, T, t, at}) => { const p = pr(t, at, 0.4);
  return <div style={{position: 'absolute', left: SAFE.x0 + 20, width: SAFE.x1 - SAFE.x0 - 40, top: SAFE.y0 + 30, textAlign: 'center', fontSize: 66, fontWeight: 800, letterSpacing: -1.5, lineHeight: 1.12, color: T.ink, opacity: at === 0 ? 1 : p, transform: `translateY(${(1 - (at === 0 ? 1 : p)) * 20}px)`}}>
    {text.split(/(\*[^*]+\*)/).map((s, i) => s.startsWith('*') ? <span key={i} style={{color: T.accent}}>{s.slice(1, -1)}</span> : <span key={i}>{s}</span>)}</div>; };

// Static-camera Reel body for pattern-led Reels / scratch tests: captions[] = [t, text], blocks[] = patterns.
export type PatternSpec = {theme: Th; dur: number; captions: [number, string][]; blocks: Block[]};
export const PatternReel: React.FC<PatternSpec> = (S) => { const t = useCurrentFrame() / 60; const T = S.theme;
  const ci = Math.max(0, S.captions.filter(c => c[0] <= t).length - 1);
  return <AbsoluteFill style={{background: T.bg, fontFamily: 'Inter, sans-serif', overflow: 'hidden'}}>
    <AbsoluteFill style={{backgroundImage: `radial-gradient(${T.bgGrid ?? 'rgba(128,128,128,0.08)'} 2.2px, transparent 2.2px)`, backgroundSize: '44px 44px'}}/>
    {S.captions.length > 0 && <TopCaption key={ci} text={S.captions[ci][1]} T={T} t={t} at={S.captions[ci][0]}/>}
    <Blocks blocks={S.blocks} T={T} t={t}/>
  </AbsoluteFill>; };
