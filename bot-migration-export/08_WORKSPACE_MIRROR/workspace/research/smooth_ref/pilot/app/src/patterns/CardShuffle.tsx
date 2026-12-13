// CARD SHUFFLE: deck of cards; front card slides out right, deck advances forward (Top-N, tools list, "one by one").
import React from 'react';
import {prog, PT, Tile, IconC, card, Heading, ease} from './common';
export type SCard = {label: string; sub: string; I: IconC};
export const CardShuffle: React.FC<{t: number; T: PT; title: [string, string]; cards: SCard[]; every?: number; start?: number}> = ({t, T, title, cards, every = 0.7, start = 0.9}) => {
  const n = cards.length; const raw = Math.max(0, (t - start) / every); const k = Math.floor(raw); const pr = Math.min(n - 1, k + ease(Math.min(1, (raw - k) / 0.75)));
  const appear = prog(t, 0.2, 0.6);
  return <div style={{position: 'absolute', left: 0, top: 0, width: 900, height: 1350}}>
    <Heading t={t} s={0} pre={title[0]} key_={title[1]} T={T}/>
    {cards.map((C, i) => { const rel = i - pr; const out = rel < 0 ? Math.min(1, -rel) : 0; const depth = Math.max(0, rel); if (depth > 3) return null;
      const c = T.palette[i % T.palette.length];
      return <div key={i} style={{position: 'absolute', left: 140 + out * 520, top: 330 + depth * 55, width: 620, height: 760, ...card(T), zIndex: 100 - Math.round(depth * 10),
        opacity: appear * (1 - out) * (depth > 2 ? 3 - depth : 1), transform: `scale(${1 - depth * 0.06}) rotate(${out * 10}deg)`, transformOrigin: '50% 0%', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 34}}>
        <div style={{position: 'absolute', top: 30, left: 36, fontSize: 30, fontWeight: 700, color: T.sub}}>#{i + 1}</div>
        <Tile I={C.I} c={c} s={200}/><div style={{fontSize: 58, fontWeight: 800, color: T.ink}}>{C.label}</div><div style={{fontSize: 34, fontWeight: 500, color: T.sub, textAlign: 'center', padding: '0 50px'}}>{C.sub}</div></div>; })}
  </div>;
};
