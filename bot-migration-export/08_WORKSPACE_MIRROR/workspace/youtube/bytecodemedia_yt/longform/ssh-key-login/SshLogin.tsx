// Long video: How SSH Really Logs You In (Nov 9 2026). 1920x1080 @60. Static camera.
// Look: "security cream" — warm cream paper #FFF8F1 + navy accent, teal = Mira's laptop, gold = keys/secrets, crimson = wrong/attacker.
import React from 'react';
import {AbsoluteFill, Audio, Img, staticFile, useCurrentFrame, interpolate, Easing, spring} from 'remotion';
import {IconDeviceLaptop, IconServer, IconKey, IconLock, IconLockOpen, IconCheck, IconX, IconEye, IconShieldCheck, IconFileText, IconFingerprint, IconClock, IconThumbUp, IconBell, IconCoffee, IconPlayerTrackPrev, IconAlertTriangle, IconBook, IconSkull, IconSignature, IconWifi, IconBan, IconHash, IconMask, IconForms} from '@tabler/icons-react';
import TL from './timeline.json';

const BG = '#FFF8F1', DOT = 'rgba(30,58,138,0.10)', CARD = '#FFFFFF', CARD2 = '#F5EEE4', LINE = '#E6D9C8';
const TERM = '#111C3D', TBAR = '#1A2850', TINK = '#E8ECF7', TSUB = '#9AA7C7', TOK = '#4ADE80', TGOLD = '#FBBF24', TRED = '#FB7185';
const A = '#1E3A8A', A2 = '#2F4FB8', TEAL = '#0F766E', GOLD = '#B45309', INK = '#1A2238', SUB = '#5E6577', RED = '#DC2626', OK = '#15803D';
const SHADOW = '0 14px 34px rgba(26,34,56,0.10), 0 2px 6px rgba(26,34,56,0.06)';
const SANS = 'Inter, sans-serif', MONO = 'JBM, "DejaVu Sans Mono", monospace';
const ease = Easing.bezier(0.22, 1, 0.36, 1);
const P = (t: number, s: number, d = 0.6) => interpolate(t, [s, s + d], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
const rise = (p: number, dy = 30) => ({opacity: p, transform: `translateY(${(1 - p) * dy}px)`});
const pop = (t: number, s: number) => { if (t < s) return 0; return spring({frame: Math.round((t - s) * 60), fps: 60, config: {damping: 12, stiffness: 160, mass: 0.6}}); };
const hx = (a: number) => Math.round(Math.max(0, Math.min(1, a)) * 255).toString(16).padStart(2, '0');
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

// ---------- caption (one top line, words revealed with the voice) ----------
const KEY = ['ssh', 'key', 'keys', 'private', 'public', 'signature', 'signs', 'passphrase', 'authorized_keys', 'ssh-keygen', 'ed25519', 'session', 'identifier', 'exchange', 'host', 'encrypted', 'encrypts', 'agent', 'ssh-agent', 'ssh-add', 'known_hosts', 'fingerprint', 'subscribe', 'like', 'proof', 'secret', '.ssh', '700', '600', '22', 'iv', 'integrity', 'encryption', 'diffie-hellman', '32', '64', 'six', 'ssh-copy-id', 'sshd', 'signatures', 'matches', 'trust', 'id_ed25519', 'id_ed25519.pub', 'ssh-ed25519', 'banner', 'timing', '-a', '1h', '-t'];
const WARN = ['wrong', 'password', 'plain', 'fake', 'refuses', 'useless', 'never', 'cannot', 'root', 'trap', 'secretly', 'copied'];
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
    {c.map((w, i) => { const p = P(t, w.s - 0.04, 0.22); const n = nz(w.d); const col = WARN.includes(n) ? RED : KEY.includes(n) ? A2 : INK;
      return <span key={i} style={{color: col, opacity: p, transform: `translateY(${(1 - p) * 14}px)`, whiteSpace: 'nowrap', fontFamily: /[-_.]/.test(w.d.replace(/[.,?!:]$/, '')) && !/^[A-Za-z']+$/.test(w.d.replace(/[.,?!:]$/, '')) ? MONO : SANS}}>{w.d}</span>; })}
  </div>;
};

// ---------- chapter pill ----------
const CH: [string, string][] = [['hook', '1 · PASSWORD MYTH'], ['keygen', '2 · KEY PAIR'], ['authkeys', '3 · AUTH KEYS'], ['challenge', '4 · CHALLENGE'], ['session', '5 · SESSION KEYS'], ['nothide', '6 · NOT HIDDEN'], ['agent', '7 · SSH-AGENT'], ['recap', '8 · RECAP']];
const Pill: React.FC<{t: number}> = ({t}) => {
  if (t >= EC - 0.2) return null; let lab = ''; let at = 0; CH.forEach(([id, l]) => { if (t >= S(id).start - 0.31) { lab = l; at = S(id).start; } }); if (!lab) return null;
  const p = 1 - P(t, EC - 0.6, 0.4); const flash = at > 1 ? Math.exp(-Math.max(0, t - at) / 0.5) : 0;
  return <div style={{position: 'absolute', left: 1560, top: 70, width: 290, opacity: p}}>
    <div style={{height: 60, borderRadius: 30, background: CARD, boxShadow: `${SHADOW}, 0 0 ${24 * flash}px ${A}66`, border: `2px solid ${flash > 0.3 ? A : LINE}`, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 10, fontFamily: SANS, fontSize: 23, fontWeight: 800, color: A, letterSpacing: 1}}>
      <div style={{width: 12, height: 12, borderRadius: 6, background: GOLD}}/>{lab}</div>
    <div style={{marginTop: 10, height: 6, borderRadius: 3, background: LINE}}><div style={{width: `${Math.min(1, t / EC) * 100}%`, height: 6, borderRadius: 3, background: A}}/></div>
  </div>;
};

const Bg: React.FC = () => <AbsoluteFill style={{background: `radial-gradient(1200px 700px at 50% 45%, #FFFDF9 0%, ${BG} 70%)`}}><AbsoluteFill style={{backgroundImage: `radial-gradient(${DOT} 2px, transparent 2.5px)`, backgroundSize: '48px 48px'}}/></AbsoluteFill>;
const Card: React.FC<{x: number; y: number; w: number; h: number; p: number; glow?: string; children?: any; style?: any}> = ({x, y, w, h, p, glow, children, style}) => {
  const b = beat(useCurrentFrame() / 60);
  return <div style={{position: 'absolute', left: x, top: y, width: w, height: h, background: CARD, borderRadius: 22, border: `2px solid ${glow ?? LINE}`, boxShadow: `${SHADOW}${glow ? `, 0 0 ${14 + 20 * b}px ${glow}${hx(0.16 + 0.2 * b)}` : ''}`, ...rise(p), ...style}}>{children}</div>; };
const Chip: React.FC<{x: number; y: number; p: number; c?: string; children: any; size?: number; mono?: boolean}> = ({x, y, p, c = A, children, size = 32, mono}) =>
  <div style={{position: 'absolute', left: x, top: y, padding: '12px 26px', borderRadius: 16, background: CARD, border: `2px solid ${c}`, boxShadow: SHADOW, fontFamily: mono ? MONO : SANS, fontSize: size, fontWeight: 800, color: c, whiteSpace: 'nowrap', opacity: Math.min(1, p), transform: `scale(${0.85 + 0.15 * p})`, transformOrigin: 'left center'}}>{children}</div>;
const Strike: React.FC<{p: number; w: number; x?: number; y?: string | number}> = ({p, w, x = -8, y = '50%'}) => <div style={{position: 'absolute', left: x, top: y, width: w * p, height: 8, borderRadius: 4, background: RED, boxShadow: `0 0 10px ${RED}66`}}/>;
const Label: React.FC<{c?: string; children: any}> = ({c = SUB, children}) => <div style={{fontFamily: SANS, fontSize: 24, fontWeight: 800, letterSpacing: 2, color: c}}>{children}</div>;

// ---------- typing terminal / code card (4-8 lines) ----------
type TLn = {t: string; at: number; c?: string; band?: number; bandC?: string; cmd?: boolean; prompt?: string};
const Term: React.FC<{t: number; x: number; y: number; w: number; lines: TLn[]; p: number; title: string; fs?: number; glow?: string}> = ({t, x, y, w, lines, p, title, fs = 32, glow = A}) => {
  const lh = Math.round(fs * 1.6); const cw = fs * 0.6;
  let lastTyped = -1; lines.forEach((l, i) => { if (t >= l.at) lastTyped = i; });
  return <Card x={x} y={y} w={w} h={64 + lines.length * lh + 44} p={p} glow={glow} style={{background: TERM, overflow: 'hidden', border: `2px solid ${glow}`}}>
    <div style={{height: 60, background: TBAR, display: 'flex', alignItems: 'center', gap: 12, paddingLeft: 26}}>
      {['#FF5F57', '#FEBC2E', '#28C840'].map(c => <div key={c} style={{width: 18, height: 18, borderRadius: 9, background: c}}/>)}
      <div style={{marginLeft: 22, color: TSUB, fontFamily: MONO, fontSize: 24}}>{title}</div></div>
    <div style={{padding: '20px 34px', fontFamily: MONO, fontSize: fs, lineHeight: `${lh}px`, color: TINK, whiteSpace: 'pre'}}>
      {lines.map((l, i) => { const o = P(t, l.at, 0.2); const cps = l.cmd ? 28 : 120; const n = Math.floor(interpolate(t, [l.at, l.at + Math.max(0.15, l.t.length / cps)], [0, l.t.length], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
        const band = l.band != null ? P(t, l.band, 0.4) : 0; const bc = l.bandC ?? TGOLD; const pr = l.prompt ?? '$ ';
        const cur = i === lastTyped && l.cmd && Math.floor(t * 2.5) % 2 === 0;
        return <div key={i} style={{opacity: o, position: 'relative', margin: '0 -14px', padding: '0 14px', borderRadius: 8, height: lh, background: band > 0 ? `${bc}${hx(0.2 * band)}` : 'transparent', outline: band > 0 ? `3px solid ${bc}${hx(band)}` : 'none', color: l.c ?? (l.cmd ? TINK : TSUB)}}>
          {l.cmd && <span style={{color: TOK}}>{pr}</span>}{l.t.slice(0, n)}{cur && <span style={{display: 'inline-block', width: cw, height: fs * 1.05, background: TGOLD, verticalAlign: 'middle', marginLeft: 2}}/>}
        </div>; })}
    </div></Card>; };

// ---------- the running scenario: Mira's laptop <-> ShopLane staging box ----------
const Node: React.FC<{x: number; y: number; w?: number; h?: number; kind: 'laptop' | 'server' | 'fake'; p: number; title?: string; sub?: string; glow?: string; children?: any}> = ({x, y, w = 400, h = 240, kind, p, title, sub, glow, children}) => {
  const c = kind === 'laptop' ? TEAL : kind === 'server' ? A : RED; const I = kind === 'laptop' ? IconDeviceLaptop : kind === 'server' ? IconServer : IconMask;
  return <Card x={x} y={y} w={w} h={h} p={p} glow={glow ?? c} style={kind === 'fake' ? {border: `3px dashed ${RED}`} : undefined}>
    <div style={{display: 'flex', alignItems: 'center', gap: 18, padding: '22px 26px 0'}}>
      <div style={{width: 76, height: 76, borderRadius: 18, background: `${c}14`, display: 'flex', alignItems: 'center', justifyContent: 'center'}}><I size={50} color={c} stroke={1.8}/></div>
      <div><div style={{fontFamily: SANS, fontSize: 32, fontWeight: 800, color: INK}}>{title ?? (kind === 'laptop' ? "Mira's laptop" : 'staging box')}</div>
        <div style={{fontFamily: MONO, fontSize: 21, color: SUB, marginTop: 2}}>{sub ?? (kind === 'laptop' ? 'cafe Wi-Fi' : 'staging.shoplane.dev')}</div></div></div>
    <div style={{position: 'absolute', left: 26, right: 26, bottom: 22}}>{children}</div>
  </Card>;
};
const Badge: React.FC<{p: number; c: string; I: any; children: any; glowA?: number}> = ({p, c, I, children, glowA = 0}) =>
  <div style={{display: 'flex', alignItems: 'center', gap: 12, height: 62, borderRadius: 14, background: `${c}12`, border: `2px solid ${c}`, padding: '0 18px', fontFamily: SANS, fontSize: 26, fontWeight: 800, color: c, opacity: p, transform: `scale(${0.8 + 0.2 * p})`, transformOrigin: 'left center', boxShadow: glowA > 0 ? `0 0 ${10 + 24 * glowA}px ${c}${hx(0.5 * glowA)}` : 'none', whiteSpace: 'nowrap'}}><I size={34} color={c}/>{children}</div>;
const Wire: React.FC<{x1: number; x2: number; y: number; p?: number; c?: string}> = ({x1, x2, y, p = 1, c = LINE}) =>
  <svg width={1920} height={1080} style={{position: 'absolute', left: 0, top: 0, opacity: p}}><line x1={x1} y1={y} x2={x2} y2={y} stroke={c} strokeWidth={5} strokeDasharray="14 12" strokeLinecap="round"/></svg>;
// packet: self-drawing trail + tracing dot + label chip riding above it
const Packet: React.FC<{x1: number; x2: number; y: number; p: number; label: any; c: string; fade?: number; mono?: boolean; below?: boolean; trail?: boolean}> = ({x1, x2, y, p, label, c, fade = 1, mono, below, trail = true}) => {
  if (p <= 0 || fade <= 0) return null; const cx = x1 + (x2 - x1) * p;
  return <div style={{position: 'absolute', inset: 0, opacity: fade}}>
    <svg width={1920} height={1080} style={{position: 'absolute', left: 0, top: 0}}>
      {trail && <line x1={x1} y1={y} x2={cx} y2={y} stroke={c} strokeWidth={6} strokeLinecap="round"/>}
      <circle cx={cx} cy={y} r={14} fill={c} style={{filter: `drop-shadow(0 0 10px ${c})`}}/></svg>
    <div style={{position: 'absolute', left: cx, top: below ? y + 26 : y - 74, transform: `translateX(${-(x2 > x1 ? p : 1 - p) * 100}%)`, padding: '8px 18px', borderRadius: 12, background: CARD, border: `2px solid ${c}`, boxShadow: SHADOW, fontFamily: mono ? MONO : SANS, fontSize: 25, fontWeight: 800, color: c, whiteSpace: 'nowrap'}}>{label}</div>
  </div>;
};
// encrypted tunnel: outline draws on, bytes stream through as a dot-grid wave
const Tunnel: React.FC<{t: number; x1: number; x2: number; y: number; p: number; c?: string}> = ({t, x1, x2, y, p, c = A}) => {
  if (p <= 0) return null; const L = (x2 - x1) * 2 + 120; const cols = Math.floor((x2 - x1 - 40) / 26);
  return <div style={{position: 'absolute', inset: 0}}>
    <svg width={1920} height={1080} style={{position: 'absolute', left: 0, top: 0}}>
      <rect x={x1} y={y - 34} width={x2 - x1} height={68} rx={34} fill={`${c}0D`} stroke={c} strokeWidth={4} strokeDasharray={L} strokeDashoffset={L * (1 - p)}/>
      {Array.from({length: cols}).map((_, i) => [0, 1, 2].map(r => { const ph = Math.sin((i * 0.55) - t * 5 + r * 1.1); const o = p * (0.25 + 0.55 * (0.5 + 0.5 * ph));
        return <circle key={`${i}-${r}`} cx={x1 + 30 + i * 26} cy={y - 16 + r * 16} r={3.2 + 1.6 * (0.5 + 0.5 * ph)} fill={c} opacity={o}/>; }))}
    </svg></div>;
};
const Counter: React.FC<{t: number; at: number; to: number; unit: string; label: string; c: string; x: number; y: number; w?: number}> = ({t, at, to, unit, label, c, x, y, w = 760}) => {
  const p = P(t, at, 1.0); const n = Math.round(to * p); const b = Math.exp(-Math.max(0, t - at - 1.0) / 0.5) * (t > at + 1.0 ? 1 : 0);
  return <Card x={x} y={y} w={w} h={250} p={P(t, at - 0.2, 0.4)} glow={c}>
    <div style={{display: 'flex', alignItems: 'center', gap: 30, height: '100%', paddingLeft: 44}}>
      <div style={{fontFamily: MONO, fontSize: 150, fontWeight: 800, color: c, textShadow: `0 0 ${10 + 30 * b}px ${c}${hx(0.25 + 0.4 * b)}`, width: 220, textAlign: 'right'}}>{n}</div>
      <div><div style={{fontFamily: SANS, fontSize: 46, fontWeight: 800, color: INK}}>{unit}</div><div style={{fontFamily: SANS, fontSize: 30, color: SUB, marginTop: 6}}>{label}</div></div></div></Card>;
};

// ---------- scenes ----------
const LX = 140, SX = 1380, NW = 400; const WL = LX + NW, WR = SX;
const Hook: React.FC<{t: number}> = ({t}) => {
  const out = outOf(t, 'hook'); const k = (w: string, n = 0) => cue('hook', w, n);
  const so = k('So'); const wrong = k('Wrong.'); const sig = k('signature,'); const inn = k('in.');
  const pw = interpolate(t, [so, wrong], [0, 0.5], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease}); const pwFade = 1 - P(t, wrong + 0.55, 0.3);
  const sp = P(t, sig, 1.0); const sigFade = 1 - P(t, inn + 0.3, 0.3);
  return <AbsoluteFill style={{opacity: out}}>
    <Term t={t} x={140} y={180} w={1640} p={1} title="mira@cafe-laptop — zsh" fs={34} glow={TEAL} lines={[
      {t: 'ssh mira@staging.shoplane.dev', at: -0.6, cmd: true},
      {t: '# no password prompt…', at: k('no') - 0.1, c: TGOLD},
      {t: 'mira@staging:~$', at: inn, c: TOK}]}/>
    <Node x={LX} y={520} kind="laptop" p={1}><Badge p={P(t, k('Nothing'), 0.4)} c={GOLD} I={IconKey} glowA={beat(t)}>private key · stays here</Badge></Node>
    <Node x={SX} y={520} kind="server" p={1} glow={t >= inn ? OK : A}><Badge p={P(t, inn, 0.4)} c={OK} I={IconCheck}>mira logged in</Badge></Node>
    <Wire x1={WL} x2={WR} y={640}/>
    <Packet x1={WL + 20} x2={WR - 20} y={640} p={pw} c={RED} fade={pwFade} label={<span style={{position: 'relative'}}>password: ••••••<Strike p={P(t, wrong, 0.35)} w={250}/></span>}/>
    <div style={{position: 'absolute', left: 860, top: 690, width: 200, textAlign: 'center', fontFamily: SANS, fontSize: 40, fontWeight: 900, color: RED, opacity: P(t, wrong, 0.25) * pwFade, transform: `scale(${0.7 + 0.3 * pop(t, wrong)})`}}>WRONG</div>
    <Packet x1={WL + 20} x2={WR - 20} y={640} p={sp} c={A} fade={sigFade} label={<span style={{display: 'flex', alignItems: 'center', gap: 8}}><IconSignature size={28} color={A}/>signature</span>}/>
    <Chip x={140} y={830} p={pop(t, k('signature,') + 0.3)} c={A} size={32}>the server only gets a signature</Chip>
  </AbsoluteFill>;
};
const Agenda: React.FC<{t: number}> = ({t}) => {
  const sc = S('agenda'); const out = outOf(t, 'agenda'); const k = (w: string, n = 0) => cue('agenda', w, n);
  const items = [{n: '1', h: 'The key pair: where each half lives', at: k('One:'), I: IconKey, c: GOLD}, {n: '2', h: 'How the server checks Mira, secret unseen', at: k('Two:'), I: IconSignature, c: A}, {n: '3', h: 'What SSH encrypts, and what it can\'t hide', at: k('Three:', 1), I: IconEye, c: TEAL}];
  return <AbsoluteFill style={{opacity: out * P(t, sc.start - 0.2, 0.4)}}>
    <div style={{position: 'absolute', left: 140, top: 190, fontFamily: SANS, fontSize: 60, fontWeight: 800, color: INK, letterSpacing: -1.5, ...rise(P(t, sc.start, 0.5))}}>By the end, you'll know <span style={{color: A}}>three things</span></div>
    {items.map((x, i) => { const hot = t >= x.at; return <Card key={i} x={140} y={310 + i * 220} w={1400} h={190} p={P(t, sc.start + 0.2 + i * 0.25, 0.5)} glow={hot ? x.c : undefined} style={{opacity: P(t, sc.start + 0.2 + i * 0.25, 0.5) * (hot ? 1 : 0.55)}}>
      <div style={{display: 'flex', alignItems: 'center', height: '100%', gap: 40, paddingLeft: 40}}>
        <div style={{width: 110, height: 110, borderRadius: 24, background: CARD2, color: x.c, fontFamily: SANS, fontWeight: 900, fontSize: 64, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${1 + 0.15 * Math.exp(-Math.max(0, t - x.at) / 0.3) * (hot ? 1 : 0)})`}}>{x.n}</div>
        <div style={{fontFamily: SANS, fontSize: 50, fontWeight: 800, color: INK}}>{x.h}</div>
        <div style={{marginLeft: 'auto', marginRight: 50, opacity: P(t, x.at, 0.4)}}><x.I size={70} color={x.c}/></div></div></Card>; })}
  </AbsoluteFill>;
};
const Myth: React.FC<{t: number}> = ({t}) => {
  const sc = S('myth'); const out = outOf(t, 'myth'); const k = (w: string, n = 0) => cue('myth', w, n);
  const trav = k('travel'); const std = k('standard'); const enc = k('encrypted'); const per = k('person'); const rec = k('receives'); const fake = k('fake'); const key = k('Key'); const rem = k('removes');
  const pp = P(t, trav, 1.3); const quote = P(t, std, 0.5) * (1 - P(t, per - 0.4, 0.4)); const row2 = P(t, per, 0.4) * (1 - P(t, key - 0.4, 0.4));
  return <AbsoluteFill style={{opacity: out}}>
    <Chip x={140} y={180} p={pop(t, sc.start + 0.1)} c={RED} size={30}><span style={{display: 'flex', alignItems: 'center', gap: 10}}><IconForms size={30} color={RED}/>password login</span></Chip>
    <Node x={LX} y={270} kind="laptop" p={P(t, sc.start, 0.4)} h={220}/>
    <Node x={SX} y={270} kind="server" p={P(t, sc.start + 0.1, 0.4)} h={220} glow={t >= rec ? RED : A}><Badge p={P(t, rec, 0.4)} c={RED} I={IconEye}>sees: hunter2</Badge></Node>
    <Wire x1={WL} x2={WR} y={400}/>
    <Tunnel t={t} x1={WL + 10} x2={WR - 10} y={400} p={P(t, enc, 1.0)}/>
    <Packet x1={WL + 20} x2={WR - 20} y={400} p={pp} c={t >= enc ? A : RED} mono trail={t < enc} label={<span style={{position: 'relative'}}>{t >= enc ? '9f 3a 7c e1 04 b2 …' : 'password: hunter2'}{t >= rem && <Strike p={P(t, rem, 0.4)} w={300}/>}</span>}/>
    <div style={{position: 'absolute', left: 860, top: 200, width: 200, display: 'flex', flexDirection: 'column', alignItems: 'center', opacity: P(t, per, 0.4) * (1 - P(t, key - 0.4, 0.4))}}>
      <IconEye size={64} color={SUB}/><div style={{fontFamily: SANS, fontSize: 24, fontWeight: 800, color: SUB}}>cafe neighbour</div></div>
    <div style={{opacity: quote}}>
      <Card x={140} y={560} w={1640} h={230} p={1} glow={GOLD}><div style={{padding: '22px 36px', fontFamily: SANS}}>
        <div style={{display: 'flex', alignItems: 'center', gap: 12}}><IconBook size={30} color={SUB}/><Label>RFC 4252 · SSH AUTHENTICATION · §8 PASSWORD METHOD</Label></div>
        <div style={{fontSize: 38, fontWeight: 700, color: INK, marginTop: 12, lineHeight: 1.3}}>"…the cleartext password is transmitted in the packet, <span style={{color: A, opacity: P(t, k('whole'), 0.4)}}>the entire packet is encrypted by the transport layer.</span>"</div></div></Card></div>
    <div style={{opacity: row2}}>
      <Card x={140} y={600} w={520} h={190} p={pop(t, k('read'))} glow={OK}><div style={{padding: '24px 30px'}}><Label c={OK}>CAFE NEIGHBOUR</Label><div style={{fontFamily: SANS, fontSize: 36, fontWeight: 800, color: INK, marginTop: 10}}>can't read it ✓</div></div></Card>
      <Card x={700} y={600} w={520} h={190} p={pop(t, rec)} glow={RED}><div style={{padding: '24px 30px'}}><Label c={RED}>REAL SERVER</Label><div style={{fontFamily: SANS, fontSize: 36, fontWeight: 800, color: INK, marginTop: 10}}>still receives it</div></div></Card>
      <Card x={1260} y={600} w={520} h={190} p={pop(t, fake)} glow={RED} style={{border: `3px dashed ${RED}`}}><div style={{padding: '24px 30px'}}><div style={{display: 'flex', alignItems: 'center', gap: 10}}><IconMask size={30} color={RED}/><Label c={RED}>FAKE SERVER</Label></div><div style={{fontFamily: SANS, fontSize: 36, fontWeight: 800, color: INK, marginTop: 10}}>receives it too</div></div></Card>
    </div>
    <Card x={140} y={600} w={1640} h={190} p={P(t, key, 0.5)} glow={OK}><div style={{display: 'flex', alignItems: 'center', gap: 28, height: '100%', paddingLeft: 44}}><IconKey size={72} color={GOLD}/>
      <div><div style={{fontFamily: SANS, fontSize: 46, fontWeight: 800, color: INK}}>key login: <span style={{color: OK}}>no shared secret to send</span></div><div style={{fontFamily: SANS, fontSize: 30, color: SUB, marginTop: 8, opacity: P(t, k('send'), 0.4)}}>nothing a server, real or fake, could collect and reuse</div></div></div></Card>
  </AbsoluteFill>;
};
const Keygen: React.FC<{t: number}> = ({t}) => {
  const sc = S('keygen'); const out = outOf(t, 'keygen'); const k = (w: string, n = 0) => cue('keygen', w, n);
  const priv = k('id_ed25519'); const pub = k('id_ed25519.pub'); const an = k('An'); const lock = k('locked');
  const A1 = P(t, sc.start, 0.4) * (1 - P(t, an - 0.4, 0.4)); const A2 = P(t, an - 0.1, 0.4);
  return <AbsoluteFill style={{opacity: out}}>
    <div style={{opacity: A1}}>
      <Term t={t} x={140} y={180} w={1640} p={1} title="mira@cafe-laptop — zsh" fs={30} glow={TEAL} lines={[
        {t: 'ssh-keygen -t ed25519 -C "mira@cafe-laptop"', at: k('ssh-keygen') - 0.1, cmd: true},
        {t: 'Generating public/private ed25519 key pair.', at: k('ed25519.') + 0.5},
        {t: '# newer ssh-keygen: no arguments = Ed25519 too', at: k('Newer'), c: TGOLD},
        {t: 'Your identification has been saved in ~/.ssh/id_ed25519', at: priv, c: TINK, band: k('private'), bandC: TGOLD},
        {t: 'Your public key has been saved in ~/.ssh/id_ed25519.pub', at: pub, c: TINK, band: k('public'), bandC: '#93C5FD'}]}/>
    </div>
    <div style={{opacity: A2}}>
      <Counter t={t} at={k('32')} to={32} unit="bytes" label="Ed25519 public key" c={A} x={140} y={180}/>
      <Counter t={t} at={k('64')} to={64} unit="bytes" label="every signature" c={GOLD} x={1020} y={180}/>
    </div>
    <Card x={140} y={570} w={800} h={250} p={pop(t, priv)} glow={GOLD}>
      <div style={{padding: '24px 32px'}}>
        <div style={{display: 'flex', alignItems: 'center', gap: 14}}><IconKey size={40} color={GOLD}/><div style={{fontFamily: MONO, fontSize: 34, fontWeight: 800, color: INK}}>id_ed25519</div><div style={{marginLeft: 'auto'}}><Label c={GOLD}>PRIVATE</Label></div></div>
        <div style={{fontFamily: SANS, fontSize: 30, color: SUB, marginTop: 16}}>stays on Mira's laptop, never copied</div>
        <div style={{display: 'flex', alignItems: 'center', gap: 12, marginTop: 18, fontFamily: SANS, fontSize: 30, fontWeight: 800, color: t >= lock ? GOLD : SUB, opacity: P(t, lock, 0.4)}}>
          {t >= lock + 0.5 ? <IconLock size={36} color={GOLD}/> : <IconLockOpen size={36} color={SUB}/>}locked with a passphrase</div></div></Card>
    <Card x={980} y={570} w={800} h={250} p={pop(t, pub)} glow={A}>
      <div style={{padding: '24px 32px'}}>
        <div style={{display: 'flex', alignItems: 'center', gap: 14}}><IconKey size={40} color={A}/><div style={{fontFamily: MONO, fontSize: 34, fontWeight: 800, color: INK}}>id_ed25519.pub</div><div style={{marginLeft: 'auto'}}><Label c={A}>PUBLIC</Label></div></div>
        <div style={{fontFamily: SANS, fontSize: 30, color: SUB, marginTop: 16}}>one short line, safe to share</div>
        <div style={{fontFamily: MONO, fontSize: 24, color: A, marginTop: 20, opacity: P(t, k('starts'), 0.4), whiteSpace: 'nowrap'}}>ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIGx… mira@cafe-laptop</div></div></Card>
    <Chip x={980} y={860} p={pop(t, k('check'))} c={OK} size={30}>✓ can check a signature</Chip>
    <Chip x={1390} y={860} p={pop(t, k('never'))} c={RED} size={30}>✗ can never make one</Chip>
  </AbsoluteFill>;
};
const AuthKeys: React.FC<{t: number}> = ({t}) => {
  const sc = S('authkeys'); const out = outOf(t, 'authkeys'); const k = (w: string, n = 0) => cue('authkeys', w, n);
  const cp = k('ssh-copy-id,'); const ak = k('authorized_keys'); const wr = k('written'); const ref = k('refuses'); const s7 = k('700,'); const s6 = k('600.'); const lk = k('lock');
  const ch1 = pop(t, ref) * (1 - P(t, k('keep') - 0.3, 0.3)); const ch2 = pop(t, k('keep'));
  const rows: [string, string, string, number][] = [['~', 'drwxr-xr-x', 'drwxr-xr-x', 1e9], ['~/.ssh', 'drwxrwxrwx', 'drwx------  700', s7], ['authorized_keys', '-rw-rw-rw-', '-rw-------  600', s6]];
  return <AbsoluteFill style={{opacity: out}}>
    <Node x={LX} y={180} kind="laptop" p={P(t, sc.start, 0.4)} h={220}><Badge p={1} c={A} I={IconKey}>id_ed25519.pub</Badge></Node>
    <Node x={SX} y={180} kind="server" p={P(t, sc.start + 0.1, 0.4)} h={220} glow={t >= lk ? GOLD : A}><Badge p={P(t, lk, 0.4)} c={GOLD} I={IconLock} glowA={beat(t)}>lock: only her key</Badge></Node>
    <Wire x1={WL} x2={WR} y={290}/>
    <Packet x1={WL + 20} x2={WR - 20} y={290} p={P(t, cp, 1.6)} c={A} fade={1 - P(t, ak + 0.6, 0.3)} mono label="ssh-ed25519 AAAA… mira@cafe-laptop"/>
    <Chip x={WL + 60} y={330} p={pop(t, cp) * (1 - P(t, ak + 0.6, 0.3))} c={TEAL} size={26} mono>ssh-copy-id mira@staging</Chip>
    <Term t={t} x={140} y={470} w={1100} p={P(t, ak - 0.4, 0.4)} title="staging: /home/mira/.ssh/authorized_keys" fs={26} glow={A} lines={[
      {t: '# one public key per line', at: ak, c: TSUB},
      {t: 'ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIGx… mira@cafe-laptop', at: ak + 0.3, c: TINK, band: k('One', 1), bandC: '#93C5FD'},
      {t: 'ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIK9… dev@ci-runner', at: k('per'), c: TSUB}]}/>
    <Card x={1290} y={470} w={490} h={300} p={P(t, k('Permissions'), 0.5)} glow={t >= ref && t < s7 ? RED : t >= s6 ? OK : A}>
      <div style={{padding: '22px 26px'}}><Label>PERMISSIONS · sshd checks</Label>
        {rows.map(([n, bad, good, fix], i) => { const isBad = i > 0 && t >= wr && t < fix; const fixed = t >= fix;
          return <div key={i} style={{marginTop: 16, display: 'flex', flexDirection: 'column'}}>
            <div style={{fontFamily: MONO, fontSize: 22, color: SUB}}>{n}</div>
            <div style={{fontFamily: MONO, fontSize: 26, fontWeight: 800, color: fixed ? OK : isBad ? RED : INK, transform: `scale(${1 + 0.08 * (fixed ? Math.exp(-(t - fix) / 0.3) : 0)})`, transformOrigin: 'left center'}}>{fixed ? good : bad}</div></div>; })}
      </div></Card>
    <Chip x={140} y={800} p={ch1} c={RED} size={30}><span style={{display: 'flex', alignItems: 'center', gap: 10}}><IconBan size={30} color={RED}/>writable by others → sshd refuses the file</span></Chip>
    <Chip x={140} y={800} p={ch2} c={OK} size={28} mono>chmod 700 ~/.ssh   chmod 600 ~/.ssh/authorized_keys</Chip>
    <Chip x={140} y={910} p={pop(t, lk)} c={GOLD} size={30}>the server now holds a lock only her key can open</Chip>
  </AbsoluteFill>;
};
const Challenge: React.FC<{t: number}> = ({t}) => {
  const sc = S('challenge'); const out = outOf(t, 'challenge'); const k = (w: string, n = 0) => cue('challenge', w, n);
  const says = k('says:'); const fnd = k('finds'); const prove = k('prove'); const sign = k('signs'); const only = k('Only'); const chk = k('checks'); const mt = k('matches,'); const and = k('And', 3); const use = k('useless');
  const A1 = P(t, sign - 0.3, 0.4) * (1 - P(t, and - 0.4, 0.4)); const A2 = P(t, and - 0.1, 0.4);
  const sigP = P(t, only, 1.4);
  return <AbsoluteFill style={{opacity: out}}>
    <Node x={LX} y={180} kind="laptop" p={P(t, sc.start, 0.4)} h={230}><Badge p={1} c={GOLD} I={IconKey} glowA={t >= sign && t < only ? 0.5 + 0.5 * Math.sin(t * 8) : 0}>{t >= k('never') ? 'private key · never moved' : 'private key'}</Badge></Node>
    <Node x={SX} y={180} kind="server" p={P(t, sc.start + 0.1, 0.4)} h={230} glow={t >= mt && t < and ? OK : A}><Badge p={P(t, fnd, 0.4)} c={t >= mt ? OK : A} I={t >= mt ? IconCheck : IconFileText}>{t >= mt ? 'match → mira is in' : 'key found ✓'}</Badge></Node>
    <Wire x1={WL} x2={WR} y={270}/><Wire x1={WL} x2={WR} y={350}/>
    <Packet x1={WL + 20} x2={WR - 20} y={270} p={P(t, says + 0.6, 1.3)} c={TEAL} fade={1 - P(t, prove - 0.2, 0.3)} label="I am mira + this public key"/>
    <Packet x1={WR - 20} x2={WL + 20} y={350} p={P(t, prove - 0.1, 1.0)} c={A} fade={1 - P(t, sign + 0.4, 0.3)} below label="okay, prove it"/>
    <Packet x1={WL + 20} x2={WR - 20} y={270} p={sigP} c={GOLD} fade={1 - P(t, mt + 0.6, 0.3)} label={<span style={{display: 'flex', alignItems: 'center', gap: 8}}><IconSignature size={28} color={GOLD}/>signature · 64 bytes</span>}/>
    <div style={{opacity: A1}}>
      <Term t={t} x={140} y={470} w={1100} p={1} title="what the laptop signs · RFC 4252 §7" fs={26} glow={GOLD} lines={[
        {t: 'string   session identifier   # this connection only', at: k('message', 1), c: TINK, band: k('session'), bandC: TGOLD},
        {t: 'byte     SSH_MSG_USERAUTH_REQUEST', at: k('message', 1) + 0.3},
        {t: 'string   user name            # mira', at: k('user'), c: TINK, band: k('user'), bandC: '#93C5FD'},
        {t: 'string   "ssh-connection", "publickey", TRUE', at: k('user') + 0.3},
        {t: 'string   public key           # ssh-ed25519 AAAA…', at: k('key.', 3), c: TINK, band: k('key.', 3), bandC: '#93C5FD'}]}/>
      <Card x={1290} y={470} w={490} h={322} p={P(t, chk - 0.2, 0.4)} glow={t >= mt ? OK : A}>
        <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', height: '100%', gap: 16}}>
          <div style={{fontFamily: MONO, fontSize: 26, color: INK}}>verify(signature,</div><div style={{fontFamily: MONO, fontSize: 26, color: A}}>public key)</div>
          <div style={{width: 110, height: 110, borderRadius: 55, background: t >= mt ? OK : CARD2, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${t >= mt ? pop(t, mt) : 0.8})`}}>{t >= mt ? <IconCheck size={70} color="#fff" stroke={3}/> : <IconClock size={56} color={SUB}/>}</div></div></Card>
    </div>
    <div style={{opacity: A2}}>
      <Card x={140} y={470} w={760} h={250} p={1} glow={SUB}><div style={{padding: '24px 32px'}}><Label c={SUB}>COPIED FROM YESTERDAY</Label>
        <div style={{display: 'flex', alignItems: 'center', gap: 14, marginTop: 14}}><IconSignature size={44} color={SUB}/><div style={{fontFamily: MONO, fontSize: 30, color: INK}}>signed session 7f3a…</div></div>
        <div style={{fontFamily: SANS, fontSize: 28, color: SUB, marginTop: 14}}>replayed by someone at the cafe</div></div></Card>
      <Card x={1020} y={470} w={760} h={250} p={P(t, k('new') - 0.2, 0.4)} glow={A}><div style={{padding: '24px 32px'}}><Label c={A}>TODAY'S CONNECTION</Label>
        <div style={{display: 'flex', alignItems: 'center', gap: 14, marginTop: 14}}><IconHash size={44} color={A}/><div style={{fontFamily: MONO, fontSize: 30, color: INK}}>session c91e…</div></div>
        <div style={{fontFamily: SANS, fontSize: 28, color: SUB, marginTop: 14}}>a new identifier every time</div></div></Card>
      <div style={{position: 'absolute', left: 900, top: 535, width: 120, height: 120, borderRadius: 60, background: RED, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${pop(t, use - 0.3)})`, boxShadow: `0 0 24px ${RED}88`}}><IconX size={76} color="#fff" stroke={3}/></div>
      <Chip x={140} y={790} p={pop(t, use)} c={RED} size={34}>7f3a… ≠ c91e…  →  a copied signature is useless today</Chip>
    </div>
  </AbsoluteFill>;
};
const Session: React.FC<{t: number}> = ({t}) => {
  const sc = S('session'); const out = outOf(t, 'session'); const k = (w: string, n = 0) => cue('session', w, n);
  const rw = k('Rewind'); const each = k('Each'); const swap = k('swap'); const same = k('same'); const six = k('six'); const hash = k('hash'); const sg = k('signs'); const kn = k('knows'); const every = k('every'); const ask = k('If'); const lk = k('like'); const sb = k('subscribe.');
  const main = 1 - P(t, ask - 0.4, 0.4); const G1 = P(t, six - 0.2, 0.4) * (1 - P(t, hash - 0.6, 0.4)); const G2 = P(t, hash - 0.3, 0.4) * (1 - P(t, every - 0.5, 0.4)); const G3 = P(t, every - 0.2, 0.4);
  const cols: [string, number][] = [['IV', k('IV,')], ['encryption key', k('encryption')], ['integrity key', k('integrity')]];
  return <AbsoluteFill style={{opacity: out}}>
    <div style={{opacity: main}}>
      <Chip x={140} y={180} p={pop(t, rw)} c={SUB} size={28}><span style={{display: 'flex', alignItems: 'center', gap: 10}}><IconPlayerTrackPrev size={28} color={SUB}/>rewind: first second, before login</span></Chip>
      <Node x={LX} y={260} kind="laptop" p={P(t, sc.start, 0.4)} h={220}>
        <div style={{display: 'flex', gap: 12}}><Badge p={P(t, each, 0.4)} c={GOLD} I={IconLock}>x</Badge><Badge p={P(t, same, 0.4)} c={A} I={IconKey} glowA={t >= same ? beat(t) : 0}>K</Badge></div></Node>
      <Node x={SX} y={260} kind="server" p={P(t, sc.start + 0.1, 0.4)} h={220} glow={t >= sg ? GOLD : A}>
        <div style={{display: 'flex', gap: 12}}><Badge p={P(t, each + 0.2, 0.4)} c={GOLD} I={IconLock}>y</Badge><Badge p={P(t, same, 0.4)} c={A} I={IconKey} glowA={t >= same ? beat(t) : 0}>K</Badge></div></Node>
      <Wire x1={WL} x2={WR} y={330}/><Wire x1={WL} x2={WR} y={410}/>
      <Packet x1={WL + 20} x2={WR - 20} y={330} p={P(t, swap, 1.2)} c={TEAL} fade={1 - P(t, every - 0.6, 0.3)} mono label="public value from x"/>
      <Packet x1={WR - 20} x2={WL + 20} y={410} p={P(t, swap + 0.15, 1.2)} c={A} fade={1 - P(t, every - 0.6, 0.3)} mono below label="public value from y"/>
      <div style={{position: 'absolute', left: 700, top: 196, width: 520, textAlign: 'center', whiteSpace: 'nowrap', fontFamily: SANS, fontSize: 28, fontWeight: 800, color: A, opacity: P(t, k('never'), 0.4) * (1 - P(t, every - 0.5, 0.4))}}>K never crossed the wire</div>
      <div style={{opacity: G1}}>
        <Card x={140} y={540} w={1640} h={330} p={1} glow={A}>
          <div style={{padding: '22px 34px'}}><div style={{display: 'flex', alignItems: 'center', gap: 16}}><div style={{fontFamily: MONO, fontSize: 60, fontWeight: 800, color: A}}>{Math.round(6 * P(t, six, 0.8))}</div><Label>SESSION KEYS · RFC 4253 §7.2 · HASH(K ‖ H ‖ "A"…"F" ‖ session_id)</Label></div>
            {['laptop → server', 'server → laptop'].map((dir, r) => <div key={r} style={{display: 'flex', alignItems: 'center', gap: 22, marginTop: 18}}>
              <div style={{width: 300, fontFamily: SANS, fontSize: 30, fontWeight: 800, color: r ? A : TEAL}}>{dir}</div>
              {cols.map(([n, at], i) => <div key={i} style={{width: 390, height: 74, borderRadius: 14, border: `2px solid ${GOLD}`, background: `${GOLD}10`, display: 'flex', alignItems: 'center', gap: 12, paddingLeft: 20, fontFamily: SANS, fontSize: 30, fontWeight: 800, color: GOLD, opacity: Math.min(1, pop(t, at + r * 0.12)), transform: `scale(${0.85 + 0.15 * Math.min(1, pop(t, at + r * 0.12))})`}}><IconKey size={32} color={GOLD}/>{n}</div>)}
            </div>)}
          </div></Card></div>
      <div style={{opacity: G2}}>
        <Card x={140} y={540} w={1640} h={330} p={1} glow={GOLD}>
          <div style={{padding: '26px 36px'}}><Label>EXCHANGE HASH · RFC 4253 §8</Label>
            <div style={{fontFamily: MONO, fontSize: 36, color: INK, marginTop: 16}}>H = hash(V_C ‖ V_S ‖ I_C ‖ I_S ‖ K_S ‖ e ‖ f ‖ K)</div>
            <div style={{display: 'flex', alignItems: 'center', gap: 16, marginTop: 20, fontFamily: SANS, fontSize: 36, fontWeight: 800, color: A, opacity: P(t, k('identifier.', 1), 0.4)}}><IconHash size={40} color={A}/>first H = the session identifier</div>
            <div style={{display: 'flex', alignItems: 'center', gap: 16, marginTop: 16, fontFamily: SANS, fontSize: 32, fontWeight: 800, color: GOLD, opacity: P(t, sg, 0.4)}}><IconSignature size={38} color={GOLD}/>server signs H with its host key{t >= kn && <span style={{color: OK, marginLeft: 14, opacity: P(t, kn, 0.4)}}>→ laptop: real staging box ✓</span>}</div></div></Card></div>
      <div style={{opacity: G3}}>
        <Tunnel t={t} x1={WL + 10} x2={WR - 10} y={370} p={P(t, every - 0.2, 1.0)}/>
        <Card x={140} y={560} w={1640} h={200} p={1} glow={A}><div style={{display: 'flex', alignItems: 'center', gap: 28, height: '100%', paddingLeft: 44}}><IconShieldCheck size={76} color={A}/>
          <div><div style={{fontFamily: SANS, fontSize: 46, fontWeight: 800, color: INK}}>from here on, <span style={{color: A}}>every byte is encrypted</span></div>
            <div style={{fontFamily: SANS, fontSize: 32, color: SUB, marginTop: 8, opacity: P(t, k('user'), 0.4)}}>even her user name: login happens inside the tunnel</div></div></div></Card></div>
    </div>
    <div style={{position: 'absolute', left: 0, right: 0, top: 440, display: 'flex', justifyContent: 'center', gap: 40, opacity: P(t, ask - 0.1, 0.4)}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 14, padding: '18px 40px', borderRadius: 50, background: CARD, boxShadow: SHADOW, border: `2px solid ${t >= lk ? A : LINE}`, fontFamily: SANS, fontSize: 48, fontWeight: 800, color: t >= lk ? A : INK, transform: `scale(${1 + 0.12 * Math.exp(-Math.max(0, t - lk) / 0.3) * (t >= lk ? 1 : 0)})`}}><IconThumbUp size={56} color={t >= lk ? A : INK}/>Like</div>
      <div style={{display: 'flex', alignItems: 'center', gap: 14, padding: '18px 40px', borderRadius: 50, background: t >= sb ? '#FF0033' : CARD, border: `2px solid ${t >= sb ? '#FF0033' : LINE}`, boxShadow: SHADOW, fontFamily: SANS, fontSize: 48, fontWeight: 800, color: t >= sb ? '#fff' : INK, transform: `scale(${1 + 0.12 * Math.exp(-Math.max(0, t - sb) / 0.3) * (t >= sb ? 1 : 0)})`}}>Subscribe<IconBell size={50} color={t >= sb ? '#fff' : INK}/></div></div>
  </AbsoluteFill>;
};
const NotHide: React.FC<{t: number}> = ({t}) => {
  const sc = S('nothide'); const out = outOf(t, 'nothide'); const k = (w: string, n = 0) => cue('nothide', w, n);
  const trap = k('trap.'); const A1 = P(t, sc.start, 0.4) * (1 - P(t, trap - 0.4, 0.4)); const A2 = P(t, trap - 0.1, 0.4);
  const osh = k('OpenSSH'); const items: [string, string, number][] = [['IP addresses', '203.0.113.24 → 198.51.100.7', k('IP')], ['port', '22', k('port')], ['version banner', 'SSH-2.0-OpenSSH_…', k('banner')], ['packets', 'size + timing', k('size')]];
  // packet timing graph: irregular typing rhythm vs fixed 20 ms ticks
  const gx = 1120, gy = 560, gw = 620, gh = 200;
  const raw: [number, number][] = [0, .15, .2, .48, .52, .6, .9, .95].map((u, i) => [gx + u * gw, gy + gh - [60, 140, 90, 170, 70, 120, 160, 80][i]]);
  const tick: [number, number][] = Array.from({length: 9}).map((_, i) => [gx + i * gw / 8, gy + gh - 110] as [number, number]);
  const path = (pts: [number, number][]) => 'M' + pts.map(q => q.join(' ')).join(' L');
  const len = (pts: [number, number][]) => pts.slice(1).reduce((s, q, i) => s + Math.hypot(q[0] - pts[i][0], q[1] - pts[i][1]), 0);
  const dot = (pts: [number, number][], p: number) => { let need = p * len(pts); for (let i = 1; i < pts.length; i++) { const s = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); if (need <= s) { const f = need / s; return [pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * f, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * f]; } need -= s; } return pts[pts.length - 1]; };
  const p1 = P(t, k('timing'), 1.6), p2 = P(t, k('fixed'), 1.6); const L1 = len(raw), L2 = len(tick); const d1 = dot(raw, p1), d2 = dot(tick, p2);
  return <AbsoluteFill style={{opacity: out}}>
    <div style={{opacity: A1}}>
      <Node x={LX} y={180} kind="laptop" p={1} h={200} sub="203.0.113.24"/>
      <Node x={SX} y={180} kind="server" p={1} h={200} sub="198.51.100.7 : 22"/>
      <Tunnel t={t} x1={WL + 10} x2={WR - 10} y={280} p={1}/>
      <div style={{position: 'absolute', left: 860, top: 330, width: 200, display: 'flex', flexDirection: 'column', alignItems: 'center', ...rise(pop(t, sc.start + 0.2), 20)}}>
        <IconWifi size={56} color={RED}/><div style={{fontFamily: SANS, fontSize: 24, fontWeight: 800, color: RED}}>cafe Wi-Fi watcher</div></div>
      <Card x={140} y={470} w={920} h={420} p={P(t, k('Her'), 0.4)} glow={RED}>
        <div style={{padding: '22px 32px'}}><Label c={RED}>STILL VISIBLE ON THE WIRE</Label>
          {items.map(([h, v, at], i) => <div key={i} style={{display: 'flex', alignItems: 'center', gap: 18, marginTop: 20, ...rise(pop(t, at), 16)}}>
            <div style={{width: 46, height: 46, borderRadius: 12, background: RED, display: 'flex', alignItems: 'center', justifyContent: 'center'}}><IconEye size={30} color="#fff"/></div>
            <div style={{width: 280, fontFamily: SANS, fontSize: 32, fontWeight: 800, color: INK}}>{h}</div><div style={{fontFamily: MONO, fontSize: 28, color: SUB}}>{v}</div></div>)}
          <div style={{marginTop: 22, height: 10, borderRadius: 5, background: CARD2}}><div style={{width: `${25 * items.filter(x => t >= x[2]).length}%`, height: 10, borderRadius: 5, background: RED}}/></div></div></Card>
      <Card x={1100} y={470} w={680} h={420} p={P(t, k('size') - 0.2, 0.4)} glow={t >= osh ? OK : A}>
        <div style={{padding: '22px 30px'}}><Label c={t >= osh ? OK : A}>{t >= osh ? 'OBSCUREKEYSTROKETIMING · 20 MS' : 'PACKET TIMING = TYPING RHYTHM'}</Label></div></Card>
      <svg width={1920} height={1080} style={{position: 'absolute', left: 0, top: 0, opacity: P(t, k('size') - 0.2, 0.4)}}>
        <path d={path(raw)} stroke={A} strokeWidth={6} fill="none" strokeDasharray={L1} strokeDashoffset={L1 * (1 - p1)} strokeLinejoin="round" opacity={1 - 0.65 * P(t, k('fixed'), 0.5)}/>
        {p1 > 0 && p1 < 1 && <circle cx={d1[0]} cy={d1[1]} r={12} fill={A} style={{filter: `drop-shadow(0 0 8px ${A})`}}/>}
        <path d={path(tick)} stroke={OK} strokeWidth={6} fill="none" strokeDasharray={L2} strokeDashoffset={L2 * (1 - p2)}/>
        {tick.map((q, i) => <circle key={i} cx={q[0]} cy={q[1]} r={9 * Math.min(1, pop(t, k('fixed') + i * 0.18))} fill={i % 3 === 2 ? CARD : OK} stroke={OK} strokeWidth={3}/>)}
        {p2 > 0 && p2 < 1 && <circle cx={d2[0]} cy={d2[1]} r={12} fill={OK} style={{filter: `drop-shadow(0 0 8px ${OK})`}}/>}
        <line x1={gx} y1={gy + gh + 10} x2={gx + gw} y2={gy + gh + 10} stroke={LINE} strokeWidth={3}/></svg>
      <div style={{position: 'absolute', left: 1130, top: 800, width: 620, fontFamily: SANS, fontSize: 26, fontWeight: 700, color: SUB, opacity: P(t, k('fake'), 0.4)}}>fixed intervals + fake packets (hollow dots)</div>
      <Chip x={1100} y={910} p={pop(t, k('never'))} c={RED} size={26}>traffic patterns are never fully hidden</Chip>
    </div>
    <div style={{opacity: A2}}>
      <Term t={t} x={140} y={180} w={1640} p={1} title="mira@cafe-laptop — first connection" fs={27} glow={t >= k('Check') ? OK : RED} lines={[
        {t: 'ssh mira@staging.shoplane.dev', at: trap - 0.1, cmd: true},
        {t: "The authenticity of host 'staging.shoplane.dev (198.51.100.7)' can't be established.", at: k('shows'), c: TINK},
        {t: 'ED25519 key fingerprint is SHA256:Qm4vT1…8Xc.', at: k('fingerprint') - 0.1, c: TGOLD, band: k('fingerprint') + 0.3, bandC: TGOLD},
        {t: 'Are you sure you want to continue connecting (yes/no/[fingerprint])? yes', at: k('asks'), c: TINK},
        {t: "Warning: Permanently added 'staging.shoplane.dev' (ED25519) to the list of known hosts.", at: k('known_hosts'), c: TOK, band: k('remembers'), bandC: TOK}]}/>
      <Card x={140} y={580} w={800} h={230} p={pop(t, k('yes', 1))} glow={RED} style={{border: `3px dashed ${RED}`}}>
        <div style={{display: 'flex', alignItems: 'center', gap: 24, height: '100%', paddingLeft: 36}}><IconMask size={70} color={RED}/>
          <div><div style={{fontFamily: SANS, fontSize: 38, fontWeight: 800, color: INK}}>"yes" to a fake server</div><div style={{fontFamily: SANS, fontSize: 30, color: RED, marginTop: 8, fontWeight: 700, opacity: P(t, k('encryption'), 0.4)}}>encryption can't save her</div></div></div></Card>
      <Card x={980} y={580} w={800} h={230} p={pop(t, k('Check'))} glow={OK}>
        <div style={{display: 'flex', alignItems: 'center', gap: 24, height: '100%', paddingLeft: 36}}><IconFingerprint size={70} color={OK}/>
          <div><div style={{fontFamily: SANS, fontSize: 38, fontWeight: 800, color: INK}}>check it once</div><div style={{fontFamily: MONO, fontSize: 28, color: OK, marginTop: 8, fontWeight: 700, opacity: P(t, k('known_hosts'), 0.4)}}>~/.ssh/known_hosts remembers</div></div></div></Card>
    </div>
  </AbsoluteFill>;
};
const Agent: React.FC<{t: number}> = ({t}) => {
  const sc = S('agent'); const out = outOf(t, 'agent'); const k = (w: string, n = 0) => cue('agent', w, n);
  const ag = k('ssh-agent'); const add = k('ssh-add'); const pp = k('passphrase,', 1); const sg = k('signs'); const tt = k('-t'); const dr = k('drops'); const fw = k('Agent', 2); const ask = k('ask'); const sigs = k('signatures.'); const root = k('root'); const use = k('use'); const fwd = k('forward');
  const A1 = P(t, sc.start, 0.4) * (1 - P(t, fw - 0.4, 0.4)); const A2 = P(t, fw - 0.1, 0.4);
  const inAgent = P(t, pp + 0.4, 0.6) * (1 - P(t, k('hour.') , 0.5)); const clock = interpolate(t, [dr - 0.3, dr + 1.4], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return <AbsoluteFill style={{opacity: out}}>
    <div style={{opacity: A1}}>
      <Card x={140} y={180} w={820} h={600} p={1} glow={TEAL}>
        <div style={{padding: '24px 32px'}}>
          <div style={{display: 'flex', alignItems: 'center', gap: 16}}><IconDeviceLaptop size={46} color={TEAL}/><div style={{fontFamily: SANS, fontSize: 34, fontWeight: 800, color: INK}}>Mira's laptop</div></div>
          <div style={{marginTop: 26, height: 110, borderRadius: 16, border: `2px solid ${GOLD}`, background: `${GOLD}0F`, display: 'flex', alignItems: 'center', gap: 16, paddingLeft: 24}}>
            <IconLock size={44} color={GOLD}/><div><div style={{fontFamily: MONO, fontSize: 30, fontWeight: 800, color: INK}}>~/.ssh/id_ed25519</div><div style={{fontFamily: SANS, fontSize: 24, color: SUB}}>on disk, locked by the passphrase</div></div></div>
          <div style={{marginTop: 28, height: 290, borderRadius: 16, border: `3px solid ${t >= ag ? A : LINE}`, background: CARD2, position: 'relative', opacity: P(t, ag - 0.2, 0.4)}}>
            <div style={{position: 'absolute', left: 24, top: 18}}><Label c={A}>SSH-AGENT · IN MEMORY</Label></div>
            <div style={{position: 'absolute', left: 24, top: 80, height: 90, width: 450, borderRadius: 14, background: CARD, border: `2px solid ${GOLD}`, display: 'flex', alignItems: 'center', gap: 14, paddingLeft: 20, opacity: inAgent, transform: `translateY(${(1 - Math.min(1, inAgent * 2)) * -60}px)`, boxShadow: `0 0 ${10 + 20 * beat(t)}px ${GOLD}55`}}>
              <IconLockOpen size={40} color={GOLD}/><div style={{fontFamily: SANS, fontSize: 28, fontWeight: 800, color: GOLD}}>unlocked key</div></div>
            <div style={{position: 'absolute', left: 24, top: 194, fontFamily: SANS, fontSize: 28, fontWeight: 800, color: OK, opacity: P(t, sg, 0.4) * (1 - P(t, k('hour.'), 0.4)), display: 'flex', alignItems: 'center', gap: 10}}><IconSignature size={34} color={OK}/>signs each login for her</div>
            <svg width={160} height={160} style={{position: 'absolute', right: 24, top: 60, opacity: P(t, tt, 0.4)}}>
              <circle cx={80} cy={80} r={64} stroke={LINE} strokeWidth={12} fill="none"/>
              <circle cx={80} cy={80} r={64} stroke={clock >= 1 ? RED : A} strokeWidth={12} fill="none" strokeDasharray={402} strokeDashoffset={402 * (1 - clock)} transform="rotate(-90 80 80)" strokeLinecap="round"/>
              <text x={80} y={92} textAnchor="middle" fontFamily="Inter" fontWeight={800} fontSize={34} fill={INK}>{clock >= 1 ? '0:00' : `${Math.max(0, 60 - Math.round(60 * clock))}m`}</text></svg>
          </div></div></Card>
      <Term t={t} x={1000} y={180} w={780} p={P(t, ag - 0.4, 0.4)} title="zsh" fs={23} glow={A} lines={[
        {t: 'eval "$(ssh-agent -s)"', at: ag, cmd: true},
        {t: 'ssh-add ~/.ssh/id_ed25519', at: add, cmd: true},
        {t: 'Enter passphrase for /home/mira/.ssh/id_ed25519:', at: k('types'), c: TINK},
        {t: 'Identity added: ~/.ssh/id_ed25519', at: pp + 0.4, c: TOK},
        {t: 'ssh-add -t 1h ~/.ssh/id_ed25519', at: k('Add'), cmd: true, band: tt + 0.3, bandC: TGOLD},
        {t: '# lifetime: key leaves the agent after 1 h', at: dr, c: TGOLD}]}/>
      <Chip x={1000} y={200} p={pop(t, k('Typing')) * (1 - P(t, ag - 0.6, 0.3))} c={RED} size={28}>typing the passphrase every time gets old</Chip>
      <Chip x={1000} y={600} p={pop(t, k('once,'))} c={TEAL} size={28}>passphrase typed once</Chip>
      <Chip x={1000} y={700} p={pop(t, dr)} c={A} size={28}>-t 1h → key drops out after one hour</Chip>
    </div>
    <div style={{opacity: A2}}>
      <Node x={140} y={190} kind="laptop" p={1} w={460} h={250} sub="ssh-agent running"><Badge p={1} c={GOLD} I={IconKey} glowA={t >= k('leaves,') ? beat(t) : 0}>{t >= k('leaves,') ? 'key never leaves' : 'key in agent'}</Badge></Node>
      <Node x={1320} y={190} kind="server" p={1} w={460} h={250} glow={t >= root ? RED : A} sub="ssh -A mira@staging"><Badge p={P(t, root, 0.4)} c={RED} I={IconSkull}>root user here</Badge></Node>
      <Wire x1={600} x2={1320} y={280}/><Wire x1={600} x2={1320} y={360}/>
      <Packet x1={1300} x2={620} y={280} p={P(t, ask - 0.2, 1.1)} c={A} fade={1 - P(t, root - 0.5, 0.3)} label="sign this for me"/>
      <Packet x1={620} x2={1300} y={360} p={P(t, sigs + 0.2, 1.1)} c={GOLD} fade={1 - P(t, root - 0.5, 0.3)} below label="signature only"/>
      <Packet x1={1300} x2={620} y={280} p={P(t, use - 0.2, 1.2)} c={RED} label="root: sign as mira"/>
      <Chip x={140} y={520} p={pop(t, k('-A,')) * (1 - P(t, k('connected.') - 0.35, 0.3))} c={A} size={32} mono>ssh -A → staging may ask her laptop's agent to sign</Chip>
      <Chip x={140} y={520} p={pop(t, k('connected.'))} c={RED} size={32}><span style={{display: 'flex', alignItems: 'center', gap: 12}}><IconAlertTriangle size={34} color={RED}/>root on that box can use her agent while she's connected</span></Chip>
      <Chip x={140} y={640} p={pop(t, fwd)} c={OK} size={32}>ssh -A only to machines you trust (ForwardAgent default: no)</Chip>
      <Card x={140} y={770} w={1640} h={150} p={P(t, k('itself') - 0.1, 0.4)} glow={GOLD}><div style={{display: 'flex', alignItems: 'center', gap: 22, height: '100%', paddingLeft: 36}}><IconBook size={40} color={SUB}/>
        <div style={{fontFamily: SANS, fontSize: 30, fontWeight: 700, color: INK}}>ssh-agent(1): "passphrases and private keys <span style={{color: GOLD}}>never go over the network</span>"</div></div></Card>
    </div>
  </AbsoluteFill>;
};
const Shine: React.FC<{t: number; at: number; children: string; c: string}> = ({t, at, children, c}) => {
  const s = interpolate(t, [at, at + 0.9], [-30, 130], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return <span style={{backgroundImage: `linear-gradient(100deg, ${c} 0%, ${c} ${s - 18}%, #F8D27A ${s}%, ${c} ${s + 18}%, ${c} 100%)`, WebkitBackgroundClip: 'text', backgroundClip: 'text', color: 'transparent'}}>{children}</span>;
};
const Recap: React.FC<{t: number}> = ({t}) => {
  const sc = S('recap'); const out = outOf(t, 'recap'); const k = (w: string, n = 0) => cue('recap', w, n);
  const rows: [string, string, number][] = [['Private key', 'stays on the laptop, locked by a passphrase', k('private')], ['Public key', 'one line in ~/.ssh/authorized_keys', k('public')], ['Login', 'a signature over this session, checked with the public key', k('Login')], ['Key exchange', '6 session keys · host key proves the server', k('exchange')], ['Still visible', 'IP · port 22 · banner · packet timing', k('IP,')], ['ssh-agent', 'signs for you, never hands out the key', k('ssh-agent')]];
  return <AbsoluteFill style={{opacity: out * P(t, sc.start - 0.2, 0.4)}}>
    <div style={{position: 'absolute', left: 120, top: 180, width: 1680, display: 'grid', gridTemplateColumns: '440px 1180px', fontFamily: SANS, fontSize: 26, fontWeight: 800, color: SUB, letterSpacing: 2, padding: '0 30px', boxSizing: 'border-box'}}><div>PIECE</div><div>WHAT TO REMEMBER</div></div>
    {rows.map((r, i) => { const p = P(t, r[2], 0.5); const hot = t >= r[2] && (i === rows.length - 1 ? true : t < rows[i + 1][2]);
      return <div key={i} style={{position: 'absolute', left: 120, top: 225 + i * 112, width: 1680, height: 96, borderRadius: 16, background: hot ? '#EEF2FF' : CARD, border: `${hot ? 3 : 2}px solid ${hot ? A : LINE}`, boxShadow: hot ? `${SHADOW}, 0 0 ${14 + 22 * beat(t)}px ${A}33` : SHADOW, display: 'grid', gridTemplateColumns: '440px 1150px', alignItems: 'center', padding: '0 30px', boxSizing: 'border-box', ...rise(p, 20)}}>
        <div style={{fontFamily: i === 5 ? MONO : SANS, fontSize: 38, fontWeight: 800}}><Shine t={t} at={r[2] + 0.1} c={i === 0 ? GOLD : i === 4 ? RED : A}>{r[0]}</Shine></div><div style={{fontFamily: SANS, fontSize: 34, fontWeight: 700, color: INK}}>{r[1]}</div></div>; })}
    <div style={{position: 'absolute', left: 0, right: 0, top: 910, display: 'flex', justifyContent: 'center', fontFamily: SANS, fontSize: 50, fontWeight: 900, color: INK, ...rise(P(t, k('without'), 0.5))}}>
      <span style={{position: 'relative'}}>password on the wire<Strike p={P(t, k('handing'), 0.5)} w={540}/></span><span style={{color: OK, marginLeft: 30}}>only proof</span></div>
  </AbsoluteFill>;
};
const Outro: React.FC<{t: number}> = ({t}) => {
  const sc = S('outro'); if (t > EC + 0.4) return null; const out = 1 - P(t, EC - 0.1, 0.4); const k = (w: string, n = 0) => cue('outro', w, n);
  const items: [string, string, number, string, boolean, any][] = [['straight in', 'ssh mira@staging', k('lets'), TEAL, false, IconDeviceLaptop], ['no password sent', 'password', k('No'), RED, true, IconForms], ['only proof', 'signature ✓', k('proof.'), OK, false, IconSignature]];
  return <AbsoluteFill style={{opacity: out * P(t, sc.start - 0.2, 0.4)}}>
    {items.map(([h, s, at, c, st, I], i) => <Card key={i} x={160 + i * 540} y={300} w={500} h={380} p={pop(t, at)} glow={c}>
      <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', height: '100%', gap: 22}}>
        <I size={70} color={c}/><div style={{fontFamily: SANS, fontSize: 44, fontWeight: 900, color: c}}>{h}</div>
        <div style={{position: 'relative', fontFamily: MONO, fontSize: 34, color: INK}}>{s}{st && <Strike p={P(t, at + 0.3, 0.4)} w={s.length * 20.4 + 16}/>}</div></div></Card>)}
  </AbsoluteFill>;
};
const End: React.FC<{t: number}> = ({t}) => {
  if (t < EC - 0.3) return null; const lt = t - EC; const bgIn = P(lt, -0.3, 0.4); const lg = P(lt, 0.05, 0.6), bt = P(lt, 0.35, 0.5);
  const press = lt > 0.9 && lt < 1.15 ? 1 - Math.sin((lt - 0.9) / 0.25 * Math.PI) * 0.08 : 1; const done = lt >= 1.03;
  const rl = lt < 1.1 ? -1 : (lt - 1.1) % 2.5; const ring = rl >= 0 && rl < 0.6 ? Math.sin(rl * 40) * 18 * (1 - rl / 0.6) : 0;
  const breathe = 0.5 + 0.5 * Math.sin(lt * 2.6);
  return <AbsoluteFill style={{opacity: bgIn}}>
    <Bg/>
    <div style={{position: 'absolute', left: 150, top: 230, width: 400, height: 400, borderRadius: 40, background: '#fff', overflow: 'hidden', border: `2px solid ${LINE}`, boxShadow: `${SHADOW}, 0 0 ${30 + 50 * breathe}px ${A}${hx(0.15 + 0.3 * breathe)}`, ...rise(lg, 40)}}>
      <Img src={staticFile('bytecode_logo.png')} style={{width: 490, height: 490, marginLeft: -45, marginTop: -45}}/></div>
    <div style={{position: 'absolute', left: 150, top: 690, width: 400, height: 110, borderRadius: 55, background: done ? '#E5E7EB' : '#FF0033', color: done ? '#374151' : '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 16, fontFamily: SANS, fontSize: 42, fontWeight: 800, opacity: bt, transform: `translateY(${(1 - bt) * 40}px) scale(${press})`}}>
      {done ? 'SUBSCRIBED' : 'SUBSCRIBE'}<div style={{transform: `rotate(${ring}deg)`, transformOrigin: '50% 10%', display: 'flex'}}><IconBell size={46} color={done ? '#374151' : '#fff'} stroke={2.4}/></div></div>
    <div style={{position: 'absolute', left: 820, top: 150, fontFamily: SANS, fontSize: 46, fontWeight: 800, color: INK, ...rise(P(lt, 0.4, 0.5))}}>Watch <span style={{color: A}}>next</span></div>
    {['ssh/end_jwt.png', 'ssh/end_linux.png'].map((src, i) => <div key={i} style={{position: 'absolute', left: 820, top: 240 + i * 400, width: 640, height: 360, borderRadius: 18, overflow: 'hidden', border: `3px solid ${A}`, boxShadow: `${SHADOW}, 0 0 ${16 + 24 * breathe}px ${A}${hx(0.12 + 0.25 * breathe)}`, ...rise(P(lt, 0.6 + i * 0.2, 0.5))}}>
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
export const SshLogin: React.FC = () => {
  const f = useCurrentFrame(); const t = f / 60;
  const fontCss = `@font-face{font-family:Inter;src:url(${staticFile('Inter.ttf')}) format('truetype');font-weight:100 900;}@font-face{font-family:JBM;src:url(${staticFile('uuid/JBMono.ttf')}) format('truetype');font-weight:100 900;}`;
  const on = (id: string) => { const s = S(id); return t >= s.start - 0.4 && t <= s.end + 0.05; };
  return <AbsoluteFill style={{background: BG}}>
    <style>{fontCss}</style><Bg/>
    <Audio src={staticFile('ssh/vo.wav')}/>
    <AbsoluteFill style={{transform: `scale(${1 + 0.012 * beatAmt(t)})`, transformOrigin: '50% 55%'}}>
    {(t < 0.31 || on('hook')) && <Hook t={t}/>}{on('agenda') && <Agenda t={t}/>}{on('myth') && <Myth t={t}/>}{on('keygen') && <Keygen t={t}/>}
    {on('authkeys') && <AuthKeys t={t}/>}{on('challenge') && <Challenge t={t}/>}{on('session') && <Session t={t}/>}{on('nothide') && <NotHide t={t}/>}
    {on('agent') && <Agent t={t}/>}{on('recap') && <Recap t={t}/>}{on('outro') && <Outro t={t}/>}
    </AbsoluteFill>
    <End t={t}/>
    <Pill t={t}/>
    <Caption t={t}/>
  </AbsoluteFill>;
};
export const SSH_FRAMES = Math.round(TOTAL * 60);
