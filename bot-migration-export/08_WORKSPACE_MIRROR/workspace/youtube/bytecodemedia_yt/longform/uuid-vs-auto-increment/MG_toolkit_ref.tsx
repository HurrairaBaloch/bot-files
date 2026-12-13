import React from 'react';
import {AbsoluteFill, useCurrentFrame, spring, interpolate, staticFile} from 'remotion';
import {EndCard} from './EndCard';
const FPS = 60, CX = 490, OR = '#FF4D1C', INK = '#0E0E10', CREAM = '#F1ECE2', CY = '#22D3EE';
const font = `@font-face{font-family:Inter;src:url(${staticFile('Inter.ttf')});font-weight:100 900;}`;
const SANS = 'Inter, sans-serif', MONO = '"DejaVu Sans Mono", monospace';
const sp = (f: number, d = 0, damping = 9) => spring({frame: f - d, fps: FPS, config: {damping, stiffness: 170, mass: 0.7}});
const cl = (v: number, a: number, b: number, o0 = 0, o1 = 1) => interpolate(v, [a, b], [o0, o1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
const metal: React.CSSProperties = {background: 'linear-gradient(180deg,#ffffff 0%,#c9ccd3 38%,#6b6f78 52%,#e9ebef 70%,#9aa0aa 100%)', WebkitBackgroundClip: 'text', color: 'transparent', filter: 'drop-shadow(0 0 18px rgba(255,77,28,0.55))'};
const Cap: React.FC<{f: number; text: string; color?: string; top?: number}> = ({f, text, color = INK, top = 320}) =>
  <div style={{position: 'absolute', left: 40, width: 900, top, textAlign: 'center', fontFamily: SANS, fontWeight: 900, fontSize: 64, color, letterSpacing: -1}}>
    {text.split(' ').map((w, i) => { const p = sp(f, i * 4); return <span key={i} style={{display: 'inline-block', marginRight: 18, transform: `translateY(${(1 - p) * 60}px) scale(${p})`, opacity: cl(p, 0, 0.3)}}>{w}</span>; })}</div>;

// S1 kinetic title
const S1: React.FC<{f: number}> = ({f}) => <AbsoluteFill style={{background: CREAM}}>
  {['HOW', 'GIT', 'WORKS'].map((w, i) => { const p = sp(f, i * 9, 8); return <div key={w} style={{position: 'absolute', left: 40, width: 900, top: 600 + i * 210, textAlign: 'center', fontFamily: SANS, fontWeight: 900, fontSize: 190, lineHeight: 1, color: i === 1 ? OR : INK, letterSpacing: -8, transform: `translateY(${(1 - p) * 120}px) scale(${0.5 + 0.5 * p})`, opacity: cl(p, 0, 0.25), transformOrigin: `50% 50%`}}>{w}{i === 2 && <span style={{color: OR}}>.</span>}</div>; })}
  <div style={{position: 'absolute', left: 40, width: 900, top: 1300, textAlign: 'center', fontFamily: MONO, fontSize: 38, color: '#555', opacity: cl(f, 40, 55)}}>in 15 seconds</div>
</AbsoluteFill>;

// S2 terminal typing
const S2: React.FC<{f: number}> = ({f}) => {
  const cmd = 'git commit -m "fix login"'; const n = Math.floor(cl(f, 18, 70, 0, cmd.length));
  const win = sp(f, 0, 10); const out = cl(f, 82, 92); const cur = Math.floor(f / 15) % 2 === 0;
  return <AbsoluteFill style={{background: INK}}>
    <Cap f={f} text="You save a snapshot" color="#fff"/>
    <div style={{position: 'absolute', left: 90, top: 640, width: 800, height: 560, borderRadius: 28, background: '#18181C', border: '2px solid #2c2c33', boxShadow: `0 0 30px rgba(255,77,28,${0.3 * win})`, transform: `scale(${win}) translateY(${(1 - win) * 80}px)`, overflow: 'hidden'}}>
      <div style={{height: 70, background: '#222228', display: 'flex', alignItems: 'center', gap: 16, paddingLeft: 28}}>
        {['#FF5F57', '#FEBC2E', '#28C840'].map(c => <div key={c} style={{width: 24, height: 24, borderRadius: 12, background: c}}/>)}
        <div style={{marginLeft: 200, color: '#888', fontFamily: MONO, fontSize: 28}}>~/app — zsh</div></div>
      <div style={{padding: 36, fontFamily: MONO, fontSize: 38, color: '#eee', lineHeight: 1.6}}>
        <div><span style={{color: CY}}>$ </span>{cmd.slice(0, n)}{f < 82 && <span style={{display: 'inline-block', width: 22, height: 44, background: cur ? OR : 'transparent', verticalAlign: 'middle', marginLeft: 4}}/>}</div>
        <div style={{opacity: out, color: '#9be59b', transform: `translateY(${(1 - out) * 20}px)`}}>[main a1b2c3d] fix login</div>
        <div style={{opacity: cl(f, 96, 106), color: '#aaa'}}>1 file changed, 3 insertions(+)</div>
      </div></div></AbsoluteFill>;
};

// S3 dot grid ripple
const S3: React.FC<{f: number}> = ({f}) => {
  const cols = 13, rows = 15, gx = 60, gy = 62, x0 = CX - (cols - 1) * gx / 2, y0 = 560;
  const dots = []; for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
    const d = Math.hypot(c - 6, r - 7); const t = f / FPS; const amp = cl(f, 10, 40);
    const wave = Math.sin(d * 0.9 - t * 9) * amp; const lit = f > 20 + d * 4 && wave > 0.2;
    dots.push(<div key={r * cols + c} style={{position: 'absolute', left: x0 + c * gx - 9, top: y0 + r * gy - 9 + wave * 14, width: 18, height: 18 * (1 + Math.max(0, wave) * 0.8), borderRadius: 9, background: lit ? OR : '#e8e2d6', transform: `rotate(${wave * 35}deg)`, boxShadow: lit ? `0 0 14px ${OR}` : 'none'}}/>);
  }
  return <AbsoluteFill style={{background: INK}}><Cap f={f} text="Every file, every change" color="#fff"/>{dots}
    <div style={{position: 'absolute', left: 40, width: 900, top: 1520, textAlign: 'center', fontFamily: MONO, fontSize: 36, color: OR, opacity: cl(f, 50, 65)}}>tracked → hashed → stored</div></AbsoluteFill>;
};

// S4 commit graph drawing with tracing dot
const S4: React.FC<{f: number}> = ({f}) => {
  const pts: [number, number][] = [[140, 1400], [140, 1160], [140, 920], [140, 680]];
  const br: [number, number][] = [[140, 1160], [440, 1040], [740, 920], [740, 800], [140, 680]];
  const p1 = cl(f, 6, 60), p2 = cl(f, 40, 110);
  const path = (a: [number, number][]) => 'M' + a.map(p => p.join(' ')).join(' L');
  const L1 = 720, L2 = (() => { let s = 0; for (let i = 1; i < br.length; i++) s += Math.hypot(br[i][0] - br[i - 1][0], br[i][1] - br[i - 1][1]); return s; })();
  const at = (a: [number, number][], p: number, len: number) => { let need = p * len; for (let i = 1; i < a.length; i++) { const s = Math.hypot(a[i][0] - a[i - 1][0], a[i][1] - a[i - 1][1]); if (need <= s) { const k = need / s; return [a[i - 1][0] + (a[i][0] - a[i - 1][0]) * k, a[i - 1][1] + (a[i][1] - a[i - 1][1]) * k]; } need -= s; } return a[a.length - 1]; };
  const d1 = at(pts, p1, L1), d2 = at(br, p2, L2);
  return <AbsoluteFill style={{background: CREAM}}><Cap f={f} text="Branch it. Merge it."/>
    <svg width={1080} height={1920} style={{position: 'absolute'}}>
      <path d={path(pts)} stroke={INK} strokeWidth={14} fill="none" strokeDasharray={L1} strokeDashoffset={L1 * (1 - p1)} strokeLinecap="round"/>
      <path d={path(br)} stroke={OR} strokeWidth={14} fill="none" strokeDasharray={L2} strokeDashoffset={L2 * (1 - p2)} strokeLinecap="round" strokeLinejoin="round"/>
      {pts.map((p, i) => { const s = sp(f, 8 + i * 14); return <circle key={i} cx={p[0]} cy={p[1]} r={30 * s} fill={CREAM} stroke={INK} strokeWidth={10}/>; })}
      {[br[1], br[2], br[3]].map((p, i) => { const s = sp(f, 50 + i * 16); return <circle key={i} cx={p[0]} cy={p[1]} r={30 * s} fill={CREAM} stroke={OR} strokeWidth={10}/>; })}
      <circle cx={d1[0]} cy={d1[1]} r={16} fill={INK}/>
      <circle cx={d2[0]} cy={d2[1]} r={18} fill={OR} style={{filter: `drop-shadow(0 0 12px ${OR})`}}/>
    </svg>
    {[['main', 200, 1420, INK, 20], ['feature', 520, 1080, OR, 60], ['merge', 200, 640, INK, 110]].map(([t, x, y, c, d]) => { const s = sp(f, d as number); return <div key={t as string} style={{position: 'absolute', left: x as number, top: (y as number) - 30, fontFamily: MONO, fontWeight: 700, fontSize: 40, color: c as string, transform: `scale(${s})`, transformOrigin: 'left center'}}>{t}</div>; })}
  </AbsoluteFill>;
};

// S5 counter
const S5: React.FC<{f: number}> = ({f}) => {
  const p = cl(f, 8, 70); const e = 1 - Math.pow(1 - p, 3); const n = Math.round(40 * e);
  const hex = 'a1b2c3d4e5f60718293a4b5c6d7e8f9012345678'.slice(0, n);
  return <AbsoluteFill style={{background: INK}}><Cap f={f} text="Each commit gets an ID" color="#fff"/>
    <div style={{position: 'absolute', left: 40, width: 900, top: 560, textAlign: 'center', fontFamily: SANS, fontWeight: 900, fontSize: 420, lineHeight: 1, color: OR, textShadow: `0 0 60px rgba(255,77,28,0.6)`, fontVariantNumeric: 'tabular-nums'}}>{n}</div>
    <div style={{position: 'absolute', left: 40, width: 900, top: 1020, textAlign: 'center', fontFamily: SANS, fontWeight: 800, fontSize: 56, color: '#fff', opacity: cl(f, 20, 34)}}>hex characters</div>
    <div style={{position: 'absolute', left: 80, width: 820, top: 1180, textAlign: 'center', fontFamily: MONO, fontSize: 40, color: '#9aa0aa', wordBreak: 'break-all', lineHeight: 1.4}}>{hex}</div>
    <div style={{position: 'absolute', left: 40, width: 900, top: 1420, textAlign: 'center', fontFamily: MONO, fontSize: 34, color: CY, opacity: cl(f, 70, 84)}}>a SHA-1 hash of the content</div>
  </AbsoluteFill>;
};

// S6 wireframe sphere
const S6: React.FC<{f: number}> = ({f}) => {
  const R = 300, cy = 1000, rot = f * 0.03, tilt = 0.4; const g = sp(f, 0, 12);
  const dots = [];
  for (let la = -80; la <= 80; la += 20) for (let lo = 0; lo < 360; lo += 12) {
    const a = la * Math.PI / 180, b = lo * Math.PI / 180 + rot;
    let x = Math.cos(a) * Math.sin(b), y = Math.sin(a), z = Math.cos(a) * Math.cos(b);
    const y2 = y * Math.cos(tilt) - z * Math.sin(tilt), z2 = y * Math.sin(tilt) + z * Math.cos(tilt);
    const eq = la === 0; const s = (z2 + 1.6) / 2.6;
    dots.push(<div key={la + '_' + lo} style={{position: 'absolute', left: CX + x * R * g - 5, top: cy + y2 * R * g - 5, width: 10 * s, height: 10 * s, borderRadius: 6, background: eq ? OR : '#fff', opacity: 0.25 + 0.75 * s}}/>);
  }
  const nodes = [0, 1, 2, 3, 4].map(i => { const b = i * 1.256 + rot; return [CX + Math.sin(b) * R * 1.0 * g, cy + 0, Math.cos(b)]; });
  return <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 52%, #2a1208 0%, #0E0E10 55%)'}}><Cap f={f} text="Every clone = full history" color="#fff"/>
    <div style={{position: 'absolute', left: CX - 360, top: cy - 360, width: 720, height: 720, borderRadius: 360, background: 'radial-gradient(circle, rgba(255,77,28,0.35) 0%, rgba(255,77,28,0) 65%)'}}/>
    {dots}
    {nodes.map((n, i) => <div key={i} style={{position: 'absolute', left: n[0] - 22, top: n[1] - 22, width: 44, height: 44, borderRadius: 22, background: OR, boxShadow: `0 0 30px ${OR}`, opacity: n[2] > -0.2 ? 1 : 0.3, transform: `scale(${sp(f, 20 + i * 5)})`}}/>)}
    <div style={{position: 'absolute', left: 40, width: 900, top: 1420, textAlign: 'center', fontFamily: MONO, fontSize: 36, color: '#ccc', opacity: cl(f, 40, 55)}}>no single point of failure</div>
  </AbsoluteFill>;
};

// S7 metallic recap
const S7: React.FC<{f: number}> = ({f}) => {
  const s = sp(f, 0, 7); const shine = cl(f, 10, 80, -100, 200);
  return <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 50%, #3a1a0e 0%, #0E0E10 60%)'}}>
    <div style={{position: 'absolute', left: 40, width: 900, top: 620, textAlign: 'center', fontFamily: SANS, fontWeight: 900, fontSize: 300, letterSpacing: -10, ...metal, backgroundImage: `linear-gradient(110deg, transparent ${shine - 20}%, rgba(255,255,255,0.9) ${shine}%, transparent ${shine + 20}%), linear-gradient(180deg,#ffffff 0%,#c9ccd3 38%,#6b6f78 52%,#e9ebef 70%,#9aa0aa 100%)`, transform: `scale(${s})`}}>GIT</div>
    {['commit', 'branch', 'merge', 'push'].map((w, i) => { const p = sp(f, 18 + i * 7); return <div key={w} style={{position: 'absolute', left: 40, width: 900, top: 1000 + i * 110, textAlign: 'center', fontFamily: SANS, fontWeight: 900, fontSize: 80, color: i % 2 ? OR : '#fff', transform: `translateY(${(1 - p) * 80}px) scale(${p})`}}>{w}</div>; })}
  </AbsoluteFill>;
};

const SC = [{C: S1, s: 0, d: 96, tr: 'zoom'}, {C: S2, s: 96, d: 120, tr: 'zoom'}, {C: S3, s: 216, d: 110, tr: 'slice'}, {C: S4, s: 326, d: 130, tr: 'zoom'}, {C: S5, s: 456, d: 110, tr: 'slice'}, {C: S6, s: 566, d: 110, tr: 'zoom'}, {C: S7, s: 676, d: 110, tr: 'slice'}];
const END = 786;
const T = {bg: CREAM, bgGrid: '', card: '#fff', ink: INK, sub: '#555', accent: OR, line: '#999', shadow: '0 0 60px rgba(255,77,28,0.35)', palette: [OR]};
export const MG: React.FC = () => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{background: INK}}><style>{font}</style>
    {SC.map(({C, s, d, tr}, i) => {
      if (f < s || f >= s + d + (i < SC.length - 1 ? 14 : 14)) return null;
      const lf = f - s; let style: React.CSSProperties = {};
      if (tr === 'zoom' && i > 0) { const z = cl(lf, 0, 12); style = {transform: `scale(${1.35 - 0.35 * z})`, opacity: cl(lf, 0, 5), filter: `blur(${(1 - z) * 10}px)`}; }
      if (tr === 'slice') { const k = cl(lf, 0, 14) * 260; style = {clipPath: `polygon(${k - 130}% 0%, ${k}% 0%, ${k - 130 - 30}% 100%, ${k - 290}% 100%)`}; style.clipPath = `polygon(-60% 0%, ${k - 60}% 0%, ${k - 160}% 100%, -160% 100%)`; }
      return <AbsoluteFill key={i} style={{...style, zIndex: i}}><C f={lf}/></AbsoluteFill>;
    })}
    {f >= END && <AbsoluteFill style={{zIndex: 50}}><EndCard T={T} t={(f - END) / FPS}/></AbsoluteFill>}
    {f >= END && <div style={{position: 'absolute', zIndex: 51, left: 40, width: 900, top: 1440, textAlign: 'center', fontFamily: SANS, fontWeight: 900, fontSize: 54, color: INK, opacity: cl(f - END, 50, 70)}}>Follow <span style={{color: OR}}>ByteCode</span> for more</div>}
  </AbsoluteFill>;
};
