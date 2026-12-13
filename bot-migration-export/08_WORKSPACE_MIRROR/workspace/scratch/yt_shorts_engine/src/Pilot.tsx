import React from 'react';
import {AbsoluteFill, Audio, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import {linkTheme as T} from './theme';
import words from './words.json';

const FPS = 60;
const ease = Easing.bezier(0.22, 1, 0.36, 1); // ease-out, no overshoot
const prog = (t: number, s: number, d = 0.6) => interpolate(t, [s, s + d], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
const fontFace = `@font-face{font-family:Inter;src:url(${staticFile('Inter.ttf')}) format('truetype');font-weight:100 900;}`;

// camera keyframes: t, centre x, centre y, zoom (world coords)
const CAM: [number, number, number, number][] = [
  [0, 330, 430, 1.55], [5.6, 330, 430, 1.55], [6.6, 540, 880, 1.0], [11.2, 560, 900, 1.0],
  [13.6, 470, 1150, 0.92], [16.3, 540, 1650, 0.95], [19.1, 560, 1900, 1.0],
  [21.0, 540, 1250, 0.66], [23.4, 330, 470, 1.35], [25.3, 330, 470, 1.35], [26.6, 520, 1250, 0.64], [30, 520, 1250, 0.62],
];
const cam = (t: number) => {
  let i = 0; while (i < CAM.length - 2 && t > CAM[i + 1][0]) i++;
  const [t0, x0, y0, z0] = CAM[i], [t1, x1, y1, z1] = CAM[i + 1];
  // easeInOut-ish within segment but gentle: use cubic ease-out after a short hold
  const p = interpolate(t, [t0, Math.min(t1, t0 + 1.1)], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.bezier(0.45, 0, 0.2, 1)});
  return {x: x0 + (x1 - x0) * p, y: y0 + (y1 - y0) * p, z: z0 * Math.pow(z1 / z0, p)};
};

const S = (c: string, w = 3) => ({fill: 'none', stroke: c, strokeWidth: w, strokeLinecap: 'round' as const, strokeLinejoin: 'round' as const});
const Icon: React.FC<{k: string; c: string}> = ({k, c}) => (
  <svg width={64} height={64} viewBox="0 0 48 48">
    {k === 'browser' && <><rect x="5" y="9" width="38" height="30" rx="5" {...S(c)}/><path d="M5 17h38" {...S(c)}/><circle cx="11" cy="13" r="1.2" fill={c}/><circle cx="15.5" cy="13" r="1.2" fill={c}/></>}
    {k === 'dns' && <><path d="M12 6h20a4 4 0 0 1 4 4v28a4 4 0 0 1-4 4H12z" {...S(c)}/><path d="M12 6v36M18 16h12M18 23h12M18 30h8" {...S(c)}/></>}
    {k === 'server' && <><rect x="8" y="7" width="32" height="13" rx="3" {...S(c)}/><rect x="8" y="27" width="32" height="13" rx="3" {...S(c)}/><path d="M14 13.5h2M14 33.5h2M24 13.5h10M24 33.5h10" {...S(c)}/></>}
    {k === 'db' && <><ellipse cx="24" cy="11" rx="14" ry="5" {...S(c)}/><path d="M10 11v26c0 2.8 6.3 5 14 5s14-2.2 14-5V11M10 24c0 2.8 6.3 5 14 5s14-2.2 14-5" {...S(c)}/></>}
  </svg>
);

const Node: React.FC<{t: number; s: number; x: number; y: number; k: string; label: string; sub: string; active?: number}> = ({t, s, x, y, k, label, sub, active = 0}) => {
  const p = prog(t, s, 0.7); const c = T.nodes[k];
  return (
    <div style={{position: 'absolute', left: x - 190, top: y - 110, width: 380, height: 220, background: T.card, borderRadius: 12, boxShadow: T.shadow,
      opacity: p, transform: `translateY(${(1 - p) * 40}px) scale(${0.96 + 0.04 * p})`, display: 'flex', alignItems: 'center', gap: 22, padding: '0 30px',
      outline: `${3 * active}px solid ${c}`, outlineOffset: 4}}>
      <div style={{width: 104, height: 104, borderRadius: 12, background: c + '18', display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0}}><Icon k={k} c={c}/></div>
      <div>
        <div style={{fontSize: 40, fontWeight: 700, color: T.ink, opacity: prog(t, s + 0.09), transform: `translateY(${(1 - prog(t, s + 0.09)) * 16}px)`}}>{label}</div>
        <div style={{fontSize: 25, fontWeight: 500, color: T.sub, marginTop: 6, opacity: prog(t, s + 0.18), transform: `translateY(${(1 - prog(t, s + 0.18)) * 16}px)`}}>{sub}</div>
      </div>
    </div>);
};

// connector that draws on, with a travelling packet dot
const Arrow: React.FC<{t: number; s: number; d: string; len: number; c: string; label?: string; lx?: number; ly?: number; dur?: number}> = ({t, s, d, len, c, label, lx = 0, ly = 0, dur = 0.9}) => {
  const p = prog(t, s, dur); const done = prog(t, s + dur - 0.2, 0.3);
  return (<>
    <svg style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}} width={1} height={1}>
      <defs><marker id={'m' + c.slice(1)} viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M1 1L8 5L1 9" {...S(c, 2)}/></marker></defs>
      <path d={d} {...S(c, 5)} strokeDasharray={len} strokeDashoffset={len * (1 - p)} markerEnd={done > 0.5 ? `url(#m${c.slice(1)})` : undefined} opacity={p > 0 ? 1 : 0}/>
    </svg>
    {label && <div style={{position: 'absolute', left: lx, top: ly, transform: `translate(-50%,-50%) translateY(${(1 - done) * 14}px)`, opacity: done, background: T.card, borderRadius: 12, boxShadow: T.shadow,
      padding: '10px 20px', fontSize: 26, fontWeight: 600, color: c, whiteSpace: 'nowrap'}}>{label}</div>}
  </>);
};

const TITLES: [number, string, string][] = [
  [0, 'One tap, ', 'one second'], [3.8, 'A lot happens ', 'in a blink'], [6.1, 'Step 1: ask ', 'DNS'],
  [13.7, 'Step 2: hit the ', 'server'], [16.4, 'Step 3: fetch ', 'the data'], [21.1, 'Step 4: the ', 'response'], [25.4, 'Five stops, ', 'one tap'],
];

export const Pilot: React.FC = () => {
  const f = useCurrentFrame(); const t = f / FPS; const c = cam(t);
  const ti = TITLES.filter(x => x[0] <= t).length - 1; const [ts, a, b] = TITLES[ti];
  const tp = prog(t, ts, 0.6);
  // captions: chunks of up to 4 words
  const W = words as [number, number, string][];
  const chunks: number[][] = []; let cur: number[] = [];
  W.forEach((w, i) => { cur.push(i); if (cur.length >= 4 || /[.,]$/.test(w[2])) { chunks.push(cur); cur = []; } }); if (cur.length) chunks.push(cur);
  const ch = chunks.find((g, gi) => t >= W[g[0]][0] - 0.05 && (gi === chunks.length - 1 ? t < W[g[g.length - 1]][1] + 1.2 : t < W[chunks[gi + 1][0]][0] - 0.05));
  const pageDraw = (i: number) => prog(t, 2.3 + i * 0.09, 0.5) * (1 - prog(t, 5.8, 0.4)) + prog(t, 23.9 + i * 0.09, 0.5);
  const tap = prog(t, 0.45, 0.5);
  return (
    <AbsoluteFill style={{background: T.bg, fontFamily: 'Inter', overflow: 'hidden'}}>
      <style>{fontFace}</style>
      <Audio src={staticFile('vo.wav')}/>
      <AbsoluteFill style={{backgroundImage: `radial-gradient(${T.bgGrid} 2.2px, transparent 2.2px)`, backgroundSize: `${44 * c.z}px ${44 * c.z}px`,
        backgroundPosition: `${540 - c.x * c.z}px ${960 - c.y * c.z}px`}}/>
      {/* world */}
      <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 2600, transformOrigin: '0 0',
        transform: `translate(${540 - c.x * c.z}px, ${960 - c.y * c.z}px) scale(${c.z})`}}>
        <Arrow t={t} s={7.0} d="M330 640 C 330 820, 760 760, 760 960" len={640} c={T.accent} label="where is site.com?" lx={560} ly={790}/>
        <Arrow t={t} s={11.4} d="M650 1080 C 450 1080, 200 980, 230 660" len={640} c={T.nodes.dns} label="93.184.216.34" lx={330} ly={980}/>
        <Arrow t={t} s={14.0} d="M330 660 C 120 900, 120 1350, 300 1480" len={900} c={T.accent} label="GET /page" lx={130} ly={1180}/>
        <Arrow t={t} s={16.8} d="M420 1700 C 470 1950, 650 1880, 760 2070" len={520} c={T.nodes.server} label="find my data" lx={650} ly={1880}/>
        <Arrow t={t} s={19.4} d="M860 2050 C 920 1800, 700 1640, 560 1640" len={600} c={T.accent2} label="here it is" lx={880} ly={1790}/>
        <Arrow t={t} s={21.4} d="M480 1480 C 640 1200, 560 820, 470 670" len={880} c={T.accent2} label="200 OK · page" lx={640} ly={1130} dur={1.2}/>
        {/* browser card with page */}
        <div style={{position: 'absolute', left: 90, top: 200, width: 480, height: 440, background: T.card, borderRadius: 12, boxShadow: T.shadow, opacity: prog(t, 0, 0.5), overflow: 'hidden'}}>
          <div style={{height: 56, borderBottom: `2px solid ${T.bg}`, display: 'flex', alignItems: 'center', gap: 10, padding: '0 20px'}}>
            {['#F87171', '#FBBF24', '#34D399'].map(k => <div key={k} style={{width: 14, height: 14, borderRadius: 7, background: k}}/>)}
            <div style={{marginLeft: 12, flex: 1, height: 30, borderRadius: 8, background: T.bg, fontSize: 19, color: T.sub, display: 'flex', alignItems: 'center', paddingLeft: 14}}>site.com</div>
          </div>
          <div style={{padding: 26, position: 'relative', height: 380}}>
            <div style={{position: 'absolute', left: 26, top: 30, fontSize: 30, fontWeight: 600, color: T.accent, textDecoration: 'underline', opacity: 1 - prog(t, 2.2, 0.3)}}>
              → Read the article
              <div style={{position: 'absolute', left: 120, top: 10, width: 70, height: 70, marginLeft: -35, marginTop: -35, borderRadius: 35, border: `4px solid ${T.accent}`, opacity: (1 - tap) * (tap > 0 ? 1 : 0), transform: `scale(${0.3 + tap})`}}/>
            </div>
            {[0.92, 0.6, 1, 0.85, 0.7, 0.4].map((w, i) => { const p = pageDraw(i); return (
              <div key={i} style={{height: i === 0 ? 44 : 22, width: `${w * 100}%`, borderRadius: 8, marginTop: i === 0 ? 6 : i === 1 ? 26 : 18, background: i === 0 ? T.ink : i === 1 ? T.accent + '55' : T.line + '66',
                opacity: p, transform: `translateY(${(1 - p) * 18}px)`}}/>); })}
          </div>
        </div>
        <div style={{position: 'absolute', left: 140, top: 130, fontSize: 34, fontWeight: 700, color: T.ink, opacity: prog(t, 0.2)}}>Browser</div>
        <div style={{position: 'absolute', left: 430, top: 140, padding: '8px 18px', borderRadius: 12, background: T.accent, color: '#fff', fontSize: 26, fontWeight: 700,
          opacity: prog(t, 1.7) * (1 - prog(t, 6.0, 0.4)), transform: `translateY(${(1 - prog(t, 1.7)) * 16}px)`}}>0.3 s</div>
        <Node t={t} s={6.3} x={760} y={1080} k="dns" label="DNS" sub="the web's phone book" active={prog(t, 7.6, 0.3) * (1 - prog(t, 13, 0.4))}/>
        <Node t={t} s={13.9} x={360} y={1600} k="server" label="Server" sub="builds your page" active={prog(t, 15.4, 0.3) * (1 - prog(t, 23, 0.4))}/>
        <Node t={t} s={16.6} x={760} y={2180} k="db" label="Database" sub="stores the data" active={prog(t, 17.6, 0.3) * (1 - prog(t, 20.8, 0.4))}/>
        {/* step numbers stagger in at the end */}
        {[[90, 210], [570, 980], [170, 1500], [570, 2080]].map(([x, y], i) => { const p = prog(t, 25.6 + i * 0.09, 0.5); return (
          <div key={i} style={{position: 'absolute', left: x - 30, top: y - 30, width: 60, height: 60, borderRadius: 30, background: T.ink, color: '#fff', fontSize: 30, fontWeight: 700,
            display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: p, transform: `scale(${0.8 + 0.2 * p})`}}>{i + 1}</div>); })}
      </div>
      {/* header (screen space) */}
      <div style={{position:'absolute',left:0,right:0,top:0,height:300,background:`linear-gradient(${T.bg} 70%, ${T.bg}00)`}}/>
      <div style={{position: 'absolute', left: 70, top: 110, fontSize: 62, fontWeight: 800, color: T.ink, letterSpacing: -1.5, opacity: tp, transform: `translateY(${(1 - tp) * 26}px)`}}>
        {a}<span style={{color: T.accent}}>{b}</span>
        <div style={{height: 6, width: 90 * tp, background: T.accent, borderRadius: 3, marginTop: 14}}/>
      </div>
      {/* captions */}
      {ch && <div style={{position: 'absolute', left: 60, right: 60, bottom: 230, display: 'flex', justifyContent: 'center', flexWrap: 'wrap', gap: 14}}>
        {ch.map(i => { const p = prog(t, W[i][0] - 0.05, 0.25); const on = t >= W[i][0] && t < W[i][1] + 0.1; return (
          <span key={i} style={{fontSize: 58, fontWeight: 700, color: on ? T.accent : T.ink, opacity: 0.25 + 0.75 * p, transform: `translateY(${(1 - p) * 12}px)`, display: 'inline-block',
            background: 'rgba(255,255,255,0.85)', padding: '4px 14px', borderRadius: 12}}>{W[i][2]}</span>); })}
      </div>}
    </AbsoluteFill>);
};
