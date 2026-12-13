// TILE GRID: grid of filled round icon tiles pop in diagonally, one/selected tiles highlight with ring (many things / "one of these").
import React from 'react';
import {prog, PT, IconC, Heading} from './common';
export const TileGrid: React.FC<{t: number; T: PT; title: [string, string]; I: IconC; HI: IconC; cols: number; rows: number; hi: [number, number]; caption: string; hiAt: number}> = ({t, T, title, I, HI, cols, rows, hi, caption, hiAt}) => {
  const s = 104, g = 34, w = cols * s + (cols - 1) * g, x0 = (900 - w) / 2, y0 = 300; const h = prog(t, hiAt, 0.5); const cp = prog(t, hiAt + 0.3, 0.6);
  return <div style={{position: 'absolute', left: 0, top: 0, width: 900, height: 1350}}>
    <Heading t={t} s={0} pre={title[0]} key_={title[1]} T={T}/>
    {Array.from({length: rows * cols}, (_, k) => { const r = Math.floor(k / cols), c = k % cols; const p = prog(t, 0.3 + (r + c) * 0.06, 0.5); const isH = r === hi[0] && c === hi[1];
      const col = isH ? T.palette[1] : T.palette[0]; const dim = isH ? 1 : 1 - 0.55 * h; const II = isH ? HI : I;
      return <div key={k} style={{position: 'absolute', left: x0 + c * (s + g), top: y0 + r * (s + g), width: s, height: s, borderRadius: s / 2, background: col, opacity: p * dim,
        transform: `scale(${(0.6 + 0.4 * p) * (isH ? 1 + 0.25 * h : 1)})`, display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: isH ? `0 0 0 ${10 * h}px ${col}33, 0 8px 20px ${col}55` : `0 6px 14px ${col}44`}}><II size={s * 0.5} color="#fff" stroke={2}/></div>; })}
    <div style={{position: 'absolute', left: 0, width: 900, top: y0 + rows * (s + g) + 60, textAlign: 'center', fontSize: 50, fontWeight: 800, color: T.ink, letterSpacing: 1, opacity: cp, transform: `translateY(${(1 - cp) * 30}px)`}}>{caption}</div>
  </div>;
};
