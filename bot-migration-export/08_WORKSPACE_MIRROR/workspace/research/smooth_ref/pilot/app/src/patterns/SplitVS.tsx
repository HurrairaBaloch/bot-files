// SPLIT VS: two columns, rows reveal pairwise, winner tick per row (X vs Y, junior vs senior).
import React from 'react';
import {prog, STAGGER, PT, Tile, IconC, card, Heading} from './common';
export const SplitVS: React.FC<{t: number; T: PT; title: [string, string]; a: {label: string; I: IconC}; b: {label: string; I: IconC}; rows: [string, string, string][]}> = ({t, T, title, a, b, rows}) => {
  const ca = T.palette[0], cb = T.palette[1]; const head = (x: number, s: {label: string; I: IconC}, c: string, st: number) => { const p = prog(t, st, 0.6);
    return <div style={{position: 'absolute', left: x, top: 190, width: 400, height: 250, ...card(T), display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 18, opacity: p, transform: `translateY(${(1 - p) * 40}px)`}}><Tile I={s.I} c={c} s={120}/><div style={{fontSize: 44, fontWeight: 800, color: T.ink}}>{s.label}</div></div>; };
  const vs = prog(t, 0.5, 0.5);
  return <div style={{position: 'absolute', left: 0, top: 0, width: 900, height: 1350}}>
    <Heading t={t} s={0} pre={title[0]} key_={title[1]} T={T}/>
    {head(20, a, ca, 0.2)}{head(480, b, cb, 0.2 + STAGGER)}
    <div style={{position: 'absolute', left: 410, top: 275, width: 80, height: 80, borderRadius: 40, background: T.ink, color: '#fff', fontSize: 30, fontWeight: 800, display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: vs, transform: `scale(${0.8 + 0.2 * vs})`, zIndex: 5}}>VS</div>
    {rows.map(([k, l, r], i) => { const s = 0.8 + i * 0.35; const p = prog(t, s, 0.5); const pl = prog(t, s + STAGGER, 0.5), pr = prog(t, s + 2 * STAGGER, 0.5);
      return <div key={i} style={{position: 'absolute', left: 20, top: 490 + i * 150, width: 860}}>
        <div style={{fontSize: 26, fontWeight: 700, color: T.sub, textAlign: 'center', opacity: p, letterSpacing: 2}}>{k.toUpperCase()}</div>
        <div style={{display: 'flex', gap: 60, marginTop: 8}}>{[[l, ca, pl], [r, cb, pr]].map(([v, c, q]: any, j) =>
          <div key={j} style={{flex: 1, height: 84, ...card(T), borderLeft: `8px solid ${c}`, display: 'flex', alignItems: 'center', padding: '0 24px', fontSize: 34, fontWeight: 600, color: T.ink, opacity: q, transform: `translateX(${(1 - q) * (j ? 40 : -40)}px)`}}>{v}</div>)}</div></div>; })}
  </div>;
};
