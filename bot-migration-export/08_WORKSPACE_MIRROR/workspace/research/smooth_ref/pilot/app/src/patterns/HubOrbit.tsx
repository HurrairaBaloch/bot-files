// HUB / ORBIT: central dark hub, ring draws on, satellites pop around it with spokes (one tool + ecosystem, "everything connects to X").
import React from 'react';
import {prog, PT, Tile, IconC, Heading} from './common';
export const HubOrbit: React.FC<{t: number; T: PT; title: [string, string]; hub: {label: string; I: IconC}; sats: {label: string; I: IconC}[]}> = ({t, T, title, hub, sats}) => {
  const cx = 450, cy = 720, R = 310; const hp = prog(t, 0.2, 0.6); const ring = prog(t, 0.4, 1.2); const C = 2 * Math.PI * R;
  return <div style={{position: 'absolute', left: 0, top: 0, width: 900, height: 1350}}>
    <Heading t={t} s={0} pre={title[0]} key_={title[1]} T={T}/>
    <svg width={900} height={1350} style={{position: 'absolute', left: 0, top: 0}}>
      <circle cx={cx} cy={cy} r={R} fill="none" stroke={T.line} strokeOpacity={0.35} strokeWidth={4} strokeDasharray={`${C * ring} ${C}`} transform={`rotate(-90 ${cx} ${cy})`} strokeLinecap="round"/>
      {sats.map((_, i) => { const a = -Math.PI / 2 + i * 2 * Math.PI / sats.length; const p = prog(t, 0.9 + i * 0.12, 0.5);
        return <line key={i} x1={cx} y1={cy} x2={cx + (R * Math.cos(a)) * p} y2={cy + (R * Math.sin(a)) * p} stroke={T.palette[i % T.palette.length]} strokeWidth={4} strokeOpacity={0.5} strokeLinecap="round"/>; })}
    </svg>
    <div style={{position: 'absolute', left: cx - 110, top: cy - 110, width: 220, height: 220, borderRadius: 110, background: T.ink, display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: hp, transform: `scale(${0.8 + 0.2 * hp})`, boxShadow: T.shadow}}><hub.I size={110} color="#fff" stroke={2}/></div>
    <div style={{position: 'absolute', left: 0, width: 900, top: cy + 130, textAlign: 'center', fontSize: 40, fontWeight: 800, color: T.ink, opacity: hp}}>{hub.label}</div>
    {sats.map((s, i) => { const a = -Math.PI / 2 + i * 2 * Math.PI / sats.length; const p = prog(t, 1.0 + i * 0.12, 0.6); const x = cx + R * Math.cos(a), y = cy + R * Math.sin(a);
      return <div key={i} style={{position: 'absolute', left: x - 60, top: y - 60, width: 120, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10, opacity: p, transform: `scale(${0.7 + 0.3 * p})`}}>
        <Tile I={s.I} c={T.palette[i % T.palette.length]} s={120}/><div style={{fontSize: 30, fontWeight: 700, color: T.ink, whiteSpace: 'nowrap', background: 'rgba(255,255,255,0.9)', padding: '2px 10px', borderRadius: 8}}>{s.label}</div></div>; })}
  </div>;
};
