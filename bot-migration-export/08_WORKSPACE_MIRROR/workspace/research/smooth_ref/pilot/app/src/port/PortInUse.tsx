// Long video: Port Already in Use (EADDRINUSE) (Nov 6 2026). 1920x1080 @60. Static camera. Look: dark slate + amber, cyan = the new process, rose = errors.
import React from 'react';
import {AbsoluteFill, Audio, Img, staticFile, useCurrentFrame, interpolate, Easing, spring} from 'remotion';
import {IconServer, IconBell, IconThumbUp, IconCheck, IconX, IconRefresh, IconBrandDocker, IconTerminal2, IconGhost, IconApps, IconDoor, IconAlertTriangle, IconBook, IconClock, IconBolt, IconMail, IconDeviceLaptop, IconBox} from '@tabler/icons-react';
import TL from './timeline.json';

const BG = '#0E1726', DOT = 'rgba(148,163,184,0.10)', CARD = '#16233A', CARD2 = '#1E2E4A', LINE = '#2C3E5E', TERM = '#0A111E';
const A = '#F5A524', A2 = '#FBBF24', CY = '#38BDF8', INK = '#E6EDF7', SUB = '#94A3B8', RED = '#F43F5E', OK = '#34D399';
const SHADOW = '0 14px 34px rgba(0,0,0,0.35), 0 2px 6px rgba(0,0,0,0.25)';
const SANS = 'Inter, sans-serif', MONO = 'JBM, "DejaVu Sans Mono", monospace';
const ease = Easing.bezier(0.22, 1, 0.36, 1);
const P = (t: number, s: number, d = 0.6) => interpolate(t, [s, s + d], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
const rise = (p: number, dy = 30) => ({opacity: p, transform: `translateY(${(1 - p) * dy}px)`});
const pop = (t: number, s: number) => { if (t < s) return 0; return spring({frame: Math.round((t - s) * 60), fps: 60, config: {damping: 12, stiffness: 160, mass: 0.6}}); };
type W = {d: string; s: number}; type Sc = {id: string; start: number; end: number; vdur: number; words: W[]};
const SC: Sc[] = (TL as any).scenes; const TOTAL: number = (TL as any).total; const EC: number = (TL as any).endcard;
const nz = (s: string) => s.toLowerCase().replace(/[^a-z0-9_:$=.-]/g, '').replace(/[.,:]+$/, '');
const S = (id: string) => SC.find(x => x.id === id)!;
const cue = (id: string, word: string, nth = 0): number => {
  const sc = S(id); let k = -1; const w = nz(word);
  for (const x of sc.words) { if (nz(x.d) === w) { k++; if (k === nth) return x.s; } }
  for (const x of sc.words) if (nz(x.d).includes(w)) return x.s;
  console.warn('CUE MISS', id, word); return sc.start;
};
const outOf = (t: number, id: string) => 1 - P(t, S(id).end - 0.35, 0.35);

// ---------- caption ----------
const KEY = ['port', 'ports', 'door', 'pid', 'pid.', 'lsof', 'ss', 'netstat', 'tasklist', 'taskkill', 'kill', 'sigterm', 'listening', 'listener', 'listen', 'docker', 'host', 'politely', 'subscribe', 'like', 'socket', 'so_reuseaddr', 'time_wait', 'libuv', 'process', 'free', 'find'];
const WARN = ['wrong', 'eaddrinuse', 'boom', 'clashes', 'zombie', 'orphan', 'sigkill', '-9', 'never', 'refuses', 'allocated', 'no', 'steals', 'ignores', "don't", 'forces'];
const chunks = (sc: Sc) => { const out: W[][] = []; let cur: W[] = [];
  sc.words.forEach((w, i) => { cur.push(w); const end = /[.?!,:]$/.test(w.d); const rest = sc.words.length - i - 1;
    if ((end && cur.length >= 4 && rest !== 1 && rest !== 2) || cur.length >= 6 || rest === 0) { out.push(cur); cur = []; } }); return out; };
const ALL = SC.map(sc => chunks(sc)).flat();
const BEATS: number[] = []; SC.forEach(sc => sc.words.forEach((w, i) => { const n = nz(w.d); const prev = sc.words[i - 1]; if (i === 0 || /[.?!]$/.test(prev.d) || KEY.includes(n) || WARN.includes(n)) BEATS.push(w.s); }));
const beat = (t: number) => { let lb = -99; for (const b of BEATS) { if (b <= t) lb = b; else break; } return t >= EC ? 0 : Math.exp(-(t - lb) / 0.4); };
const Caption: React.FC<{t: number}> = ({t}) => {
  if (t >= EC) return null;
  let idx = -1; ALL.forEach((c, i) => { if (c[0].s - 0.05 <= t) idx = i; }); if (idx < 0) return null;
  const c = ALL[idx]; const last = c[c.length - 1]; const nextS = ALL[idx + 1]?.[0].s ?? 1e9;
  if (t > last.s + 1.4 && t < nextS - 0.05) return null;
  return <div style={{position: 'absolute', top: 62, left: 100, width: 1440, height: 84, display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 15, fontFamily: SANS, fontSize: 48, fontWeight: 800, letterSpacing: -0.5}}>
    {c.map((w, i) => { const p = P(t, w.s - 0.04, 0.22); const n = nz(w.d); const col = WARN.includes(n) ? RED : KEY.includes(n) ? A : INK;
      return <span key={i} style={{color: col, opacity: p, transform: `translateY(${(1 - p) * 14}px)`, whiteSpace: 'nowrap', fontFamily: /[-:_$=/]/.test(w.d) && !/^[A-Za-z]+[,.]?$/.test(w.d) ? MONO : SANS}}>{w.d}</span>; })}
  </div>;
};

// ---------- chapter pill ----------
const CH: [string, string][] = [['port', 'PORTS 101'], ['why', 'WHY'], ['find', 'MAC / LINUX'], ['win', 'WINDOWS'], ['kill', 'KILL SAFELY'], ['timewait', 'TIME_WAIT'], ['env', 'PORT ENV'], ['docker', 'DOCKER -p'], ['recap', 'RECAP']];
const Pill: React.FC<{t: number}> = ({t}) => {
  if (t >= EC - 0.2) return null; let lab = ''; let at = 0; CH.forEach(([id, l]) => { if (t >= S(id).start) { lab = l; at = S(id).start; } }); if (!lab) return null;
  const p = P(t, S('port').start, 0.5) * (1 - P(t, EC - 0.6, 0.4)); const flash = Math.exp(-(t - at) / 0.5);
  return <div style={{position: 'absolute', left: 1580, top: 70, width: 260, opacity: p}}>
    <div style={{height: 60, borderRadius: 30, background: CARD, boxShadow: `${SHADOW}, 0 0 ${24 * flash}px ${A}88`, border: `2px solid ${flash > 0.3 ? A : LINE}`, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 10, fontFamily: SANS, fontSize: 25, fontWeight: 800, color: A, letterSpacing: 1}}>
      <div style={{width: 12, height: 12, borderRadius: 6, background: A}}/>{lab}</div>
    <div style={{marginTop: 10, height: 6, borderRadius: 3, background: LINE}}><div style={{width: `${Math.min(1, t / EC) * 100}%`, height: 6, borderRadius: 3, background: A}}/></div>
  </div>;
};

const Bg: React.FC = () => <AbsoluteFill style={{background: `radial-gradient(1200px 700px at 50% 45%, #13203A 0%, ${BG} 70%)`}}><AbsoluteFill style={{backgroundImage: `radial-gradient(${DOT} 2px, transparent 2.5px)`, backgroundSize: '48px 48px'}}/></AbsoluteFill>;
const Card: React.FC<{x: number; y: number; w: number; h: number; p: number; glow?: string; children?: any; style?: any}> = ({x, y, w, h, p, glow, children, style}) => {
  const b = beat(useCurrentFrame() / 60);
  return <div style={{position: 'absolute', left: x, top: y, width: w, height: h, background: CARD, borderRadius: 22, border: `2px solid ${glow ?? LINE}`, boxShadow: `${SHADOW}${glow ? `, 0 0 ${18 + 26 * b}px ${glow}${Math.round(0x30 + 0x40 * b).toString(16)}` : ''}`, ...rise(p), ...style}}>{children}</div>; };
const Chip: React.FC<{x: number; y: number; p: number; c?: string; children: any; size?: number; mono?: boolean}> = ({x, y, p, c = A, children, size = 34, mono}) =>
  <div style={{position: 'absolute', left: x, top: y, padding: '12px 26px', borderRadius: 16, background: CARD, border: `2px solid ${c}`, boxShadow: SHADOW, fontFamily: mono ? MONO : SANS, fontSize: size, fontWeight: 800, color: c, whiteSpace: 'nowrap', opacity: Math.min(1, p), transform: `scale(${0.85 + 0.15 * p})`, transformOrigin: 'left center'}}>{children}</div>;
const Strike: React.FC<{p: number; w: number; x?: number; y?: string | number}> = ({p, w, x = -8, y = '50%'}) => <div style={{position: 'absolute', left: x, top: y, width: w * p, height: 8, borderRadius: 4, background: RED, boxShadow: `0 0 14px ${RED}88`}}/>;

// ---------- typing terminal ----------
type TLn = {t: string; at: number; c?: string; band?: number; bandC?: string; cmd?: boolean; prompt?: string};
const Term: React.FC<{t: number; x: number; y: number; w: number; lines: TLn[]; p: number; title: string; fs?: number; glow?: string}> = ({t, x, y, w, lines, p, title, fs = 34, glow = A}) => {
  const lh = Math.round(fs * 1.6); const cw = fs * 0.6;
  let lastTyped = -1; lines.forEach((l, i) => { if (t >= l.at) lastTyped = i; });
  return <Card x={x} y={y} w={w} h={64 + lines.length * lh + 44} p={p} glow={glow} style={{background: TERM, overflow: 'hidden'}}>
    <div style={{height: 60, background: '#111B2E', display: 'flex', alignItems: 'center', gap: 12, paddingLeft: 26, borderBottom: `1px solid ${LINE}`}}>
      {['#FF5F57', '#FEBC2E', '#28C840'].map(c => <div key={c} style={{width: 18, height: 18, borderRadius: 9, background: c}}/>)}
      <div style={{marginLeft: 22, color: SUB, fontFamily: MONO, fontSize: 24}}>{title}</div></div>
    <div style={{padding: '20px 34px', fontFamily: MONO, fontSize: fs, lineHeight: `${lh}px`, color: INK, whiteSpace: 'pre'}}>
      {lines.map((l, i) => { const o = P(t, l.at, 0.2); const cps = l.cmd ? 28 : 120; const n = Math.floor(interpolate(t, [l.at, l.at + Math.max(0.15, l.t.length / cps)], [0, l.t.length], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
        const band = l.band != null ? P(t, l.band, 0.4) : 0; const bc = l.bandC ?? A; const pr = l.prompt ?? '$ ';
        const cur = i === lastTyped && l.cmd && Math.floor(t * 2.5) % 2 === 0;
        return <div key={i} style={{opacity: o, position: 'relative', margin: '0 -14px', padding: '0 14px', borderRadius: 8, height: lh, background: band > 0 ? `${bc}${Math.round(0x30 * band).toString(16).padStart(2, '0')}` : 'transparent', outline: band > 0 ? `3px solid ${bc}${Math.round(0xff * band).toString(16).padStart(2, '0')}` : 'none', color: l.c ?? (l.cmd ? INK : SUB)}}>
          {l.cmd && <span style={{color: OK}}>{pr}</span>}{l.t.slice(0, n)}{cur && <span style={{display: 'inline-block', width: cw, height: fs * 1.05, background: A, verticalAlign: 'middle', marginLeft: 2}}/>}
        </div>; })}
    </div></Card>; };

// ---------- door (port) ----------
const Door: React.FC<{x: number; y: number; n: string; owner?: string; oc?: string; op?: number; busy?: boolean; free?: boolean; w?: number; h?: number}> = ({x, y, n, owner, oc = A, op = 0, busy, free, w = 200, h = 300}) =>
  <div style={{position: 'absolute', left: x, top: y, width: w, height: h}}>
    <div style={{position: 'absolute', inset: 0, borderRadius: '18px 18px 6px 6px', background: CARD2, border: `3px solid ${busy ? oc : free ? OK : LINE}`, boxShadow: busy ? `0 0 26px ${oc}55` : 'none'}}/>
    <div style={{position: 'absolute', left: 0, right: 0, top: 14, textAlign: 'center', fontFamily: MONO, fontSize: 40, fontWeight: 800, color: busy ? oc : free ? OK : INK}}>:{n}</div>
    <div style={{position: 'absolute', right: 22, top: h * 0.55, width: 14, height: 14, borderRadius: 7, background: SUB}}/>
    {owner && <div style={{position: 'absolute', left: 14, right: 14, bottom: 18, height: 96, borderRadius: 14, background: `${oc}22`, border: `2px solid ${oc}`, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', opacity: op, transform: `scale(${0.6 + 0.4 * op})`}}>
      <IconServer size={34} color={oc}/><div style={{fontFamily: MONO, fontSize: 22, color: INK, marginTop: 4}}>{owner}</div></div>}
  </div>;
const Proc: React.FC<{x: number; y: number; label: string; sub: string; c: string; p: number; shake?: number}> = ({x, y, label, sub, c, p, shake = 0}) =>
  <div style={{position: 'absolute', left: x + Math.sin(shake * 40) * 14 * shake, top: y, width: 300, height: 130, borderRadius: 18, background: CARD, border: `3px solid ${c}`, boxShadow: `${SHADOW}, 0 0 24px ${c}55`, display: 'flex', alignItems: 'center', gap: 16, paddingLeft: 22, opacity: Math.min(1, p), transform: `scale(${0.8 + 0.2 * Math.min(1, p)})`}}>
    <IconTerminal2 size={48} color={c}/><div><div style={{fontFamily: MONO, fontSize: 28, fontWeight: 800, color: c}}>{label}</div><div style={{fontFamily: SANS, fontSize: 22, color: SUB}}>{sub}</div></div></div>;

// ---------- scenes ----------
const ERR = 'Error: listen EADDRINUSE: address already in use :::3000';
const Hook: React.FC<{t: number}> = ({t}) => {
  const sc = S('hook'); const out = outOf(t, 'hook'); const k = (w: string, n = 0) => cue('hook', w, n);
  const wrong = k('Wrong.'); const st = P(t, wrong - 0.05, 0.4); const rs = k('Restart');
  return <AbsoluteFill style={{opacity: out}}>
    <Term t={t} x={140} y={200} w={1640} p={P(t, sc.start, 0.4)} title="~/shop-api — zsh" fs={36} glow={t >= k('boom.') ? RED : A} lines={[
      {t: 'npm run dev', at: k('npm') - 0.1, cmd: true},
      {t: '> shop-api@1.0.0 dev', at: k('dev,') + 0.1},
      {t: ERR, at: k('boom.'), c: RED, band: k('Address'), bandC: RED},
      {t: '    at Server.setupListenHandle [as _listen2]', at: k('boom.') + 0.5}]}/>
    {[[140, 'the old reflex', 'restart the laptop', '~3 min · lose every tab', SUB, rs - 0.1], [1020, 'the real fix', 'lsof -i :3000', '~2 s · see who owns it', OK, k('one')]].map(([x, h, c, s, col, at]: any, i) => {
      const dim = i === 0 ? 1 - 0.45 * P(t, wrong, 0.4) : 1;
      return <Card key={i} x={x} y={600} w={760} h={190} p={P(t, at, 0.4)} glow={i === 0 ? (t >= wrong ? RED : SUB) : OK} style={{opacity: P(t, at, 0.4) * dim}}>
        <div style={{padding: '22px 34px'}}><div style={{fontFamily: SANS, fontSize: 26, fontWeight: 800, letterSpacing: 2, color: i === 0 && t >= wrong ? RED : SUB}}>{i === 0 && t >= wrong ? 'WRONG FIX' : h.toUpperCase()}</div>
          <div style={{display: 'flex', alignItems: 'center', gap: 18, marginTop: 8, fontFamily: i ? MONO : SANS, fontSize: 50, fontWeight: 800, color: col}}>{i === 0 ? <IconRefresh size={54} color={SUB} style={{transform: `rotate(${interpolate(t, [rs, wrong], [0, 300], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}deg)`}}/> : <IconTerminal2 size={54} color={OK}/>}{c}</div>
          <div style={{fontFamily: SANS, fontSize: 28, color: SUB, marginTop: 8}}>{s}</div></div></Card>; })}
    <div style={{position: 'absolute', left: 900, top: 670, width: 120, textAlign: 'center', fontFamily: SANS, fontSize: 36, fontWeight: 900, color: SUB, opacity: P(t, wrong, 0.3)}}>vs</div>
    <Chip x={140} y={840} p={pop(t, k('owns'))} c={CY} size={36}>something still owns :3000</Chip>
  </AbsoluteFill>;
};
const Agenda: React.FC<{t: number}> = ({t}) => {
  const sc = S('agenda'); const out = outOf(t, 'agenda'); const k = (w: string, n = 0) => cue('agenda', w, n);
  const items = [{n: '1', h: 'What a port really is', at: k('One:')}, {n: '2', h: 'Find the process: Mac, Linux, Windows', at: k('Two:')}, {n: '3', h: 'Free it safely, Docker included', at: k('Three:')}];
  return <AbsoluteFill style={{opacity: out * P(t, sc.start - 0.2, 0.4)}}>
    <div style={{position: 'absolute', left: 140, top: 200, fontFamily: SANS, fontSize: 60, fontWeight: 800, color: INK, letterSpacing: -1.5, ...rise(P(t, sc.start, 0.5))}}>In the next <span style={{color: A}}>6 minutes</span></div>
    {items.map((x, i) => <Card key={i} x={140} y={320 + i * 220} w={1400} h={190} p={P(t, x.at, 0.5)} glow={t >= x.at ? A : undefined}>
      <div style={{display: 'flex', alignItems: 'center', height: '100%', gap: 40, paddingLeft: 40}}>
        <div style={{width: 110, height: 110, borderRadius: 24, background: CARD2, color: A, fontFamily: SANS, fontWeight: 900, fontSize: 64, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{x.n}</div>
        <div style={{fontFamily: SANS, fontSize: 52, fontWeight: 800, color: INK}}>{x.h}</div></div></Card>)}
  </AbsoluteFill>;
};
// building with doors; process A owns 3000, process B bounces off
const Building: React.FC<{t: number; p: number; ownAt: number; secondAt: number; noAt: number; x?: number; label?: string}> = ({t, p, ownAt, secondAt, noAt, x = 300, label = '127.0.0.1'}) => {
  const doors = ['22', '80', '443', '3000', '5432'];
  const bx = interpolate(t, [secondAt, noAt], [1700, 1250], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
  const bounce = t > noAt ? 1250 + 230 * P(t, noAt, 0.5) : bx; const shake = t > noAt ? Math.exp(-(t - noAt) / 0.35) : 0;
  return <div style={{position: 'absolute', inset: 0, opacity: p}}>
    <div style={{position: 'absolute', left: x, top: 210, width: 1160, height: 470, borderRadius: 26, background: CARD, border: `2px solid ${LINE}`, boxShadow: SHADOW}}>
      <div style={{position: 'absolute', left: 30, top: 22, display: 'flex', alignItems: 'center', gap: 14, fontFamily: MONO, fontSize: 34, color: INK}}><IconDeviceLaptop size={40} color={A}/>IP address <span style={{color: A, fontWeight: 800}}>{label}</span></div>
    </div>
    {doors.map((d, i) => <Door key={d} x={x + 40 + i * 222} y={330} n={d} busy={d === '3000' && t >= ownAt} owner={d === '3000' ? 'node · 4812' : undefined} op={P(t, ownAt, 0.4)}/>)}
    {t >= secondAt && <Proc x={bounce} y={720} label="npm run dev" sub="wants :3000" c={CY} p={pop(t, secondAt)} shake={shake}/>}
    {t >= noAt && <div style={{position: 'absolute', left: 1020, top: 720, width: 130, height: 130, borderRadius: 65, background: RED, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${pop(t, noAt)})`, boxShadow: `0 0 30px ${RED}`}}><IconX size={84} color="#fff" stroke={3}/></div>}
  </div>;
};
const Port: React.FC<{t: number}> = ({t}) => {
  const sc = S('port'); const out = outOf(t, 'port'); const k = (w: string, n = 0) => cue('port', w, n);
  const only = k('only'); const docs = k('docs'); const sec = k('second'); const no = k('no,');
  const rule = P(t, only, 0.5) * (1 - P(t, sec - 0.4, 0.3)); const err = P(t, no + 0.4, 0.4) * (1 - P(t, docs - 0.4, 0.3));
  return <AbsoluteFill style={{opacity: out}}>
    <Building t={t} p={P(t, sc.start + 0.2, 0.5)} ownAt={k('listen')} secondAt={sec} noAt={no}/>
    <Chip x={300} y={180} p={pop(t, k('building.')) * (1 - P(t, k('door.') - 0.2, 0.3))} size={28}>IP address = the building</Chip>
    <Chip x={1010} y={180} p={pop(t, k('door.'))} size={28} c={CY}>port = the door number</Chip>
    <div style={{position: 'absolute', left: 300, top: 740, opacity: rule, transform: `translateY(${(1 - rule) * 20}px)`}}>
      <Card x={0} y={0} w={1160} h={130} p={1} glow={A}><div style={{display: 'flex', alignItems: 'center', justifyContent: 'center', height: '100%', gap: 20, fontFamily: SANS, fontSize: 46, fontWeight: 800, color: INK}}><IconDoor size={54} color={A}/>1 port + 1 address = <span style={{color: A}}>1 listener</span></div></Card></div>
    <div style={{position: 'absolute', left: 300, top: 900, fontFamily: MONO, fontSize: 40, fontWeight: 800, color: RED, opacity: err}}>EADDRINUSE: address already in use</div>
    <div style={{position: 'absolute', left: 0, top: 0, opacity: P(t, docs - 0.2, 0.4)}}>
      <Card x={300} y={720} w={1160} h={170} p={1} glow={A2}><div style={{padding: '20px 34px', fontFamily: SANS}}><div style={{display: 'flex', alignItems: 'center', gap: 12, fontSize: 26, fontWeight: 800, color: SUB, letterSpacing: 2}}><IconBook size={30} color={SUB}/>NODE.JS DOCS · net · server.listen()</div>
        <div style={{fontSize: 40, fontWeight: 700, color: INK, marginTop: 8}}>"One of the most common errors raised when listening is <span style={{color: RED, fontFamily: MONO}}>EADDRINUSE</span>."</div></div></Card></div>
  </AbsoluteFill>;
};
const Why: React.FC<{t: number}> = ({t}) => {
  const sc = S('why'); const out = outOf(t, 'why'); const k = (w: string, n = 0) => cue('why', w, n);
  const items: [any, string, string, number, string][] = [
    [IconTerminal2, 'old copy of the same server', 'still running in another tab', k('old'), A],
    [IconGhost, 'background watcher', '"zombie"? really an orphan, still alive', k('background'), A],
    [IconBrandDocker, 'Docker container', 'publishing port 3000', k('Docker'), CY],
    [IconApps, 'another app', 'got to :3000 first', k('another', 1), CY]];
  const rs = k('restart'); const fd = k('find');
  const titleIn = P(t, sc.start, 0.45) * (1 - P(t, items[0][3] - 0.25, 0.35));
  return <AbsoluteFill style={{opacity: out}}>
    <Card x={160} y={360} w={1600} h={200} p={titleIn} glow={A}>
      <div style={{display: 'flex', alignItems: 'center', gap: 28, height: '100%', paddingLeft: 48}}>
        <IconDoor size={72} color={A}/>
        <div style={{fontFamily: SANS, fontSize: 56, fontWeight: 800, color: INK}}>So who is <span style={{color: A}}>behind the door?</span></div>
      </div>
    </Card>
    {items.map(([I, h, s, at, c], i) => <Card key={i} x={140 + (i % 2) * 840} y={200 + Math.floor(i / 2) * 250} w={800} h={220} p={pop(t, at)} glow={t >= at ? c : undefined}>
      <div style={{display: 'flex', alignItems: 'center', gap: 28, height: '100%', paddingLeft: 34}}>
        <div style={{width: 110, height: 110, borderRadius: 24, background: CARD2, display: 'flex', alignItems: 'center', justifyContent: 'center'}}><I size={64} color={c}/></div>
        <div><div style={{fontFamily: SANS, fontSize: 40, fontWeight: 800, color: INK}}>{h}</div><div style={{fontFamily: SANS, fontSize: 28, color: SUB, marginTop: 8}}>{s}</div></div></div></Card>)}
    <Card x={140} y={730} w={1640} h={120} p={P(t, rs, 0.4)} glow={RED}><div style={{display: 'flex', alignItems: 'center', gap: 22, height: '100%', paddingLeft: 34, fontFamily: SANS, fontSize: 42, fontWeight: 800, color: INK}}><IconRefresh size={50} color={RED}/>a restart kills all four <span style={{color: RED}}>+ your whole session</span></div></Card>
    <Chip x={140} y={880} p={pop(t, fd)} c={OK} size={38}>find the exact process instead</Chip>
  </AbsoluteFill>;
};
const Find: React.FC<{t: number}> = ({t}) => {
  const sc = S('find'); const out = outOf(t, 'find'); const k = (w: string, n = 0) => cue('find', w, n);
  const ss = k('ss'); const A1 = P(t, sc.start, 0.4) * (1 - P(t, ss - 0.4, 0.4)); const A2 = P(t, ss - 0.1, 0.4);
  const lst = k('-sTCP:LISTEN');
  return <AbsoluteFill style={{opacity: out}}>
    <div style={{opacity: A1}}>
      <Term t={t} x={140} y={200} w={1640} p={1} title="~/shop-api — zsh (Mac or Linux)" fs={34} lines={[
        {t: 'lsof -i :3000', at: k('lsof') - 0.1, cmd: true},
        {t: 'COMMAND  PID USER  FD   TYPE DEVICE SIZE/OFF NODE NAME', at: k('output')},
        {t: 'node    4812 dev   23u  IPv6  58211      0t0  TCP *:3000 (LISTEN)', at: k('output') + 0.25, c: INK, band: k('PID,'), bandC: A},
        {t: 'lsof -iTCP:3000 -sTCP:LISTEN', at: lst, cmd: true}]}/>
      <Chip x={140} y={620} p={pop(t, k('lists'))} size={32}>lsof = list open files</Chip>
      <Chip x={650} y={620} p={pop(t, k('socket'))} size={32} c={CY}>a socket counts as a file</Chip>
      <Chip x={1230} y={620} p={pop(t, k('id.'))} size={32}>PID = process id: 4812</Chip>
      <Chip x={140} y={740} p={pop(t, lst + 0.2)} size={32} c={OK}>-sTCP:LISTEN → only the listener</Chip>
    </div>
    <div style={{opacity: A2}}>
      <Term t={t} x={140} y={200} w={1640} p={1} title="~/shop-api — bash (Linux)" fs={28} lines={[
        {t: 'ss -ltnp', at: ss, cmd: true},
        {t: 'State  Recv-Q Send-Q Local Address:Port  Peer Address:Port Process', at: ss + 0.6},
        {t: 'LISTEN 0      511                *:3000             *:*     users:(("node",pid=4812,fd=23))', at: ss + 0.9, c: INK, band: k('process', 1), bandC: A},
        {t: 'sudo ss -ltnp   # see other users\' processes', at: k('sudo,'), cmd: true}]}/>
      {[['-l', 'listening', k('-l')], ['-t', 'TCP', k('-t')], ['-n', 'numeric', k('-n')], ['-p', 'process', k('-p')]].map(([f, d, at]: any, i) =>
        <Card key={f} x={140 + i * 420} y={580} w={380} h={150} p={pop(t, at)} glow={t >= at ? A : undefined}>
          <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', height: '100%'}}><div style={{fontFamily: MONO, fontSize: 56, fontWeight: 800, color: A}}>{f}</div><div style={{fontFamily: SANS, fontSize: 30, color: INK, fontWeight: 700}}>{d}</div></div></Card>)}
      <Chip x={140} y={790} p={pop(t, k('another'))} size={32} c={RED}>another user's process? Process column stays empty</Chip>
      <Chip x={140} y={890} p={pop(t, k('sudo,'))} size={32} c={OK}>fix: run it with sudo</Chip>
    </div>
  </AbsoluteFill>;
};
const Win: React.FC<{t: number}> = ({t}) => {
  const sc = S('win'); const out = outOf(t, 'win'); const k = (w: string, n = 0) => cue('win', w, n);
  const tl = k('tasklist'); const pr = 'C:\\dev> ';
  return <AbsoluteFill style={{opacity: out}}>
    <Term t={t} x={140} y={200} w={1640} p={P(t, sc.start, 0.4)} title="Command Prompt — Windows" fs={30} glow={CY} lines={[
      {t: 'netstat -ano | findstr :3000', at: k('netstat') - 0.1, cmd: true, prompt: pr},
      {t: '  TCP    0.0.0.0:3000     0.0.0.0:0      LISTENING       4812', at: k('findstr') + 0.6, c: INK, band: k('LISTENING.'), bandC: A},
      {t: '  TCP    [::]:3000        [::]:0         LISTENING       4812', at: k('findstr') + 0.8, c: INK},
      {t: 'tasklist /FI "PID eq 4812"', at: tl, cmd: true, prompt: pr},
      {t: 'Image Name      PID Session Name  Session#   Mem Usage', at: tl + 1.0},
      {t: 'node.exe       4812 Console              1    48,212 K', at: tl + 1.2, c: INK, band: k('node.exe.'), bandC: OK}]}/>
    {[['-a', 'all + listening', k('-a')], ['-n', 'numeric', k('-n')], ['-o', 'owning PID', k('-o')]].map(([f, d, at]: any, i) =>
      <Card key={f} x={140 + i * 560} y={640} w={500} h={140} p={pop(t, at)} glow={t >= at ? CY : undefined}>
        <div style={{display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 22, height: '100%'}}><div style={{fontFamily: MONO, fontSize: 54, fontWeight: 800, color: CY}}>{f}</div><div style={{fontFamily: SANS, fontSize: 34, color: INK, fontWeight: 700}}>{d}</div></div></Card>)}
    <Chip x={140} y={830} p={pop(t, k('column.'))} size={32}>last column = PID 4812</Chip>
    <Chip x={620} y={830} p={pop(t, k('name.'))} size={32} c={OK}>tasklist names it: node.exe</Chip>
  </AbsoluteFill>;
};
const Kill: React.FC<{t: number}> = ({t}) => {
  const sc = S('kill'); const out = outOf(t, 'kill'); const k = (w: string, n = 0) => cue('kill', w, n);
  const term = k('SIGTERM,'); const k9 = k('-9.'); const sk = k('SIGKILL,'); const win = k('Windows,'); const bf = k('Before');
  const A1 = P(t, sc.start, 0.4) * (1 - P(t, win - 0.4, 0.4)); const A2 = P(t, win - 0.1, 0.4);
  const gone = P(t, k('check'), 0.6);
  return <AbsoluteFill style={{opacity: out}}>
    <div style={{opacity: A1}}>
      <Term t={t} x={140} y={200} w={1020} p={1} title="zsh" fs={32} lines={[
        {t: 'kill 4812', at: k('kill') - 0.1, cmd: true, band: term, bandC: OK},
        {t: 'lsof -i :3000', at: k('check'), cmd: true},
        {t: '(nothing: port 3000 is free)', at: k('check') + 0.7, c: OK},
        {t: 'kill -9 4812   # only if ignored', at: k('-9.'), cmd: true, band: sk, bandC: RED}]}/>
      <Card x={1220} y={200} w={560} h={364} p={1} glow={t >= k9 ? RED : OK}>
        <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', height: '100%', gap: 14}}>
          <div style={{opacity: 1 - 0.75 * gone * (t < k9 ? 1 : 0), transform: `scale(${1 - 0.15 * gone * (t < k9 ? 1 : 0)})`, display: 'flex', flexDirection: 'column', alignItems: 'center'}}><IconServer size={84} color={t >= k9 ? RED : A}/><div style={{fontFamily: MONO, fontSize: 34, color: INK}}>node · 4812</div></div>
          <div style={{display: 'flex', alignItems: 'center', gap: 12, fontFamily: SANS, fontSize: 30, fontWeight: 800, color: t >= k9 ? RED : OK, transform: `translateX(${(1 - P(t, t >= k9 ? k9 : term, 0.5)) * -120}px)`, opacity: P(t, term, 0.3)}}>
            {t >= k9 ? <IconBolt size={40} color={RED}/> : <IconMail size={40} color={OK}/>}{t >= k9 ? 'SIGKILL: no cleanup' : 'SIGTERM: "please exit"'}</div>
          <div style={{fontFamily: SANS, fontSize: 26, color: SUB, opacity: P(t, k('close'), 0.3) * (t < k9 ? 1 : 0)}}>closing files, finishing requests…</div></div></Card>
      <Chip x={140} y={640} p={pop(t, term)} c={OK} size={32}>kill PID → SIGTERM (default): asks nicely</Chip>
      <Chip x={140} y={760} p={pop(t, sk)} c={RED} size={32}>kill -9 → SIGKILL: cannot be caught</Chip>
    </div>
    <div style={{opacity: A2}}>
      <Term t={t} x={140} y={200} w={1640} p={1} title="Command Prompt — Windows" fs={34} glow={CY} lines={[
        {t: 'taskkill /PID 4812 /F', at: k('taskkill'), cmd: true, prompt: 'C:\\dev> ', band: k('/F'), bandC: RED},
        {t: 'SUCCESS: The process with PID 4812 has been terminated.', at: k('forces') + 0.3, c: OK}]}/>
      <Chip x={140} y={460} p={pop(t, k('/PID'))} size={32} c={CY} mono>/PID 4812 → which process</Chip>
      <Chip x={800} y={460} p={pop(t, k('forces'))} size={32} c={RED} mono>/F → force it</Chip>
      <Card x={140} y={620} w={1640} h={220} p={P(t, bf, 0.5)} glow={A2}>
        <div style={{display: 'flex', alignItems: 'center', gap: 28, height: '100%', paddingLeft: 40}}><IconAlertTriangle size={80} color={A2}/>
          <div><div style={{fontFamily: SANS, fontSize: 44, fontWeight: 800, color: INK}}>read the COMMAND name first</div>
            <div style={{fontFamily: SANS, fontSize: 32, color: SUB, marginTop: 10, opacity: P(t, k('database'), 0.4)}}>postgres, mysqld, a system service? stop it the proper way</div></div></div></Card>
    </div>
  </AbsoluteFill>;
};
const TimeWait: React.FC<{t: number}> = ({t}) => {
  const sc = S('timewait'); const out = outOf(t, 'timewait'); const k = (w: string, n = 0) => cue('timewait', w, n);
  const so = k('SO_REUSEADDR,'); const here = k('here'); const ask = k('If');
  const A1 = P(t, sc.start, 0.4) * (1 - P(t, so - 0.4, 0.4)); const A2 = P(t, so - 0.1, 0.4) * (1 - P(t, here - 0.4, 0.4)); const A3 = P(t, here - 0.1, 0.4) * (1 - P(t, ask - 0.4, 0.4)); const A4 = P(t, ask - 0.1, 0.4);
  const tw = k('TIME_WAIT.'); const cl = k('closes,'); const late = k('late');
  const fin = P(t, cl, 0.8); const ttl = 1 - interpolate(t, [tw + 0.5, so], [0, 0.85], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const lk = k('like'); const sb = k('subscribe.');
  return <AbsoluteFill style={{opacity: out}}>
    <div style={{opacity: A1}}>
      <Chip x={140} y={200} p={pop(t, sc.start + 0.2)} size={32}>stop → start → error flashes for a moment</Chip>
      {[[140, 'server :3000', A], [1380, 'browser', CY]].map(([x, l, c]: any, i) => <Card key={i} x={x} y={330} w={400} h={200} p={P(t, sc.start + 0.3 + i * 0.2, 0.4)} glow={c}>
        <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', height: '100%', gap: 10}}>{i ? <IconDeviceLaptop size={64} color={c}/> : <IconServer size={64} color={c}/>}<div style={{fontFamily: MONO, fontSize: 32, color: INK}}>{l}</div></div></Card>)}
      <svg width={1920} height={1080} style={{position: 'absolute', left: 0, top: 0}}>
        <line x1={560} y1={400} x2={1360} y2={400} stroke={LINE} strokeWidth={4}/>
        <line x1={560} y1={460} x2={1360} y2={460} stroke={LINE} strokeWidth={4}/></svg>
      {[0, 1].map(i => { const p = P(t, cl + i * 0.5, 0.7); return <div key={i} style={{position: 'absolute', left: i ? 1360 - 120 - 680 * p : 560 + 680 * p, top: (i ? 460 : 400) - 22, padding: '4px 16px', borderRadius: 10, background: OK, color: BG, fontFamily: MONO, fontSize: 26, fontWeight: 800, opacity: p > 0 && p < 1 ? 1 : 0}}>FIN</div>; })}
      <Card x={560} y={600} w={800} h={170} p={P(t, tw, 0.4) * fin} glow={A2}>
        <div style={{padding: '22px 34px'}}><div style={{display: 'flex', alignItems: 'center', gap: 16, fontFamily: MONO, fontSize: 44, fontWeight: 800, color: A2}}><IconClock size={48} color={A2}/>TIME_WAIT</div>
          <div style={{marginTop: 16, height: 18, borderRadius: 9, background: CARD2}}><div style={{width: `${ttl * 100}%`, height: 18, borderRadius: 9, background: A2}}/></div></div></Card>
      <Chip x={140} y={830} p={pop(t, k('first'))} size={30}>the side that closed first keeps a record</Chip>
      <Chip x={1020} y={830} p={pop(t, late)} size={30} c={CY}>so late packets can't hit a new connection</Chip>
    </div>
    <div style={{opacity: A2}}>
      <Term t={t} x={140} y={200} w={1640} p={1} title="what the server does before bind()" fs={34} lines={[
        {t: 'setsockopt(fd, SOL_SOCKET, SO_REUSEADDR, &on, sizeof(on));', at: so, c: INK, band: k('bind'), bandC: OK},
        {t: 'bind(fd, *:3000)   // ok, old connections in TIME_WAIT', at: k('bind') + 0.3, c: OK}]}/>
      <Card x={140} y={520} w={1640} h={170} p={P(t, k('Node'), 0.5)} glow={OK}><div style={{display: 'flex', alignItems: 'center', gap: 24, height: '100%', paddingLeft: 40}}><IconCheck size={64} color={OK}/>
        <div><div style={{fontFamily: SANS, fontSize: 42, fontWeight: 800, color: INK}}>Node already does this on Mac and Linux</div><div style={{fontFamily: MONO, fontSize: 28, color: SUB, marginTop: 6, opacity: P(t, k('libuv.'), 0.3)}}>libuv · src/unix/tcp.c · uv__tcp_bind()</div></div></div></Card>
    </div>
    <div style={{opacity: A3}}>
      <Card x={140} y={200} w={1640} h={200} p={1} glow={A2}><div style={{padding: '22px 34px', fontFamily: SANS}}><div style={{display: 'flex', alignItems: 'center', gap: 12, fontSize: 26, fontWeight: 800, color: SUB, letterSpacing: 2}}><IconBook size={30} color={SUB}/>LINUX MAN PAGE · socket(7) · SO_REUSEADDR</div>
        <div style={{fontSize: 40, fontWeight: 700, color: INK, marginTop: 10}}>"a socket may bind, <span style={{color: RED, opacity: P(t, k('except'), 0.3)}}>except when there is an active listening socket bound to the address</span>"</div></div></Card>
      <Door x={600} y={470} n="3000" busy owner="node · 4812" op={1}/>
      <Proc x={interpolate(t, [k('steals') - 0.6, k('steals')], [1500, 900], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease}) + 240 * P(t, k('steals'), 0.5)} y={560} label="SO_REUSEADDR" sub="new server" c={CY} p={pop(t, k('steals') - 0.7)} shake={t > k('steals') ? Math.exp(-(t - k('steals')) / 0.35) : 0}/>
      <Chip x={140} y={830} p={pop(t, k('running.'))} size={36} c={RED}>never steals a port from a running server</Chip>
    </div>
    <div style={{position: 'absolute', left: 0, right: 0, top: 440, display: 'flex', justifyContent: 'center', gap: 40, opacity: A4}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 14, padding: '18px 40px', borderRadius: 50, background: CARD, boxShadow: SHADOW, border: `2px solid ${t >= lk ? A : LINE}`, fontFamily: SANS, fontSize: 48, fontWeight: 800, color: t >= lk ? A : INK, transform: `scale(${1 + 0.12 * Math.exp(-Math.max(0, t - lk) / 0.3) * (t >= lk ? 1 : 0)})`}}><IconThumbUp size={56} color={t >= lk ? A : INK}/>Like</div>
      <div style={{display: 'flex', alignItems: 'center', gap: 14, padding: '18px 40px', borderRadius: 50, background: t >= sb ? '#FF0033' : CARD, boxShadow: SHADOW, fontFamily: SANS, fontSize: 48, fontWeight: 800, color: '#fff', transform: `scale(${1 + 0.12 * Math.exp(-Math.max(0, t - sb) / 0.3) * (t >= sb ? 1 : 0)})`}}>Subscribe<IconBell size={50} color="#fff"/></div></div>
  </AbsoluteFill>;
};
const Env: React.FC<{t: number}> = ({t}) => {
  const sc = S('env'); const out = outOf(t, 'env'); const k = (w: string, n = 0) => cue('env', w, n);
  const ps = k('PowerShell,'); const nc = k('process.env.PORT,'); const p31 = k('PORT=3001');
  return <AbsoluteFill style={{opacity: out}}>
    <Term t={t} x={140} y={200} w={1640} p={P(t, sc.start + 0.2, 0.4)} title="terminal" fs={34} lines={[
      {t: '# Mac / Linux', at: p31 - 0.3},
      {t: 'PORT=3001 npm run dev', at: p31, cmd: true, band: p31 + 0.8, bandC: OK},
      {t: '# Windows PowerShell', at: ps},
      {t: '$env:PORT=3001; npm run dev', at: k('$env:PORT'), cmd: true, prompt: 'PS> '}]}/>
    <Term t={t} x={140} y={590} w={1020} p={P(t, nc - 0.3, 0.4)} title="server.js" fs={32} glow={CY} lines={[
      {t: 'const port = process.env.PORT || 3000;', at: nc, c: INK, band: k('back'), bandC: CY},
      {t: 'app.listen(port);', at: nc + 0.6, c: INK}]}/>
    <Door x={1240} y={560} n="3000" busy owner="node · 4812" op={1} w={250} h={290}/>
    <Door x={1530} y={560} n="3001" free={t >= p31 + 0.8} owner="npm run dev" oc={CY} op={P(t, p31 + 0.8, 0.5)} busy={t >= p31 + 0.8} w={250} h={290}/>
    <Chip x={140} y={880} p={pop(t, k('Next.js'))} size={30} c={OK}>Next.js: reads PORT</Chip>
    <Chip x={540} y={880} p={pop(t, k('Vite'))} size={30} c={RED}>Vite: ignores PORT, use --port</Chip>
    <Chip x={1140} y={880} p={pop(t, k('next', 1))} size={30} c={CY}>default: tries the next free port</Chip>
  </AbsoluteFill>;
};
const Docker: React.FC<{t: number}> = ({t}) => {
  const sc = S('docker'); const out = outOf(t, 'docker'); const k = (w: string, n = 0) => cue('docker', w, n);
  const run = k('Run'); const A1 = P(t, sc.start, 0.4) * (1 - P(t, run - 0.4, 0.4)); const A2 = P(t, run - 0.1, 0.4);
  const fst = k('first'); const snd = k('second'); const hs = k('host');
  return <AbsoluteFill style={{opacity: out}}>
    <div style={{opacity: A1}}>
      <Term t={t} x={140} y={200} w={1640} p={1} title="zsh" fs={38} glow={CY} lines={[{t: 'docker run -p 3000:3000 shop-api', at: k('docker') - 0.1, cmd: true}]}/>
      {[[140, 'YOUR MACHINE (host)', ':3000', A, fst, IconDeviceLaptop], [1040, 'CONTAINER', ':3000', CY, snd, IconBox]].map(([x, h, n, c, at, I]: any, i) =>
        <Card key={i} x={x} y={410} w={740} h={250} p={pop(t, at)} glow={i === 0 && t >= hs ? RED : c}>
          <div style={{display: 'flex', alignItems: 'center', gap: 26, height: '100%', paddingLeft: 40}}><I size={80} color={c}/><div><div style={{fontFamily: SANS, fontSize: 30, fontWeight: 800, color: SUB, letterSpacing: 2}}>{h}</div><div style={{fontFamily: MONO, fontSize: 72, fontWeight: 800, color: i === 0 && t >= hs ? RED : c}}>{n}</div></div></div></Card>)}
      <div style={{position: 'absolute', left: 880, top: 505, width: 160, height: 60, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: MONO, fontSize: 40, fontWeight: 800, color: SUB, opacity: P(t, snd, 0.4)}}>→</div>
      <Chip x={140} y={700} p={pop(t, hs)} size={30} c={RED}>the host side is the one that clashes</Chip>
      <Chip x={140} y={800} p={pop(t, k('allocated,'))} size={30} c={RED} mono>Bind for 0.0.0.0:3000 failed: port is already allocated</Chip>
      <Chip x={140} y={900} p={pop(t, k('lsof'))} size={30} c={A}>lsof may only show Docker, not your app</Chip>
    </div>
    <div style={{opacity: A2}}>
      <Term t={t} x={140} y={200} w={1640} p={1} title="zsh" fs={30} glow={CY} lines={[
        {t: 'docker ps', at: run, cmd: true},
        {t: 'CONTAINER ID   IMAGE      PORTS                    NAMES', at: run + 0.5},
        {t: 'a1b2c3d4e5f6   shop-api   0.0.0.0:3000->3000/tcp   old-api', at: run + 0.7, c: INK, band: k('PORTS'), bandC: A},
        {t: 'docker stop old-api', at: k('stop'), cmd: true},
        {t: 'docker run -p 3001:3000 shop-api', at: k('3001:3000.'), cmd: true, band: k('3001:3000.') + 0.6, bandC: OK}]}/>
      <Chip x={140} y={650} p={pop(t, k('3001:3000.') + 0.3)} size={34} c={OK} mono>host :3001 → container :3000</Chip>
      <Chip x={140} y={770} p={pop(t, k('inside'))} size={34} c={CY}>the app inside still listens on 3000</Chip>
    </div>
  </AbsoluteFill>;
};
const Recap: React.FC<{t: number}> = ({t}) => {
  const sc = S('recap'); const out = outOf(t, 'recap'); const k = (w: string, n = 0) => cue('recap', w, n);
  const rows: [string, string, number][] = [['The rule', 'one listener per port + address', k('One')], ['Find: Mac / Linux', 'lsof -i :3000  ·  ss -ltnp', k('lsof')], ['Find: Windows', 'netstat -ano  ·  tasklist /FI', k('netstat')], ['Free it', 'kill PID → kill -9  ·  taskkill /F', k('kill')], ['Docker', 'docker ps  ·  host side of -p', k('Docker?')], ['Sidestep', 'PORT=3001 npm run dev', k('pick')]];
  const nv = k('never');
  return <AbsoluteFill style={{opacity: out * P(t, sc.start - 0.2, 0.4)}}>
    <div style={{position: 'absolute', left: 120, top: 180, width: 1680, display: 'grid', gridTemplateColumns: '520px 1160px', fontFamily: SANS, fontSize: 26, fontWeight: 800, color: SUB, letterSpacing: 2, padding: '0 30px', boxSizing: 'border-box'}}><div>STEP</div><div>COMMAND</div></div>
    {rows.map((r, i) => { const p = P(t, r[2], 0.5); const hot = t >= r[2] && (i === rows.length - 1 ? t < nv : t < rows[i + 1][2]);
      return <div key={i} style={{position: 'absolute', left: 120, top: 225 + i * 108, width: 1680, height: 94, borderRadius: 16, background: hot ? '#1F2C47' : CARD, border: `${hot ? 3 : 2}px solid ${hot ? A : LINE}`, boxShadow: hot ? `${SHADOW}, 0 0 ${16 + 30 * beat(t)}px ${A}55` : SHADOW, display: 'grid', gridTemplateColumns: '520px 1100px', alignItems: 'center', padding: '0 30px', boxSizing: 'border-box', ...rise(p, 20)}}>
        <div style={{fontFamily: SANS, fontSize: 36, fontWeight: 800, color: A}}>{r[0]}</div><div style={{fontFamily: i ? MONO : SANS, fontSize: 34, fontWeight: 700, color: INK}}>{r[1]}</div></div>; })}
    <div style={{position: 'absolute', left: 0, right: 0, top: 895, display: 'flex', justifyContent: 'center', fontFamily: SANS, fontSize: 54, fontWeight: 900, color: INK, ...rise(P(t, nv, 0.5))}}>
      <span style={{position: 'relative'}}>restart the laptop<Strike p={P(t, k('laptop.') , 0.5)} w={500}/></span><span style={{color: OK, marginLeft: 30}}>never needed</span></div>
  </AbsoluteFill>;
};
const Outro: React.FC<{t: number}> = ({t}) => {
  const sc = S('outro'); if (t > EC + 0.4) return null; const out = 1 - P(t, EC - 0.1, 0.4); const k = (w: string, n = 0) => cue('outro', w, n);
  const items: [string, string, number, string, boolean][] = [["don't reboot", 'restart', k("don't"), RED, true], ['find the PID', 'lsof -i :3000', k('Find'), A, false], ['end it politely', 'kill 4812', k('end'), OK, false]];
  return <AbsoluteFill style={{opacity: out * P(t, sc.start - 0.2, 0.4)}}>
    {items.map(([h, s, at, c, st], i) => <Card key={i} x={160 + i * 540} y={320} w={500} h={340} p={pop(t, at)} glow={c}>
      <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', height: '100%', gap: 22}}>
        <div style={{fontFamily: SANS, fontSize: 46, fontWeight: 900, color: c}}>{h}</div>
        <div style={{position: 'relative', fontFamily: MONO, fontSize: 42, color: INK}}>{s}{st && <Strike p={P(t, at + 0.3, 0.4)} w={s.length * 25.2 + 16}/>}</div></div></Card>)}
  </AbsoluteFill>;
};
const End: React.FC<{t: number}> = ({t}) => {
  if (t < EC - 0.3) return null; const lt = t - EC; const bgIn = P(lt, -0.3, 0.4); const lg = P(lt, 0.05, 0.6), bt = P(lt, 0.35, 0.5);
  const press = lt > 0.9 && lt < 1.15 ? 1 - Math.sin((lt - 0.9) / 0.25 * Math.PI) * 0.08 : 1; const done = lt >= 1.03;
  const rl = lt < 1.1 ? -1 : (lt - 1.1) % 2.5; const ring = rl >= 0 && rl < 0.6 ? Math.sin(rl * 40) * 18 * (1 - rl / 0.6) : 0;
  const breathe = 0.5 + 0.5 * Math.sin(lt * 2.6);
  return <AbsoluteFill style={{opacity: bgIn}}>
    <Bg/>
    <div style={{position: 'absolute', left: 150, top: 230, width: 400, height: 400, borderRadius: 40, background: '#fff', overflow: 'hidden', boxShadow: `${SHADOW}, 0 0 ${30 + 60 * breathe}px ${A}${Math.round(0x30 + 0x60 * breathe).toString(16)}`, ...rise(lg, 40)}}>
      <Img src={staticFile('bytecode_logo.png')} style={{width: 490, height: 490, marginLeft: -45, marginTop: -45}}/></div>
    <div style={{position: 'absolute', left: 150, top: 690, width: 400, height: 110, borderRadius: 55, background: done ? '#E5E7EB' : '#FF0033', color: done ? '#374151' : '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 16, fontFamily: SANS, fontSize: 42, fontWeight: 800, opacity: bt, transform: `translateY(${(1 - bt) * 40}px) scale(${press})`}}>
      {done ? 'SUBSCRIBED' : 'SUBSCRIBE'}<div style={{transform: `rotate(${ring}deg)`, transformOrigin: '50% 10%', display: 'flex'}}><IconBell size={46} color={done ? '#374151' : '#fff'} stroke={2.4}/></div></div>
    <div style={{position: 'absolute', left: 820, top: 150, fontFamily: SANS, fontSize: 46, fontWeight: 800, color: INK, ...rise(P(lt, 0.4, 0.5))}}>Watch <span style={{color: A}}>next</span></div>
    {['port/end_linux.png', 'port/end_uuid.png'].map((src, i) => <div key={i} style={{position: 'absolute', left: 820, top: 240 + i * 400, width: 640, height: 360, borderRadius: 18, overflow: 'hidden', border: `3px solid ${A}`, boxShadow: `${SHADOW}, 0 0 ${16 + 30 * breathe}px ${A}${Math.round(0x22 + 0x50 * breathe).toString(16)}`, ...rise(P(lt, 0.6 + i * 0.2, 0.5))}}>
      <Img src={staticFile(src)} style={{width: 640, height: 360, objectFit: 'cover'}}/></div>)}
  </AbsoluteFill>;
};

const VBEATS: number[] = (() => { const b: number[] = []; const sc = (TL as any).scenes;
  for (const x of sc) { const w = x.words; b.push(w[0].s);
    for (let i = 1; i < w.length; i++) if (/[.,?!:;]$/.test(w[i - 1].d)) b.push(w[i].s); }
  b.push(EC); b.sort((a, c) => a - c); const o: number[] = [];
  for (let i = 0; i < b.length; i++) { o.push(b[i]); const nx = b[i + 1]; if (nx !== undefined) { const g = nx - b[i]; if (g > 2.2) { const kk = Math.ceil(g / 2.0); for (let j = 1; j < kk; j++) o.push(b[i] + (g * j) / kk); } } }
  return o.filter(x => x <= EC + 0.01); })();
const beatAmt = (t: number) => { let v = 0; for (const b of VBEATS) { if (b > t) break; v = Math.exp(-(t - b) / 0.35); } return v; };
export const PortInUse: React.FC = () => {
  const f = useCurrentFrame(); const t = f / 60;
  const fontCss = `@font-face{font-family:Inter;src:url(${staticFile('Inter.ttf')}) format('truetype');font-weight:100 900;}@font-face{font-family:JBM;src:url(${staticFile('uuid/JBMono.ttf')}) format('truetype');font-weight:100 900;}`;
  const on = (id: string) => { const s = S(id); return t >= s.start - 0.4 && t <= s.end + 0.05; };
  return <AbsoluteFill style={{background: BG}}>
    <style>{fontCss}</style><Bg/>
    <Audio src={staticFile('port/vo.wav')}/>
    <AbsoluteFill style={{transform: `scale(${1 + 0.014 * beatAmt(t)})`, transformOrigin: '50% 55%'}}>
    {on('hook') && <Hook t={t}/>}{on('agenda') && <Agenda t={t}/>}{on('port') && <Port t={t}/>}{on('why') && <Why t={t}/>}
    {on('find') && <Find t={t}/>}{on('win') && <Win t={t}/>}{on('kill') && <Kill t={t}/>}{on('timewait') && <TimeWait t={t}/>}
    {on('env') && <Env t={t}/>}{on('docker') && <Docker t={t}/>}{on('recap') && <Recap t={t}/>}{on('outro') && <Outro t={t}/>}
    </AbsoluteFill>
    <End t={t}/>
    <Pill t={t}/>
    <Caption t={t}/>
  </AbsoluteFill>;
};
export const PORT_FRAMES = Math.round(TOTAL * 60);
