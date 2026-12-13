// Long video: UUID vs Auto-Increment IDs (Nov 5 2026). 1920x1080 @60. Static camera. Look: light mint + emerald, rose for problems.
import React from 'react';
import {AbsoluteFill, Audio, Img, staticFile, useCurrentFrame, interpolate, Easing, spring} from 'remotion';
import {IconDatabase, IconServer, IconBell, IconLock, IconLockOpen, IconKey, IconEyeOff, IconClock, IconThumbUp, IconCheck, IconX, IconWorld, IconShieldCheck} from '@tabler/icons-react';
import TL from './timeline.json';

const BG = '#F1F8F3', DOT = 'rgba(5,150,105,0.10)', CARD = '#FFFFFF', CARD2 = '#E7F5EC', LINE = '#CFE3D6';
const G = '#059669', G2 = '#10B981', INK = '#0B2A1C', SUB = '#4F6F5E', RED = '#E11D48', HOT = '#F59E0B';
const SHADOW = '0 14px 34px rgba(11,42,28,0.10), 0 2px 6px rgba(11,42,28,0.06)';
const SANS = 'Inter, sans-serif', MONO = 'JBM, "DejaVu Sans Mono", monospace';
const ease = Easing.bezier(0.22, 1, 0.36, 1);
const P = (t: number, s: number, d = 0.6) => interpolate(t, [s, s + d], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
const rise = (p: number, dy = 30) => ({opacity: p, transform: `translateY(${(1 - p) * dy}px)`});
const pop = (t: number, s: number) => { if (t < s) return 0; return spring({frame: Math.round((t - s) * 60), fps: 60, config: {damping: 12, stiffness: 160, mass: 0.6}}); };
type W = {d: string; s: number}; type Sc = {id: string; start: number; end: number; vdur: number; words: W[]};
const SC: Sc[] = (TL as any).scenes; const TOTAL: number = (TL as any).total; const EC: number = (TL as any).endcard;
const nz = (s: string) => s.toLowerCase().replace(/[^a-z0-9_-]/g, '');
const S = (id: string) => SC.find(x => x.id === id)!;
const cue = (id: string, word: string, nth = 0): number => {
  const sc = S(id); let k = -1; const w = nz(word);
  for (const x of sc.words) { if (nz(x.d) === w) { k++; if (k === nth) return x.s; } }
  for (const x of sc.words) if (nz(x.d).includes(w)) return x.s;
  console.warn('CUE MISS', id, word); return sc.start;
};
const outOf = (t: number, id: string) => 1 - P(t, S(id).end - 0.35, 0.35);

// ---------- caption (one line, 4-7 words, word reveal) ----------
const KEY = ['uuid', 'uuids', 'guid', 'guids', 'version', 'ulid', 'cuid2', 'rfc', '9562', 'b-tree', 'b-trees', 'index', 'bytes', 'time-ordered', 'timestamp', 'uuidv7', 'uuid_to_bin', 'subscribe', 'like', 'sorted', 'sort', 'sorts', 'order', 'random', '128-bit', 'hot', 'native', 'coordinate', '7', '4'];
const WARN = ['wrong', 'leak', 'leaks', 'clash', 'clashes', 'collide', 'split', 'scatter', 'scatters', 'cold', 'burden', 'dramatic', 'catch', 'reveals', 'secret', 'poor', 'forgets'];
const chunks = (sc: Sc) => { const out: W[][] = []; let cur: W[] = [];
  sc.words.forEach((w, i) => { cur.push(w); const end = /[.?!,:]$/.test(w.d); const rest = sc.words.length - i - 1;
    if ((end && cur.length >= 4 && rest !== 1 && rest !== 2) || cur.length >= 7 || rest === 0) { out.push(cur); cur = []; } }); return out; };
const ALL = SC.map(sc => chunks(sc)).flat();
const BEATS: number[] = []; SC.forEach(sc => sc.words.forEach((w, i) => { const n = nz(w.d); const prev = sc.words[i - 1]; if (i === 0 || /[.?!]$/.test(prev.d) || KEY.includes(n) || WARN.includes(n)) BEATS.push(w.s); }));
const beat = (t: number) => { let lb = -99; for (const b of BEATS) { if (b <= t) lb = b; else break; } return t >= EC ? 0 : Math.exp(-(t - lb) / 0.4); };
const Caption: React.FC<{t: number}> = ({t}) => {
  if (t >= EC) return null;
  let idx = -1; ALL.forEach((c, i) => { if (c[0].s - 0.05 <= t) idx = i; }); if (idx < 0) return null;
  const c = ALL[idx]; const last = c[c.length - 1]; const nextS = ALL[idx + 1]?.[0].s ?? 1e9;
  if (t > last.s + 1.4 && t < nextS - 0.05) return null;
  return <div style={{position: 'absolute', top: 62, left: 100, width: 1440, height: 84, display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 15, fontFamily: SANS, fontSize: 50, fontWeight: 800, letterSpacing: -0.5}}>
    {c.map((w, i) => { const p = P(t, w.s - 0.04, 0.22); const n = nz(w.d); const col = WARN.includes(n) ? RED : KEY.includes(n) ? G : INK;
      return <span key={i} style={{color: col, opacity: p, transform: `translateY(${(1 - p) * 14}px)`, whiteSpace: 'nowrap'}}>{w.d}</span>; })}
  </div>;
};

// ---------- chapter pill + progress (top-right) ----------
const CH: [string, string][] = [['leak', 'INT IDs'], ['guid', 'UUID vs GUID'], ['v4', 'UUID vs INT'], ['v7', 'v4 vs v7'], ['size', 'STORAGE'], ['ulid', 'ULID / CUID2'], ['recap', 'RECAP']];
const Pill: React.FC<{t: number}> = ({t}) => {
  if (t >= EC - 0.2) return null; let lab = ''; let at = 0; CH.forEach(([id, l]) => { if (t >= S(id).start) { lab = l; at = S(id).start; } }); if (!lab) return null;
  const p = P(t, S('leak').start, 0.5) * (1 - P(t, EC - 0.6, 0.4)); const flash = Math.exp(-(t - at) / 0.5);
  return <div style={{position: 'absolute', left: 1580, top: 70, width: 260, opacity: p}}>
    <div style={{height: 60, borderRadius: 30, background: CARD, boxShadow: `${SHADOW}, 0 0 ${24 * flash}px ${G}88`, border: `2px solid ${flash > 0.3 ? G : LINE}`, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 10, fontFamily: SANS, fontSize: 26, fontWeight: 800, color: G, letterSpacing: 1}}>
      <div style={{width: 12, height: 12, borderRadius: 6, background: G}}/>{lab}</div>
    <div style={{marginTop: 10, height: 6, borderRadius: 3, background: LINE}}><div style={{width: `${Math.min(1, t / EC) * 100}%`, height: 6, borderRadius: 3, background: G}}/></div>
  </div>;
};

const Bg: React.FC = () => <AbsoluteFill style={{background: BG, backgroundImage: `radial-gradient(${DOT} 2px, transparent 2.5px)`, backgroundSize: '48px 48px'}}/>;
const Card: React.FC<{x: number; y: number; w: number; h: number; p: number; glow?: string; children?: any; style?: any}> = ({x, y, w, h, p, glow, children, style}) => {
  const b = beat(useCurrentFrame() / 60);
  return <div style={{position: 'absolute', left: x, top: y, width: w, height: h, background: CARD, borderRadius: 22, border: `2px solid ${glow ?? LINE}`, boxShadow: `${SHADOW}${glow ? `, 0 0 ${18 + 26 * b}px ${glow}${Math.round(0x30 + 0x50 * b).toString(16)}` : ''}`, ...rise(p), ...style}}>{children}</div>; };
const Chip: React.FC<{x: number; y: number; p: number; c?: string; children: any; size?: number}> = ({x, y, p, c = G, children, size = 34}) =>
  <div style={{position: 'absolute', left: x, top: y, padding: '12px 26px', borderRadius: 16, background: CARD, border: `2px solid ${c}`, boxShadow: SHADOW, fontFamily: SANS, fontSize: size, fontWeight: 800, color: c, whiteSpace: 'nowrap', opacity: Math.min(1, p), transform: `scale(${0.85 + 0.15 * p})`, transformOrigin: 'left center'}}>{children}</div>;
const Strike: React.FC<{p: number; w: number; x?: number; y?: string | number}> = ({p, w, x = -8, y = '50%'}) => <div style={{position: 'absolute', left: x, top: y, width: w * p, height: 7, borderRadius: 4, background: RED}}/>;

// ---------- code card (4-8 lines, 44px mono, key band, in-place swap) ----------
type CL = {t: string; at: number; swap?: {t: string; at: number}; band?: number; c?: string};
const Code: React.FC<{t: number; x: number; y: number; w: number; lines: CL[]; p: number; title: string}> = ({t, x, y, w, lines, p, title}) =>
  <Card x={x} y={y} w={w} h={88 + lines.length * 68 + 40} p={p} glow={G}>
    <div style={{height: 64, background: CARD2, borderRadius: '20px 20px 0 0', display: 'flex', alignItems: 'center', gap: 12, paddingLeft: 26}}>
      {['#FF5F57', '#FEBC2E', '#28C840'].map(c => <div key={c} style={{width: 18, height: 18, borderRadius: 9, background: c}}/>)}
      <div style={{marginLeft: 22, color: SUB, fontFamily: MONO, fontSize: 26}}>{title}</div></div>
    <div style={{padding: '22px 34px', fontFamily: MONO, fontSize: 42, lineHeight: '68px', color: INK, whiteSpace: 'pre'}}>
      {lines.map((l, i) => { const o = P(t, l.at, 0.3); const n = Math.floor(interpolate(t, [l.at, l.at + Math.max(0.3, l.t.length / 40)], [0, l.t.length], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
        const sw = l.swap ? P(t, l.swap.at, 0.5) : 0; const band = l.band != null ? P(t, l.band, 0.4) : (l.swap ? sw : 0);
        const txt = sw > 0.5 ? l.swap!.t : l.t.slice(0, n);
        return <div key={i} style={{opacity: o, position: 'relative', margin: '0 -14px', padding: '0 14px', borderRadius: 10, background: band > 0 ? `rgba(16,185,129,${0.16 * band})` : 'transparent', outline: band > 0 ? `3px solid rgba(5,150,105,${band})` : 'none', color: txt.startsWith('--') ? SUB : (l.c ?? INK)}}>
          <span style={{opacity: l.swap ? Math.abs(sw - 0.5) * 2 : 1, color: l.swap && sw < 0.5 ? RED : undefined}}>{txt}</span>
          {l.swap && sw < 0.5 && t >= l.swap.at - 0.6 && <Strike p={P(t, l.swap.at - 0.6, 0.5)} w={l.t.length * 25.3} x={14} y={32}/>}
        </div>; })}
    </div></Card>;

// ---------- orders table ----------
const OrdersTable: React.FC<{t: number; x: number; y: number; rows: {id: string; who: string; amt: string; at: number; c?: string}[]; p: number; w?: number; title?: string; idw?: number}> = ({t, x, y, rows, p, w = 760, title = 'orders', idw = 220}) =>
  <Card x={x} y={y} w={w} h={120 + rows.length * 76} p={p}>
    <div style={{display: 'flex', alignItems: 'center', gap: 14, padding: '20px 28px 8px', fontFamily: MONO, fontSize: 32, color: G, fontWeight: 700}}><IconDatabase size={36} color={G}/>{title}</div>
    <div style={{display: 'grid', gridTemplateColumns: `${idw}px 1fr 160px`, padding: '4px 28px', fontFamily: SANS, fontSize: 24, fontWeight: 800, color: SUB, letterSpacing: 2}}><div>ID</div><div>CUSTOMER</div><div>TOTAL</div></div>
    {rows.map((r, i) => { const q = pop(t, r.at); return <div key={i} style={{display: 'grid', gridTemplateColumns: `${idw}px 1fr 160px`, alignItems: 'center', height: 68, margin: '4px 16px', padding: '0 12px', borderRadius: 12, background: r.c ? `${r.c}18` : CARD2, border: `2px solid ${r.c ?? 'transparent'}`, fontFamily: MONO, fontSize: 34, color: INK, opacity: Math.min(1, q), transform: `scale(${0.8 + 0.2 * q})`}}>
      <div style={{color: r.c ?? G, fontWeight: 800}}>{r.id}</div><div style={{fontFamily: SANS, fontSize: 30}}>{r.who}</div><div>{r.amt}</div></div>; })}
  </Card>;

// ---------- scenes ----------
const Hook: React.FC<{t: number}> = ({t}) => {
  const sc = S('hook'); const out = outOf(t, 'hook'); const wrong = cue('hook', 'Wrong.'); const st = P(t, wrong - 0.05, 0.4);
  const rows = [{id: '1', who: 'Aisha', amt: '$24', at: cue('hook', 'One,')}, {id: '2', who: 'Bilal', amt: '$61', at: cue('hook', 'two,')}, {id: '3', who: 'Chen', amt: '$18', at: cue('hook', 'three?')}];
  const ai = cue('hook', 'Auto-increment?');
  return <AbsoluteFill style={{opacity: out}}>
    <OrdersTable t={t} x={140} y={230} p={P(t, sc.start, 0.5)} rows={rows}/>
    <div style={{position: 'absolute', left: 140, top: 640, fontFamily: MONO, fontSize: 40, color: INK, ...rise(P(t, ai, 0.4))}}>id <span style={{color: G}}>INT AUTO_INCREMENT</span></div>
    <div style={{position: 'absolute', left: 140, top: 700, fontFamily: SANS, fontSize: 46, fontWeight: 800, color: SUB, ...rise(P(t, cue('hook', 'Safe,'), 0.4))}}>safe, right?</div>
    <div style={{position: 'absolute', left: 120, top: 700 + 30, width: 420 * st, height: 9, borderRadius: 5, background: RED}}/>
    <div style={{position: 'absolute', left: 140, top: 420, width: 780 * st, height: 10, borderRadius: 5, background: RED, boxShadow: `0 0 18px ${RED}88`}}/>
    <div style={{position: 'absolute', left: 980, top: 250, fontFamily: SANS, fontSize: 140, fontWeight: 900, color: RED, letterSpacing: 4, opacity: P(t, wrong, 0.25), transform: `rotate(-6deg) scale(${1.25 - 0.25 * P(t, wrong, 0.3)})`}}>WRONG</div>
    <Chip x={1000} y={520} p={pop(t, cue('hook', 'leak'))} c={RED} size={44}>leaks your sales</Chip>
    <Chip x={1000} y={640} p={pop(t, cue('hook', 'clash'))} c={RED} size={44}>clashes when DBs merge</Chip>
  </AbsoluteFill>;
};
const Agenda: React.FC<{t: number}> = ({t}) => {
  const sc = S('agenda'); const out = outOf(t, 'agenda');
  const items = [{n: '1', h: 'Why counting ids leak and clash', at: cue('agenda', 'One:')}, {n: '2', h: 'Why random UUIDs slow your index', at: cue('agenda', 'Two:')}, {n: '3', h: 'Which id to pick today', at: cue('agenda', 'Three:')}];
  return <AbsoluteFill style={{opacity: out * P(t, sc.start - 0.2, 0.4)}}>
    <div style={{position: 'absolute', left: 140, top: 200, fontFamily: SANS, fontSize: 60, fontWeight: 800, color: INK, letterSpacing: -1.5, ...rise(P(t, sc.start, 0.5))}}>You'll understand <span style={{color: G}}>3 things</span></div>
    {items.map((x, i) => <Card key={i} x={140} y={320 + i * 220} w={1400} h={190} p={P(t, x.at, 0.5)} glow={t >= x.at ? G : undefined}>
      <div style={{display: 'flex', alignItems: 'center', height: '100%', gap: 40, paddingLeft: 40}}>
        <div style={{width: 110, height: 110, borderRadius: 24, background: CARD2, color: G, fontFamily: SANS, fontWeight: 900, fontSize: 64, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{x.n}</div>
        <div style={{fontFamily: SANS, fontSize: 52, fontWeight: 800, color: INK}}>{x.h}</div></div></Card>)}
  </AbsoluteFill>;
};
const Counter: React.FC<{t: number; a: number; b: number; from: number; to: number; x: number; y: number; label: string; c?: string}> = ({t, a, b, from, to, x, y, label, c = G}) => {
  const n = Math.round(interpolate(t, [a, b], [from, to], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)}));
  return <div style={{position: 'absolute', left: x, top: y, fontFamily: SANS, ...rise(P(t, a - 0.3, 0.4))}}>
    <div style={{fontSize: 30, fontWeight: 800, color: SUB, letterSpacing: 2}}>{label}</div>
    <div style={{fontFamily: MONO, fontSize: 120, fontWeight: 800, color: c, fontVariantNumeric: 'tabular-nums', lineHeight: 1.1}}>#{n}</div></div>;
};
const Leak: React.FC<{t: number}> = ({t}) => {
  const sc = S('leak'); const out = outOf(t, 'leak'); const k = (w: string, n = 0) => cue('leak', w, n);
  const tbl = P(t, sc.start + 0.3, 0.5) * (1 - P(t, k('Worse,') - 0.3, 0.4));
  const rows = [{id: '1037', who: 'Dana', amt: '$42', at: k('Every')}, {id: '1038', who: 'Eli', amt: '$15', at: k('Every') + 0.5}, {id: '1039', who: 'Farah', amt: '$77', at: k('Every') + 1.0}, {id: '1040', who: 'You', amt: '$30', at: k('1040.'), c: G}];
  const sub = k('Subtract,'); const url = k('Worse,'); const t41 = k('1041,'), t42 = k('1042.'); const urlN = t < t41 ? 1040 : t < t42 ? 1041 : 1042;
  const acc = k('access');
  return <AbsoluteFill style={{opacity: out}}>
    <div style={{opacity: tbl}}><OrdersTable t={t} x={120} y={190} p={1} rows={rows} title="shoplane.orders"/></div>
    <div style={{opacity: tbl}}>
      <Counter t={t} a={k('1040.')} b={k('1040.') + 0.6} from={1000} to={1040} x={980} y={200} label="MONDAY"/>
      <Counter t={t} a={k('1900.') - 0.8} b={k('1900.')} from={1040} to={1900} x={1360} y={200} label="NEXT MONDAY" c={RED}/>
      <Card x={980} y={460} w={760} h={230} p={P(t, sub, 0.5)} glow={RED}>
        <div style={{padding: '26px 34px', fontFamily: MONO, fontSize: 52, color: INK}}>1900 − 1040 =
          <div style={{fontSize: 74, fontWeight: 800, color: RED, opacity: P(t, k('860'), 0.3)}}>860 orders/week</div></div></Card>
      <Chip x={980} y={730} p={pop(t, k('competitor'))} c={RED}>your competitor can do this math</Chip>
    </div>
    <div style={{opacity: P(t, url, 0.5)}}>
      <Card x={160} y={260} w={1600} h={130} p={1}>
        <div style={{display: 'flex', alignItems: 'center', gap: 20, height: '100%', paddingLeft: 34, fontFamily: MONO, fontSize: 52, color: SUB}}><IconWorld size={52} color={SUB}/>shoplane.com/orders/<span style={{color: urlN === 1040 ? G : RED, fontWeight: 800, display: 'inline-block', transform: `translateY(${-14 * Math.exp(-(t - (urlN === 1041 ? t41 : urlN === 1042 ? t42 : url)) / 0.15)}px)`}}>{urlN}</span></div></Card>
      {[1040, 1041, 1042].map((n, i) => { const at = [k('1040,'), t41, t42][i]; return <Card key={n} x={160 + i * 540} y={470} w={500} h={300} p={pop(t, at)} glow={i ? RED : G}>
        <div style={{padding: 30, fontFamily: SANS}}><div style={{fontFamily: MONO, fontSize: 44, fontWeight: 800, color: i ? RED : G}}>order {n}</div>
          <div style={{fontSize: 34, color: INK, marginTop: 16}}>{['You', 'Gita', 'Hamza'][i]} · {['$30', '$88', '$12'][i]}</div>
          <div style={{fontSize: 30, color: SUB, marginTop: 10}}>{['your order', 'not yours', 'not yours'][i]}</div></div></Card>; })}
      <div style={{position: 'absolute', left: 820, top: 820, display: 'flex', alignItems: 'center', gap: 18, fontFamily: SANS, fontSize: 44, fontWeight: 800, color: RED, ...rise(P(t, acc, 0.4))}}>
        {t < acc + 0.6 ? <IconLock size={58} color={SUB}/> : <IconLockOpen size={58} color={RED}/>}missing access check = someone else's order</div>
    </div>
  </AbsoluteFill>;
};
const Merge: React.FC<{t: number}> = ({t}) => {
  const sc = S('merge'); const out = outOf(t, 'merge'); const k = (w: string, n = 0) => cue('merge', w, n);
  const m = P(t, k('Merge'), 1.0); const coll = k('collide.'); const sh = k('Shards'); const a1 = 1 - P(t, sh - 0.3, 0.4);
  const db = (x: number, name: string, who: string[]) => <OrdersTable t={t} x={x} y={220} p={P(t, k(name === 'shoplane' ? 'ShopLane' : 'rival'), 0.5)} w={620} title={name + '.orders'} idw={160}
    rows={[{id: '498', who: who[0], amt: '$20', at: k('Both')}, {id: '499', who: who[1], amt: '$35', at: k('Both') + 0.3}, {id: '500', who: who[2], amt: '$64', at: k('500.'), c: t >= coll ? RED : G}]}/>;
  const srv = P(t, sh, 0.5) * 1; const n1 = Math.round(interpolate(t, [k('Two'), k('number,')], [496, 501], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
  return <AbsoluteFill style={{opacity: out}}>
    <div style={{opacity: a1}}>
      <div style={{position: 'absolute', left: 0, top: 0, transform: `translateX(${m * 330}px)`}}>{db(140, 'shoplane', ['Ivy', 'Jon', 'Kai'])}</div>
      <div style={{position: 'absolute', left: 0, top: 0, transform: `translateX(${-m * 330}px) translateY(${m * 30}px)`}}>{db(1160, 'rival', ['Lea', 'Mo', 'Nia'])}</div>
      <Chip x={640} y={820} p={pop(t, coll)} c={RED} size={42}>ERROR: duplicate key value (id)=(500)</Chip>
    </div>
    <div style={{opacity: srv}}>
      {[0, 1].map(i => <Card key={i} x={260 + i * 900} y={250} w={500} h={360} p={pop(t, sh + i * 0.2)} glow={t >= k('number,') ? RED : undefined}>
        <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', height: '100%', gap: 14}}><IconServer size={84} color={G}/>
          <div style={{fontFamily: SANS, fontSize: 36, fontWeight: 800, color: INK}}>shard {i + 1}</div>
          <div style={{fontFamily: MONO, fontSize: 70, fontWeight: 800, color: t >= k('number,') ? RED : G}}>next: {n1}</div></div></Card>)}
      <div style={{position: 'absolute', left: 860, top: 400, fontFamily: SANS, fontSize: 90, fontWeight: 900, color: RED, opacity: P(t, k('number,'), 0.3)}}>=</div>
      <Card x={560} y={700} w={800} h={150} p={P(t, k('RFC'), 0.5)} glow={HOT}>
        <div style={{padding: '22px 34px', fontFamily: SANS}}><div style={{fontSize: 26, fontWeight: 800, color: SUB, letterSpacing: 2}}>RFC 9562 · SECTION 2.1</div>
          <div style={{fontSize: 38, fontWeight: 700, color: INK, marginTop: 6}}>coordinating sequential IDs <span style={{color: RED, opacity: P(t, k('burden.'), 0.3)}}>"can easily become a burden"</span></div></div></Card>
    </div>
  </AbsoluteFill>;
};
const UUID4 = '895fd7b3-26b9-4c7f-9118-bb16000f49c8';
const Guid: React.FC<{t: number}> = ({t}) => {
  const sc = S('guid'); const out = outOf(t, 'guid'); const k = (w: string, n = 0) => cue('guid', w, n);
  const ty = k('UUID,'); const n = Math.floor(interpolate(t, [ty, k('dashes.') + 0.2], [0, 36], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
  const g = k('GUID?'); const top = P(t, g, 0.6);
  return <AbsoluteFill style={{opacity: out}}>
    <div style={{position: 'absolute', left: 0, right: 0, top: 220, textAlign: 'center', fontFamily: SANS, fontSize: 52, fontWeight: 800, color: INK, ...rise(P(t, sc.start, 0.5) * (1 - P(t, ty - 0.3, 0.3)))}}>an id <span style={{color: G}}>nobody has to coordinate</span></div>
    <div style={{position: 'absolute', left: 160, top: interpolate(top, [0, 1], [380, 230]), width: 1600}}>
      <Card x={0} y={0} w={1600} h={160} p={P(t, ty - 0.2, 0.4)} glow={G}>
        <div style={{display: 'flex', alignItems: 'center', justifyContent: 'center', height: '100%', fontFamily: MONO, fontSize: 70, color: INK, letterSpacing: 1}}>
          {UUID4.slice(0, n).split('').map((ch, i) => <span key={i} style={{color: ch === '-' ? RED : INK}}>{ch}</span>)}<span style={{width: 6, height: 70, background: G, opacity: n < 36 || Math.floor(t * 2) % 2 ? 1 : 0}}/></div></Card>
    </div>
    <div style={{opacity: 1 - top}}>
      <Chip x={420} y={590} p={pop(t, k('128-bit'))}>128 bits</Chip>
      <Chip x={720} y={590} p={pop(t, k('36'))}>36 characters: {n}/36</Chip>
      <Chip x={1180} y={590} p={pop(t, k('dashes.'))} c={RED}>hex + dashes</Chip>
    </div>
    <div style={{position: 'absolute', left: 0, right: 0, top: 440, display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 50, fontFamily: SANS, fontSize: 120, fontWeight: 900, opacity: top}}>
      <span style={{color: G, transform: `scale(${pop(t, g)})`}}>UUID</span><span style={{color: INK, opacity: P(t, k('same'), 0.3)}}>=</span><span style={{color: G, transform: `scale(${pop(t, k('same'))})`}}>GUID</span></div>
    <Card x={360} y={640} w={1200} h={150} p={P(t, k('RFC'), 0.5)} glow={HOT}>
      <div style={{padding: '22px 34px', fontFamily: SANS}}><div style={{fontSize: 26, fontWeight: 800, color: SUB, letterSpacing: 2}}>RFC 9562 · THE CURRENT UUID STANDARD (2024)</div>
        <div style={{fontSize: 40, fontWeight: 700, color: INK, marginTop: 6}}>UUIDs, <span style={{color: G, opacity: P(t, k('known'), 0.3)}}>"also known as GUIDs"</span></div></div></Card>
    <Chip x={360} y={830} p={pop(t, k('Microsoft'))} size={32}>.NET: Guid.NewGuid()</Chip>
    <Chip x={800} y={830} p={pop(t, k('Microsoft') + 0.3)} size={32}>SQL Server: uniqueidentifier</Chip>
  </AbsoluteFill>;
};
const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const V4: React.FC<{t: number}> = ({t}) => {
  const sc = S('v4'); const out = outOf(t, 'v4'); const k = (w: string, n = 0) => cue('v4', w, n);
  const bits = k('122'); const ev = k('Every'); const sw = k('Switch');
  const gridA = P(t, bits - 0.2, 0.4) * (1 - P(t, ev - 0.3, 0.4)); const srvA = P(t, ev, 0.5) * (1 - P(t, sw - 0.4, 0.4));
  const fr = Math.floor(t * 10);
  const hex = (seed: number) => Array.from({length: 32}, (_, i) => '0123456789abcdef'[Math.floor(rnd(seed * 97 + i) * 16)]).join('');
  const fmt = (h: string) => `${h.slice(0, 8)}-${h.slice(8, 12)}-4${h.slice(13, 16)}-${'89ab'[parseInt(h[16], 16) % 4]}${h.slice(17, 20)}-${h.slice(20, 32)}`;
  return <AbsoluteFill style={{opacity: out}}>
    <div style={{position: 'absolute', left: 0, right: 0, top: 210, textAlign: 'center', fontFamily: SANS, fontSize: 64, fontWeight: 900, color: INK, ...rise(P(t, sc.start, 0.5) * (1 - P(t, sw - 0.4, 0.4)))}}>UUID <span style={{color: G}}>version 4</span> = random</div>
    <div style={{position: 'absolute', left: 360, top: 340, width: 1200, display: 'grid', gridTemplateColumns: 'repeat(16, 1fr)', gap: 14, opacity: gridA}}>
      {Array.from({length: 128}, (_, i) => { const fixed = i === 48 || i === 49 || i === 50 || i === 51 || i === 64 || i === 65; const on = fixed ? (i === 49 || i === 64) : rnd(i * 13 + Math.floor(t * 8) * 7) > 0.5; const q = P(t, bits + i * 0.006, 0.3);
        return <div key={i} style={{width: 46, height: 46, borderRadius: 23, background: fixed ? (on ? INK : '#9AA9A0') : on ? G : CARD2, border: `2px solid ${fixed ? INK : LINE}`, transform: `scale(${q})`}}/>; })}
    </div>
    <Chip x={560} y={760} p={pop(t, k('random'))}>122 random bits</Chip><Chip x={960} y={760} p={pop(t, k('random') + 0.3)} c={INK}>6 fixed: version + variant</Chip>
    <div style={{opacity: srvA}}>
      {[0, 1, 2].map(i => <Card key={i} x={140 + i * 560} y={330} w={520} h={330} p={pop(t, ev + i * 0.2)}>
        <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', height: '100%', gap: 16}}><IconServer size={70} color={G}/>
          <div style={{fontFamily: SANS, fontSize: 32, fontWeight: 800, color: INK}}>server {i + 1}</div>
          <div style={{fontFamily: MONO, fontSize: 25, color: G}}>{fmt(hex(Math.floor((fr + i * 3) / 4) * 3 + i))}</div>
          <div style={{fontFamily: SANS, fontSize: 26, color: SUB}}>no shared counter</div></div></Card>)}
      <Chip x={140} y={860} p={pop(t, k('collisions'))}>collisions: negligible</Chip>
      <Chip x={620} y={860} p={pop(t, k('tells'))}>orders before it: <span style={{color: RED}}>?</span></Chip>
    </div>
    <Code t={t} x={160} y={260} w={1600} p={P(t, sw - 0.3, 0.5)} title="schema.sql (Postgres)" lines={[
      {t: 'CREATE TABLE orders (', at: sw - 0.2},
      {t: '  id bigserial PRIMARY KEY,', at: sw - 0.1, swap: {t: '  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),', at: k('default,')}},
      {t: '  customer_id bigint NOT NULL,', at: sw},
      {t: '  total numeric(10,2)', at: sw + 0.1},
      {t: ');', at: sw + 0.2}]}/>
    {[['leak', 'leak'], ['clash', 'merge']].map(([l, w], i) => { const at = k(w, i ? 1 : 0); const g = P(t, k('gone.'), 0.4);
      return <div key={l} style={{position: 'absolute', left: 520 + i * 460, top: 800, padding: '14px 34px', borderRadius: 16, background: CARD, border: `2px solid ${g > 0.5 ? G : RED}`, boxShadow: SHADOW, fontFamily: SANS, fontSize: 40, fontWeight: 800, color: g > 0.5 ? G : RED, display: 'flex', alignItems: 'center', gap: 12, opacity: pop(t, at)}}>
        {g > 0.5 ? <IconCheck size={42} color={G}/> : <IconX size={42} color={RED}/>}{l} {g > 0.5 ? 'gone' : ''}</div>; })}
  </AbsoluteFill>;
};

// ---------- B-tree leaf pages (shared by split + v7) ----------
type Pg = {id: string; keys: {k: string; at: number}[]; idx: number; prevIdx?: number; born?: number};
const PW = 240, PG = 34;
const Pages: React.FC<{t: number; pages: Pg[]; moveAt: number; n0: number; n1: number; hotId?: string; coldAt?: number; hit: Record<string, number[]>; hitColor: string; y?: number}> = ({t, pages, moveAt, n0, n1, hit, hitColor, y = 560, coldAt, hotId}) => {
  const mv = P(t, moveAt, 0.8); const n = n0 + (n1 - n0) * mv; const x0 = 960 - (n * PW + (n - 1) * PG) / 2;
  const rootX = 960, rootY = 290;
  return <>
    <svg width={1920} height={1080} style={{position: 'absolute', left: 0, top: 0}}>
      {pages.filter(p => p.born == null || t >= p.born).map(p => { const i = p.prevIdx != null ? p.prevIdx + (p.idx - p.prevIdx) * mv : p.idx; const cx = x0 + i * (PW + PG) + PW / 2;
        return <path key={p.id} d={`M${rootX},${rootY + 50} C${rootX},${(rootY + y) / 2} ${cx},${(rootY + y) / 2} ${cx},${y}`} stroke="#A9C9B5" strokeWidth={3} fill="none"/>; })}
    </svg>
    <div style={{position: 'absolute', left: rootX - 150, top: rootY - 50, width: 300, height: 100, borderRadius: 18, background: CARD, border: `2px solid ${G}`, boxShadow: SHADOW, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: MONO, fontSize: 34, color: G, fontWeight: 800}}>B-tree index</div>
    {pages.map(p => { if (p.born != null && t < p.born) return null; const i = p.prevIdx != null ? p.prevIdx + (p.idx - p.prevIdx) * mv : p.idx; const x = x0 + i * (PW + PG);
      const hits = hit[p.id] ?? []; const lh = hits.filter(h => h <= t).pop(); const fl = lh != null ? Math.exp(-(t - lh) / 0.6) : 0; const bp = p.born != null ? pop(t, p.born) : 1;
      const cold = coldAt != null && t >= coldAt && p.id !== hotId && hits.length > 0; const hot = hotId === p.id && coldAt != null && t >= coldAt;
      const vis = p.keys.filter(kk => t >= kk.at); const full = vis.length >= 4;
      return <div key={p.id} style={{position: 'absolute', left: x, top: y, width: PW, height: 380, borderRadius: 18, background: hot ? '#ECFDF5' : cold ? '#FFF1F2' : CARD, border: `3px solid ${fl > 0.2 ? hitColor : hot ? G : cold ? RED : full ? HOT : LINE}`, boxShadow: `${SHADOW}, 0 0 ${40 * fl}px ${hitColor}`, opacity: Math.min(1, bp), transform: `scale(${0.7 + 0.3 * Math.min(1, bp)})`}}>
        <div style={{fontFamily: SANS, fontSize: 22, fontWeight: 800, color: SUB, letterSpacing: 2, textAlign: 'center', marginTop: 12}}>PAGE {p.id}</div>
        {vis.map((kk, j) => { const q = pop(t, kk.at); return <div key={kk.k} style={{margin: '10px 16px 0', height: 58, borderRadius: 10, background: CARD2, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: MONO, fontSize: 30, color: INK, opacity: Math.min(1, q), transform: `translateY(${(1 - Math.min(1, q)) * -40}px)`}}>{kk.k}</div>; })}
        {full && <div style={{position: 'absolute', bottom: 10, left: 0, right: 0, textAlign: 'center', fontFamily: SANS, fontSize: 22, fontWeight: 800, color: HOT}}>FULL</div>}
        {cold && <div style={{position: 'absolute', bottom: 10, left: 0, right: 0, textAlign: 'center', fontFamily: SANS, fontSize: 22, fontWeight: 800, color: RED}}>COLD · RE-READ</div>}
        {hot && <div style={{position: 'absolute', bottom: 10, left: 0, right: 0, textAlign: 'center', fontFamily: SANS, fontSize: 22, fontWeight: 800, color: G}}>HOT · IN MEMORY</div>}
      </div>; })}
  </>;
};
const Split: React.FC<{t: number}> = ({t}) => {
  const sc = S('split'); const out = outOf(t, 'split'); const k = (w: string, n = 0) => cue('split', w, n);
  const r = k('Random'); const sp = k('split'); const far = k('far');
  const ins = [r + 0.3, r + 1.0, r + 1.7, r + 2.3];
  const pages: Pg[] = [
    {id: 'A', idx: 0, keys: [{k: '0c1…', at: -1}, {k: '1f4…', at: -1}, {k: '27a…', at: ins[1]}]},
    {id: 'B', idx: 1, prevIdx: 1, keys: [{k: '4a2…', at: -1}, {k: '4f0…', at: -1}, {k: '52d…', at: -1}, {k: '58e…', at: ins[3]}]},
    {id: 'B2', idx: 2, prevIdx: 1, born: sp, keys: [{k: '5e7…', at: sp + 0.3}, {k: '61b…', at: sp + 0.3}]},
    {id: 'C', idx: 3, prevIdx: 2, keys: [{k: '8b3…', at: -1}, {k: '93c…', at: ins[0]}, {k: 'a07…', at: far}]},
    {id: 'D', idx: 4, prevIdx: 3, keys: [{k: 'c4e…', at: -1}, {k: 'd19…', at: ins[2]}]},
    {id: 'E', idx: 5, prevIdx: 4, keys: [{k: 'f20…', at: -1}, {k: 'fa8…', at: -1}]}];
  const bKeys = t >= sp + 0.3 ? 3 : 4; pages[1].keys = pages[1].keys.map((x, i) => ({...x, at: i < bKeys ? x.at : 1e9}));
  if (t >= sp + 0.3) pages[1].keys = pages[1].keys.slice(0, 3);
  const hit = {C: [ins[0], far], A: [ins[1]], D: [ins[2]], B: [ins[3], sp], B2: [sp + 0.3]};
  const q = P(t, k('RFC'), 0.5);
  return <AbsoluteFill style={{opacity: out}}>
    <div style={{opacity: 1}}><Pages t={t} pages={pages} moveAt={sp} n0={5} n1={6} hit={hit} hitColor={RED} coldAt={k('cold')} hotId="E"/></div>
    <Chip x={140} y={180} p={pop(t, k('sorted'))} size={30}>keys kept in sorted order</Chip>
    <Chip x={1400} y={180} p={pop(t, sp)} c={RED} size={30}>page split: B → B + B2</Chip>
    <Card x={1160} y={330} w={660} h={170} p={q * (1 - P(t, k('cold') - 0.4, 0.3))} glow={HOT} style={{zIndex: 5}}>
      <div style={{padding: '18px 28px', fontFamily: SANS}}><div style={{fontSize: 22, fontWeight: 800, color: SUB, letterSpacing: 2}}>RFC 9562 · SECTION 2.1</div>
        <div style={{fontSize: 30, fontWeight: 700, color: INK, marginTop: 6}}>v4: <span style={{color: RED, opacity: P(t, k('poor'), 0.3)}}>"poor database-index locality"</span><span style={{opacity: P(t, k('dramatic.'), 0.3)}}>, effect on B-trees "can be dramatic"</span></div></div></Card>
  </AbsoluteFill>;
};
const V7S = '01a1abcb-7480-7a4c-823b-1612dd272d13';
const V7: React.FC<{t: number}> = ({t}) => {
  const sc = S('v7'); const out = outOf(t, 'v7'); const k = (w: string, n = 0) => cue('v7', w, n);
  const b48 = k('48'); const rem = k('remaining'); const so = k('So'); const tree = P(t, so - 0.2, 0.5) * (1 - P(t, k('Postgres') - 0.5, 0.4)); const bar = P(t, sc.start + 0.3, 0.5) * (1 - P(t, so - 0.4, 0.4));
  const st = k('sort'); const e = k('end'); const nn = ['…7480', '…7487', '…748e', '…7495', '…749c', '…74a3'];
  const ats = [st, st + 0.8, k('lands'), e - 0.2, e + 0.5, k('like')];
  const pages: Pg[] = [
    {id: 'A', idx: 0, keys: ['…6f0a', '…6f9c', '…70e1', '…7213'].map(x => ({k: x, at: -1}))},
    {id: 'B', idx: 1, keys: ['…7301', '…7344', '…73b0', '…7419'].map(x => ({k: x, at: -1}))},
    {id: 'C', idx: 2, keys: [{k: '…7452', at: -1}, ...nn.slice(0, 3).map((x, i) => ({k: x, at: ats[i]}))]},
    {id: 'D', idx: 3, prevIdx: 2, born: ats[3] - 0.1, keys: nn.slice(3).map((x, i) => ({k: x, at: ats[3 + i]}))}];
  const hit = {C: ats.slice(0, 3), D: ats.slice(3)};
  const pg = k('Postgres');
  return <AbsoluteFill style={{opacity: out}}>
    <div style={{opacity: bar}}>
      <div style={{position: 'absolute', left: 0, right: 0, top: 220, textAlign: 'center', fontFamily: SANS, fontSize: 64, fontWeight: 900, color: INK, ...rise(P(t, sc.start, 0.5))}}>UUID <span style={{color: G}}>version 7</span></div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 330, textAlign: 'center', fontFamily: MONO, fontSize: 68, color: INK}}>
        <span style={{color: G, fontWeight: 800, background: `rgba(16,185,129,${0.18 * P(t, b48, 0.4)})`, borderRadius: 10, padding: '0 6px'}}>01a1abcb-7480</span>-<span style={{color: RED, fontWeight: 800}}>7</span><span style={{opacity: 0.4 + 0.6 * P(t, rem, 0.4)}}>a4c-823b-1612dd272d13</span></div>
      <div style={{position: 'absolute', left: 160, top: 470, width: 1600, height: 120, display: 'flex', borderRadius: 18, overflow: 'hidden', boxShadow: SHADOW}}>
        <div style={{width: `${48 / 128 * 100 * P(t, b48, 0.6)}%`, background: G, color: '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: SANS, fontSize: 34, fontWeight: 800, whiteSpace: 'nowrap', overflow: 'hidden'}}>48 bits · unix_ts_ms</div>
        <div style={{width: `${4 / 128 * 100}%`, background: INK, opacity: P(t, rem, 0.3)}}/>
        <div style={{flex: 1, background: CARD2, opacity: P(t, rem, 0.4), display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: SANS, fontSize: 34, fontWeight: 800, color: G}}>random (74 bits) + version/variant</div></div>
      <Chip x={160} y={630} p={pop(t, k('milliseconds.'))}>{'2026-11-05 13:00:00.000 UTC'}</Chip>
    </div>
    <div style={{opacity: tree}}>
      <Pages t={t} pages={pages} moveAt={ats[3] - 0.2} n0={3} n1={4} hit={hit} hitColor={G} y={560} coldAt={k('coordination,')} hotId="D"/>
      <Chip x={140} y={180} p={pop(t, st)} size={30}>new ids sort in time order</Chip>
      <Chip x={1350} y={180} p={pop(t, e)} size={30}>append at the end → new page</Chip>
      <Card x={1300} y={340} w={520} h={170} p={P(t, k('locality'), 0.5)} glow={HOT}>
        <div style={{padding: '18px 26px', fontFamily: SANS}}><div style={{fontSize: 22, fontWeight: 800, color: SUB, letterSpacing: 2}}>RFC 9562 · SECTION 6.11</div>
          <div style={{fontSize: 30, fontWeight: 700, color: INK, marginTop: 6}}>locality vs random: <span style={{color: G}}>"one order of magnitude or more"</span></div></div></Card>
    </div>
    <Code t={t} x={160} y={250} w={1600} p={P(t, pg - 0.3, 0.5)} title="schema.sql (Postgres 18)" lines={[
      {t: '-- Postgres 18+: built-in uuidv7()', at: pg},
      {t: 'CREATE TABLE orders (', at: pg + 0.2},
      {t: '  id uuid PRIMARY KEY DEFAULT uuidv7(),', at: pg + 0.4, band: k('uuidv7')},
      {t: '  customer_id bigint NOT NULL,', at: pg + 0.6},
      {t: '  total numeric(10,2)', at: pg + 0.8},
      {t: ');', at: pg + 1.0}]}/>
  </AbsoluteFill>;
};
const Trade: React.FC<{t: number}> = ({t}) => {
  const sc = S('trade'); const out = outOf(t, 'trade'); const k = (w: string, n = 0) => cue('trade', w, n);
  const rv = k('reveals'); const rfc = k('RFC'); const pub = k('And'); const ask = k('If');
  const A1 = P(t, sc.start, 0.5) * (1 - P(t, rfc - 0.3, 0.4)); const A2 = P(t, rfc, 0.5) * (1 - P(t, pub - 0.3, 0.4)); const A3 = P(t, pub, 0.5);
  const lk = k('like'); const sb = k('subscribe.');
  return <AbsoluteFill style={{opacity: out}}>
    <div style={{opacity: A1}}>
      <div style={{position: 'absolute', left: 0, right: 0, top: 300, textAlign: 'center', fontFamily: MONO, fontSize: 70, color: INK}}><span style={{color: G, fontWeight: 800, background: `rgba(16,185,129,${0.2 * P(t, rv, 0.4)})`, borderRadius: 10, padding: '0 6px'}}>01a1abcb-7480</span>-7a4c-823b-1612dd272d13</div>
      <svg width={1920} height={1080} style={{position: 'absolute', left: 0, top: 0}}><path d="M640,400 C640,470 760,470 760,520" stroke={G} strokeWidth={5} fill="none" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - P(t, rv + 0.2, 0.6)}/></svg>
      <Card x={560} y={530} w={800} h={140} p={pop(t, k('created.'))} glow={G}><div style={{display: 'flex', alignItems: 'center', justifyContent: 'center', height: '100%', gap: 20, fontFamily: MONO, fontSize: 44, color: INK}}><IconClock size={52} color={G}/>created 2026-11-05 13:00 UTC</div></Card>
      <Chip x={760} y={720} p={pop(t, k('fine.'))}>for orders: usually fine</Chip>
    </div>
    <div style={{opacity: A2}}>
      <Card x={360} y={260} w={1200} h={150} p={1} glow={HOT}><div style={{padding: '22px 34px', fontFamily: SANS}}><div style={{fontSize: 26, fontWeight: 800, color: SUB, letterSpacing: 2}}>RFC 9562 · SECTION 8, SECURITY</div>
        <div style={{fontSize: 38, fontWeight: 700, color: INK, marginTop: 6}}>don't assume UUIDs are hard to guess</div></div></Card>
      {[['a UUID is not a secret', k('secret'), IconKey], ['not an access token', k('token.'), IconLock]].map(([s, at, I]: any, i) => <Card key={i} x={360 + i * 620} y={470} w={580} h={150} p={pop(t, at)} glow={RED}>
        <div style={{display: 'flex', alignItems: 'center', gap: 20, height: '100%', paddingLeft: 30, fontFamily: SANS, fontSize: 38, fontWeight: 800, color: INK}}><I size={50} color={RED}/>{s}</div></Card>)}
      <Card x={560} y={680} w={800} h={130} p={pop(t, k('Always'))} glow={G}><div style={{display: 'flex', alignItems: 'center', gap: 20, height: '100%', paddingLeft: 30, fontFamily: SANS, fontSize: 42, fontWeight: 800, color: G}}><IconShieldCheck size={54} color={G}/>always check permissions</div></Card>
    </div>
    <div style={{opacity: A3}}>
      {[['PUBLIC LINK', 'random id', 'shoplane.com/o/tz4a98xx…', P(t, k('public'), 0.5)], ['INTERNAL KEY', 'UUID v7', 'orders.id', P(t, k('internal'), 0.5)]].map(([h, s, c, p]: any, i) => <Card key={i} x={200 + i * 800} y={260} w={720} h={250} p={p} glow={G}>
        <div style={{padding: 34, fontFamily: SANS}}><div style={{fontSize: 26, fontWeight: 800, color: SUB, letterSpacing: 2}}>{h}</div><div style={{fontSize: 64, fontWeight: 900, color: G, marginTop: 6}}>{s}</div><div style={{fontFamily: MONO, fontSize: 30, color: INK, marginTop: 8}}>{c}</div></div></Card>)}
      <div style={{position: 'absolute', left: 0, right: 0, top: 600, display: 'flex', justifyContent: 'center', gap: 40, opacity: P(t, ask, 0.4)}}>
        <div style={{display: 'flex', alignItems: 'center', gap: 14, padding: '18px 40px', borderRadius: 50, background: CARD, boxShadow: SHADOW, border: `2px solid ${t >= lk ? G : LINE}`, fontFamily: SANS, fontSize: 44, fontWeight: 800, color: t >= lk ? G : INK, transform: `scale(${1 + 0.12 * Math.exp(-Math.max(0, t - lk) / 0.3) * (t >= lk ? 1 : 0)})`}}><IconThumbUp size={52} color={t >= lk ? G : INK}/>Like</div>
        <div style={{display: 'flex', alignItems: 'center', gap: 14, padding: '18px 40px', borderRadius: 50, background: t >= sb ? '#FF0033' : CARD, boxShadow: SHADOW, fontFamily: SANS, fontSize: 44, fontWeight: 800, color: t >= sb ? '#fff' : INK, transform: `scale(${1 + 0.12 * Math.exp(-Math.max(0, t - sb) / 0.3) * (t >= sb ? 1 : 0)})`}}>Subscribe<IconBell size={46} color={t >= sb ? '#fff' : INK}/></div></div>
    </div>
  </AbsoluteFill>;
};
const Bytes: React.FC<{t: number; at: number; n: number; label: string; c: string; y: number; struck?: number}> = ({t, at, n, label, c, y, struck}) =>
  <div style={{position: 'absolute', left: 140, top: y, ...rise(P(t, at - 0.2, 0.4))}}>
    <div style={{fontFamily: SANS, fontSize: 32, fontWeight: 800, color: INK, marginBottom: 10}}>{label} <span style={{color: c}}>{n} bytes</span></div>
    <div style={{position: 'relative', display: 'flex', gap: 6}}>{Array.from({length: n}, (_, i) => <div key={i} style={{width: 38, height: 52, borderRadius: 8, background: c, opacity: 0.85, transform: `scale(${pop(t, at + i * 0.03)})`}}/>)}
      {struck != null && <Strike p={P(t, struck, 0.4)} w={n * 44 + 16}/>}</div></div>;
const Size: React.FC<{t: number}> = ({t}) => {
  const sc = S('size'); const out = outOf(t, 'size'); const k = (w: string, n = 0) => cue('size', w, n);
  const my = k('MySQL,'); const A1 = 1 - P(t, my - 0.4, 0.4); const fk = k('foreign');
  return <AbsoluteFill style={{opacity: out}}>
    <div style={{position: 'absolute', left: 0, width: 1920, top: 470, textAlign: 'center', fontFamily: SANS, fontSize: 72, fontWeight: 900, color: INK, opacity: Math.min(P(t, sc.start + 0.05, 0.35), 1 - P(t, k('bigint') - 0.35, 0.3)), transform: `translateY(${(1 - P(t, sc.start + 0.05, 0.35)) * 30}px)`}}>How many <span style={{color: G}}>bytes</span> is one id?</div>
    <div style={{opacity: A1}}>
      <Bytes t={t} at={k('bigint')} n={8} label="bigint" c={SUB} y={200}/>
      <Bytes t={t} at={k('uuid')} n={16} label="uuid" c={G} y={330}/>
      <Bytes t={t} at={k('36')} n={36} label="text '01a1abcb-…'" c={RED} y={460} struck={k('string.')}/>
      {[['orders.id', k('index')], ['order_items.order_id', fk], ['payments.order_id', fk + 0.4]].map(([s, at]: any, i) => <Card key={i} x={140 + i * 560} y={640} w={520} h={130} p={pop(t, at)} glow={G}>
        <div style={{display: 'flex', alignItems: 'center', justifyContent: 'center', height: '100%', gap: 14, fontFamily: MONO, fontSize: 32, color: INK}}><IconKey size={36} color={G}/>{s} <span style={{color: G}}>+16 B</span></div></Card>)}
      <Chip x={140} y={820} p={pop(t, k('native'))}>store it as the native uuid type</Chip>
    </div>
    <Code t={t} x={160} y={250} w={1600} p={P(t, my - 0.2, 0.5)} title="schema.sql (MySQL 8)" lines={[
      {t: '-- MySQL: 16 bytes, not 36 chars', at: my},
      {t: 'CREATE TABLE orders (', at: my + 0.2},
      {t: '  id BINARY(16) PRIMARY KEY,', at: my + 0.4, band: k('16', 1)},
      {t: '  total DECIMAL(10,2)', at: my + 0.6},
      {t: ');', at: my + 0.7},
      {t: 'INSERT INTO orders VALUES (UUID_TO_BIN(?), 49.99);', at: my + 0.9, band: k('UUID_TO_BIN.')}]}/>
  </AbsoluteFill>;
};
const ULIDS = ['01M6NWPX4024YK1JY9FM7YYY98', '01M6NWPYJWE363AWC11BY16B8D', '01M6NWQ01RAW6HR922Z4MRSCX5', '01M6NWQ1GM38TGTXCRBPCWJGR9'];
const CUIDS = ['tz4a98xxat96iws9zmbrgj3a', 'pfh0haxfpzowht3oi213cqos', 'nc6bzmkmd014706rfda898to', 'lp1x7ma3wzr0ckgq5vjd2ehm'];
const Ulid: React.FC<{t: number}> = ({t}) => {
  const sc = S('ulid'); const out = outOf(t, 'ulid'); const k = (w: string, n = 0) => cue('ulid', w, n);
  const cu = k('CUID2'); const A1 = P(t, sc.start, 0.5) * (1 - P(t, cu - 0.3, 0.4)); const A2 = P(t, cu, 0.5);
  const sortT = k('sorts'); const order = [2, 0, 3, 1]; const sp = P(t, sortT, 0.9);
  const cs = k('sort.'); const cord = [3, 1, 0, 2];
  return <AbsoluteFill style={{opacity: out}}>
    <div style={{opacity: A1}}>
      <div style={{position: 'absolute', left: 0, right: 0, top: 200, textAlign: 'center', fontFamily: SANS, fontSize: 60, fontWeight: 900, color: INK}}>ULID</div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 290, textAlign: 'center', fontFamily: MONO, fontSize: 76, letterSpacing: 2}}>
        <span style={{color: G, fontWeight: 800, background: `rgba(16,185,129,${0.18 * P(t, k('48'), 0.4)})`, borderRadius: 10}}>01M6NWPX40</span><span style={{color: INK, opacity: 0.4 + 0.6 * P(t, k('80'), 0.4)}}>24YK1JY9FM7YYY98</span></div>
      <Chip x={470} y={400} p={pop(t, k('48'))}>10 chars · 48-bit ms time</Chip><Chip x={1000} y={400} p={pop(t, k('80'))} c={INK}>16 chars · 80 random bits</Chip>
      <Chip x={470} y={490} p={pop(t, k('26'))} size={30}>26 chars · Crockford base32 · 128 bits</Chip>
      {ULIDS.map((u, i) => { const from = order.indexOf(i); const y = 610 + (from + (i - from) * sp) * 90; return <div key={u} style={{position: 'absolute', left: 560, top: y, width: 800, height: 76, borderRadius: 14, background: CARD, boxShadow: SHADOW, border: `2px solid ${sp > 0.9 ? G : LINE}`, display: 'flex', alignItems: 'center', gap: 20, paddingLeft: 26, fontFamily: MONO, fontSize: 36, color: INK, opacity: P(t, k('text.') - 1.6 + from * 0.15, 0.4)}}>
        <span style={{color: G}}>{u.slice(0, 10)}</span>{u.slice(10)}<span style={{marginLeft: 'auto', marginRight: 22, fontFamily: SANS, fontSize: 26, color: SUB}}>{['13:00:00.000', '13:00:01.500', '13:00:03.000', '13:00:04.500'][i]}</span></div>; })}
    </div>
    <div style={{opacity: A2}}>
      <div style={{position: 'absolute', left: 0, right: 0, top: 200, textAlign: 'center', fontFamily: SANS, fontSize: 60, fontWeight: 900, color: INK}}>CUID2 <span style={{color: SUB, fontSize: 40}}>hashes everything</span></div>
      {CUIDS.map((u, i) => { const p = P(t, cs, 0.9); const y = 330 + (i + (cord[i] - i) * p) * 100; return <div key={u} style={{position: 'absolute', left: 460, top: y, width: 1000, height: 84, borderRadius: 14, background: CARD, boxShadow: SHADOW, border: `2px solid ${LINE}`, display: 'flex', alignItems: 'center', gap: 20, paddingLeft: 26, fontFamily: MONO, fontSize: 38, color: INK, opacity: P(t, cu + 0.4 + i * 0.25, 0.4)}}>
        <IconEyeOff size={40} color={SUB}/>{u}<span style={{marginLeft: 'auto', marginRight: 22, fontFamily: SANS, fontSize: 28, color: SUB}}>created: <span style={{color: RED}}>?</span></span></div>; })}
      <Chip x={460} y={760} p={pop(t, k('nothing,'))}>reveals nothing, not even time</Chip>
      <Chip x={1000} y={760} p={pop(t, k('sort.'))} c={RED}>not meant to sort</Chip>
      <Chip x={460} y={860} p={pop(t, k('public'))}>good for public ids</Chip><Chip x={900} y={860} p={pop(t, k('speed.'))} c={RED}>not for index speed</Chip>
    </div>
  </AbsoluteFill>;
};
const Recap: React.FC<{t: number}> = ({t}) => {
  const sc = S('recap'); const out = outOf(t, 'recap'); const k = (w: string, n = 0) => cue('recap', w, n);
  const rows: [string, string, string, number][] = [['Auto-increment', 'fast, ordered', 'leaks count, clashes on merge', k('Auto-increment')], ['UUID v4', 'no coordination, no leak', 'scatters the index', k('Version', 0)], ['UUID v7', 'ordered + no coordination', 'reveals creation time', k('Version', 1)], ['ULID', 'v7 idea, sorts as text', 'community spec, not an RFC', k('ULID')], ['CUID2', 'reveals nothing', 'not sortable', k('CUID2')]];
  const ans = k('answer'); const shine = interpolate(t, [ans, ans + 1.4], [-30, 130], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return <AbsoluteFill style={{opacity: out * P(t, sc.start - 0.2, 0.4)}}>
    <div style={{position: 'absolute', left: 120, top: 180, width: 1680, display: 'grid', gridTemplateColumns: '400px 600px 680px', fontFamily: SANS, fontSize: 26, fontWeight: 800, color: SUB, letterSpacing: 2, padding: '0 30px', boxSizing: 'border-box'}}><div>ID</div><div>GOOD AT</div><div>WATCH OUT</div></div>
    {rows.map((r, i) => { const p = P(t, r[3], 0.5); const win = i === 2 && t >= ans - 0.5; const hot = win || (t >= r[3] && (i === rows.length - 1 ? t < ans - 0.5 : t < rows[i + 1][3]));
      return <div key={i} style={{position: 'absolute', left: 120, top: 230 + i * 120, width: 1680, height: 104, borderRadius: 16, background: win ? '#ECFDF5' : CARD, border: `${win ? 4 : 2}px solid ${hot ? G : LINE}`, boxShadow: hot ? `${SHADOW}, 0 0 ${16 + 30 * beat(t)}px ${G}55` : SHADOW, display: 'grid', gridTemplateColumns: '400px 600px 680px', alignItems: 'center', padding: '0 30px', boxSizing: 'border-box', ...rise(p, 20)}}>
        <div style={{fontFamily: MONO, fontSize: 40, fontWeight: 800, color: G}}>{r[0]}</div><div style={{fontFamily: SANS, fontSize: 34, fontWeight: 700, color: INK}}>{r[1]}</div><div style={{fontFamily: SANS, fontSize: 34, fontWeight: 700, color: RED}}>{r[2]}</div></div>; })}
    <div style={{position: 'absolute', left: 0, right: 0, top: 860, textAlign: 'center', fontFamily: SANS, fontSize: 60, fontWeight: 900, color: INK, ...rise(P(t, k('For'), 0.5))}}>ShopLane's orders table → <span style={{color: 'transparent', backgroundImage: `linear-gradient(100deg, ${G} ${shine - 20}%, #A7F3D0 ${shine}%, ${G} ${shine + 20}%)`, WebkitBackgroundClip: 'text', backgroundClip: 'text', opacity: P(t, k('UUID'), 0.3)}}>UUID v7</span></div>
  </AbsoluteFill>;
};
const Outro: React.FC<{t: number}> = ({t}) => {
  const sc = S('outro'); if (t > EC + 0.4) return null; const out = 1 - P(t, EC - 0.1, 0.4); const k = (w: string, n = 0) => cue('outro', w, n);
  const items: [string, string, number, string][] = [["don't count", '1, 2, 3', k("don't", 0), RED], ["don't scatter", '7f, 0c, b2', k("don't", 1), RED], ['time-ordered id', 'UUID v7', k('Pick'), G]];
  return <AbsoluteFill style={{opacity: out * P(t, sc.start - 0.2, 0.4)}}>
    {items.map(([h, s, at, c], i) => <Card key={i} x={160 + i * 540} y={320} w={500} h={340} p={pop(t, at)} glow={c}>
      <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', height: '100%', gap: 22}}>
        <div style={{fontFamily: SANS, fontSize: 46, fontWeight: 900, color: c}}>{h}</div>
        <div style={{position: 'relative', fontFamily: MONO, fontSize: 48, color: INK}}>{s}{c === RED && <Strike p={P(t, at + 0.3, 0.4)} w={s.length * 29 + 16}/>}</div></div></Card>)}
  </AbsoluteFill>;
};
// end card: logo + SUBSCRIBE left; right side = 2 baked thumbnails for the YouTube end-screen elements (jYN2qNkGYO0, 58znTaYTDqE)
const End: React.FC<{t: number}> = ({t}) => {
  if (t < EC - 0.3) return null; const lt = t - EC; const bgIn = P(lt, -0.3, 0.4); const lg = P(lt, 0.05, 0.6), bt = P(lt, 0.35, 0.5);
  const press = lt > 0.9 && lt < 1.15 ? 1 - Math.sin((lt - 0.9) / 0.25 * Math.PI) * 0.08 : 1; const done = lt >= 1.03;
  const rl = lt < 1.1 ? -1 : (lt - 1.1) % 2.5; const ring = rl >= 0 && rl < 0.6 ? Math.sin(rl * 40) * 18 * (1 - rl / 0.6) : 0;
  const breathe = 0.5 + 0.5 * Math.sin(lt * 2.6);
  return <AbsoluteFill style={{opacity: bgIn}}>
    <Bg/>
    <div style={{position: 'absolute', left: 150, top: 230, width: 400, height: 400, borderRadius: 40, background: '#fff', overflow: 'hidden', boxShadow: `${SHADOW}, 0 0 ${30 + 60 * breathe}px ${G}${Math.round(0x30 + 0x60 * breathe).toString(16)}`, ...rise(lg, 40)}}>
      <Img src={staticFile('bytecode_logo.png')} style={{width: 490, height: 490, marginLeft: -45, marginTop: -45}}/></div>
    <div style={{position: 'absolute', left: 150, top: 690, width: 400, height: 110, borderRadius: 55, background: done ? '#E5E7EB' : '#FF0033', color: done ? '#374151' : '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 16, fontFamily: SANS, fontSize: 42, fontWeight: 800, opacity: bt, transform: `translateY(${(1 - bt) * 40}px) scale(${press})`}}>
      {done ? 'SUBSCRIBED' : 'SUBSCRIBE'}<div style={{transform: `rotate(${ring}deg)`, transformOrigin: '50% 10%', display: 'flex'}}><IconBell size={46} color={done ? '#374151' : '#fff'} stroke={2.4}/></div></div>
    <div style={{position: 'absolute', left: 820, top: 150, fontFamily: SANS, fontSize: 46, fontWeight: 800, color: INK, ...rise(P(lt, 0.4, 0.5))}}>Watch <span style={{color: G}}>next</span></div>
    {['uuid/end_linux.png', 'uuid/end_cpu.png'].map((src, i) => <div key={i} style={{position: 'absolute', left: 820, top: 240 + i * 400, width: 640, height: 360, borderRadius: 18, overflow: 'hidden', border: `3px solid ${G}`, boxShadow: `${SHADOW}, 0 0 ${16 + 30 * breathe}px ${G}${Math.round(0x22 + 0x50 * breathe).toString(16)}`, ...rise(P(lt, 0.6 + i * 0.2, 0.5))}}>
      <Img src={staticFile(src)} style={{width: 640, height: 360, objectFit: 'cover'}}/></div>)}
  </AbsoluteFill>;
};

const VBEATS: number[] = (() => { const b: number[] = []; const sc = (TL as any).scenes;
  for (const x of sc) { if (x.id === 'outro') break; const w = x.words; b.push(w[0].s); if (x.id === 'size') b.push(x.start + 0.05);
    for (let i = 1; i < w.length; i++) if (/[.,?!:;]$/.test(w[i - 1].d)) b.push(w[i].s); }
  b.sort((a, c) => a - c); const o: number[] = [];
  for (let i = 0; i < b.length; i++) { o.push(b[i]); const nx = b[i + 1]; if (nx !== undefined) { let g = nx - b[i]; let k = 1; while (g / (k + 1) > 2.3 || (g > 2.6 && k === 1 && false)) k++; if (g > 2.6) { const kk = Math.ceil(g / 2.3); for (let j = 1; j < kk; j++) o.push(b[i] + (g * j) / kk); } } }
  return o; })();
const beatAmt = (t: number) => { let v = 0; for (const b of VBEATS) { if (b > t) break; v = Math.exp(-(t - b) / 0.35); } return v; };
export const UuidIds: React.FC = () => {
  const f = useCurrentFrame(); const t = f / 60;
  const fontCss = `@font-face{font-family:Inter;src:url(${staticFile('Inter.ttf')}) format('truetype');font-weight:100 900;}@font-face{font-family:JBM;src:url(${staticFile('uuid/JBMono.ttf')}) format('truetype');font-weight:100 900;}`;
  const on = (id: string) => { const s = S(id); return t >= s.start - 0.4 && t <= s.end + 0.05; };
  return <AbsoluteFill style={{background: BG}}>
    <style>{fontCss}</style><Bg/>
    <Audio src={staticFile('uuid/vo.wav')}/>
    <AbsoluteFill style={{transform: `scale(${1 + 0.014 * beatAmt(t)})`, transformOrigin: '50% 55%'}}>
    {on('hook') && <Hook t={t}/>}{on('agenda') && <Agenda t={t}/>}{on('leak') && <Leak t={t}/>}{on('merge') && <Merge t={t}/>}
    {on('guid') && <Guid t={t}/>}{on('v4') && <V4 t={t}/>}{on('split') && <Split t={t}/>}{on('v7') && <V7 t={t}/>}
    {on('trade') && <Trade t={t}/>}{on('size') && <Size t={t}/>}{on('ulid') && <Ulid t={t}/>}{on('recap') && <Recap t={t}/>}{on('outro') && <Outro t={t}/>}
    </AbsoluteFill>
    <End t={t}/>
    <Pill t={t}/>
    <Caption t={t}/>
  </AbsoluteFill>;
};
export const UUID_FRAMES = Math.round(TOTAL * 60);
