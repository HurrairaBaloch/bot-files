// RANK LADDER: rows with icon + label + bar that fills to value, sorted; top row highlighted (rankings, easiest→hardest, Top-N with scores).
import React from 'react';
import {prog, STAGGER, PT, Tile, IconC, card, Heading} from './common';
export const RankLadder: React.FC<{t: number; T: PT; title: [string, string]; items: {label: string; v: number; I: IconC}[]; unit?: string}> = ({t, T, title, items, unit = ''}) => (
  <div style={{position: 'absolute', left: 0, top: 0, width: 900, height: 1350}}>
    <Heading t={t} s={0} pre={title[0]} key_={title[1]} T={T}/>
    {items.map((it, i) => { const s = 0.3 + i * STAGGER * 2; const p = prog(t, s, 0.6); const b = prog(t, s + 0.25, 0.9); const c = T.palette[i % T.palette.length];
      return <div key={i} style={{position: 'absolute', left: 20, top: 200 + i * 175, width: 860, height: 145, ...card(T), display: 'flex', alignItems: 'center', gap: 22, padding: '0 26px', opacity: p, transform: `translateX(${(1 - p) * -50}px)`}}>
        <div style={{fontSize: 34, fontWeight: 800, color: T.sub, width: 46}}>{i + 1}</div><Tile I={it.I} c={c} s={88}/>
        <div style={{flex: 1}}><div style={{fontSize: 36, fontWeight: 700, color: T.ink}}>{it.label}</div>
          <div style={{marginTop: 12, height: 18, borderRadius: 9, background: '#EDEFF5'}}><div style={{height: 18, borderRadius: 9, width: `${it.v * b}%`, background: c}}/></div></div>
        <div style={{fontSize: 34, fontWeight: 800, color: c, width: 110, textAlign: 'right'}}>{Math.round(it.v * b)}{unit}</div></div>; })}
  </div>);
