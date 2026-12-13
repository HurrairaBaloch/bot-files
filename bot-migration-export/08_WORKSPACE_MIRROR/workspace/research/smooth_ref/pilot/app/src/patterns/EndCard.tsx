// End card per 2026-10-30 rule: animated ByteCode logo + SUBSCRIBE press + bell ring, no spoken ask, inside SAFE.
import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {IconBell} from '@tabler/icons-react';
import {prog, PT, SAFE} from './common';
const SCX = (SAFE.x0 + SAFE.x1) / 2, SCY = (SAFE.y0 + SAFE.y1) / 2;
export const EndCard: React.FC<{T: PT; t: number}> = ({T, t}) => {
  const bgIn = prog(t, 0, 0.3), lg = prog(t, 0.05, 0.6), bt = prog(t, 0.35, 0.5);
  const press = t > 0.9 && t < 1.15 ? 1 - Math.sin((t - 0.9) / 0.25 * Math.PI) * 0.08 : 1; const done = t >= 1.03;
  const ring = t > 1.1 && t < 1.7 ? Math.sin((t - 1.1) * 40) * 18 * (1 - (t - 1.1) / 0.6) : 0;
  return <AbsoluteFill style={{background: T.bg, opacity: bgIn}}>
    <div style={{position: 'absolute', left: SCX - 230, top: SCY - 400, width: 460, height: 460, borderRadius: 40, background: '#fff', boxShadow: T.shadow, overflow: 'hidden', opacity: lg, transform: `translateY(${(1 - lg) * 40}px) scale(${0.85 + 0.15 * lg})`}}>
      <Img src={staticFile('bytecode_logo.png')} style={{width: 560, height: 560, marginLeft: -50, marginTop: -50}}/></div>
    <div style={{position: 'absolute', left: SCX - 230, top: SCY + 120, width: 460, height: 120, borderRadius: 60, background: done ? '#E5E7EB' : '#FF0033', color: done ? '#374151' : '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 18, fontSize: 46, fontWeight: 800, boxShadow: T.shadow, opacity: bt, transform: `translateY(${(1 - bt) * 40}px) scale(${press})`}}>
      {done ? 'SUBSCRIBED' : 'SUBSCRIBE'}<div style={{transform: `rotate(${ring}deg)`, transformOrigin: '50% 10%', display: 'flex'}}><IconBell size={50} color={done ? '#374151' : '#fff'} stroke={2.4}/></div></div>
  </AbsoluteFill>;
};
