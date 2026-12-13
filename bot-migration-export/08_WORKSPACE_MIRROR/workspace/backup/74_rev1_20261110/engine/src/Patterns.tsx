// PRESENTATION PATTERNS (Waqas via tech expert, 2026-10-31 02:47 PKT). Reusable spec node types, drawn in SCREEN space
// inside the SAFE box with a STATIC camera: elements pop / slide / grow in place, never pan. Font, 60fps ease-out unchanged.
// Use 2-4 kinds per Reel; arrow flow (spec.arrows) at most once. Make visuals big: each block fills its box.
import React from 'react';
import {AbsoluteFill, useCurrentFrame, interpolate, Easing} from 'remotion';
import * as L from 'lucide-react';
import {Motion, MotionView, MOTION_TYPES, trStyle} from './Motions';
import {TermFullView, QuizView, FORMAT_TYPES, TermFullBlock, QuizBlock} from './Formats';

export const SAFE = {x0: 40, y0: 285, x1: 940, y1: 1635};
const ease = Easing.bezier(0.22, 1, 0.36, 1);
const pr = (t: number, s: number, d = 0.5) => interpolate(t, [s, s + d], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
const pop = (p: number) => `scale(${0.85 + 0.15 * p}) translateY(${(1 - p) * 30}px)`;
type Th = {bg: string; bgBase?: string; id?: string; card: string; ink: string; sub: string; accent: string; accent2: string; shadow: string; bad: string; bgGrid?: string};
const Ico: React.FC<{n?: string; c: string; s?: number}> = ({n, c, s = 60}) => { const C = n ? (L as any)[n] : null; return C ? <C size={s} color={c} strokeWidth={2.2}/> : null; };
const MONO = "'JetBrains Mono','DejaVu Sans Mono',monospace";

export type Block = {at: number; off?: number; top?: number; height?: number} & (
  | {type: 'strike'; wrong: string; right: string; icon?: string; swapAt?: number; note?: string; tpl?: 'card' | 'stamp'; ask?: string; lineAt?: number; noteAt?: number}
  | {type: 'bignum'; value: number; unit: string; from?: number; decimals?: number; prefix?: string; suffix?: string; countDur?: number; bits?: number; fixed?: number[]; big?: boolean; plain?: boolean}
  | {type: 'dots'; count: number; cols?: number; hi?: number; label?: string; hiLabel?: string}
  | {type: 'equation'; a: string; b: string; result: string; aIcon?: string; bIcon?: string; rIcon?: string; revealAt?: number; bigR?: boolean; pulse?: number}
  | {type: 'checklist'; items: string[]; counterLabel?: string; step?: number; start?: number}
  | {type: 'table'; cols: string[]; rows: string[][]; key: number; keyAt?: number; rowAt?: number[]; key2?: number; key2At?: number; hlRows?: [number, number][]}
  | {type: 'rail'; items: {title: string; sub?: string; icon?: string}[]; step?: number; big?: boolean}
  | {type: 'code'; title?: string; bad: string[]; good: string[]; key: number; swapAt: number; hlAt?: number; badOut?: string; goodOut?: string}
  | TermFullBlock
  | QuizBlock
) & {tr?: 'slice' | 'zoom'};
export const PATTERN_TYPES = ['strike', 'bignum', 'dots', 'equation', 'checklist', 'table', 'rail', 'code', ...FORMAT_TYPES];

const Card: React.FC<{T: Th; style?: React.CSSProperties; children: React.ReactNode}> = ({T, style, children}) =>
  <div style={{background: T.card, borderRadius: 18, boxShadow: T.shadow, boxSizing: 'border-box', ...style}}>{children}</div>;

const BlockView: React.FC<{b: Block; T: Th; t: number}> = ({b, T, t}) => {
  const tt = t - b.at; const W = SAFE.x1 - SAFE.x0;
  switch (b.type) {
    case 'strike': { const sw = b.swapAt ?? 1.0; const p = pr(tt, 0); const line = pr(tt, b.lineAt ?? sw * 0.45, 0.35); /* 2026-11-02: lineAt = strike already drawn at frame 0 */ const r = pr(tt, sw);
      // 2026-11-01 PKT: hook template B ('stamp') - question line, bare struck myth + rotated MYTH stamp, answer pill
      if (b.tpl === 'stamp') return <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 46, width: W - 16}}>
        {b.ask && <div style={{fontSize: 64, fontWeight: 800, color: T.accent, opacity: p, marginBottom: 70}}>{b.ask}</div>}{/* 2026-11-02: room for the MYTH stamp */}
        <div style={{position: 'relative', padding: '10px 20px', opacity: p * (1 - 0.35 * r), display: 'flex', alignItems: 'center', gap: 24}}>
          {b.icon && <Ico n={b.icon} c={T.bad} s={110}/>}
          <div style={{fontSize: 96, fontWeight: 900, color: T.ink, lineHeight: 1.05, textAlign: 'center'}}>{b.wrong}</div>
          <div style={{position: 'absolute', left: 0, top: '52%', height: 14, borderRadius: 7, background: T.bad, width: `${line * 100}%`}}/>
          <div style={{position: 'absolute', right: -10, top: -70, padding: '8px 26px', border: `7px solid ${T.bad}`, borderRadius: 14, color: T.bad, fontSize: 54, fontWeight: 900, letterSpacing: 6, transform: `rotate(12deg) scale(${1.6 - 0.6 * line})`, opacity: line}}>MYTH</div>
        </div>
        <div style={{padding: '34px 60px', borderRadius: 999, background: T.accent2, color: '#fff', fontSize: 84, fontWeight: 900, opacity: r, transform: pop(r), boxShadow: `0 0 60px ${T.accent2}88`}}>{b.right}</div>
        {b.note && <div style={{fontSize: 42, color: T.sub, fontWeight: 600, opacity: pr(tt, b.noteAt ?? sw + 0.3)}}>{b.note}</div>}
      </div>;
      return <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 50}}>
        <Card T={T} style={{width: W - 16, padding: '40px 50px', display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 30, opacity: p * (1 - 0.2 * r), transform: pop(p) + ` scale(${1 - 0.08 * r})`, position: 'relative'}}>
          {b.icon && <div style={{width: 128, height: 128, borderRadius: 24, background: T.bad + '22', border: `4px solid ${T.bad}66`, boxSizing: 'border-box', display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0}}><Ico n={b.icon} c={T.bad} s={76}/></div>}
          {/* 2026-11-02 REVISE: icon in a clean badge, strike line drawn straight across the TEXT only (no scribble over the icon) */}
          <div style={{position: 'relative'}}><div style={{fontSize: 84, fontWeight: 800, color: T.ink, lineHeight: 1.1}}>{b.wrong}</div>
            <div style={{position: 'absolute', left: -8, top: '50%', marginTop: -6, height: 12, borderRadius: 6, background: T.bad, width: `calc(${line * 100}% + 16px)`}}/></div>
          <div style={{position: 'absolute', right: -24, top: -24, width: 64, height: 64, borderRadius: 32, background: T.bad, opacity: line, display: 'flex', alignItems: 'center', justifyContent: 'center'}}><Ico n="X" c="#fff" s={40}/></div>
        </Card>
        <Card T={T} style={{width: W - 16, padding: '44px 50px', display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 30, opacity: r, transform: pop(r), outline: `5px solid ${T.accent2}`}}>
          <Ico n="Check" c={T.accent2} s={96}/><div style={{fontSize: 92, fontWeight: 800, color: T.ink}}>{b.right}</div>
        </Card>
        {b.note && <div style={{fontSize: 40, color: T.sub, fontWeight: 600, opacity: pr(tt, b.noteAt ?? sw + 0.3)}}>{b.note}</div>}
      </div>; }
    case 'bignum': { const d = b.countDur ?? 1.2; const v = interpolate(tt, [0.1, 0.1 + d], [b.from ?? 0, b.value], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease}); const p = pr(tt, 0);
      if (b.big) { const N = b.bits ?? 128; const fx = new Set(b.fixed ?? []); const cols = 16; const cw = (W - 16 - (cols - 1) * 8) / cols; let r = 0; const order = Array.from({length: N}, (_, i) => (i * 37) % N); const rank: number[] = []; order.forEach((q, k) => { rank[q] = k; });
        /* 2026-11-01 REVISE: full-width random-bits visual - huge number + 128-cell bit strip (random cells light as the count runs, fixed version/variant cells in grey) */
        return <div style={{width: W - 16, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 18, opacity: p, transform: pop(p)}}>
          <div style={{display: 'flex', alignItems: 'baseline', gap: 26}}><div style={{fontFamily: "'Inter',sans-serif", fontSize: 250, fontWeight: 900, color: T.accent, letterSpacing: -8, lineHeight: 1, textShadow: `0 0 50px ${T.accent}88`, fontVariantNumeric: 'tabular-nums'}}>{Math.round(v)}</div></div>
          <div style={{fontSize: 72, fontWeight: 900, color: T.ink, lineHeight: 1.05, textAlign: 'center'}}>{b.unit}</div>
          <div style={{display: 'grid', gridTemplateColumns: `repeat(${cols}, ${cw}px)`, gap: 8, marginTop: 18}}>{Array.from({length: N}, (_, i) => { const f = fx.has(i); const on = !f && rank[i] / N < (v - (b.from ?? 0)) / Math.max(1, b.value - (b.from ?? 0)); if (!f) r++;
            return <div key={i} style={{height: cw * 0.72, borderRadius: 6, background: f ? T.sub + '66' : on ? (i % 3 ? T.accent : T.accent2) : T.sub + '1F', fontFamily: MONO, fontSize: cw * 0.55, fontWeight: 800, color: '#111', display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{f ? '' : on ? ((Math.imul(i + 11, 2654435761) >>> 13) & 1) : ''}</div>; })}</div>
          <div style={{fontSize: 46, fontWeight: 700, color: T.sub, opacity: pr(tt, 0.4 + d)}}>{N - fx.size} random + {fx.size} fixed (version, variant) = {N} bits</div>
        </div>; }
      return <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', opacity: p, transform: pop(p)}}>
        <div style={{fontFamily: MONO, fontSize: 280, fontWeight: 800, color: T.accent, letterSpacing: -10, lineHeight: 1}}>{b.prefix ?? ''}{b.plain ? String(Math.round(v)) : v.toLocaleString('en-US', {minimumFractionDigits: b.decimals ?? 0, maximumFractionDigits: b.decimals ?? 0})}{b.suffix ?? ''}</div>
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
        const p = pr(tt, s); return <Card T={T} style={{width: W - 16, padding: '30px 40px', display: 'flex', alignItems: 'center', gap: 28, opacity: p, transform: pop(p), outline: q ? `4px dashed ${c}` : undefined}}>
          {ic && <div style={{width: 110, height: 110, borderRadius: 16, background: c, display: 'flex', alignItems: 'center', justifyContent: 'center'}}><Ico n={ic} c="#fff" s={70}/></div>}
          <div style={{fontSize: 64, fontWeight: 800, color: q ? c : T.ink, fontFamily: q ? MONO : undefined}}>{txt}</div></Card>; };
      const op = (s: string, at: number) => <div style={{fontSize: 90, fontWeight: 900, color: T.sub, opacity: pr(tt, at), lineHeight: 1}}>{s}</div>;
      return <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 22}}>
        {tile(b.a, b.aIcon, T.accent, 0)}{op('+', 0.3)}{tt < ra ? tile('?', 'HelpCircle', T.bad, 0.5, true) : tile(b.b, b.bIcon, T.accent2, ra)}{op('=', 0.8)}{b.bigR ? (() => { const p = pr(tt, 1.0); const pu = b.pulse && tt > ra + 0.6 ? 0.5 - 0.5 * Math.cos((tt - ra - 0.6) * Math.PI * 2 / b.pulse) : 0; /* 2026-11-01: big laptop result card, pulses */ return <Card T={T} style={{width: W - 16, padding: '34px 40px', display: 'flex', alignItems: 'center', gap: 36, opacity: p, transform: pop(p) + ` scale(${1 + 0.05 * pu})`, outline: `5px solid ${T.accent}`, boxShadow: `0 0 ${20 + 50 * pu}px ${T.accent}88`}}><div style={{width: 220, height: 220, borderRadius: 24, background: T.accent, display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0}}><Ico n={b.rIcon ?? 'Laptop'} c="#111" s={170}/></div><div style={{fontSize: 78, fontWeight: 900, color: T.ink}}>{b.result}</div></Card>; })() : tile(b.result, b.rIcon, T.ink, 1.0)}
      </div>; }
    case 'checklist': { const st = b.step ?? 0.6; const s0 = b.start ?? 0.4; /* 2026-11-02: start = first tick cue */ const n = Math.min(b.items.length, Math.max(0, Math.floor((tt - s0) / st) + 1)); const p = pr(tt, 0);
      return <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 34, opacity: p}}>
        <div style={{display: 'flex', alignItems: 'baseline', gap: 20}}><div style={{fontFamily: MONO, fontSize: 200, fontWeight: 800, color: T.accent, lineHeight: 1, transform: `scale(${1 + 0.08 * (1 - pr(tt, s0 + (n - 1) * st, 0.25))})`}}>{n}</div><div style={{fontFamily: MONO, fontSize: 44, color: T.sub, fontWeight: 700, letterSpacing: 4}}>/ {b.items.length} {b.counterLabel ?? ''}</div></div>
        <Card T={T} style={{width: W - 16, padding: '24px 40px'}}>
          {b.items.map((it, i) => { const q = pr(tt, s0 + i * st, 0.3); const on = i < n; return <div key={i} style={{display: 'flex', alignItems: 'center', gap: 26, padding: '16px 0', opacity: 0.35 + 0.65 * q}}>
            <div style={{width: 64, height: 64, borderRadius: 14, background: on ? T.accent2 : 'transparent', border: `4px solid ${on ? T.accent2 : T.sub + '66'}`, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${0.8 + 0.2 * q})`}}>{on && <Ico n="Check" c="#fff" s={44}/>}</div>
            <div style={{fontSize: 52, fontWeight: 700, color: T.ink}}>{it}</div></div>; })}
        </Card></div>; }
    case 'table': { const kp = pr(tt, b.keyAt ?? 1.0); const cw = (W - 16) / b.cols.length;
      return <Card T={T} style={{width: W - 16, overflow: 'hidden', position: 'relative'}}>
        <div style={{position: 'absolute', left: cw * b.key, top: 0, width: cw, height: '100%', background: T.accent + '22', outline: `4px solid ${T.accent}`, outlineOffset: -4, opacity: kp * (b.key2 != null ? 1 - pr(tt, b.key2At ?? 99) : 1), borderRadius: 12}}/>
        {b.key2 != null && <div style={{position: 'absolute', left: cw * b.key2, top: 0, width: cw, height: '100%', background: T.accent2 + '22', outline: `4px solid ${T.accent2}`, outlineOffset: -4, opacity: pr(tt, b.key2At ?? 99), borderRadius: 12}}/>} {/* 2026-11-01: optional 2nd highlight step */}
        {[b.cols, ...b.rows].map((r, ri) => { const hr = (b.hlRows ?? []).filter(h => tt >= h[1]).pop(); const hon = hr && hr[0] === ri ? pr(tt, hr[1], 0.3) : 0; const p = pr(tt, ri > 0 && b.rowAt && b.rowAt[ri - 1] != null ? b.rowAt[ri - 1] : ri * 0.15, 0.35); /* 2026-11-01: rowAt = per-row reveal synced to voice */ return <div key={ri} style={{display: 'flex', borderBottom: ri < b.rows.length ? `2px solid ${T.sub}22` : undefined, background: ri === 0 ? T.sub + '14' : hon > 0 ? T.accent2 + Math.round(0x40 * hon).toString(16).padStart(2, '0') : undefined, boxShadow: hon > 0 ? `inset 8px 0 0 ${T.accent2}` : undefined, opacity: p, transform: `translateY(${(1 - p) * 20}px)`}}>
          {r.map((c, ci) => <div key={ci} style={{width: cw, padding: '26px 20px', boxSizing: 'border-box', fontSize: ri === 0 ? 34 : 40, fontWeight: ri === 0 || ci === b.key ? 800 : 500, color: ri === 0 ? T.sub : ci === b.key ? T.accent : T.ink, fontFamily: ri === 0 ? MONO : undefined, textTransform: ri === 0 ? 'uppercase' : undefined, position: 'relative'}}>{c}</div>)}
        </div>; })}
      </Card>; }
    case 'rail': { const st = b.step ?? 0.5; const B = b.big ? 1.4 : 1; /* 2026-11-02: big = summary scaled to full card width */
      return <div style={{position: 'relative', width: W - 16, display: 'flex', flexDirection: 'column', gap: 28}}>
        <div style={{position: 'absolute', left: 44 * B, top: 20, bottom: 20, width: 8, borderRadius: 4, background: T.sub + '33'}}/>
        <div style={{position: 'absolute', left: 44 * B, top: 20, width: 8, borderRadius: 4, background: T.accent, height: `${pr(tt, 0, st * b.items.length) * 100}%`, maxHeight: 'calc(100% - 40px)'}}/>
        {b.items.map((it, i) => { const p = pr(tt, 0.2 + i * st, 0.5); return <div key={i} style={{display: 'flex', alignItems: 'center', gap: 30}}>
          <div style={{width: 96 * B, height: 96 * B, borderRadius: 48 * B, flexShrink: 0, background: p > 0.3 ? T.accent : T.card, color: '#fff', fontFamily: MONO, fontSize: 48 * B, fontWeight: 800, display: 'flex', alignItems: 'center', justifyContent: 'center', zIndex: 1, boxShadow: T.shadow, transform: `scale(${0.7 + 0.3 * p})`}}>{i + 1}</div>
          <Card T={T} style={{flex: 1, padding: `${28 * B}px 34px`, display: 'flex', alignItems: 'center', gap: 26, opacity: p, transform: `translateX(${(1 - p) * 220}px)`}}>
            {it.icon && <div style={{width: 96 * B, height: 96 * B, borderRadius: 16 * B, background: T.accent2, display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0}}><Ico n={it.icon} c="#fff" s={60 * B}/></div>}
            <div><div style={{fontSize: 50 * B, fontWeight: 800, color: T.ink}}>{it.title}</div>{it.sub && <div style={{fontSize: 34 * B, color: T.sub, fontWeight: 500, marginTop: 6}}>{it.sub}</div>}</div>
          </Card></div>; })}
      </div>; }
    case 'code': { if ((T as any).code && !(T as any)._c) { T = {...T, ...(T as any).code, _c: 1} as any; } /* 2026-11-04: dark code card on light themes */ // 2026-10-31 nits: full safe width, code >=48px, two steps (highlight key line, then swap IN PLACE by crossfade; no flip -> no blank frame)
      const hl = pr(tt, b.hlAt ?? Math.max(0.6, b.swapAt - 1.2), 0.4); const sw = pr(tt, b.swapAt, 0.45); const p = pr(tt, 0); const good = sw > 0.5;
      const c = good ? T.accent2 : T.bad; const mx = Math.max(...b.bad.concat(b.good).map(l => l.length)) + 3; const nL = Math.max(b.bad.length, b.good.length); const fs = nL <= 3 ? Math.max(48, Math.min(72, Math.floor((W - 16 - 70) / (mx * 0.6)))) : Math.max(48, Math.min(60, Math.floor((W - 16 - 70) / (mx * 0.6)))); // 2026-10-31 21:50: <=3 lines up to 72px, auto-fit longest line in 884px
      const n = Math.min(8, Math.max(b.bad.length, b.good.length)); const short = n <= 3; const lh = short ? 1.7 : 1.45; // <=3 lines: taller rows + output strip, card fits content (no empty space)
      const row = (l: string, i: number, k: string, op: number, dy: number) => <div key={k + i} style={{position: 'absolute', left: 0, right: 0, top: 22 + i * fs * lh, padding: '0 26px', whiteSpace: 'pre', height: fs * lh, display: 'flex', alignItems: 'center', opacity: op, transform: `translateY(${dy}px)`,
        color: i === b.key ? T.ink : T.sub, fontWeight: i === b.key ? 800 : 500}}><span style={{opacity: 0.4, marginRight: 20, fontSize: fs * 0.7}}>{i + 1}</span>{l}</div>;
      return <Card T={T} style={{width: W - 16, overflow: 'hidden', opacity: p, transform: pop(p)}}>
        <div style={{height: 76, display: 'flex', alignItems: 'center', gap: 12, padding: '0 26px', background: T.sub + '14'}}>
          {['#F87171', '#FBBF24', '#34D399'].map(k => <div key={k} style={{width: 18, height: 18, borderRadius: 9, background: k}}/>)}
          <div style={{marginLeft: 14, fontSize: 32, fontWeight: 600, color: T.sub, fontFamily: MONO}}>{b.title ?? 'app.js'}</div>
          <div style={{marginLeft: 'auto', fontSize: 34, fontWeight: 800, color: '#fff', background: c, borderRadius: 10, padding: '6px 16px', transform: `scale(${1 + 0.12 * Math.sin(sw * Math.PI)})`}}>{good ? 'GOOD' : 'BAD'}</div>
        </div>
        <div style={{position: 'relative', height: n * fs * lh + 44, fontFamily: MONO, fontSize: fs}}>
          <div style={{position: 'absolute', left: 0, top: 22 + b.key * fs * lh, height: fs * lh, width: `${100 * Math.max(hl, sw)}%`, background: c + '30', borderLeft: `10px solid ${c}`, boxSizing: 'border-box'}}/>
          {b.bad.slice(0, 8).map((l, i) => { const same = b.good[i] === l; return row(l, i, 'b', same ? 1 : 1 - sw, same ? 0 : -18 * sw); })}
          {b.good.slice(0, 8).map((l, i) => b.bad[i] === l ? null : row(l, i, 'g', sw, 18 * (1 - sw)))}
        </div>
        {(short || b.badOut || b.goodOut) && <div style={{position: 'relative', height: 130, borderTop: `3px dashed ${T.sub}44`, background: c + '18', fontFamily: MONO, fontSize: 46, fontWeight: 800, opacity: pr(tt, 0.3, 0.4)}}>
          {[[b.badOut ?? '> output: wrong', T.bad, 1 - sw], [b.goodOut ?? '> output: correct', T.accent2, sw]].map(([txt, cc, op], k) =>
            <div key={k} style={{position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', padding: '0 30px', color: cc as string, opacity: op as number, whiteSpace: 'pre'}}>{txt as string}</div>)}
        </div>}</Card>; }
    case 'termfull': return <TermFullView b={b as TermFullBlock} T={T} t={tt}/>;
    case 'quiz': return <QuizView b={b as QuizBlock} T={T} t={tt}/>;
  }
  return null;
};

// Renders active blocks + toolkit motions centred in their region of the SAFE box (clipped to it). Default region = below the top caption.
// 2026-10-31 nit: CROSSFADE - an item stays up until the next item starts (gaps are bridged) and fades out over XF=0.2s (was 0.35s) while the next
// fades in, so there is never a near-blank frame between blocks.
type Item = Block | Motion;
export const XF = 0.2; // crossfade (tech expert 2026-10-31 21:36: 0.35s -> 0.2s, outgoing card no longer ghosts behind the new one)
export const Blocks: React.FC<{blocks: Item[]; T: Th; t: number}> = ({blocks, T, t}) => { const ats = blocks.map(b => b.at).sort((a, b) => a - b);
  return <>{blocks.map((b, i) => { const nxt = ats.find(a => a > b.at); const off = nxt === undefined ? (b.off ?? 1e9) : Math.max(b.off ?? nxt, nxt);
    if (t < b.at || t >= off + XF) return null; const out = 1 - pr(t, off, XF);
    const top = b.top ?? SAFE.y0 + 230, h = b.height ?? SAFE.y1 - 40 - top; const isM = MOTION_TYPES.includes(b.type);
    return <div key={i} style={{position: 'absolute', left: SAFE.x0, top, width: SAFE.x1 - SAFE.x0, height: h, overflow: 'hidden', display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: out, ...trStyle(b.tr, t - b.at)}}>
      {isM ? <MotionView m={b as Motion} T={T} t={t - b.at} h={h}/> : <BlockView b={b as Block} T={T} t={t}/>}</div>; })}</>; };

// One top caption, 4-7 words, 1-2 accent keywords: "Where is the *C drive*?" (asterisks mark accent words)
// 2026-10-31 21:36 PKT (Waqas via tech expert): DYNAMIC - still ONE caption, but its words reveal in sync with the voice (words[] =
// faster-whisper times from build.py); each word springs in when spoken, *key terms* flash/glow into the theme accent. Layout is fixed
// (unrevealed words hold their space, no reflow). Caption at t=0 (frame-0 hook) is fully shown at frame 0; its key terms light up when spoken.
const nrm = (x: string) => x.toLowerCase().replace(/[^a-z0-9]/g, '');
export const captionTimes = (text: string, at: number, until: number, words?: [number, number, string][]) => {
  const cw = text.replace(/\*/g, '').split(/\s+/).filter(Boolean); const W = (words ?? []).filter(w => w[0] >= at - 0.25 && w[0] < until);
  const tm: (number | null)[] = cw.map(() => null); let j = 0;
  cw.forEach((w, i) => { const k = W.findIndex((x, q) => q >= j && nrm(x[2]) === nrm(w)); if (k >= 0) { tm[i] = W[k][0]; j = k + 1; } });
  const span = Math.max(0.6, Math.min(2.2, (W.length ? W[Math.min(W.length - 1, cw.length)][0] : at + 1.5) - at));
  return cw.map((_, i) => { if (tm[i] !== null) return tm[i]!; const p = tm.slice(0, i).reverse().find(x => x !== null); const n = tm.slice(i + 1).find(x => x !== null);
    const base = Math.max(at, p ?? at); return Math.max(base, Math.min(n ?? at + span, base + span / cw.length)) - 0.02; }).map(x => x).reduce<number[]>((a, x, i) => { a.push(Math.max(Math.min(x, at + 0.15 + i * 0.4), i ? a[i - 1] : at)); return a; }, []);
  // cap: word i is up by at+0.15+0.4*i even if the voice words come in another order / are paraphrased (never an empty caption row)
};
export const TopCaption: React.FC<{text: string; T: Th; t: number; at: number; until?: number; words?: [number, number, string][]}> = ({text, T, t, at, until, words}) => {
  const toks: {parts: {w: string; key: boolean}[]; sp: boolean}[] = []; /* one entry per spoken word; parts keep accent spans */ text.split(/(\*[^*]+\*)/).forEach(s => { const k = s.startsWith('*'); (k ? s.slice(1, -1) : s).split(/(\s+)/).forEach(w => { if (!w) return; if (/^\s+$/.test(w)) { if (toks.length) toks[toks.length - 1].sp = true; return; }
    const L = toks[toks.length - 1]; if (L && !L.sp) L.parts.push({w, key: k}); else toks.push({parts: [{w, key: k}], sp: false}); }); });
  const tm = captionTimes(text, at, until ?? at + 6, words); const f0 = at <= 0;
  return <div style={{position: 'absolute', left: SAFE.x0 + 20, width: SAFE.x1 - SAFE.x0 - 40, top: SAFE.y0 + 50, textAlign: 'center', fontSize: 66, fontWeight: 800, letterSpacing: -1.5, lineHeight: 1.12, color: T.ink, display: 'flex', flexWrap: 'wrap', justifyContent: 'center', columnGap: 18}}>
    {toks.map((o, i) => { const ti = tm[Math.min(i, tm.length - 1)] ?? at; const rv = f0 ? 1 : pr(t, ti - 0.04, 0.28); const lit = pr(t, ti, 0.3); const glow = lit * (1 - pr(t, ti + 0.5, 0.6)); const key = o.parts.some(q => q.key);
      return <span key={i} style={{display: 'inline-block', opacity: rv, transform: `translateY(${(1 - rv) * 22}px) scale(${0.9 + 0.1 * rv + (key ? 0.08 * glow : 0)})`}}>
        {o.parts.map((q, j) => <span key={j} style={{color: q.key && lit > 0.5 ? T.accent : T.ink, textShadow: q.key && glow > 0.01 ? `0 0 ${28 * glow}px ${T.accent}` : 'none'}}>{q.w}</span>)}</span>; })}</div>; };

// Static-camera Reel body for pattern-led Reels / scratch tests: captions[] = [t, text], blocks[] = patterns.
export type PatternSpec = {theme: Th; dur: number; captions: [number, string][]; blocks: Block[]; motions?: Motion[]; words?: [number, number, string][]};
export const PatternReel: React.FC<PatternSpec> = (S) => { const t = useCurrentFrame() / 60; const T = S.theme;
  const ci = Math.max(0, S.captions.filter(c => c[0] <= t).length - 1);
  return <AbsoluteFill style={{background: T.bg, fontFamily: 'Inter, sans-serif', overflow: 'hidden'}}>
    <AbsoluteFill style={{backgroundImage: `radial-gradient(${T.bgGrid ?? 'rgba(128,128,128,0.08)'} 2.2px, transparent 2.2px)`, backgroundSize: '44px 44px'}}/>
    {S.captions.length > 0 && <TopCaption key={ci} text={S.captions[ci][1]} T={T} t={t} at={S.captions[ci][0]} until={S.captions[ci + 1]?.[0]} words={S.words}/>}
    <Blocks blocks={[...S.blocks, ...(S.motions ?? [])]} T={T} t={t}/>
  </AbsoluteFill>; };
