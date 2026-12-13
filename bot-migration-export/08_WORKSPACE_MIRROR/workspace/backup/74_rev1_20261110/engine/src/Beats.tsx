// 2026-11-10 Beat engine (ANALYSIS.md R1-R15): 10-16 beats of 1.5-4s, each its own layout with one big hero
// object whose motion enacts the spoken sentence. One caption system (top headline >=64px, one line).
// Dark stage, semantic colour (red wrong / green fix / amber key / cyan flow). Ends on payoff, then the
// existing animated logo + SUBSCRIBE end card (standing rule; R10 waits for Waqas).
import React from 'react';
import {AbsoluteFill, Audio, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import {EndCard} from './Reel';

const FPS = 60;
export const END74 = 1.8;
const MONO = "'JetBrains Mono', monospace";
const ease = Easing.bezier(0.22, 1, 0.36, 1);
const io = Easing.bezier(0.45, 0, 0.2, 1);
const pr = (u: number, s: number, d = 0.45, e = ease) => interpolate(u, [s, s + d], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: e});
const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
const C = {amber: '#F5B83D', green: '#34D399', red: '#F87171', cyan: '#38BDF8', violet: '#A78BFA', ink: '#F3F5F8', sub: '#A3AEBD', card: '#0F141C', line: '#2A3442'};

export type Beat = {id: string; layout: string; t: number; end: number; text: string; w: [number, number, string][]; head: string; hs: number; chap: string; vig: string};
export type BeatsSpec = {audio?: string; dur: number; beats: Beat[]; theme: any; kicker: string};

const glow = (c: string, s = 1) => ({border: `3px solid ${c}`, boxShadow: `0 0 ${30 * s}px ${c}66, inset 0 0 ${22 * s}px ${c}22`});
const Box: React.FC<{x: number; y: number; w: number; h: number; c?: string; bg?: string; r?: number; s?: number; style?: React.CSSProperties; children?: React.ReactNode}> = ({x, y, w, h, c = C.cyan, bg = C.card, r = 24, s = 1, style, children}) => (
  <div style={{position: 'absolute', left: x, top: y, width: w, height: h, borderRadius: r, background: bg, boxSizing: 'border-box', ...glow(c, s), ...style}}>{children}</div>);
const Txt: React.FC<{x: number; y: number; w?: number; size: number; c?: string; wt?: number; mono?: boolean; al?: 'left' | 'center' | 'right'; style?: React.CSSProperties; children?: React.ReactNode}> = ({x, y, w, size, c = C.ink, wt = 800, mono, al = 'left', style, children}) => (
  <div style={{position: 'absolute', left: x, top: y, width: w, fontSize: size, fontWeight: wt, color: c, fontFamily: mono ? MONO : 'Inter', textAlign: al, lineHeight: 1.12, whiteSpace: 'nowrap', letterSpacing: mono ? 0 : -0.5, ...style}}>{children}</div>);
const Check: React.FC<{x: number; y: number; s?: number; c?: string; k: number}> = ({x, y, s = 56, c = C.green, k}) => (
  <svg style={{position: 'absolute', left: x, top: y, overflow: 'visible'}} width={s} height={s} viewBox="0 0 56 56">
    <circle cx={28} cy={28} r={26} fill={c + '22'} stroke={c} strokeWidth={3} opacity={k}/>
    <path d="M16 29 L25 38 L41 19" fill="none" stroke={c} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={40} strokeDashoffset={40 * (1 - k)}/>
  </svg>);
const Dot: React.FC<{x: number; y: number; c: string; r?: number; o?: number}> = ({x, y, c, r = 18, o = 1}) => (
  <div style={{position: 'absolute', left: x - r, top: y - r, width: 2 * r, height: 2 * r, borderRadius: r, background: c, boxShadow: `0 0 26px ${c}, 0 0 8px #fff8`, opacity: o}}/>);
const Line: React.FC<{d: string; c: string; k?: number; len?: number; wdt?: number; dash?: boolean}> = ({d, c, k = 1, len = 1400, wdt = 5, dash}) => (
  <svg style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}} width={1} height={1}>
    <path d={d} fill="none" stroke={c} strokeWidth={wdt} strokeLinecap="round" strokeDasharray={dash ? '14 14' : len} strokeDashoffset={dash ? 0 : len * (1 - k)} opacity={0.85}/>
  </svg>);
// cubic ease travel along a straight segment
const along = (k: number, a: [number, number], b: [number, number]) => [lerp(a[0], b[0], k), lerp(a[1], b[1], k)];

// Code editor prop (F1 grammar reused as a beat): tabs, line numbers, >=40px mono, <=6 lines
const Editor: React.FC<{x: number; y: number; w: number; h: number; tab: string; c: string; children?: React.ReactNode}> = ({x, y, w, h, tab, c, children}) => (
  <Box x={x} y={y} w={w} h={h} c={c} bg="#0D1117" r={26} style={{overflow: 'hidden'}}>
    <div style={{height: 78, background: '#161B22', display: 'flex', alignItems: 'center', gap: 14, padding: '0 26px', borderBottom: '2px solid #222a35'}}>
      {['#F87171', '#FBBF24', '#34D399'].map(k => <div key={k} style={{width: 20, height: 20, borderRadius: 10, background: k}}/>)}
      <div style={{marginLeft: 22, padding: '8px 22px', background: '#0D1117', borderRadius: '12px 12px 0 0', borderBottom: `4px solid ${c}`, fontFamily: MONO, fontSize: 40, color: C.ink}}>{tab}</div>
    </div>
    {children}
  </Box>);

const Phone: React.FC<{x: number; y: number; w: number; h: number; c?: string; o?: number; children?: React.ReactNode}> = ({x, y, w, h, c = C.violet, o = 1, children}) => (
  <div style={{position: 'absolute', left: x, top: y, width: w, height: h, borderRadius: w * 0.13, background: '#05070A', border: '10px solid #1F2633', boxShadow: `0 0 40px ${c}55`, overflow: 'hidden', opacity: o}}>
    <div style={{position: 'absolute', left: w / 2 - 70, top: 18, width: 140, height: 34, borderRadius: 17, background: '#000'}}/>
    {children}
  </div>);

// ------------------------------- beat layouts -------------------------------
type LP = {u: number; B: Beat; d: number};
const cue = (B: Beat, i: number) => B.w[Math.max(0, Math.min(i, B.w.length - 1))][0];

const SplitHook: React.FC<LP> = ({u, B}) => {
  const fl = pr(u, cue(B, 5) - 0.05, 0.9);  // "fluff?" -> UML puffs away
  const k5 = 1 + 0.06 * Math.sin(u * 5);
  const uml = [['Subject', 90, 560], ['Observer', 90, 760], ['Context', 90, 960]] as const;
  return (<>
    <div style={{position: 'absolute', left: 0, top: 500, width: 490, height: 1135, background: 'linear-gradient(180deg,#3A1117,#1C0A0D)'}}/>
    <div style={{position: 'absolute', left: 490, top: 500, width: 590, height: 1135, background: 'linear-gradient(180deg,#0E3526,#081A13)'}}/>
    <div style={{position: 'absolute', left: 486, top: 500, width: 8, height: 1135, background: C.amber, boxShadow: `0 0 24px ${C.amber}`}}/>
    <Txt x={60} y={530} size={40} c="#FCA5A5" mono wt={700}>TEXTBOOK</Txt>
    <Txt x={530} y={530} size={40} c="#6EE7B7" mono wt={700}>YOUR CODE</Txt>
    {uml.map(([n, x, y], i) => { const dy = -fl * (120 + i * 60); const o = 1 - 0.75 * fl; return (
      <div key={n} style={{position: 'absolute', left: x + Math.sin(u * 3 + i) * 6 * fl, top: y + 40 + dy, width: 340, height: 150, border: '3px solid #FCA5A5', borderRadius: 8, background: '#2A0F14', opacity: o, filter: `blur(${fl * 3}px)`}}>
        <div style={{height: 64, borderBottom: '3px solid #FCA5A588', fontSize: 38, fontWeight: 800, color: '#FECACA', display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{n}</div>
        <div style={{fontFamily: MONO, fontSize: 40, color: '#FCA5A5', padding: '8px 18px'}}>+ update()</div>
      </div>); })}
    <Txt x={40} y={1300} w={450} al="center" size={104} wt={900} c={C.red} style={{textShadow: `0 0 30px ${C.red}88`}}>FLUFF?</Txt>
    <Txt x={494} y={590} w={446} al="center" size={420} wt={900} c={C.amber} style={{transform: `scale(${k5})`, textShadow: `0 0 50px ${C.amber}99`, lineHeight: 1}}>5</Txt>
    <Txt x={494} y={1090} w={446} al="center" size={52} wt={800}>patterns you</Txt>
    <Txt x={494} y={1160} w={446} al="center" size={52} wt={800} c={C.green}>already ship</Txt>
    <Txt x={494} y={1330} w={446} al="center" size={40} wt={600} mono c="#A7F3D0">S · F · O · S · A</Txt>
  </>);
};

const Count5: React.FC<LP> = ({u, B}) => {
  const n = Math.min(5, Math.floor(interpolate(u, [0.05, 1.0], [0, 5.99], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})));
  const flip = pr(u, cue(B, 6) - 0.05, 0.4);
  const L = ['S', 'F', 'O', 'S', 'A'];
  return (<>
    <Txt x={40} y={560} w={900} al="center" size={360} wt={900} c={C.amber} mono style={{lineHeight: 1, textShadow: `0 0 60px ${C.amber}88`}}>{n}</Txt>
    <Txt x={40} y={960} w={900} al="center" size={44} wt={700} mono c={C.sub}>PATTERNS IN YOUR CODE</Txt>
    {L.map((l, i) => { const on = n > i; const k = pr(u, 0.05 + i * 0.19, 0.25); return (
      <Box key={i} x={115 + i * 154} y={1100} w={136} h={260} c={on ? C.amber : C.line} bg={on ? '#2A1F08' : C.card} r={20} s={on ? 1 : 0.2} style={{transform: `translateY(${(1 - k) * 30}px)`}}>
        <div style={{position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 110, fontWeight: 900, color: on ? C.amber : '#334155', transform: `rotateY(${(1 - flip) * 0}deg) scale(${1 + 0.12 * flip * Math.sin(Math.PI * pr(u, cue(B, 6) + i * 0.06, 0.3))})`}}>{l}</div>
      </Box>); })}
    <div style={{position: 'absolute', left: 115, top: 1410, width: 752, height: 18, borderRadius: 9, background: '#1E2632'}}/>
    <div style={{position: 'absolute', left: 115, top: 1410, width: 752 * n / 5, height: 18, borderRadius: 9, background: C.amber, boxShadow: `0 0 18px ${C.amber}`}}/>
  </>);
};

const SingletonRoutes: React.FC<LP> = ({u, B}) => {
  const mods = ['api.py', 'worker.py', 'cli.py'];
  const cy = 1010; const box = {x: 380, y: 700, w: 540, h: 620};
  return (<>
    {mods.map((m, i) => { const y = 700 + i * 230; const k = pr(u, 0.05 + i * 0.08, 0.35); const go = pr(u, cue(B, 1) - 0.1 + i * 0.22, 0.6, io); const [dx, dy] = along(go, [300, y + 70], [box.x, cy + (i - 1) * 60]); const lit = go >= 1;
      return (<React.Fragment key={m}>
        <Line d={`M300 ${y + 70} L${box.x} ${cy + (i - 1) * 60}`} c={lit ? C.amber : '#3B4757'} k={k} len={420}/>
        <Box x={50} y={y} w={250} h={140} c={C.cyan} r={20} style={{opacity: k, transform: `translateX(${(1 - k) * -40}px)`}}>
          <Txt x={0} y={46} w={244} al="center" size={40} mono wt={600}>{m}</Txt>
        </Box>
        {go > 0 && go < 1 && <Dot x={dx} y={dy} c={C.amber}/>}
      </React.Fragment>); })}
    {(() => { const k = pr(u, 0.2, 0.45); const hit = Math.max(...[0, 1, 2].map(i => { const a = cue(B, 1) - 0.1 + i * 0.22 + 0.6; return Math.max(0, 1 - Math.abs(u - a) / 0.25); })); return (
      <Box x={box.x} y={box.y} w={box.w} h={box.h} c={C.amber} bg="#1D1607" r={30} s={1 + hit} style={{opacity: k, transform: `scale(${(0.9 + 0.1 * k) * (1 + 0.03 * hit)})`}}>
        <Txt x={0} y={60} w={534} al="center" size={84} wt={900} c={C.amber}>Config</Txt>
        <Txt x={0} y={180} w={534} al="center" size={40} mono c={C.sub}>db_url, debug</Txt>
        <div style={{position: 'absolute', left: 50, top: 280, width: 434, height: 2, background: '#5A4410'}}/>
        <Txt x={0} y={330} w={534} al="center" size={40} mono c={C.ink}>instances</Txt>
        <Txt x={0} y={372} w={534} al="center" size={220} wt={900} mono c={C.amber} style={{lineHeight: 1}}>1</Txt>
      </Box>); })()}
  </>);
};

const EditorSame: React.FC<LP> = ({u, B}) => {
  const lines: [string, number, string?][] = [['a = Config.get()', 0.05, '0x7f3a'], ['b = Config.get()', cue(B, 2) - 0.1, '0x7f3a'], ['a is b', cue(B, 5) - 0.15]];
  const tr = pr(u, cue(B, 8) - 0.1, 0.35);
  return (<Editor x={110} y={560} w={760} h={900} tab="app.py" c={C.cyan}>
    {lines.map(([s, at, addr], i) => { const n = Math.floor(interpolate(u, [at, at + 0.45], [0, s.length], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})); const ak = pr(u, at + 0.5, 0.3); return (
      <div key={i} style={{position: 'absolute', left: 0, top: 130 + i * 120, height: 100, width: 754, display: 'flex', alignItems: 'center', fontFamily: MONO, fontSize: 42, background: i < 2 && ak > 0 ? `rgba(56,189,248,${0.10 * ak})` : 'transparent'}}>
        <span style={{width: 66, textAlign: 'right', color: '#4B5563', marginRight: 26}}>{i + 1}</span>
        <span style={{color: C.ink, whiteSpace: 'pre'}}>{s.slice(0, n)}</span>
        {addr && <span style={{marginLeft: 24, color: C.amber, opacity: ak, fontSize: 40}}>→ {addr}</span>}
      </div>); })}
    <div style={{position: 'absolute', left: 92, top: 520, height: 100, display: 'flex', alignItems: 'center', gap: 26, opacity: tr, transform: `scale(${0.7 + 0.3 * tr})`, transformOrigin: 'left center'}}>
      <span style={{fontFamily: MONO, fontSize: 44, color: '#6B7280'}}>&gt;&gt;&gt;</span>
      <span style={{fontFamily: MONO, fontSize: 64, fontWeight: 800, color: C.green, padding: '6px 30px', borderRadius: 16, ...glow(C.green)}}>True</span>
    </div>
    <Txt x={92} y={690} size={40} wt={700} c={C.sub} style={{opacity: tr}}>same object, same address</Txt>
  </Editor>);
};

const Gear: React.FC<{x: number; y: number; r: number; a: number; c: string}> = ({x, y, r, a, c}) => (
  <svg style={{position: 'absolute', left: x - r, top: y - r}} width={2 * r} height={2 * r} viewBox="-50 -50 100 100">
    <g transform={`rotate(${a})`}>{Array.from({length: 8}).map((_, i) => <rect key={i} x={-7} y={-48} width={14} height={20} rx={3} fill={c} transform={`rotate(${i * 45})`}/>)}
      <circle r={32} fill="none" stroke={c} strokeWidth={12}/><circle r={9} fill={c}/></g>
  </svg>);
const FactoryMachine: React.FC<LP> = ({u, B}) => {
  const inK = pr(u, cue(B, 1) - 0.1, 0.55, io); const outK = pr(u, cue(B, 7) - 0.15, 0.55);
  const spin = u * 140 + 200 * pr(u, cue(B, 4), 0.8);
  const ok = pr(u, cue(B, 9), 0.35);
  return (<>
    <Box x={340} y={560} w={300} h={110} c={C.amber} bg="#221A08" r={55} style={{transform: `translate(0px, ${inK * 300}px) scale(${1 - 0.4 * inK})`, opacity: 1 - pr(u, cue(B, 1) + 0.4, 0.15)}}>
      <Txt x={0} y={26} w={294} al="center" size={48} mono wt={700} c={C.amber}>"card"</Txt>
    </Box>
    <Box x={120} y={780} w={740} h={420} c={C.cyan} bg="#0B1824" r={34} s={1 + 0.6 * Math.sin(Math.PI * pr(u, cue(B, 4), 0.8))}>
      <Gear x={130} y={210} r={90} a={spin} c={C.cyan}/>
      <Gear x={250} y={300} r={56} a={-spin * 1.6} c="#7DD3FC"/>
      <Txt x={330} y={150} size={56} wt={900}>Payment</Txt>
      <Txt x={330} y={220} size={56} wt={900} c={C.cyan}>Factory</Txt>
    </Box>
    {[0, 1, 2].map(i => <div key={i} style={{position: 'absolute', left: 300 + i * 160, top: 1200, width: 100, height: 30, background: '#1E293B', borderRadius: '0 0 12px 12px'}}/>)}
    <Box x={150} y={1250} w={680} h={200} c={C.green} bg="#0A2018" r={28} style={{opacity: outK, transform: `translateY(${(1 - outK) * -160}px) scale(${0.6 + 0.4 * outK})`}}>
      <Txt x={40} y={30} size={40} mono c="#6EE7B7">new object</Txt>
      <Txt x={40} y={88} size={72} wt={900} c={C.green}>CardPayment</Txt>
      <Check x={570} y={66} s={70} k={ok}/>
    </Box>
  </>);
};

const EditorCheckout: React.FC<LP> = ({u, B}) => {
  const vals = ['"card"', '"paypal"', '"upi"']; const vi = Math.min(2, Math.floor(Math.max(0, u - 0.35) / 0.6));
  const sw = pr(u, 0.35 + vi * 0.6, 0.2);
  const band = pr(u, cue(B, 1), 0.5);
  return (<Editor x={110} y={560} w={760} h={860} tab="checkout.py" c={C.green}>
    {[['m = user.pick()', 0], ['pay = factory.create(m)', 1], ['pay.charge(total)', 2]].map(([s, i]: any) => (
      <div key={i} style={{position: 'absolute', left: 0, top: 130 + i * 120, height: 100, width: 754, display: 'flex', alignItems: 'center', fontFamily: MONO, fontSize: 42}}>
        {i === 2 && <div style={{position: 'absolute', left: 84, top: 0, height: 100, width: 640 * band, background: 'rgba(52,211,153,0.16)', borderLeft: `6px solid ${C.green}`}}/>}
        <span style={{width: 60, textAlign: 'right', color: '#4B5563', marginRight: 30, position: 'relative'}}>{i + 1}</span>
        <span style={{color: i === 2 ? C.green : C.ink, position: 'relative', whiteSpace: 'pre'}}>{s}</span>
      </div>))}
    <div style={{position: 'absolute', left: 90, top: 520, display: 'flex', gap: 22, alignItems: 'center'}}>
      <span style={{fontFamily: MONO, fontSize: 40, color: C.sub}}>m =</span>
      <span style={{fontFamily: MONO, fontSize: 54, fontWeight: 800, color: C.amber, padding: '6px 28px', borderRadius: 16, ...glow(C.amber), opacity: 0.4 + 0.6 * sw, transform: `translateY(${(1 - sw) * 20}px)`}}>{vals[vi]}</span>
    </div>
    <Txt x={90} y={660} size={44} wt={800} c={C.green} style={{opacity: band}}>line 3 never changes</Txt>
  </Editor>);
};

const ObserverFanout: React.FC<LP> = ({u, B}) => {
  const ev = {x: 490, y: 760}; const fire = cue(B, 1) - 0.05; const L = [['Email', 'receipt', 195], ['Stock', 'stock -1', 490], ['Analytics', '+1 sale', 785]] as const;
  return (<>
    <div style={{position: 'absolute', left: 40, top: 500, width: 900, height: 1135, overflow: 'hidden'}}>{[0, 1, 2].map(i => { const k = pr(u, fire + i * 0.35, 1.2, Easing.out(Easing.quad)); return k > 0 && k < 1 ? <div key={i} style={{position: 'absolute', left: ev.x - 40 - 260 * (0.6 + 2.2 * k), top: ev.y - 500 - 260 * (0.6 + 2.2 * k), width: 520 * (0.6 + 2.2 * k), height: 520 * (0.6 + 2.2 * k), borderRadius: '50%', border: `4px solid ${C.amber}`, opacity: 1 - k}}/> : null; })}</div>
    <Box x={ev.x - 300} y={ev.y - 90} w={600} h={180} c={C.amber} bg="#241B08" r={90} s={1 + Math.sin(Math.PI * pr(u, fire, 0.5))}>
      <Txt x={0} y={20} w={594} al="center" size={40} mono c="#FCD34D">EVENT</Txt>
      <Txt x={0} y={66} w={594} al="center" size={68} wt={900} c={C.amber}>OrderPlaced</Txt>
    </Box>
    {L.map(([n, s, x], i) => { const a = cue(B, 5) - 0.25 + i * 0.18; const go = pr(u, a, 0.5, io); const lit = pr(u, a + 0.5, 0.3); const [dx, dy] = along(go, [ev.x, ev.y + 90], [x, 1120]); return (<React.Fragment key={n}>
      <Line d={`M${ev.x} ${ev.y + 90} L${x} 1120`} c={lit > 0 ? C.green : '#3B4757'} k={pr(u, 0.1, 0.5)} len={600}/>
      {go > 0 && go < 1 && <Dot x={dx} y={dy} c={C.amber}/>}
      <Box x={x - 135} y={1120} w={270} h={300} c={lit > 0 ? C.green : '#3B4757'} bg={lit > 0 ? '#0A2018' : C.card} r={24} s={lit}>
        <Txt x={0} y={40} w={264} al="center" size={46} wt={900} c={lit > 0 ? C.ink : C.sub}>{n}</Txt>
        <Check x={104} y={124} s={56} k={lit}/>
        <Txt x={0} y={212} w={264} al="center" size={40} wt={700} c="#6EE7B7" style={{opacity: lit}}>{s}</Txt>
      </Box></React.Fragment>); })}
  </>);
};

const Notif: React.FC<{k: number; w: number; small?: boolean}> = ({k, w, small}) => (
  <div style={{position: 'absolute', left: 18, top: 290, width: w - 56, borderRadius: 26, background: '#1E2430', padding: '20px 24px', boxSizing: 'border-box', opacity: k, transform: `translateY(${(1 - k) * -120}px)`, boxShadow: '0 10px 30px #0008'}}>
    <div style={{display: 'flex', alignItems: 'center', gap: 14, fontSize: 38, color: C.sub, fontWeight: 600}}><div style={{width: 34, height: 34, borderRadius: 9, background: '#EF4444'}}/>YouTube · now</div>
    <div style={{fontSize: small ? 34 : 40, fontWeight: 800, color: C.ink, marginTop: 10}}>New video uploaded</div>
    {!small && <div style={{fontSize: 40, fontWeight: 700, color: '#C4B5FD', marginTop: 6}}>Design Patterns</div>}
  </div>);
const PhoneNotify: React.FC<LP> = ({u, B}) => {
  const up = pr(u, 0.15, 0.3); const n1 = pr(u, cue(B, 3) - 0.1, 0.4); const n2 = pr(u, cue(B, 5) - 0.1, 0.4); const n3 = pr(u, cue(B, 5) + 0.25, 0.4);
  const pk = (k: number) => k > 0 && k < 1 ? 1 : 0;
  return (<>
    <Box x={360} y={520} w={360} h={100} c={C.violet} bg="#1A1330" r={50} s={1 + up} style={{transform: `scale(${1 - 0.1 * Math.sin(Math.PI * up)})`}}>
      <Txt x={0} y={24} w={354} al="center" size={44} wt={900} c="#DDD6FE">Upload</Txt>
    </Box>
    {[[40, n2], [620, n3]].map(([x, k], i) => (
      <div key={i} style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, transform: `rotate(${i ? 5 : -5}deg)`, transformOrigin: `${(x as number) + 160}px 1100px`}}><Phone x={x as number} y={780} w={320} h={640} c={C.violet} o={0.6}>
        <Txt x={0} y={90} w={300} al="center" size={76} wt={800}>9:41</Txt>
        <div style={{position: 'absolute', left: 16, top: 220, width: 268, height: 110, borderRadius: 22, background: '#2A3242', boxShadow: `0 0 30px ${C.red}55`, display: 'flex', alignItems: 'center', gap: 14, padding: '0 20px', boxSizing: 'border-box', opacity: k as number, transform: `translateY(${(1 - (k as number)) * -80}px)`}}>
          <div style={{width: 30, height: 30, borderRadius: 8, background: '#EF4444', flexShrink: 0}}/><div style={{position: 'absolute', left: i ? 20 : 150, width: 90, height: 16, borderRadius: 8, background: '#64748B'}}/></div>
      </Phone></div>))}
    <Phone x={270} y={660} w={540} h={940} c={C.violet}>
      <Txt x={0} y={90} w={520} al="center" size={130} wt={800}>9:41</Txt>
      <Txt x={0} y={240} w={520} al="center" size={40} wt={600} c={C.sub}>subscriber's phone</Txt>
      <div style={{position: 'absolute', left: 0, top: 60, width: 540}}><Notif k={n1} w={540}/></div>
    </Phone>
    <Line d="M540 620 L540 660" c={C.violet} k={up}/>
  </>);
};

const StrategyToggle: React.FC<LP> = ({u, B}) => {
  const opts = ['Standard', 'Express', 'Pickup']; const prices = [4.99, 14.99, 0];
  const s1 = cue(B, 1) - 0.1, s2 = cue(B, 4) - 0.05; const sel = u < s1 ? 0 : u < s2 ? 1 : 2;
  const kx = u < s1 ? 0 : u < s2 ? pr(u, s1, 0.35) : 1 + pr(u, s2, 0.35);
  const from = sel === 0 ? 4.99 : prices[sel - 1]; const kk = sel === 0 ? 1 : pr(u, sel === 1 ? s1 : s2, 0.5);
  const price = lerp(from, prices[sel], kk);
  const band = pr(u, cue(B, 6) - 0.1, 0.4);
  return (<Box x={110} y={560} w={760} h={960} c={C.cyan} bg="#0B1622" r={34}>
    <Txt x={40} y={44} size={40} mono c={C.sub}>SHIPPING STRATEGY</Txt>
    <div style={{position: 'absolute', left: 36, top: 130, width: 682, height: 120, borderRadius: 60, background: '#162233'}}/>
    <div style={{position: 'absolute', left: 44 + kx * 224, top: 138, width: 218, height: 104, borderRadius: 52, background: C.amber, boxShadow: `0 0 28px ${C.amber}88`}}/>
    {opts.map((o, i) => <Txt key={o} x={44 + i * 224} y={166} w={218} al="center" size={40} wt={800} c={sel === i ? '#1A1204' : C.sub}>{o}</Txt>)}
    <Txt x={0} y={330} w={754} al="center" size={200} wt={900} c={C.amber} style={{lineHeight: 1, letterSpacing: -6, textShadow: `0 0 40px ${C.amber}66`}}>${price.toFixed(2)}</Txt>
    <div style={{position: 'absolute', left: 36, top: 640, width: 682, height: 2, background: '#22324A'}}/>
    <Txt x={40} y={680} size={40} mono c={C.sub}>caller:</Txt>
    <div style={{position: 'absolute', left: 36, top: 740, width: 682, height: 110, borderRadius: 18, background: `rgba(52,211,153,${0.16 * band})`, borderLeft: `6px solid ${band > 0 ? C.green : '#22324A'}`}}/>
    <Txt x={64} y={770} size={40} mono wt={600} c={band > 0.5 ? C.green : C.ink}>total = cart + ship.cost()</Txt>
  </Box>);
};

const MapsRoute: React.FC<LP> = ({u, B}) => {
  const modes = [['Drive', '12 min', C.cyan, 'M180 1340 C 260 1100, 520 1180, 560 960 S 760 760, 800 700'], ['Walk', '48 min', C.green, 'M180 1340 L 180 1060 L 420 1060 L 420 820 L 800 820 L 800 700'], ['Bike', '20 min', C.amber, 'M180 1340 C 360 1300, 360 980, 600 1000 S 700 760, 800 700']] as const;
  const ts = [cue(B, 3) - 0.1, cue(B, 4) - 0.1, cue(B, 6) - 0.1]; let m = 0; ts.forEach((x, i) => { if (u >= x) m = i; });
  const k = pr(u, u < ts[0] ? 0.05 : ts[m], 0.45, io);
  return (<Box x={110} y={560} w={760} h={1000} c={modes[m][2]} bg="#0A0F16" r={34} style={{overflow: 'hidden'}}>
    <svg style={{position: 'absolute', left: -110, top: -560}} width={1080} height={1920}>
      {Array.from({length: 8}).map((_, i) => <line key={'h' + i} x1={70} x2={910} y1={720 + i * 110} y2={720 + i * 110 + (i % 2) * 30} stroke="#1B2533" strokeWidth={16}/>)}
      {Array.from({length: 6}).map((_, i) => <line key={'v' + i} y1={560} y2={1560} x1={150 + i * 150} x2={150 + i * 150 - (i % 2) * 40} stroke="#1B2533" strokeWidth={16}/>)}
      <path d={modes[m][3]} fill="none" stroke={modes[m][2]} strokeWidth={16} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={1400} strokeDashoffset={1400 * (1 - k)} style={{filter: `drop-shadow(0 0 12px ${modes[m][2]})`}}/>
      <circle cx={180} cy={1340} r={26} fill={C.ink}/><circle cx={800} cy={700} r={30} fill={C.red}/>
    </svg>
    <div style={{position: 'absolute', left: 30, top: 28, display: 'flex', gap: 16}}>
      {modes.map(([n, , c], i) => <div key={n} style={{padding: '14px 30px', borderRadius: 40, fontSize: 42, fontWeight: 800, background: i === m ? c : '#18212D', color: i === m ? '#071018' : C.sub}}>{n}</div>)}
    </div>
    <Txt x={380} y={850} size={84} wt={900} c={modes[m][2]} style={{opacity: k, textShadow: '0 4px 20px #000'}}>{modes[m][1]}</Txt>
  </Box>);
};

const _Plug: React.FC<{x: number; y: number; c: string}> = ({x, y, c}) => (<div style={{position: 'absolute', left: x, top: y}}>
  <div style={{position: 'absolute', left: 0, top: 0, width: 200, height: 220, borderRadius: 30, background: '#1A2230', ...glow(c)}}/>
  {[60, 140].map(yy => <div key={yy} style={{position: 'absolute', left: 196, top: yy - 14, width: 70, height: 28, borderRadius: 14, background: '#CBD5E1'}}/>)}
  <div style={{position: 'absolute', left: -130, top: 98, width: 130, height: 24, background: '#334155', borderRadius: 12}}/>
</div>);
const AdapterPlug: React.FC<LP> = ({u, B}) => {
  const a = pr(u, cue(B, 1) - 0.1, 0.5, io); const b = pr(u, cue(B, 5) - 0.1, 0.5, io); const fit = pr(u, cue(B, 7) - 0.05, 0.35);
  return (<>
    <Txt x={60} y={640} size={40} mono c="#7DD3FC">old interface</Txt>
    <Txt x={940 - 330} y={640} w={330} al="right" size={40} mono c="#6EE7B7">new interface</Txt>
    <div style={{position: 'absolute', left: 0, top: 0, transform: `translateX(${a * 70 + b * 140}px)`}}>
      <div style={{position: 'absolute', left: 60, top: 820, width: 220, height: 280, borderRadius: 34, background: '#10202E', ...glow(C.cyan)}}>
        <Txt x={0} y={110} w={214} al="center" size={40} wt={900} c="#7DD3FC">Legacy</Txt></div>
      {[880, 1010].map(yy => <div key={yy} style={{position: 'absolute', left: 276, top: yy, width: 80, height: 30, borderRadius: 15, background: '#CBD5E1'}}/>)}
    </div>
    <div style={{position: 'absolute', left: 0, top: 0, transform: `translateX(${b * 140}px)`}}>
      <Box x={350} y={790} w={250} h={340} c={C.amber} bg="#241B08" r={30} s={1 + 0.8 * a * (1 - b)}>
        <Txt x={0} y={135} w={244} al="center" size={44} wt={900} c={C.amber}>Adapter</Txt>
      </Box>
      {[870, 1020].map(yy => <div key={yy} style={{position: 'absolute', left: 596, top: yy, width: 80, height: 34, background: C.amber, borderRadius: '0 8px 8px 0'}}/>)}
    </div>
    <Box x={760} y={740} w={180} h={440} c={fit > 0 ? C.green : '#475569'} bg={fit > 0 ? '#0A2018' : '#111827'} r={26} s={0.3 + fit}>
      {[124, 274].map(yy => <div key={yy} style={{position: 'absolute', left: 0, top: yy, width: 70, height: 40, background: '#000', borderRadius: '0 8px 8px 0'}}/>)}
      <Txt x={0} y={380} w={174} al="center" size={40} wt={800} c="#6EE7B7">New</Txt>
    </Box>
    <Txt x={40} y={1270} w={900} al="center" size={84} wt={900} c={C.green} style={{opacity: fit, transform: `scale(${0.8 + 0.2 * fit})`}}>it fits</Txt>
    <Txt x={40} y={1390} w={900} al="center" size={42} wt={700} c={C.sub} style={{opacity: fit}}>neither side was rewritten</Txt>
  </>);
};

const XmlToJson: React.FC<LP> = ({u, B}) => {
  const go = pr(u, cue(B, 5) - 0.1, 0.9, io); const js = pr(u, cue(B, 8) - 0.2, 0.4);
  const n = Math.floor(interpolate(u, [cue(B, 8) - 0.2, cue(B, 8) + 0.5], [0, 14], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
  return (<>
    <Box x={110} y={560} w={760} h={260} c={C.red} bg="#1F0D10" r={26}>
      <Txt x={40} y={28} size={40} mono c="#FCA5A5">LegacyERP.fetch()</Txt>
      <Txt x={40} y={110} size={56} mono wt={600} c={C.ink}>{'<order id="7"/>'}</Txt>
    </Box>
    <Line d="M490 820 L490 1180" c={C.amber} k={1} dash/>
    {go > 0 && go < 1 && <Dot x={490} y={lerp(830, 1180, go)} c={go < 0.5 ? C.red : C.green} r={22}/>}
    <Box x={240} y={920} w={500} h={150} c={C.amber} bg="#241B08" r={75} s={1 + Math.sin(Math.PI * go)}>
      <Txt x={0} y={42} w={494} al="center" size={60} wt={900} c={C.amber}>OrderAdapter</Txt>
    </Box>
    <Box x={110} y={1190} w={760} h={300} c={C.green} bg="#0A2018" r={26} style={{opacity: 0.35 + 0.65 * js}}>
      <Txt x={40} y={28} size={40} mono c="#6EE7B7">getOrder(): JSON</Txt>
      <Txt x={40} y={110} size={64} mono wt={700} c={C.green}>{'{"id": 7}'.slice(0, Math.min(9, n))}</Txt>
      <Check x={640} y={110} s={70} k={pr(u, cue(B, 9) - 0.1, 0.3)}/>
    </Box>
  </>);
};

const BookDots: React.FC<LP> = ({u, B}) => {
  const fill = interpolate(u, [0.1, 1.5], [0, 23], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}); const hi = pr(u, cue(B, 6) - 0.1, 0.5);
  const five = [0, 3, 9, 15, 20];
  return (<>
    <div style={{position: 'absolute', left: 70, top: 560, width: 330, height: 440, borderRadius: '10px 24px 24px 10px', background: 'linear-gradient(160deg,#3B2A10,#1A1206)', borderLeft: '22px solid #6B4E16', boxShadow: `0 0 34px ${C.amber}44`, transform: `rotate(${-4 + 4 * pr(u, cue(B, 5) - 0.1, 0.5)}deg)`}}>
      <Txt x={24} y={40} size={40} wt={900} c={C.amber}>Design</Txt>
      <Txt x={24} y={90} size={40} wt={900} c={C.amber}>Patterns</Txt>
      <Txt x={24} y={240} size={64} wt={900} mono c={C.ink} style={{opacity: 0.4 + 0.6 * pr(u, cue(B, 5) - 0.1, 0.3)}}>1994</Txt>
      <Txt x={24} y={350} size={40} wt={700} c={C.sub}>Gang of Four</Txt>
    </div>
    <Txt x={450} y={540} w={490} al="center" size={260} wt={900} mono c={C.amber} style={{lineHeight: 1, textShadow: `0 0 50px ${C.amber}66`}}>{Math.round(fill)}</Txt>
    <Txt x={450} y={820} w={490} al="center" size={42} wt={700} c={C.sub}>patterns in the book</Txt>
    {Array.from({length: 23}).map((_, i) => { const on = fill > i; const h5 = five.includes(i) ? hi : 0; return (
      <div key={i} style={{position: 'absolute', left: 135 + (i % 7) * 110, top: 1080 + Math.floor(i / 7) * 110, width: 74, height: 74, borderRadius: 37, background: h5 > 0 ? C.green : on ? '#4B5A6E' : '#18202B', boxShadow: h5 > 0 ? `0 0 ${30 * h5}px ${C.green}` : 'none', transform: `scale(${on ? 1 + 0.25 * h5 : 0.6})`}}/>); })}
    <Txt x={40} y={1530} w={900} al="center" size={40} wt={800} c={C.green} style={{opacity: hi}}>our 5 are all in it</Txt>
  </>);
};

const SUM = [['Singleton', 'one instance', C.amber], ['Factory', 'builds objects', C.cyan], ['Observer', 'notifies listeners', C.violet], ['Strategy', 'swaps logic', '#60A5FA'], ['Adapter', 'makes it fit', C.green]] as const;
const SummaryStack: React.FC<LP> = ({u, B}) => (<>
  {SUM.map(([n, s, c], i) => { const k = pr(u, cue(B, i) - 0.12, 0.35); return (
    <Box key={n} x={110} y={540 + i * 200} w={760} h={170} c={c} r={26} s={k} style={{opacity: k, transform: `translateX(${(1 - k) * 220}px)`}}>
      <Txt x={34} y={50} size={56} mono wt={800} c={c}>{'0' + (i + 1)}</Txt>
      <Txt x={150} y={34} size={60} wt={900}>{n}</Txt>
      <Txt x={150} y={104} size={40} wt={600} c={C.sub}>{s}</Txt>
      <Check x={660} y={53} s={64} c={C.green} k={pr(u, cue(B, i) + 0.15, 0.3)}/>
    </Box>); })}
  <Txt x={40} y={1560} w={900} al="center" size={40} mono wt={700} c={C.amber}>{Math.min(5, [0, 1, 2, 3, 4].filter(i => u >= cue(B, i)).length)} / 5</Txt>
</>);

const PollQuiz: React.FC<LP> = ({u, B}) => {
  const chips = pr(u, cue(B, 4) - 0.1, 0.35); const pick = pr(u, cue(B, 7) - 0.1, 0.5, io); const post = pr(u, cue(B, 9) - 0.05, 0.3);
  const typed = 'Observer, in checkout'; const n = Math.floor(interpolate(u, [cue(B, 7) + 0.3, cue(B, 9) - 0.1], [0, typed.length], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
  return (<Box x={110} y={560} w={760} h={1000} c={C.violet} bg="#0E0B19" r={34}>
    <Txt x={44} y={40} size={44} wt={900}>Comments</Txt>
    <Txt x={44} y={104} size={40} wt={600} c={C.sub}>Which one did you use today?</Txt>
    <div style={{position: 'absolute', left: 40, top: 190, width: 674, height: 140, borderRadius: 20, background: '#1A1528', border: `3px solid ${post > 0 ? C.green : '#3B2F5C'}`}}>
      <Txt x={30} y={44} size={42} mono c={n ? C.ink : '#6B6290'}>{n ? typed.slice(0, n) : 'Add a comment...'}</Txt>
    </div>
    <div style={{position: 'absolute', left: 414, top: 360, width: 300, height: 100, borderRadius: 50, background: post > 0 ? C.green : '#3B2F5C', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 44, fontWeight: 900, color: post > 0 ? '#06210F' : C.sub, transform: `scale(${1 - 0.08 * Math.sin(Math.PI * post)})`}}>{post >= 1 ? 'Posted' : 'Comment'}</div>
    {SUM.map(([nm, , c], i) => { const col = i % 2, row = Math.floor(i / 2); const isPick = i === 2; const x = 40 + col * 350, y = 520 + row * 140; const px = isPick ? lerp(x, 60, pick) : x, py = isPick ? lerp(y, 220, pick) : y; return (
      <div key={nm} style={{position: 'absolute', left: px, top: py, width: 330, height: 110, borderRadius: 55, border: `3px solid ${c}`, background: c + '1F', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 44, fontWeight: 800, color: C.ink, opacity: chips * (isPick ? 1 - pick : 1), transform: `scale(${(0.7 + 0.3 * chips) * (isPick ? 1 - 0.5 * pick : 1)})`}}>{nm}</div>); })}
  </Box>);
};

const LAYOUTS: Record<string, React.FC<LP>> = {split_hook: SplitHook, count5: Count5, singleton_routes: SingletonRoutes, editor_same: EditorSame, factory_machine: FactoryMachine, editor_checkout: EditorCheckout, observer_fanout: ObserverFanout, phone_notify: PhoneNotify, strategy_toggle: StrategyToggle, maps_route: MapsRoute, adapter_plug: AdapterPlug, xml_to_json: XmlToJson, book_dots: BookDots, summary_stack: SummaryStack, poll_quiz: PollQuiz};

// headline: "*word*" segments in amber
const Head: React.FC<{s: string; size: number}> = ({s, size}) => (<>{s.split('*').map((p, i) => <span key={i} style={{color: i % 2 ? C.amber : C.ink}}>{p}</span>)}</>);

export const Beats: React.FC<BeatsSpec> = (S) => {
  const t = useCurrentFrame() / FPS; const BS = S.beats;
  const font = `@font-face{font-family:Inter;src:url(${staticFile('Inter.ttf')}) format('truetype');font-weight:100 900;}@font-face{font-family:'JetBrains Mono';src:url(${staticFile('JetBrainsMono.ttf')}) format('truetype');font-weight:100 900;}`;
  let bi = 0; BS.forEach((b, i) => { if (t >= b.t) bi = i; });
  const B = BS[bi];
  return (<AbsoluteFill style={{background: '#07090D', fontFamily: 'Inter', overflow: 'hidden'}}>
    <style>{font}</style>
    {S.audio && <Audio src={staticFile(S.audio)}/>}
    {t < S.dur && <>
      {BS.map((b, i) => { const nx = BS[i + 1]; const vis = t >= b.t - 0.001 && (!nx || t < nx.t + 0.2); if (!vis) return null;
        const inK = i === 0 ? 1 : pr(t - b.t, 0, 0.28); const outK = nx ? pr(t - nx.t, 0, 0.18) : 0; const Lc = LAYOUTS[b.layout];
        return (<AbsoluteFill key={b.id} style={{opacity: inK * (1 - outK), transform: `scale(${(0.94 + 0.06 * inK) * (1 + 0.04 * outK)})`}}>
          <AbsoluteFill style={{background: `radial-gradient(ellipse 80% 55% at 50% 58%, ${b.vig}33, transparent 70%)`}}/>
          <Lc u={t - b.t} B={b} d={(nx ? nx.t : S.dur) - b.t}/>
        </AbsoluteFill>); })}
      {/* chrome: progress bar + series kicker + chapter kicker (R11) */}
      <div style={{position: 'absolute', left: 40, top: 289, width: 900, height: 6, borderRadius: 3, background: '#1A212B'}}/>
      <div style={{position: 'absolute', left: 40, top: 289, width: 900 * Math.min(1, t / S.dur), height: 6, borderRadius: 3, background: C.amber}}/>
      <Txt x={40} y={308} size={34} mono wt={700} c="#8B96A6">{S.kicker}</Txt>
      <Txt x={540} y={308} w={400} al="right" size={34} mono wt={800} c={C.amber}>{B.chap}</Txt>
      {(() => { const k = bi === 0 ? 1 : pr(t - B.t, 0, 0.25); return (
        <div key={B.id} style={{position: 'absolute', left: 40, top: 372, width: 900, textAlign: 'center', fontSize: B.hs, fontWeight: 900, letterSpacing: -1.5, lineHeight: 1.1, whiteSpace: 'nowrap', color: C.ink, opacity: k, transform: `translateY(${(1 - k) * 22}px)`}}><Head s={B.head} size={B.hs}/></div>); })()}
    </>}
    {t >= S.dur && <EndCard T={S.theme} t={t - S.dur}/>}
  </AbsoluteFill>);
};
