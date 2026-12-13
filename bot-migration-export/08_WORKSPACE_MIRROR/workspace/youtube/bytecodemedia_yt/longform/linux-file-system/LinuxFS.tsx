// Long video: Linux file system (Nov 3 2026). 1920x1080 @60. Static camera. Look: charcoal-olive + green/amber.
import React from 'react';
import {AbsoluteFill, Audio, Img, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import {IconFolder, IconFileText, IconTerminal2, IconBell, IconCpu, IconDeviceFloppy, IconSettings, IconDatabase, IconUser, IconBan, IconLink} from '@tabler/icons-react';
import TL from './timeline.json';

const BG = '#0F1410', GRID = 'rgba(34,197,94,0.055)', CARD = '#161E18', CARD2 = '#1C2620', LINE = '#2A3A2F';
const G = '#22C55E', A = '#F59E0B', INK = '#ECF3EC', SUB = '#9DB2A3', RED = '#F87171';
const SANS = 'Inter, sans-serif', MONO = 'JBM, "DejaVu Sans Mono", monospace';
const ease = Easing.bezier(0.22, 1, 0.36, 1);
const P = (t: number, s: number, d = 0.6) => interpolate(t, [s, s + d], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
const rise = (p: number, dy = 30) => ({opacity: p, transform: `translateY(${(1 - p) * dy}px)`});
type W = {d: string; s: number}; type Sc = {id: string; start: number; end: number; vdur: number; words: W[]};
const SC: Sc[] = (TL as any).scenes; const TOTAL: number = (TL as any).total; const EC: number = (TL as any).endcard;
const nz = (s: string) => s.toLowerCase().replace(/[^a-z0-9/._-]/g, '').replace(/[.]$/, '');
const S = (id: string) => SC.find(x => x.id === id)!;
/** time of nth token in scene matching word */
const cue = (id: string, word: string, nth = 0): number => {
  const sc = S(id); let k = -1; const w = nz(word);
  for (const x of sc.words) { if (nz(x.d) === w || nz(x.d).replace(/[,:;?!]/g, '') === w) { k++; if (k === nth) return x.s; } }
  for (const x of sc.words) if (nz(x.d).includes(w)) return x.s;
  console.warn('CUE MISS', id, word); return sc.start;
};

// ---------- caption ----------
const KEY = ['nginx', 'ubuntu', 'root', 'symlink', 'kernel', 'programs', 'config', 'configuration', 'virtual', 'filesystem', 'hierarchy', 'standard', 'journalctl', 'type', 'shortcut', 'usr', 'merge', 'device', 'logs', 'like', 'subscribe', 'variable', 'programs:', 'process'];
const WARN = ['wrong', 'failed', 'bug', 'wiped', 'exception', 'use', 'down', 'strange'];
const chunks = (sc: Sc) => {
  const out: W[][] = []; let cur: W[] = [];
  sc.words.forEach((w, i) => {
    cur.push(w); const end = /[.?!,:]$/.test(w.d); const rest = sc.words.length - i - 1;
    if ((end && cur.length >= 4 && rest !== 1 && rest !== 2) || cur.length >= 7 || rest === 0) { out.push(cur); cur = []; }
  }); return out;
};
const ALL = SC.map(sc => chunks(sc)).flat();
const BEATS: number[] = []; SC.forEach(sc => sc.words.forEach((w, i) => { const n = nz(w.d).replace(/[,:;?!]/g, ''); const prev = sc.words[i - 1];
  if (i === 0 || /[.?!]$/.test(prev.d) || w.d.includes('/') || KEY.includes(n) || WARN.includes(n)) BEATS.push(w.s); }));
const beat = (t: number) => { let lb = -99; for (const b of BEATS) { if (b <= t) lb = b; else break; } return t >= EC ? 0 : Math.exp(-(t - lb) / 0.4); };
const Caption: React.FC<{t: number}> = ({t}) => {
  if (t >= EC) return null;
  let idx = -1; ALL.forEach((c, i) => { if (c[0].s - 0.05 <= t) idx = i; }); if (idx < 0) return null;
  const c = ALL[idx]; const last = c[c.length - 1]; const nextS = ALL[idx + 1]?.[0].s ?? 1e9;
  const hide = t > last.s + 1.4 && t < nextS - 0.05; if (hide) return null;
  return <div style={{position: 'absolute', top: 34, left: 80, right: 80, height: 92, display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 16, fontFamily: SANS, fontSize: 52, fontWeight: 700, letterSpacing: -0.5}}>
    {c.map((w, i) => { const p = P(t, w.s - 0.04, 0.22); const nx = c[i + 1]?.s ?? (ALL[idx + 1]?.[0].s ?? w.s + 1);
      let shown = w.d; if (w.d.split('/').length > 2 && t < nx) { const segs = w.d.split('/'); const k = Math.max(2, Math.ceil(interpolate(t, [w.s, nx - 0.1], [2, segs.length], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}))); shown = segs.slice(0, k).join('/'); } const n = nz(w.d).replace(/[,:;?!]/g, '');
      const col = w.d.startsWith('/') || w.d.includes('/') ? G : WARN.includes(n) ? A : KEY.includes(n) ? G : INK;
      return <span key={i} style={{color: col, opacity: p, transform: `translateY(${(1 - p) * 14}px)`, whiteSpace: 'nowrap', textShadow: col !== INK ? `0 0 18px ${col}55` : 'none'}}>{shown}</span>; })}
  </div>;
};

// ---------- background ----------
const Bg: React.FC = () => <AbsoluteFill style={{background: BG, backgroundImage: `linear-gradient(${GRID} 1px, transparent 1px), linear-gradient(90deg, ${GRID} 1px, transparent 1px)`, backgroundSize: '60px 60px'}}/>;

// ---------- cards ----------
const Card: React.FC<{x: number; y: number; w: number; h: number; p: number; glow?: string; children?: any; style?: any}> = ({x, y, w, h, p, glow, children, style}) => { const b = beat(useCurrentFrame() / 60); const hx = (v: number) => Math.round(Math.min(255, v)).toString(16).padStart(2, '0');
  return <div style={{position: 'absolute', left: x, top: y, width: w, height: h, background: CARD, borderRadius: 18, border: `2px solid ${glow ?? LINE}`, boxShadow: `0 18px 40px rgba(0,0,0,.45)${glow ? `, 0 0 ${34 + 46 * b}px ${glow}${hx(0x44 + 0x88 * b)}` : ''}`, ...rise(p), ...style}}>{children}</div>; };

// ---------- terminal (4-8 lines, 48px) ----------
type TLn = {t: string; k?: 'cmd' | 'out' | 'warn'; at: number; dur?: number; until?: number; hl?: number};
const Terminal: React.FC<{t: number; lines: TLn[]; x?: number; y?: number; w?: number; t0: number; t1: number; title?: string; rows?: number}> = ({t, lines, rows, x = 60, y = 170, w = 1480, t0, t1, title = 'sam@web-01: ~'}) => {
  const p = P(t, t0, 0.5) * (1 - P(t, t1 - 0.35, 0.35)); if (p <= 0) return null;
  const blink = Math.floor(t * 2) % 2 === 0;
  return <Card x={x} y={y} w={w} h={70 + (rows ?? lines.length) * 76 + 60} p={p} glow={G}>
    <div style={{height: 64, background: CARD2, borderRadius: '16px 16px 0 0', display: 'flex', alignItems: 'center', gap: 14, paddingLeft: 26}}>
      {['#FF5F57', '#FEBC2E', '#28C840'].map(c => <div key={c} style={{width: 20, height: 20, borderRadius: 10, background: c}}/>)}
      <div style={{marginLeft: 26, color: SUB, fontFamily: MONO, fontSize: 28}}>{title}</div></div>
    <div style={{padding: '22px 34px', fontFamily: MONO, fontSize: 48, lineHeight: '76px', color: INK, whiteSpace: 'pre'}}>
      {lines.map((l, i) => {
        if (t < l.at || (l.until != null && t >= l.until)) return null;
        if (l.k === 'cmd') { const dur = l.dur ?? Math.max(0.5, l.t.length / 26); const n = Math.floor(interpolate(t, [l.at, l.at + dur], [0, l.t.length], {extrapolateRight: 'clamp'}));
          const isLast = !lines.some((m, j) => j > i && t >= m.at && !(m.until != null && t >= m.until));
          return <div key={i}><span style={{color: G}}>$ </span>{l.t.slice(0, n)}{isLast && <span style={{display: 'inline-block', width: 26, height: 50, verticalAlign: 'middle', background: (blink || n < l.t.length) ? A : 'transparent', marginLeft: 4}}/>}</div>; }
        const o = P(t, l.at, 0.25); const h = l.hl != null ? P(t, l.hl, 0.3) : 0; const hp = l.hl != null && t >= l.hl ? Math.exp(-(t - l.hl) / 0.6) : 0;
        return <div key={i} style={{opacity: o, color: l.k === 'warn' || h > 0.5 ? A : SUB, background: h > 0 ? `rgba(245,158,11,${0.16 * h + 0.2 * hp})` : 'transparent', outline: h > 0 ? `3px solid rgba(245,158,11,${h})` : 'none', borderRadius: 8, margin: '0 -12px', padding: '0 12px', fontWeight: h > 0.5 ? 700 : 400}}>{l.t}</div>;
      })}
    </div></Card>;
};

// ---------- right panel: path stack (/ -> usr -> sbin -> nginx) ----------
const PathStack: React.FC<{t: number; segs: {n: string; at: number; file?: boolean; warn?: number}[]; t0: number; t1: number; x?: number}> = ({t, segs, t0, t1, x = 1580}) => {
  const out = 1 - P(t, t1 - 0.35, 0.35); if (t < t0 || out <= 0) return null;
  return <div style={{position: 'absolute', left: x, top: 190, width: 300, opacity: out}}>
    {segs.map((s, i) => { const p = P(t, s.at, 0.5); const lp = i ? P(t, s.at - 0.15, 0.4) : 0; const warn = s.warn != null && t >= s.warn; const c = warn ? A : s.file ? A : G; const I = s.file ? IconFileText : IconFolder;
      return <div key={i} style={{position: 'relative', height: 150}}>
        {i > 0 && <div style={{position: 'absolute', left: 58 + (i - 1) * 18, top: -40, width: 4, height: 60 * lp, background: G, opacity: .7}}/>}
        <div style={{position: 'absolute', left: i * 18, top: 0, width: 270 - i * 18, height: 104, borderRadius: 16, background: CARD, border: `2px solid ${p > .9 && i === segs.length - 1 ? c : LINE}`, boxShadow: i === segs.length - 1 && t >= s.at ? `0 0 ${30 + 40 * beat(t)}px ${c}${Math.round(0x55 + 0x80 * beat(t)).toString(16)}` : 'none', display: 'flex', alignItems: 'center', gap: 14, paddingLeft: 18, ...rise(p, 24)}}>
          <I size={46} color={c} stroke={2}/><span style={{fontFamily: MONO, fontSize: 38, color: INK}}>{s.n}</span></div></div>; })}
  </div>;
};

// ---------- the tree ----------
type N = {id: string; label: string; x: number; y: number; parent?: string; file?: boolean};
const L1 = ['bin', 'dev', 'etc', 'home', 'proc', 'root', 'tmp', 'usr', 'var'];
const NODES: N[] = [{id: '/', label: '/', x: 960, y: 210},
  ...L1.map((n, i) => ({id: n, label: n, x: 150 + i * 202, y: 400, parent: '/'})),
  {id: 'etc/nginx', label: 'nginx', x: 554, y: 590, parent: 'etc'}, {id: 'home/sam', label: 'sam', x: 756, y: 590, parent: 'home'},
  {id: 'usr/bin', label: 'bin', x: 1380, y: 590, parent: 'usr'}, {id: 'usr/sbin', label: 'sbin', x: 1586, y: 590, parent: 'usr'}, {id: 'var/log', label: 'log', x: 1780, y: 590, parent: 'var'},
  {id: 'etc/nginx/nginx.conf', label: 'nginx.conf', x: 554, y: 780, parent: 'etc/nginx', file: true}, {id: 'usr/sbin/nginx', label: 'nginx', x: 1586, y: 780, parent: 'usr/sbin', file: true},
  {id: 'var/log/nginx', label: 'nginx', x: 1780, y: 780, parent: 'var/log'}, {id: 'var/log/nginx/error.log', label: 'error.log', x: 1740, y: 960, parent: 'var/log/nginx', file: true}];
const NB = (n: N) => ({w: n.id === '/' ? 150 : n.file ? 220 : 172, h: 84});
const Tree: React.FC<{t: number; appear: Record<string, number>; focus?: Record<string, number>; warn?: Record<string, number>; dim?: number; t0: number; t1: number; extra?: any}> = ({t, appear, focus = {}, warn = {}, t0, t1, extra}) => {
  const out = 1 - P(t, t1 - 0.35, 0.35); const fin = P(t, t0, 0.4); if (t < t0 || out <= 0) return null;
  const vis = NODES.filter(n => appear[n.id] != null && t >= appear[n.id] - 0.001);
  const anyFocus = Object.values(focus).some(v => t >= v);
  return <AbsoluteFill style={{opacity: out * fin}}>
    <svg width={1920} height={1080} style={{position: 'absolute'}}>
      {vis.filter(n => n.parent).map(n => { const pa = NODES.find(m => m.id === n.parent)!; const p = P(t, appear[n.id] - 0.25, 0.5);
        const y0 = pa.y + 42, y1 = n.y - 42, my = (y0 + y1) / 2; const d = `M${pa.x},${y0} C${pa.x},${my} ${n.x},${my} ${n.x},${y1}`;
        const hot = focus[n.id] != null && t >= focus[n.id];
        return <path key={n.id} d={d} stroke={hot ? G : '#3E5546'} strokeWidth={hot ? 4 : 3} fill="none" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - p} strokeLinecap="round"/>; })}
    </svg>
    {vis.map(n => { const p = P(t, appear[n.id], 0.5); const {w, h} = NB(n); const hot = focus[n.id] != null && t >= focus[n.id]; const wr = warn[n.id] != null && t >= warn[n.id];
      const c = wr ? A : hot ? G : n.file ? A : G; const I = n.file ? IconFileText : IconFolder; const dim = anyFocus && !hot && !wr ? 0.38 : 1;
      return <div key={n.id} style={{position: 'absolute', left: n.x - w / 2, top: n.y - h / 2, width: w, height: h, borderRadius: 16, background: hot || wr ? CARD2 : CARD, border: `2px solid ${hot || wr ? c : LINE}`, boxShadow: hot || wr ? `0 0 ${30 + 40 * beat(t)}px ${c}${Math.round(0x66 + 0x80 * beat(t)).toString(16)}` : '0 10px 24px rgba(0,0,0,.4)', display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 10, opacity: p * dim, transform: `translateY(${(1 - p) * 20}px) scale(${0.9 + 0.1 * p})`}}>
        {n.id !== '/' && <I size={36} color={c} stroke={2}/>}<span style={{fontFamily: MONO, fontSize: n.id === '/' ? 56 : 32, fontWeight: 700, color: n.id === '/' ? G : INK}}>{n.label}</span></div>; })}
    {extra}
  </AbsoluteFill>;
};


const Stop: React.FC<{t: number; t0: number; t1: number; k: string; h: string; notes?: {s: string; at: number; c?: string}[]}> = ({t, t0, t1, k, h, notes = []}) => {
  const p = P(t, t0 + 0.3, 0.5) * (1 - P(t, t1 - 0.4, 0.4)); if (p <= 0) return null;
  return <div style={{position: 'absolute', left: 60, top: 300, width: 1480, textAlign: 'center', fontFamily: SANS, ...rise(p)}}>
    <div style={{fontSize: 40, fontWeight: 800, color: A, letterSpacing: 6}}>{k}</div><div style={{fontSize: 96, fontWeight: 900, color: INK, letterSpacing: -2, marginTop: 10}}>{h}</div>
    <div style={{display: 'flex', justifyContent: 'center', gap: 22, marginTop: 40, flexWrap: 'wrap'}}>{notes.map((n, i) => { const q = P(t, n.at, 0.4); const c = n.c ?? G; return <div key={i} style={{fontFamily: n.s.includes('/') ? MONO : SANS, fontSize: 40, fontWeight: 700, color: c, padding: '14px 28px', borderRadius: 16, background: CARD, border: `2px solid ${c}`, boxShadow: `0 0 ${20 + 40 * (t >= n.at ? Math.exp(-(t - n.at) / 0.5) : 0)}px ${c}66`, opacity: q, transform: `translateY(${(1 - q) * 24}px) scale(${0.9 + 0.1 * q})`}}>{n.s}</div>; })}</div></div>;
};
// ---------- scenes ----------
const Hook: React.FC<{t: number}> = ({t}) => {
  const sc = S('hook'); const t1 = sc.end; const out = 1 - P(t, t1 - 0.35, 0.35); if (t > t1) return null;
  const apps = ['nginx', 'mysql', 'my-app']; const wrong = cue('hook', 'Wrong.'); const sorts = cue('hook', 'sorts');
  const strike = P(t, wrong - 0.05, 0.45); const flip = P(t, sorts, 0.6);
  const types = [{n: 'programs', I: IconCpu}, {n: 'config', I: IconSettings}, {n: 'data', I: IconDatabase}, {n: 'your files', I: IconUser}];
  const dn = cue('hook', 'down'), q = cue('hook', 'folder?'), one = cue('hook', 'One');
  const sd = P(t, dn - 0.3, 0.5) * (1 - P(t, one - 0.3, 0.4));
  return <AbsoluteFill style={{opacity: out}}>
    {sd > 0 && <Card x={510} y={330} w={900} h={360} p={sd} glow={RED}>
      <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', height: '100%', gap: 18, fontFamily: SANS}}>
        <div style={{display: 'flex', alignItems: 'center', gap: 20, fontSize: 60, fontWeight: 900, color: INK}}><IconTerminal2 size={70} color={RED}/>web-01 <span style={{color: RED}}>DOWN</span></div>
        <div style={{fontFamily: MONO, fontSize: 40, color: SUB}}>Ubuntu · nginx · fresh server</div>
        <div style={{fontFamily: SANS, fontSize: 48, fontWeight: 800, color: A, opacity: P(t, q - 0.4, 0.4)}}>where is its folder?</div></div></Card>}
    <div style={{position: 'absolute', left: 140, top: 180, fontFamily: SANS, fontSize: 40, fontWeight: 700, color: SUB, ...rise(P(t, cue('hook', 'One'), 0.5))}}>The guess: <span style={{color: INK}}>one folder per app</span></div>
    {apps.map((a, i) => { const p = P(t, cue('hook', 'One') + i * 0.12, 0.5);
      return <Card key={a} x={140 + i * 560} y={260} w={500} h={330} p={p * (1 - flip * 0.6)}>
        <div style={{display: 'flex', alignItems: 'center', gap: 16, padding: 28}}><IconFolder size={60} color={SUB}/><span style={{fontFamily: MONO, fontSize: 44, color: INK}}>/{a}/</span></div>
        {['program', 'settings', 'logs'].map(f => <div key={f} style={{marginLeft: 50, fontFamily: MONO, fontSize: 34, color: SUB, lineHeight: '62px'}}><IconFileText size={30} color={SUB} style={{verticalAlign: 'middle'}}/> {f}</div>)}
      </Card>; })}
    <div style={{position: 'absolute', left: 120, top: 418, width: 1680 * strike, height: 12, borderRadius: 6, background: A, boxShadow: `0 0 26px ${A}`, opacity: 1 - flip * 0.6}}/>
    <div style={{position: 'absolute', left: 0, right: 0, top: 640, textAlign: 'center', fontFamily: SANS, fontSize: 96, fontWeight: 900, color: A, letterSpacing: 4, opacity: P(t, wrong, 0.3) * (1 - flip), transform: `scale(${1.2 - 0.2 * P(t, wrong, 0.3)})`}}>WRONG</div>
    {types.map((x, i) => { const p = P(t, sorts + 0.3 + i * 0.25, 0.5);
      return <Card key={x.n} x={140 + i * 420} y={680} w={380} h={180} p={p} glow={G}><div style={{display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 18, height: '100%'}}><x.I size={56} color={G}/><span style={{fontFamily: SANS, fontSize: 44, fontWeight: 800, color: INK}}>{x.n}</span></div></Card>; })}
    <div style={{position: 'absolute', left: 0, right: 0, top: 900, textAlign: 'center', fontFamily: SANS, fontSize: 44, fontWeight: 700, color: SUB, ...rise(P(t, cue('hook', 'which'), 0.5))}}>Linux sorts by <span style={{color: G}}>type</span>, not by app</div>
  </AbsoluteFill>;
};
const Agenda: React.FC<{t: number}> = ({t}) => {
  const sc = S('agenda'); if (t < sc.start - 0.3 || t > sc.end) return null; const out = 1 - P(t, sc.end - 0.35, 0.35);
  const items = [{n: '1', h: 'Programs', s: '/usr/bin  /usr/sbin  /bin', at: cue('agenda', 'One:')}, {n: '2', h: 'Config + changing data', s: '/etc  /var  /tmp', at: cue('agenda', 'Two:')}, {n: '3', h: 'You + the kernel', s: '/home  /root  /proc  /dev', at: cue('agenda', 'Three:')}];
  return <AbsoluteFill style={{opacity: out * P(t, sc.start - 0.3, 0.4)}}>
    <div style={{position: 'absolute', left: 140, top: 190, fontFamily: SANS, fontSize: 64, fontWeight: 800, color: INK, letterSpacing: -1.5, ...rise(P(t, sc.start, 0.5))}}>Fix the server in <span style={{color: G}}>3 stops</span></div>
    {items.map((x, i) => <Card key={i} x={140} y={330 + i * 230} w={1640} h={200} p={P(t, x.at, 0.6)} glow={G}>
      <div style={{display: 'flex', alignItems: 'center', height: '100%', gap: 40, paddingLeft: 40}}>
        <div style={{width: 120, height: 120, borderRadius: 24, background: `${G}22`, color: G, fontFamily: SANS, fontWeight: 900, fontSize: 70, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{x.n}</div>
        <div><div style={{fontFamily: SANS, fontSize: 54, fontWeight: 800, color: INK}}>{x.h}</div><div style={{fontFamily: MONO, fontSize: 38, color: A, marginTop: 6, whiteSpace: 'pre'}}>{x.s}</div></div></div></Card>)}
  </AbsoluteFill>;
};

const fullApp = (): Record<string, number> => { const a: Record<string, number> = {}; NODES.forEach(n => a[n.id] = -1); return a; };
const RootScene: React.FC<{t: number}> = ({t}) => {
  const sc = S('root'); const a: Record<string, number> = {'/': cue('root', 'folder,')}; const sl = cue('root', 'slash.'); const ev = cue('root', 'Every', 0);
  L1.forEach((n, i) => a[n] = ev + 0.25 + i * 0.42);
  const fhs = cue('root', 'Filesystem'); const walk = cue('root', 'walk');
  return <>
    <Tree t={t} appear={a} t0={sc.start} t1={sc.end}/>
    <div style={{position: 'absolute', left: 960 - 80, top: 210 - 56, width: 160, height: 112, borderRadius: 20, border: `3px solid ${G}`, boxShadow: `0 0 ${20 + 50 * beat(t)}px ${G}${Math.round(0x55 + 0x90 * beat(t)).toString(16)}`, opacity: P(t, sl, 0.4) * (1 - P(t, sc.end - 0.35, 0.35))}}/>
    <div style={{position: 'absolute', left: 1100, top: 150, fontFamily: SANS, fontSize: 40, fontWeight: 800, color: A, opacity: P(t, cue('root', 'one'), 0.4) * (1 - P(t, cue('root', 'Every', 0), 0.4))}}><span style={{color: INK}}>one folder</span><span style={{opacity: P(t, cue('root', 'root,'), 0.3)}}> = root</span> <span style={{color: SUB, opacity: P(t, cue('root', 'written'), 0.4)}}>= written as </span><span style={{fontFamily: MONO, color: G, opacity: P(t, sl, 0.3)}}>/</span></div>
    <div style={{position: 'absolute', left: 140, top: 560, display: 'flex', gap: 30, opacity: (1 - P(t, ev, 0.4)) * P(t, cue('root', 'no', 0), 0.4)}}>
      {['C:\\', 'D:\\'].map(d => <div key={d} style={{position: 'relative', fontFamily: MONO, fontSize: 70, color: SUB, padding: '20px 40px', border: `2px solid ${LINE}`, borderRadius: 18}}>{d}<div style={{position: 'absolute', left: 10, right: 10, top: '50%', height: 8, background: A, borderRadius: 4}}/></div>)}
    </div>
    <Card x={560} y={700} w={800} h={170} p={P(t, fhs, 0.6) * (1 - P(t, walk, 0.5))} glow={A}>
      <div style={{padding: '26px 36px', fontFamily: SANS}}><div style={{fontSize: 46, fontWeight: 800, color: INK}}>Filesystem Hierarchy Standard</div><div style={{fontSize: 32, color: SUB, marginTop: 8}}><span style={{opacity: P(t, cue('root', 'published'), 0.4)}}>FHS 3.0 · published by </span><span style={{opacity: P(t, cue('root', 'Foundation'), 0.4), color: P(t, cue('root', 'Foundation'), 0.4) > 0.5 ? A : SUB}}>the Linux Foundation</span></div></div></Card>
    <Card x={560} y={700} w={800} h={150} p={P(t, walk, 0.6) * (1 - P(t, sc.end - 0.35, 0.35))} glow={RED}>
      <div style={{display: 'flex', alignItems: 'center', gap: 22, height: '100%', paddingLeft: 36, fontFamily: SANS, fontSize: 44, fontWeight: 800, color: INK}}><IconTerminal2 size={58} color={RED}/>web-01: <span style={{color: RED}}>site down</span></div></Card>
  </>;
};
const Which: React.FC<{t: number}> = ({t}) => {
  const sc = S('which'); const ty = cue('which', 'Type'); const pr = cue('which', 'prints');
  return <>
    <Terminal t={t} t0={sc.start} t1={sc.end} lines={[{t: 'which nginx', k: 'cmd', at: ty + 0.2}, {t: '/usr/sbin/nginx', at: pr + 0.3, hl: cue('which', '/usr/sbin')}, {t: 'which ls cat', k: 'cmd', at: cue('which', 'everyday')}, {t: '/usr/bin/ls', at: cue('which', 'ls')}, {t: '/usr/bin/cat', at: cue('which', 'cat')}]}/>
    {[{s: 'sbin = admin programs', at: cue('which', 'admin'), y: 170 + 86 + 76, c: A}, {s: 'bin = everyday', at: cue('which', 'nginx.'), y: 170 + 86 + 76 * 3, c: G}].map((c, i) => <div key={i} style={{position: 'absolute', left: 1060, top: c.y + 8, padding: '6px 20px', borderRadius: 12, background: CARD2, border: `2px solid ${c.c}`, fontFamily: SANS, fontSize: 32, fontWeight: 800, color: c.c, opacity: P(t, c.at, 0.4) * (1 - P(t, sc.end - 0.35, 0.35)), transform: `translateX(${(1 - P(t, c.at, 0.4)) * 30}px)`}}>{c.s}</div>)}
    <Stop t={t} t0={sc.start} t1={ty + 0.2} k="STOP 1" h="Programs" notes={[{s: "site → nginx", at: cue("which", "served")}, {s: "where does it live?", at: cue("which", "where"), c: A}, {s: "ask the shell", at: cue("which", "Ask")}]}/>
    <PathStack t={t} t0={sc.start} t1={sc.end} segs={[{n: '/', at: pr + 0.3}, {n: 'usr', at: pr + 0.7}, {n: 'sbin', at: pr + 1.1}, {n: 'nginx', at: pr + 1.5, file: true}]}/>
    <Card x={60} y={700} w={1480} h={150} p={P(t, cue('which', 'itself'), 0.5) * (1 - P(t, sc.end - 0.35, 0.35))}>
      <div style={{display: 'flex', alignItems: 'center', height: '100%', gap: 24, paddingLeft: 36, fontFamily: SANS, fontSize: 42, color: INK, fontWeight: 700}}><IconFolder size={56} color={G}/><span>/usr = <span style={{opacity: P(t, cue('which', 'shared,'), 0.3)}}>shared, </span><span style={{opacity: P(t, cue('which', 'read'), 0.3)}}>read-only </span><span style={{opacity: P(t, cue('which', 'program'), 0.3)}}>program files</span><span style={{color: A, opacity: P(t, cue('which', 'personal'), 0.3)}}> · not your stuff</span></span></div></Card>
  </>;
};
const Symlink: React.FC<{t: number}> = ({t}) => {
  const sc = S('symlink'); const sl = cue('symlink', 'symlink,'); const arr = P(t, cue('symlink', 'points'), 1.0); const bb = cue('symlink', '/bin/bash');
  return <>
    <Terminal t={t} t0={sc.start} t1={sc.end} lines={[{t: 'ls -l /bin', k: 'cmd', at: sc.start + 0.4}, {t: 'lrwxrwxrwx 1 root root 7 Apr 22  2024', at: sl}, {t: '  /bin -> usr/bin', k: 'warn', at: sl + 0.2}, {t: 'readlink -f /bin/bash', k: 'cmd', at: bb}, {t: '/usr/bin/bash', at: bb + 1.4}]}/>
    <AbsoluteFill style={{opacity: P(t, sc.start, 0.5) * (1 - P(t, sc.end - 0.35, 0.35))}}>
      {[{n: '/bin', y: 210, c: A, at: sc.start + 0.3}, {n: '/usr/bin', y: 760, c: G, at: sl}].map(b => <div key={b.n} style={{position: 'absolute', left: 1580, top: b.y, width: 290, height: 110, borderRadius: 18, background: CARD, border: `2px solid ${b.c}`, boxShadow: `0 0 30px ${b.c}44`, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 12, fontFamily: MONO, fontSize: 42, color: INK, ...rise(P(t, b.at, 0.5))}}>{b.n === '/bin' ? <IconLink size={44} color={A}/> : <IconFolder size={44} color={G}/>}{b.n}</div>)}
      <svg width={1920} height={1080} style={{position: 'absolute'}}>
        <path d="M1725,325 C1860,450 1600,620 1725,752" stroke={A} strokeWidth={6} fill="none" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - arr} strokeLinecap="round"/>
        {arr > 0.97 && <polygon points="1725,758 1708,728 1742,728" fill={A}/>}
      </svg>
      <div style={{position: 'absolute', left: 1600, top: 500, fontFamily: SANS, fontSize: 34, fontWeight: 800, color: A, opacity: P(t, sl + 0.4, 0.4)}}>symlink</div>
      <div style={{position: 'absolute', left: 60, top: 740, width: 1480, fontFamily: SANS, fontSize: 40, fontWeight: 700, color: SUB, ...rise(P(t, cue('symlink', 'usr', 0), 0.5))}}>The <span style={{color: G}}>usr merge</span>: on Ubuntu and most modern distros</div>
    </AbsoluteFill>
  </>;
};
const Etc: React.FC<{t: number}> = ({t}) => {
  const sc = S('etc'); const ty = cue('etc', 'Type'); const conf = cue('etc', 'nginx.conf,');
  const rows = ['conf.d          modules-available  sites-enabled', 'fastcgi.conf    modules-enabled    snippets', 'fastcgi_params  nginx.conf         uwsgi_params', 'koi-utf         proxy_params       win-utf', 'koi-win         scgi_params', 'mime.types      sites-available'];
  const hi = P(t, conf, 0.4), hi2 = P(t, cue('etc', 'sites-available,'), 0.4);
  return <>
    <Terminal t={t} t0={sc.start} t1={sc.end} title="sam@web-01: ~ (config)" lines={[{t: 'ls /etc/nginx', k: 'cmd', at: ty + 0.2}, ...rows.map((r, i) => ({t: r, at: ty + 1.0 + i * 0.12}))]}/>
    {[{x: 60 + 34 + 16 * 28.9, y: 170 + 86 + 76 * 3, w: 10 * 28.9, p: hi}, {x: 60 + 34 + 16 * 28.9, y: 170 + 86 + 76 * 6, w: 15 * 28.9, p: hi2}].map((b, i) => <div key={i} style={{position: 'absolute', left: b.x - 8, top: b.y + 2, width: b.w + 16, height: 72, borderRadius: 10, border: `3px solid ${A}`, boxShadow: `0 0 20px ${A}66`, opacity: b.p * (1 - P(t, sc.end - 0.35, 0.35))}}/>)}
    <Stop t={t} t0={sc.start} t1={ty + 0.2} k="STOP 2" h="Configuration"/>
    <PathStack t={t} t0={sc.start} t1={sc.end} segs={[{n: '/', at: sc.start + 0.4}, {n: 'etc', at: cue('etc', '/etc,')}, {n: 'nginx', at: ty + 0.8}, {n: 'nginx.conf', at: conf, file: true}]}/>
    <Card x={60} y={880} w={1480} h={130} p={P(t, cue('etc', 'port'), 0.4) * (1 - P(t, cue('etc', 'Edit') - 0.3, 0.3))} glow={A}>
      <div style={{display: 'flex', alignItems: 'center', height: '100%', gap: 26, paddingLeft: 34, fontFamily: MONO, fontSize: 38, color: INK}}>{[['listen 80;', 'port'], ['server_name example.com;', 'domain'], ['root /var/www/html;', 'root']].map(([d, w]) => <span key={w} style={{opacity: P(t, cue('etc', w), 0.35), color: t >= cue('etc', w) && t < cue('etc', w) + 0.9 ? A : INK}}>{d}</span>)}</div></Card>
    <Card x={60} y={880} w={1480} h={130} p={P(t, cue('etc', 'Edit'), 0.5) * (1 - P(t, sc.end - 0.35, 0.35))} glow={G}>
      <div style={{display: 'flex', alignItems: 'center', height: '100%', gap: 22, paddingLeft: 34, fontFamily: SANS, fontSize: 40, fontWeight: 700, color: INK}}><IconSettings size={50} color={G}/>edit text <span style={{color: SUB}}>→</span> reload service <span style={{color: SUB}}>→</span> <span style={{color: G}}>change applied</span></div></Card>
  </>;
};
// files drop into their type folder
const Drop: React.FC<{t: number}> = ({t}) => {
  const sc = S('drop'); const a = fullApp(); ['usr/bin', 'home/sam', 'var/log/nginx/error.log', 'etc/nginx/nginx.conf', 'usr/sbin/nginx'].forEach(k => delete a[k]);
  const files = [{n: 'nginx', to: 'usr/sbin', at: cue('drop', 'program')}, {n: 'nginx.conf', to: 'etc/nginx', at: cue('drop', 'config')}, {n: 'error.log', to: 'var/log/nginx', at: cue('drop', 'log')}];
  const box = {x: 300, y: 820}; const fin = P(t, sc.start, 0.4); const out = 1 - P(t, sc.end - 0.35, 0.35);
  const focus: Record<string, number> = {}; files.forEach(f => focus[f.to] = f.at + 0.9);
  return <>
    <Tree t={t} appear={a} focus={focus} t0={sc.start} t1={sc.end}/>
    <div style={{position: 'absolute', left: box.x - 210, top: box.y - 120, width: 420, height: 330, borderRadius: 22, border: `3px dashed ${SUB}`, opacity: fin * out * (1 - P(t, cue('drop', 'One', 0), 0.5) * 0.7)}}>
      <div style={{position: 'absolute', top: -56, left: 0, right: 0, textAlign: 'center', fontFamily: SANS, fontSize: 34, fontWeight: 700, color: SUB}}>the nginx package</div></div>
    {files.map((f, i) => { const to = NODES.find(n => n.id === f.to)!; const p = P(t, f.at, 0.9); const sx = box.x, sy = box.y - 60 + i * 100; const ex = to.x, ey = to.y + 95;
      const x = sx + (ex - sx) * p, y = sy + (ey - sy) * p - Math.sin(p * Math.PI) * 120;
      return <div key={f.n} style={{position: 'absolute', left: x - 120, top: y - 38, width: 240, height: 76, borderRadius: 14, background: CARD2, border: `2px solid ${A}`, boxShadow: `0 0 24px ${A}55`, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 10, fontFamily: MONO, fontSize: 32, color: INK, opacity: fin * out}}><IconFileText size={34} color={A}/>{f.n}</div>; })}
  </>;
};
const Var: React.FC<{t: number}> = ({t}) => {
  const sc = S('var'); const ty = cue('var', 'Type'); const bug = cue('var', 'bug.'); const run = cue('var', 'Run');
  return <>
    <Terminal t={t} t0={sc.start} t1={sc.end} title="sam@web-01: ~ (logs)" rows={6} lines={[{t: 'tail /var/log/nginx/error.log', k: 'cmd', at: ty + 0.2}, {t: '2026/11/03 09:14:07 [emerg] 2141#2141:', at: ty + 2.3, until: run}, {t: '  bind() to 0.0.0.0:80 failed (98:', k: 'warn', at: ty + 2.4, until: run, hl: cue('var', 'Binding')}, {t: '  Address already in use)', k: 'warn', at: ty + 2.5, until: run, hl: cue('var', 'already')}, {t: '2026/11/03 09:14:09 [emerg] 2141#2141:', at: ty + 2.7, until: run}, {t: '  still could not bind()', k: 'warn', at: ty + 2.8, until: run}, {t: 'sudo ss -ltnp', k: 'cmd', at: run, dur: 0.7}, {t: 'State  Recv-Q Send-Q  Local Address:Port', at: run + 0.8}, {t: 'LISTEN 0      511     0.0.0.0:80', at: run + 0.9, hl: run + 1.2}, {t: '  users:(("apache2",pid=1893,fd=4))', at: run + 1.0, hl: run + 1.5}, {t: 'sudo systemctl stop apache2', k: 'cmd', at: run + 2.6, dur: 1.0}]}/>
    <div style={{position: 'absolute', left: 1400, top: 920, width: 480, padding: '16px 0', textAlign: 'center', borderRadius: 18, background: CARD, border: `2px solid ${A}`, fontFamily: SANS, fontSize: 34, fontWeight: 800, color: A, opacity: P(t, cue('var', 'Something'), 0.4) * (1 - P(t, sc.end - 0.35, 0.35)), boxShadow: `0 0 ${20 + 50 * (0.5 + 0.5 * Math.sin((t - cue('var', 'Something')) * 6))}px ${A}66`}}>{t < run + 1.5 ? 'port 80: taken by ?' : 'culprit: apache2'}</div>
    <Stop t={t} t0={sc.start} t1={ty + 0.2} k="CHANGING DATA" h="/var" notes={[{s: "variable", at: cue("var", "variable")}, {s: "grows + changes", at: cue("var", "grow")}, {s: "logs", at: cue("var", "logs"), c: A}, {s: "Ubuntu default", at: cue("var", "Ubuntu")}]}/>
    <PathStack t={t} t0={sc.start} t1={sc.end} segs={[{n: '/', at: sc.start + 0.4}, {n: 'var', at: cue('var', '/var,')}, {n: 'log', at: cue('var', 'logs')}, {n: 'nginx', at: cue('var', 'by') - 2.2}, {n: 'error.log', at: cue('var', 'by') - 1.1, file: true, warn: bug}]}/>
  </>;
};
const Count: React.FC<{t: number}> = ({t}) => {
  const sc = S('count'); const a = fullApp(); ['usr/bin', 'home/sam', 'etc/nginx/nginx.conf', 'usr/sbin/nginx'].forEach(k => delete a[k]);
  const c0 = cue('count', 'Every'), c1 = cue('count', 'That\'s'); const n = Math.floor(interpolate(t, [c0, c1 + 3], [0, 48210], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.in(Easing.quad)}));
  const j = cue('count', 'journal'), tm = cue('count', 'Next'); const wipe = P(t, cue('count', 'wiped'), 0.8);
  const out = 1 - P(t, sc.end - 0.35, 0.35);
  return <>
    <Tree t={t} appear={a} focus={{'var': sc.start, 'var/log': sc.start, 'var/log/nginx': sc.start, 'var/log/nginx/error.log': sc.start, 'tmp': tm}} t0={sc.start} t1={sc.end}/>
    <Card x={120} y={600} w={1040} h={300} p={P(t, sc.start + 0.2, 0.5) * out * (1 - P(t, tm, 0.5))} glow={A}>
      <div style={{padding: '30px 40px', fontFamily: SANS}}><div style={{fontSize: 36, color: SUB, fontWeight: 700}}>lines in /var/log/nginx/access.log</div>
        <div style={{fontSize: 150, fontWeight: 900, color: A, textShadow: `0 0 50px ${A}aa`, fontVariantNumeric: 'tabular-nums', lineHeight: 1.15}}>{n.toLocaleString('en-US')}</div></div></Card>
    <Card x={120} y={600} w={1040} h={140} p={P(t, j, 0.5) * out * (1 - P(t, tm, 0.5))} style={{top: 920}} glow={G}>
      <div style={{display: 'flex', alignItems: 'center', height: '100%', gap: 22, paddingLeft: 34, fontFamily: MONO, fontSize: 44, color: INK}}><IconTerminal2 size={50} color={G}/>journalctl <span style={{fontFamily: SANS, fontSize: 34, color: SUB}}>reads the systemd journal</span></div></Card>
    <Card x={1170} y={600} w={420} h={250} p={P(t, tm + 0.4, 0.5) * out} glow={A}>
      <div style={{padding: 30, fontFamily: SANS}}><div style={{fontFamily: MONO, fontSize: 48, color: INK}}>/tmp</div>
        {['cache.tmp', 'upload-81.part'].map((f, i) => <div key={f} style={{fontFamily: MONO, fontSize: 32, color: SUB, marginTop: 14, opacity: 1 - wipe, transform: `translateX(${wipe * 60}px)`}}>{f}</div>)}
        <div style={{fontSize: 34, fontWeight: 800, color: A, marginTop: -60, opacity: wipe}}>wiped on reboot</div></div></Card>
  </>;
};
const Home: React.FC<{t: number}> = ({t}) => {
  const sc = S('home'); const a = fullApp(); ['etc/nginx/nginx.conf', 'usr/sbin/nginx', 'var/log/nginx/error.log'].forEach(k => delete a[k]); a['home/sam'] = cue('home', 'username.');
  const ex = cue('home', 'exception.'); const cd = cue('home', 'cd');
  const out = 1 - P(t, sc.end - 0.35, 0.35);
  return <>
    <Tree t={t} appear={a} focus={{'home': cue('home', '/home,'), 'home/sam': cue('home', 'username.'), 'root': ex}} t0={sc.start} t1={sc.end}/>
    <Card x={540} y={700} w={520} h={250} p={P(t, cue('home', 'projects,'), 0.5) * out} glow={G}>
      <div style={{padding: '24px 30px', fontFamily: MONO, fontSize: 36, color: INK, lineHeight: '64px'}}>
        {['projects/', '.bashrc', '.ssh/'].map((f, i) => <div key={f} style={{opacity: P(t, cue('home', 'projects,') + i * 0.6, 0.4)}}><IconUser size={32} color={G} style={{verticalAlign: 'middle'}}/> {f}</div>)}</div></Card>
    <Card x={1100} y={700} w={600} h={250} p={P(t, ex, 0.5) * out} glow={A}>
      <div style={{padding: '30px 34px', fontFamily: SANS}}><div style={{fontFamily: MONO, fontSize: 44, color: A}}>root's home = /root</div>
        <div style={{fontFamily: MONO, fontSize: 36, color: SUB, marginTop: 18, position: 'relative', display: 'inline-block'}}>/home/root<div style={{position: 'absolute', left: -6, right: -6, top: '50%', height: 6, background: A, borderRadius: 3, transform: `scaleX(${P(t, ex + 1.2, 0.4)})`, transformOrigin: 'left'}}/></div></div></Card>
    <Card x={540} y={980} w={1160} h={0} p={0}/>
    <div style={{position: 'absolute', left: 540, top: 968, fontFamily: MONO, fontSize: 48, color: INK, ...rise(P(t, cd, 0.5)), opacity: P(t, cd, 0.5) * out}}><span style={{color: G}}>$ </span>cd <span style={{fontFamily: SANS, fontSize: 38, color: SUB, opacity: P(t, cue('home', 'nothing'), 0.3)}}>(nothing after) </span><span style={{fontFamily: SANS, fontSize: 38, color: SUB, opacity: P(t, cue('home', 'takes'), 0.3)}}>→ takes you to </span><span style={{fontFamily: MONO, fontSize: 38, color: G, opacity: P(t, cue('home', 'home.'), 0.3)}}>/home/sam</span></div>
  </>;
};
const Proc: React.FC<{t: number}> = ({t}) => {
  const sc = S('proc'); const ty = cue('proc', 'Type'); const ans = cue('proc', 'answers');
  const virt = cue('proc', 'virtual'); const out = 1 - P(t, sc.end - 0.35, 0.35);
  return <>
    <Terminal t={t} t0={sc.start} t1={sc.end} title="sam@web-01: ~ (kernel)" lines={[{t: 'cat /proc/2387/status', k: 'cmd', at: ty + 0.2, dur: 3.6}, {t: 'Name:   nginx', at: ans, hl: cue('proc', 'name,')}, {t: 'State:  S (sleeping)', at: ans + 0.9, hl: cue('proc', 'state,')}, {t: 'Pid:    2387', at: ans + 1.3}, {t: 'PPid:   1', at: ans + 1.7, hl: cue('proc', 'parent')}, {t: '...', at: ans + 2.0}, {t: 'VmRSS:  5632 kB', at: ans + 2.4, hl: cue('proc', 'memory')}]}/>
    <Stop t={t} t0={sc.start} t1={ty + 0.2} k="THE STRANGE ONE" h="/proc" notes={[{s: "port 80 freed", at: cue("proc", "freed")}, {s: "nginx restarted", at: cue("proc", "restarted")}, {s: "main PID 2387", at: cue("proc", "2387"), c: A}]}/>
    <div style={{position: 'absolute', left: 1580, top: 190, width: 300, opacity: out}}>
      <div style={{height: 110, borderRadius: 18, background: CARD, border: `2px solid ${G}`, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 12, fontFamily: MONO, fontSize: 44, color: INK, ...rise(P(t, sc.start + 0.3, 0.5))}}><IconCpu size={46} color={G}/>/proc</div>
      <div style={{marginTop: 40, height: 200, borderRadius: 18, background: CARD, border: `2px solid ${A}`, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 6, ...rise(P(t, cue('proc', 'disk.'), 0.5))}}>
        <div style={{position: 'relative'}}><IconDeviceFloppy size={80} color={SUB}/><IconBan size={110} color={A} style={{position: 'absolute', left: -15, top: -15}}/></div>
        <div style={{fontFamily: SANS, fontSize: 30, fontWeight: 800, color: A}}>not on disk</div></div>
      <div style={{marginTop: 40, height: 110, borderRadius: 18, background: CARD2, border: `2px solid ${G}`, boxShadow: `0 0 30px ${G}55`, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: SANS, fontSize: 32, fontWeight: 800, color: G, ...rise(P(t, virt, 0.5))}}>made by the kernel</div>
      <div style={{marginTop: 40, height: 100, borderRadius: 18, background: CARD, border: `2px solid ${LINE}`, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 10, fontFamily: MONO, fontSize: 38, color: INK, ...rise(P(t, cue('proc', 'folder', 1), 0.5))}}><IconFolder size={40} color={G}/>2387/</div>
    </div>
  </>;
};
const Dev: React.FC<{t: number}> = ({t}) => {
  const sc = S('dev'); const sda = cue('dev', '/dev/sda,'); const nul = cue('dev', '/dev/null'); const out = 1 - P(t, sc.end - 0.35, 0.35);
  return <>
    <Terminal t={t} t0={sc.start} t1={sc.end} title="sam@web-01: ~ (devices)" lines={[{t: 'ls -l /dev/sda /dev/null', k: 'cmd', at: sc.start + 0.4}, {t: 'crw-rw-rw- 1 root root 1, 3 Nov  3 09:02', at: cue('dev', 'device')}, {t: '  /dev/null', at: cue('dev', 'device') + 0.1}, {t: 'brw-rw---- 1 root disk 8, 0 Nov  3 09:02', at: cue('dev', 'device') + 0.3}, {t: '  /dev/sda', at: cue('dev', 'device') + 0.4}, {t: 'echo "junk" > /dev/null', k: 'cmd', at: nul + 0.4}]}/>
    <div style={{position: 'absolute', left: 1580, top: 190, width: 300, opacity: out}}>
      <div style={{height: 220, borderRadius: 18, background: CARD, border: `2px solid ${G}`, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 10, ...rise(P(t, sda, 0.5))}}><IconDatabase size={80} color={G}/><span style={{fontFamily: MONO, fontSize: 36, color: INK}}>/dev/sda</span><span style={{fontFamily: SANS, fontSize: 26, color: SUB}}>your first disk</span></div>
      <div style={{position: 'relative', marginTop: 60, height: 300, borderRadius: 18, background: CARD, border: `2px solid ${A}`, overflow: 'hidden', ...rise(P(t, nul, 0.5))}}>
        {[0, 1, 2].map(i => { const p = interpolate(t, [nul + 0.5 + i * 0.7, nul + 1.4 + i * 0.7], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
          return <div key={i} style={{position: 'absolute', left: 70, top: 20 + p * 170, fontFamily: MONO, fontSize: 32, color: INK, opacity: p > 0 && p < 1 ? 1 - p : 0, transform: `scale(${1 - p * 0.7})`}}>"junk"</div>; })}
        <div style={{position: 'absolute', left: 0, right: 0, bottom: 20, textAlign: 'center', fontFamily: MONO, fontSize: 36, color: A}}>/dev/null</div></div>
    </div>
  </>;
};
const Recap: React.FC<{t: number}> = ({t}) => {
  const sc = S('recap'); if (t < sc.start - 0.2 || t > sc.end) return null; const out = 1 - P(t, sc.end - 0.35, 0.35);
  const rows = [['/usr/bin  /usr/sbin', 'programs', 'nginx', '/usr/bin'], ['/bin', 'shortcut to /usr/bin (Ubuntu)', '/bin/bash', '/bin'], ['/etc', 'config', 'nginx.conf', '/etc'], ['/var', 'changing data', 'error.log', '/var'], ['/home', 'your files', '/home/sam', '/home'], ['/proc  /dev', 'live kernel views', '/proc/2387', '/proc']];
  return <AbsoluteFill style={{opacity: out * P(t, sc.start - 0.2, 0.4)}}>
    <div style={{position: 'absolute', left: 140, top: 160, width: 1640, display: 'grid', gridTemplateColumns: '520px 640px 480px', fontFamily: SANS, fontSize: 30, fontWeight: 800, color: SUB, letterSpacing: 2, padding: '0 30px'}}><div>FOLDER</div><div>WHAT IT HOLDS</div><div>IN OUR FIX</div></div>
    {rows.map((r, i) => { const at = cue('recap', r[3]); const p = P(t, at, 0.5); const hot = t >= at && (i === rows.length - 1 || t < cue('recap', rows[i + 1][3]));
      return <div key={i} style={{position: 'absolute', left: 140, top: 215 + i * 118, width: 1640, height: 104, borderRadius: 14, background: hot ? CARD2 : CARD, border: `2px solid ${hot ? G : LINE}`, boxShadow: hot ? `0 0 ${16 + 46 * beat(t)}px ${G}${Math.round(0x44 + 0x90 * beat(t)).toString(16)}` : 'none', display: 'grid', gridTemplateColumns: '520px 640px 480px', alignItems: 'center', padding: '0 30px', boxSizing: 'border-box', ...rise(p, 20)}}>
        <div style={{fontFamily: MONO, fontSize: 40, color: G, whiteSpace: 'pre'}}>{r[0]}</div><div style={{fontFamily: SANS, fontSize: 38, fontWeight: 700, color: INK}}>{r[1]}</div><div style={{fontFamily: MONO, fontSize: 36, color: A}}>{r[2]}</div></div>; })}
    <div style={{position: 'absolute', left: 0, right: 0, top: 940, textAlign: 'center', fontFamily: SANS, fontSize: 52, fontWeight: 900, color: INK, ...rise(P(t, cue('recap', 'Three'), 0.5))}}>One rule: <span style={{color: G}}>sort by type</span></div>
  </AbsoluteFill>;
};
const Outro: React.FC<{t: number}> = ({t}) => {
  const sc = S('outro'); if (t < sc.start - 0.2 || t > EC + 0.4) return null; const out = 1 - P(t, EC - 0.1, 0.4);
  const ask = cue('outro', 'Ask');
  const m = [['programs', '/usr/bin'], ['config', '/etc'], ['data', '/var'], ['yours', '/home']];
  return <AbsoluteFill style={{opacity: out * P(t, sc.start - 0.2, 0.4)}}>
    <div style={{position: 'absolute', left: 0, right: 0, top: 220, textAlign: 'center', fontFamily: SANS, fontSize: 60, fontWeight: 800, color: INK, ...rise(P(t, sc.start, 0.5))}}>What kind of file? <span style={{color: G}}>→ where it lives</span></div>
    <div style={{position: 'absolute', left: 0, right: 0, top: 520, textAlign: 'center', fontFamily: SANS, fontSize: 54, fontWeight: 800, opacity: 1 - P(t, ask - 0.2, 0.3)}}><span style={{color: RED, opacity: P(t, cue('outro', 'breaks,'), 0.3)}}>server breaks? </span><span style={{color: SUB, opacity: P(t, cue('outro', 'hunt'), 0.3)}}>don't hunt for </span><span style={{color: A, opacity: P(t, cue('outro', 'folder.'), 0.3)}}>the app's folder</span></div>
    {m.map((x, i) => <Card key={i} x={140 + i * 420} y={420} w={380} h={300} p={P(t, ask + 0.3 + i * 0.35, 0.5)} glow={G}>
      <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', height: '100%', gap: 26}}><div style={{fontFamily: SANS, fontSize: 46, fontWeight: 800, color: INK}}>{x[0]}</div><div style={{fontFamily: MONO, fontSize: 50, color: G}}>{x[1]}</div></div></Card>)}
  </AbsoluteFill>;
};
// end card: logo + SUBSCRIBE left; right side left free for 2 YouTube end-screen videos
const End: React.FC<{t: number}> = ({t}) => {
  if (t < EC - 0.3) return null; const lt = t - EC; const bgIn = P(lt, -0.3, 0.4); const lg = P(lt, 0.05, 0.6), bt = P(lt, 0.35, 0.5);
  const press = lt > 0.9 && lt < 1.15 ? 1 - Math.sin((lt - 0.9) / 0.25 * Math.PI) * 0.08 : 1; const done = lt >= 1.03;
  const rl = lt < 1.1 ? -1 : (lt - 1.1) % 2.5; const ring = rl >= 0 && rl < 0.6 ? Math.sin(rl * 40) * 18 * (1 - rl / 0.6) : 0;
  const breathe = 0.5 + 0.5 * Math.sin(lt * 2.6);
  return <AbsoluteFill style={{opacity: bgIn}}>
    <Bg/>
    <div style={{position: 'absolute', left: 150, top: 230, width: 400, height: 400, borderRadius: 40, background: '#fff', overflow: 'hidden', boxShadow: `0 0 ${30 + 70 * breathe}px ${G}${Math.round(0x40 + 0x80 * breathe).toString(16)}`, ...rise(lg, 40)}}>
      <Img src={staticFile('bytecode_logo.png')} style={{width: 490, height: 490, marginLeft: -45, marginTop: -45}}/></div>
    <div style={{position: 'absolute', left: 150, top: 690, width: 400, height: 110, borderRadius: 55, background: done ? '#E5E7EB' : '#FF0033', color: done ? '#374151' : '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 16, fontFamily: SANS, fontSize: 42, fontWeight: 800, opacity: bt, transform: `translateY(${(1 - bt) * 40}px) scale(${press})`}}>
      {done ? 'SUBSCRIBED' : 'SUBSCRIBE'}<div style={{transform: `rotate(${ring}deg)`, transformOrigin: '50% 10%', display: 'flex'}}><IconBell size={46} color={done ? '#374151' : '#fff'} stroke={2.4}/></div></div>
    <div style={{position: 'absolute', left: 820, top: 150, fontFamily: SANS, fontSize: 46, fontWeight: 800, color: INK, ...rise(P(lt, 0.4, 0.5))}}>Watch <span style={{color: G}}>next</span></div>
    {[0, 1].map(i => <div key={i} style={{position: 'absolute', left: 820, top: 240 + i * 400, width: 640, height: 360, borderRadius: 18, border: `2px solid ${G}${i ? '55' : '88'}`, boxShadow: `0 0 ${16 + 40 * breathe}px ${G}${Math.round(0x22 + 0x60 * breathe).toString(16)}`, ...rise(P(lt, 0.6 + i * 0.2, 0.5))}}/>)}
  </AbsoluteFill>;
};

export const LinuxFS: React.FC = () => {
  const f = useCurrentFrame(); const t = f / 60;
  const fontCss = `@font-face{font-family:Inter;src:url(${staticFile('Inter.ttf')}) format('truetype');font-weight:100 900;}@font-face{font-family:JBM;src:url(${staticFile('linuxfs/JBMono.ttf')}) format('truetype');font-weight:100 900;}`;
  const on = (id: string) => { const s = S(id); return t >= s.start - 0.4 && t <= s.end + 0.05; };
  return <AbsoluteFill style={{background: BG}}>
    <style>{fontCss}</style><Bg/>
    <Audio src={staticFile('linuxfs/vo.wav')}/>
    {on('hook') && <Hook t={t}/>}{on('agenda') && <Agenda t={t}/>}{on('root') && <RootScene t={t}/>}{on('which') && <Which t={t}/>}
    {on('symlink') && <Symlink t={t}/>}{on('etc') && <Etc t={t}/>}{on('drop') && <Drop t={t}/>}{on('var') && <Var t={t}/>}{on('count') && <Count t={t}/>}
    {on('home') && <Home t={t}/>}{on('proc') && <Proc t={t}/>}{on('dev') && <Dev t={t}/>}{on('recap') && <Recap t={t}/>}{on('outro') && <Outro t={t}/>}
    <End t={t}/>
    <Caption t={t}/>
  </AbsoluteFill>;
};
export const LINUXFS_FRAMES = Math.round(TOTAL * 60);
