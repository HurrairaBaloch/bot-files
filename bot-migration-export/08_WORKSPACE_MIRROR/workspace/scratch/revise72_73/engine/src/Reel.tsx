// Generic data-driven smooth-style Reel (STYLE_SYSTEM.md v0.1). All content comes from props (spec.json, times already resolved in seconds).
import React from 'react';
import {AbsoluteFill, Audio, Img, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import * as L from 'lucide-react';
import {Blocks, Block, TopCaption} from './Patterns';
import {Motion} from './Motions';
import {pillStyle, solid} from './theme';

const FPS = 60;
// SAFE AREA (Waqas 2026-10-30 14:21 PKT): all content inside the 4:5 feed crop (centre 1080x1350 -> y 285..1635),
// clear of the IG right-side action icons (~140px) -> x 40..940. World is drawn into this box and clipped to it.
export const SAFE = {x0: 40, y0: 285, x1: 940, y1: 1635};
const SW = SAFE.x1 - SAFE.x0, SH = SAFE.y1 - SAFE.y0, SCX = (SAFE.x0 + SAFE.x1) / 2, SCY = (SAFE.y0 + SAFE.y1) / 2;
const K = SW / 1080; // world camera z=1 used to span 1080px; now spans the safe width
export const END_CARD = 1.8; // seconds appended after spec.dur for the logo + SUBSCRIBE end card
// final camera keyframe auto-fits every node (+pad) so the zoom-out map never runs off-screen (spec.fitEnd=false to disable)
export const fitCam = (S: Spec): Spec['cam'] => {
  if (S.fitEnd === false || !S.nodes.length) return S.cam;
  let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
  S.nodes.forEach(n => { const w = n.w ?? 400, h = n.h ?? 200; x0 = Math.min(x0, n.x - w / 2 - 20); x1 = Math.max(x1, n.x + w / 2 + 20); y0 = Math.min(y0, n.y - h / 2 - 20); y1 = Math.max(y1, n.y + h / 2 + 20); });
  S.arrows.forEach(r => { if (r.label && r.lx !== undefined && r.ly !== undefined) { x0 = Math.min(x0, r.lx - 120); x1 = Math.max(x1, r.lx + 120); y0 = Math.min(y0, r.ly - 30); y1 = Math.max(y1, r.ly + 30); } });
  const C = S.cam.map(k => [...k] as [number, number, number, number]); const zmin = Math.min(...C.slice(1).map(k => k[3]));
  const zfit = Math.min((SW - 40) / (x1 - x0), (SH - 360) / (y1 - y0)) / K; // ~190px header + ~170px caption rows reserved
  // every zoom-out keyframe (the widest z, normally the final map) + the last keyframe gets the fitted framing
  C.forEach((L, i) => { if (i > 0 && (L[3] <= zmin + 1e-6 || i === C.length - 1)) { const z = Math.min(L[3], zfit); C[i] = [L[0], (x0 + x1) / 2, (y0 + y1) / 2 - 30 / (z * K), z]; } });
  return C;
};
const ease = Easing.bezier(0.22, 1, 0.36, 1);
const prog = (t: number, s: number, d = 0.6) => interpolate(t, [s, s + d], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
type Th = {bg: string; bgBase?: string; id?: string; kind?: string; bgGrid: string; card: string; ink: string; sub: string; accent: string; accent2: string; line: string; shadow: string; bad: string};
export type Spec = {audio: string; dur: number; theme: Th;
  hook: {big: string[]; icon?: string; win: {title: string; lines: [string, string][]}; out: number; back: number; shake: number};
  titles: [number, string, string][]; cam: [number, number, number, number][];
  nodes: {x: number; y: number; w?: number; h?: number; icon?: string; c: string; label: string; sub?: string; at: number; on?: number; off?: number; badge?: string; fill?: string; solid?: boolean}[];
  arrows: {d: string; len: number; c: string; at: number; label?: string; lx?: number; ly?: number}[];
  nums?: [number, number][]; numsAt?: number; words: [number, number, string][]; fitEnd?: boolean; endCard?: boolean;
  // 2026-10-31 presentation rules: static-camera pattern blocks + one top caption ("Where is the *C drive*?")
  blocks?: Block[]; topCaptions?: [number, string][]; staticCam?: boolean;
  // 2026-10-31 20:00 motion toolkit (Motions.tsx): voice-cued motions share the block timeline/crossfade; pick 2-3 per Reel
  motions?: Motion[]};

const camAt = (C: Spec['cam'], t: number) => {
  // keyframe i = where the camera ARRIVES: move from C[i-1] to C[i] over ~1.1s starting at C[i][0]
  let i = 0; while (i < C.length - 1 && t >= C[i + 1][0]) i++;
  const [, x0, y0, z0] = C[Math.max(0, i - 0)], nxt = C[i + 1];
  const prev = C[Math.max(0, i - 1)]; const [t1, x1, y1, z1] = C[i];
  const p = i === 0 ? 1 : interpolate(t, [t1, t1 + 1.1], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.bezier(0.45, 0, 0.2, 1)});
  const [, px, py, pz] = prev; void nxt; void x0; void y0; void z0;
  return {x: px + (x1 - px) * p, y: py + (y1 - py) * p, z: pz * Math.pow(z1 / pz, p)};
};
const Ico: React.FC<{n?: string; c: string; s?: number}> = ({n, c, s = 60}) => { const C = n ? (L as any)[n] : null; return C ? <C size={s} color={c} strokeWidth={2.2}/> : null; };

export const Reel: React.FC<Spec> = (S) => {
  const T = S.theme; const t = useCurrentFrame() / FPS; const c0 = S.staticCam ? {x: S.cam[0][1], y: S.cam[0][2], z: S.cam[0][3]} : camAt(fitCam(S), Math.min(t, S.dur)); const c = {x: c0.x, y: c0.y, z: c0.z * K};
  const font = `@font-face{font-family:Inter;src:url(${staticFile('Inter.ttf')}) format('truetype');font-weight:100 900;}@font-face{font-family:'JetBrains Mono';src:url(${staticFile('JetBrainsMono.ttf')}) format('truetype');font-weight:100 900;}`;
  const ti = Math.max(0, S.titles.filter(x => x[0] <= t).length - 1); const [ts, a, b] = S.titles[ti]; const tp = ti === 0 ? 1 : prog(t, ts, 0.6);
  // hook card: fully visible at frame 0, out after hook.out, back for the loop at hook.back
  const hk = Math.max(1 - prog(t, S.hook.out, 0.5), prog(t, S.hook.back, 0.6)); const shake = t > S.hook.shake && t < S.hook.shake + 0.5 ? Math.sin((t - S.hook.shake) * 60) * 8 * (1 - (t - S.hook.shake) / 0.5) : 0;
  const W = S.words; const chunks: number[][] = []; let cur: number[] = [];
  W.forEach((w, i) => { cur.push(i); if (cur.length >= 4 || (/[.,?!]$/.test(w[2]) && !(/^\d+,$/.test(w[2]) && /^\d/.test(W[i + 1]?.[2] ?? ''))))  /* 2026-11-01: keep '1, 2, 3' in one chunk */ { chunks.push(cur); cur = []; } }); if (cur.length) chunks.push(cur);
  // 2026-10-31 21:50: key terms = *starred* words of the top captions -> same accent glow in the bottom word captions (row bottom = y 1620 <= 1635)
  const nk = (x: string) => x.toLowerCase().replace(/[^a-z0-9]/g, ''); const KEYS = new Set((S.topCaptions ?? []).flatMap(c => (c[1].match(/\*[^*]+\*/g) ?? []).flatMap(m => m.slice(1, -1).split(/\s+/).map(nk))).filter(Boolean));
  const ch = chunks.find((g, gi) => t >= W[g[0]][0] - 0.05 && (gi === chunks.length - 1 ? t < W[g[g.length - 1]][1] + 0.6 : t < W[chunks[gi + 1][0]][0] - 0.05));
  return (
    <AbsoluteFill style={{background: T.bg, fontFamily: 'Inter', overflow: 'hidden'}}>
      <style>{font}</style>
      <Audio src={staticFile(S.audio)}/>
      <AbsoluteFill style={{backgroundImage: (S as any).formatId === "terminal" ? "none" : `radial-gradient(${T.bgGrid} 2.2px, transparent 2.2px)`, backgroundSize: `${44 * c.z}px ${44 * c.z}px`, backgroundPosition: `${SCX - c.x * c.z}px ${SCY - c.y * c.z}px`}}/>
      <div style={{position: 'absolute', left: SAFE.x0, top: SAFE.y0, width: SW, height: SH, overflow: 'hidden'}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 4000, transformOrigin: '0 0', transform: `translate(${SW / 2 - c.x * c.z}px, ${SH / 2 - c.y * c.z}px) scale(${c.z})`}}>
        {S.arrows.map((r, i) => { const p = prog(t, r.at, 0.9); const done = prog(t, r.at + 0.7, 0.3); return (<React.Fragment key={'a' + i}>
          <svg style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}} width={1} height={1}>
            <defs><marker id={'m' + i} viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M1 1L8 5L1 9" fill="none" stroke={r.c} strokeWidth={2} strokeLinecap="round" strokeLinejoin="round"/></marker></defs>
            <path d={r.d} fill="none" stroke={r.c} strokeWidth={5} strokeLinecap="round" strokeDasharray={r.len} strokeDashoffset={r.len * (1 - p)} markerEnd={done > 0.5 ? `url(#m${i})` : undefined} opacity={p > 0 ? 1 : 0}/>
          </svg>
          {r.label && <div style={{position: 'absolute', left: r.lx, top: r.ly, transform: `translate(-50%,-50%) translateY(${(1 - done) * 14}px)`, opacity: done, background: T.card, borderRadius: 12, boxShadow: T.shadow, padding: '8px 18px', fontSize: 24, fontWeight: 600, color: r.c, whiteSpace: 'nowrap'}}>{r.label}</div>}
        </React.Fragment>); })}
        {S.nodes.map((n, i) => { const w = n.w ?? 400, h = n.h ?? 200; const p = prog(t, n.at, 0.7); const act = n.on !== undefined ? prog(t, n.on, 0.3) * (1 - prog(t, n.off ?? 999, 0.4)) : 0; return (
          <div key={'n' + i} style={{position: 'absolute', left: n.x - w / 2, top: n.y - h / 2, width: w, height: h, background: n.fill ?? T.card, borderRadius: 12, boxShadow: T.shadow, boxSizing: 'border-box',
            opacity: p, transform: `translateY(${(1 - p) * 40}px) scale(${0.96 + 0.04 * p})`, display: 'flex', alignItems: 'center', gap: 22, padding: '0 26px', outline: `${3 * act}px solid ${n.c}`, outlineOffset: 4}}>
            {n.icon && <div style={{width: 104, height: 104, borderRadius: 12, background: n.solid ? n.c : n.c + '1A', display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0, opacity: prog(t, n.at)}}><Ico n={n.icon} c={n.solid ? '#fff' : n.c}/></div>}
            <div style={{minWidth: 0}}>
              <div style={{fontSize: 38, fontWeight: 700, color: T.ink, lineHeight: 1.1, opacity: prog(t, n.at + 0.09), transform: `translateY(${(1 - prog(t, n.at + 0.09)) * 16}px)`}}>{n.label}</div>
              {n.sub && <div style={{fontSize: 25, fontWeight: 500, color: T.sub, marginTop: 8, lineHeight: 1.25, opacity: prog(t, n.at + 0.18), transform: `translateY(${(1 - prog(t, n.at + 0.18)) * 16}px)`}}>{n.sub}</div>}
            </div>
            {n.badge && <div style={{position: 'absolute', right: -14, top: -14, background: n.c, color: '#fff', fontSize: 22, fontWeight: 700, borderRadius: 12, padding: '6px 12px', opacity: prog(t, n.at + 0.3)}}>{n.badge}</div>}
          </div>); })}
        {(S.nums ?? []).map(([x, y], i) => { const p = prog(t, (S.numsAt ?? 999) + i * 0.09, 0.5); return (
          <div key={'u' + i} style={{position: 'absolute', left: x - 30, top: y - 30, width: 60, height: 60, borderRadius: 30, background: T.ink, color: '#fff', fontSize: 30, fontWeight: 700, display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: p, transform: `scale(${0.8 + 0.2 * p})`}}>{i + 1}</div>); })}
      </div>
      </div>
      {/* header (inside safe box) */}
      <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: SAFE.y0 + 190, background: `linear-gradient(${solid(T)} 80%, ${solid(T)}00)`}}/>
      <div style={{position: 'absolute', left: SAFE.x0 + 30, top: SAFE.y0 + 20, maxWidth: SW - 60, fontSize: 58, fontWeight: 800, color: T.ink, letterSpacing: -1.5, opacity: tp * (1 - hk), transform: `translateY(${(1 - tp) * 26}px)`}}>
        {a}<span style={{color: T.accent}}>{b}</span><div style={{height: 6, width: (a || b) ? 90 * tp : 0, background: T.accent, borderRadius: 3, marginTop: 14}}/>
      </div>
      {/* hook (screen space): big pain text + real broken output */}
      {hk > 0.001 && <AbsoluteFill style={{background: T.bg, opacity: hk, display: 'flex', flexDirection: 'column', alignItems: 'center', paddingTop: SAFE.y0 + 30, paddingLeft: SAFE.x0, paddingRight: 1080 - SAFE.x1}}>
        <AbsoluteFill style={{backgroundImage: `radial-gradient(${T.bgGrid} 2.2px, transparent 2.2px)`, backgroundSize: '44px 44px'}}/>
        {S.hook.big.map((l, i) => <div key={i} style={{fontSize: i === 0 ? 92 : 86, fontWeight: 900, letterSpacing: -3, color: i === 0 ? T.ink : T.accent, textAlign: 'center', lineHeight: 1.05, position: 'relative'}}>{l}</div>)}
        <div style={{marginTop: 50, width: SW - 40, background: T.card, borderRadius: 12, boxShadow: T.shadow, overflow: 'hidden', position: 'relative', transform: `translateX(${shake}px)`}}>
          <div style={{height: 60, display: 'flex', alignItems: 'center', gap: 10, padding: '0 22px', borderBottom: `2px solid ${solid(T)}`}}>
            {['#F87171', '#FBBF24', '#34D399'].map(k => <div key={k} style={{width: 15, height: 15, borderRadius: 8, background: k}}/>)}
            <div style={{marginLeft: 14, fontSize: 24, fontWeight: 600, color: T.sub}}>{S.hook.win.title}</div>
          </div>
          <div style={{padding: '26px 32px', fontFamily: 'monospace', fontSize: 34, lineHeight: 1.5}}>
            {S.hook.win.lines.map(([k, s], i) => <div key={i} style={{color: k === 'bad' ? T.bad : k === 'ok' ? T.accent2 : T.ink, fontWeight: k === 'bad' ? 700 : 500, whiteSpace: 'pre-wrap'}}>{s}</div>)}
          </div>
        </div>
        {S.hook.icon && <div style={{marginTop: 50, width: 200, height: 200, borderRadius: 24, background: T.bad + '14', display: 'flex', alignItems: 'center', justifyContent: 'center', position: 'relative', transform: `translateX(${-shake}px)`}}><Ico n={S.hook.icon} c={T.bad} s={124}/></div>}
      </AbsoluteFill>}
      {(S.blocks || S.motions) && t < S.dur && <Blocks blocks={[...(S.blocks ?? []), ...(S.motions ?? [])]} T={T} t={t}/>}
      {S.topCaptions && t < S.dur && (() => { const i = Math.max(0, S.topCaptions!.filter(c => c[0] <= t).length - 1); return <TopCaption key={i} text={S.topCaptions![i][1]} T={T} t={t} at={S.topCaptions![i][0]} until={S.topCaptions![i + 1]?.[0] ?? S.dur} words={S.words}/>; })()}
      {/* captions */}
      {ch && t < S.dur && <div style={{position: 'absolute', left: SAFE.x0 + 10, right: 1080 - SAFE.x1 + 10, bottom: 1920 - SAFE.y1 + 50, display: 'flex'  /* 2026-11-01 REVISE: row bottom y 1585 so pill + 12px slide + 1.08 scale + 28px glow stay <= 1635 */, justifyContent: 'center', flexWrap: 'wrap', gap: 14}}>
        {ch.map(i => { const p = t < W[i][0] ? 0 : prog(t, W[i][0], 0.18); /* 2026-11-03 tech expert REVISE: unspoken words hidden (opacity 0), pop in when spoken; no greyed preview */ const on = t >= W[i][0] && t < W[i][1] + 0.1; const key = KEYS.has(nk(W[i][2])); const lit = prog(t, W[i][0], 0.3); const glow = key ? lit * (1 - prog(t, W[i][0] + 0.5, 0.6)) : 0; return (
          <span key={i} style={{fontSize: 54, fontWeight: 700, color: on || (key && lit > 0.5) ? T.accent : T.ink, opacity: p, transform: `translateY(${(1 - p) * 12}px) scale(${(0.85 + 0.15 * p) * (1 + 0.08 * glow)})`, display: 'inline-block', ...pillStyle(T), padding: '4px 14px', borderRadius: 12, textShadow: glow > 0.01 ? `0 0 ${28 * glow}px ${T.accent}` : 'none'}}>{W[i][2]}</span>); })}
      </div>}
      {S.endCard !== false && t >= S.dur && <EndCard T={T} t={t - S.dur}/>}
    </AbsoluteFill>);
};

// END CARD (Waqas 2026-10-30): animated ByteCode logo + SUBSCRIBE button (press + bell), ~1.8s, inside SAFE. No spoken ask.
export const EndCard: React.FC<{T: Th; t: number}> = ({T, t}) => {
  const bgIn = prog(t, 0, 0.3); const lg = prog(t, 0.05, 0.6); const bt = prog(t, 0.35, 0.5);
  const press = t > 0.9 && t < 1.15 ? 1 - Math.sin((t - 0.9) / 0.25 * Math.PI) * 0.08 : 1; const done = t >= 1.03;
  const ring = t > 1.1 && t < 1.7 ? Math.sin((t - 1.1) * 40) * 18 * (1 - (t - 1.1) / 0.6) : 0;
  const tap = prog(t, 0.75, 0.15) * (1 - prog(t, 1.1, 0.25));
  return (<AbsoluteFill style={{background: T.bg, opacity: bgIn}}>
    <AbsoluteFill style={{backgroundImage: `radial-gradient(${T.bgGrid} 2.2px, transparent 2.2px)`, backgroundSize: '44px 44px'}}/>
    <div style={{position: 'absolute', left: SCX - 230, top: SCY - 400, width: 460, height: 460, borderRadius: 40, background: '#fff', boxShadow: T.shadow, overflow: 'hidden', opacity: lg, transform: `translateY(${(1 - lg) * 40}px) scale(${0.85 + 0.15 * lg})`}}>
      <Img src={staticFile('bytecode_logo.png')} style={{width: 560, height: 560, marginLeft: -50, marginTop: -50}}/>
    </div>
    <div style={{position: 'absolute', left: SCX - 230, top: SCY + 120, width: 460, height: 120, borderRadius: 60, background: done ? '#E5E7EB' : '#FF0033', color: done ? '#374151' : '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 18, fontSize: 46, fontWeight: 800, letterSpacing: 1,
      boxShadow: T.shadow, opacity: bt, transform: `translateY(${(1 - bt) * 40}px) scale(${press})`}}>
      {done ? 'SUBSCRIBED' : 'SUBSCRIBE'}
      <div style={{transform: `rotate(${ring}deg)`, transformOrigin: '50% 10%', display: 'flex'}}><Ico n="Bell" c={done ? '#374151' : '#fff'} s={50}/></div>
    </div>
    <div style={{position: 'absolute', left: SCX + 90, top: SCY + 200, width: 70, height: 70, borderRadius: 35, background: 'rgba(20,20,20,0.35)', opacity: tap, transform: `scale(${1 - 0.25 * tap})`}}/>
  </AbsoluteFill>);
};
