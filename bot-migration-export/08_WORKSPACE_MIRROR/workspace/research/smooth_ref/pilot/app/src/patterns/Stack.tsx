// LAYERED STACK: layers drop in bottom-up, active layer highlights (OSI, tech stack, abstraction layers).
import React from 'react';
import {prog, STAGGER, PT, Tile, IconC, card, Heading} from './common';
export type Layer = {label: string; sub: string; I: IconC};
export const Stack: React.FC<{t: number; T: PT; title: [string, string]; layers: Layer[]; activeAt?: number[]}> = ({t, T, title, layers, activeAt = []}) => {
  const n = layers.length, h = 150, gap = 22, top = 200;
  return <div style={{position: 'absolute', left: 0, top: 0, width: 900, height: 1350}}>
    <Heading t={t} s={0} pre={title[0]} key_={title[1]} T={T}/>
    {layers.map((L, i) => { const order = n - 1 - i; const p = prog(t, 0.3 + order * STAGGER * 2, 0.6);
      const act = activeAt.some((a, k) => k === i && t > a) ? prog(t, activeAt[i], 0.4) : 0; const c = T.palette[i % T.palette.length];
      return <div key={i} style={{position: 'absolute', left: 40 + (1 - act) * 20, top: top + i * (h + gap), width: 820 - (1 - act) * 40, height: h, ...card(T),
        display: 'flex', alignItems: 'center', gap: 28, padding: '0 30px', opacity: p, transform: `translateY(${(1 - p) * -60}px)`, outline: `${3 * act}px solid ${c}`, outlineOffset: 4}}>
        <Tile I={L.I} c={c} s={96}/><div><div style={{fontSize: 40, fontWeight: 700, color: T.ink}}>{L.label}</div><div style={{fontSize: 30, fontWeight: 500, color: T.sub}}>{L.sub}</div></div></div>; })}
  </div>;
};
