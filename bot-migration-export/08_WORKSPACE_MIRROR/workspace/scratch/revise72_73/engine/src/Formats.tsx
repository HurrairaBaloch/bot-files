// Format layouts for Shorts redesign 2026-11-07 (F3 terminal-first, F5 guess/quiz).
// Full-bleed concept-as-picture. Banned: centered rounded icon-tile hero from Cover.tsx.
import React from 'react';
import {interpolate, Easing} from 'remotion';

const W = 900; // SAFE width
const MONO = "'JetBrains Mono','DejaVu Sans Mono',monospace";
const SANS = 'Inter, sans-serif';
const ease = Easing.bezier(0.22, 1, 0.36, 1);
const pr = (t: number, s: number, d = 0.5) =>
  interpolate(t, [s, s + d], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});

type Th = {
  bg: string; bgBase?: string; card: string; ink: string; sub: string;
  accent: string; accent2: string; shadow: string; bad: string; kind?: string;
};

export type TermLine = {
  at: number;
  left: string;
  right?: string;
  tone?: 'prompt' | 'amber' | 'green' | 'dim' | 'ink';
};

export type TermFullBlock = {
  type: 'termfull';
  at: number; off?: number; top?: number; height?: number; tr?: 'slice' | 'zoom';
  title?: string;
  prompt?: string;
  cmd: string;
  /** If true, command is fully visible at local t=0 (frame-0 hook). */
  prefill?: boolean;
  cps?: number;
  startAt?: number;
  lines?: TermLine[];
  notes?: {at: number; text: string}[];
  /** When the laptop→server packet diagram starts appearing. */
  diagramAt?: number;
  footerAt?: number;
  footer?: string;
  /** Optional mid-body strike of the password myth (not used as the hook). */
  strikePasswordAt?: number;
};

export type QuizOption = {letter: string; title: string; sub: string; tone: 'a' | 'b'};

export type QuizBlock = {
  type: 'quiz';
  at: number; off?: number; top?: number; height?: number; tr?: 'slice' | 'zoom';
  kicker?: string;
  promptLabel?: string;
  cmd?: string;
  question: string[];
  /** Index of accent word in the last question line (optional). */
  accentWord?: string;
  options: QuizOption[];
  /** Absolute-relative: when to reveal (strike wrong, light correct). */
  revealAt: number;
  /** Which option letter is correct ('A' or 'B'). */
  correct: string;
  holdHint?: string;
  revealHint?: string;
};

const toneColor = (T: Th, tone?: TermLine['tone']) => {
  if (tone === 'prompt' || tone === 'green') return T.accent2;
  if (tone === 'amber') return T.accent;
  if (tone === 'dim') return T.sub;
  return T.ink;
};

/** F3 — full-bleed terminal + optional packet diagram (SSH public-key story). */
export const TermFullView: React.FC<{b: TermFullBlock; T: Th; t: number}> = ({b, T, t}) => {
  const darkTerm = T.kind === 'light' || T.kind === 'tinted' || T.kind === 'gradient'
    ? {bg: '#0C1218', bar: '#141C24', border: '#2A3640', ink: '#E8EEF4', sub: '#8A96A2', prompt: '#58D68D', amber: '#E8C468', blue: '#79C0FF'}
    : {bg: '#0C1218', bar: '#141C24', border: '#1F5E62', ink: T.ink, sub: T.sub, prompt: T.accent2, amber: T.accent, blue: '#79C0FF'};

  const cps = b.cps ?? 16;
  const s0 = b.startAt ?? 0.15;
  const typedN = b.prefill
    ? b.cmd.length
    : Math.floor(Math.max(0, Math.min(b.cmd.length, (t - s0) * cps)));
  const typedDone = b.prefill ? 0 : s0 + b.cmd.length / cps;
  const curOn = Math.floor(t * 2) % 2 === 0;
  const win = b.prefill ? 1 : pr(t, 0, 0.35);
  const diag = b.diagramAt != null ? pr(t, b.diagramAt, 0.55) : 0;
  const foot = b.footerAt != null ? pr(t, b.footerAt, 0.4) : 0;
  const strike = b.strikePasswordAt != null ? pr(t, b.strikePasswordAt, 0.35) : 0;

  // Shrink terminal when diagram comes in so both fit the safe region.
  const termH = diag > 0.05 ? 480 : 880;
  const fs = 29;

  return (
    <div style={{width: W - 8, display: 'flex', flexDirection: 'column', gap: 18, opacity: win, transform: `translateY(${(1 - win) * 24}px)`}}>
      {/* Terminal window — full width, not a 400px card */}
      <div style={{
        borderRadius: 16, background: darkTerm.bg, border: `2px solid ${darkTerm.border}`,
        position: 'relative', boxShadow: `${T.shadow}, 0 0 ${12 + 10 * Math.abs(Math.sin(t * 2.2))}px ${darkTerm.prompt}33`, overflow: 'hidden', height: termH, transition: 'none',
      }}>
        <div style={{height: 56, display: 'flex', alignItems: 'center', gap: 12, padding: '0 22px', background: darkTerm.bar}}>
          {['#FF5F56', '#FFBD2E', '#27C93F'].map(c =>
            <div key={c} style={{width: 16, height: 16, borderRadius: 8, background: c}}/>)}
          <div style={{flex: 1, textAlign: 'center', fontFamily: MONO, fontSize: 22, color: darkTerm.sub, fontWeight: 500}}>
            {b.title ?? 'ada@laptop  —  ssh'}
          </div>
        </div>
        <div style={{padding: '28px 30px', fontFamily: MONO, fontSize: fs, lineHeight: 1.75, color: darkTerm.ink}}>
          {b.prefill && diag < 0.05 && <div style={{fontFamily: SANS, fontSize: 72, fontWeight: 900, color: darkTerm.prompt, lineHeight: 1.15, marginBottom: 28}}>0 passwords sent</div>}
          <div style={{whiteSpace: 'pre', fontSize: b.prefill ? 36 : fs}}>
            <span style={{color: darkTerm.prompt}}>{b.prompt ?? 'ada@laptop:~$ '}</span>
            <span style={{color: darkTerm.ink}}>{b.cmd.slice(0, typedN)}</span>
            {t < typedDone + 0.5 && !b.prefill && (
              <span style={{display: 'inline-block', width: 16, height: 28, background: curOn ? darkTerm.prompt : 'transparent', verticalAlign: 'middle', marginLeft: 2}}/>
            )}
            {b.prefill && (b.lines ?? []).every(ln => t < ln.at) && (
              <span style={{display: 'inline-block', width: 16, height: 28, background: curOn ? darkTerm.prompt : 'transparent', verticalAlign: 'middle', marginLeft: 2}}/>
            )}
          </div>
          {(b.lines ?? []).map((ln, i) => {
            const p = pr(t, ln.at, 0.3);
            if (p <= 0.01) return null;
            const c = toneColor(
              {...T, accent: darkTerm.amber, accent2: darkTerm.prompt, sub: darkTerm.sub, ink: darkTerm.ink} as Th,
              ln.tone,
            );
            return (
              <div key={i} style={{opacity: p, transform: `translateY(${(1 - p) * 12}px)`, color: darkTerm.sub, whiteSpace: 'pre'}}>
                <span style={{color: ln.tone === 'green' || ln.tone === 'prompt' ? darkTerm.prompt : darkTerm.sub}}>{ln.left}</span>
                {ln.right ? <span style={{color: ln.tone === 'amber' ? darkTerm.amber : c}}>{ln.right}</span> : null}
              </div>
            );
          })}
          {(b.notes ?? []).map((n, i) => {
            const p = pr(t, n.at, 0.3);
            return p > 0.01 ? (
              <div key={'n' + i} style={{opacity: p * 0.85, color: darkTerm.sub, fontSize: 24, marginTop: i === 0 ? 18 : 4}}>{n.text}</div>
            ) : null;
          })}
        </div>
        {b.prefill && t < 4 && <div style={{position: 'absolute', left: 30, right: 30, bottom: 32, display: 'flex', flexDirection: 'column', gap: 20}}>
          {['01  SIGN SESSION DATA + SESSION ID', '02  SEND SIGNATURE, NOT PRIVATE KEY', '03  SERVER VERIFIES WITH PUBLIC KEY'].map((x,i) => <div key={x} style={{fontFamily: MONO, fontSize: 30, fontWeight: 700, padding: '22px 16px', borderLeft: `6px solid ${darkTerm.prompt}`, background: '#16252C', color: i === 1 ? darkTerm.amber : darkTerm.ink}}>{x}</div>)}
        </div>}
      </div>

      {/* Packet diagram */}
      {diag > 0.01 && (
        <div style={{opacity: diag, transform: `translateY(${(1 - diag) * 30}px)`}}>
          <div style={{fontFamily: SANS, fontSize: 26, fontWeight: 650, color: T.sub, marginBottom: 14}}>
            What actually crosses the network
          </div>
          <div style={{display: 'flex', alignItems: 'center', gap: 10}}>
            {/* Laptop */}
            <div style={{
              width: 230, height: 210, borderRadius: 16, background: darkTerm.bg,
              border: `2px solid ${darkTerm.prompt}`, padding: '18px 16px', boxSizing: 'border-box',
            }}>
              <div style={{fontFamily: SANS, fontSize: 22, fontWeight: 800, color: darkTerm.prompt, letterSpacing: 1}}>LAPTOP</div>
              <div style={{fontFamily: MONO, fontSize: 22, color: darkTerm.amber, marginTop: 16}}>private key</div>
              <div style={{fontFamily: MONO, fontSize: 22, color: darkTerm.sub}}>stays here</div>
              <div style={{fontFamily: SANS, fontSize: 26, fontWeight: 700, color: darkTerm.ink, marginTop: 22}}>ada</div>
            </div>

            {/* Arrow + labels */}
            <div style={{flex: 1, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 8}}>
              <div style={{fontFamily: MONO, fontSize: 18, fontWeight: 600, color: darkTerm.amber}}>ed25519 signature</div>
              <svg width="140" height="44" viewBox="0 0 140 44">
                <polygon points="0,18 90,18 90,6 140,22 90,38 90,26 0,26" fill={darkTerm.amber}/>
              </svg>
              {strike > 0.01 && (
                <div style={{position: 'relative', fontFamily: MONO, fontSize: 20, color: T.sub, opacity: 0.85}}>
                  password
                  <div style={{
                    position: 'absolute', left: -2, top: '45%', height: 3, borderRadius: 2,
                    background: '#1A1A2E', width: `${strike * 100}%`,
                  }}/>
                </div>
              )}
            </div>

            {/* Server */}
            <div style={{
              width: 230, height: 210, borderRadius: 16, background: darkTerm.bg,
              border: `2px solid ${darkTerm.blue}`, padding: '18px 16px', boxSizing: 'border-box',
            }}>
              <div style={{fontFamily: SANS, fontSize: 22, fontWeight: 800, color: darkTerm.blue, letterSpacing: 1}}>PROD</div>
              <div style={{fontFamily: MONO, fontSize: 20, color: darkTerm.blue, marginTop: 16}}>authorized_keys</div>
              <div style={{fontFamily: MONO, fontSize: 22, color: darkTerm.sub}}>verifies it</div>
              <div style={{fontFamily: SANS, fontSize: 26, fontWeight: 700, color: darkTerm.ink, marginTop: 22}}>shell</div>
            </div>
          </div>
        </div>
      )}

      {foot > 0.01 && b.footer && (
        <div style={{
          textAlign: 'center', fontFamily: SANS, fontSize: 44, fontWeight: 800,
          color: darkTerm.prompt, opacity: foot, transform: `scale(${0.92 + 0.08 * foot})`,
        }}>{b.footer}</div>
      )}
    </div>
  );
};

/** F5 — guess/quiz: equal-weight A/B bars, no reveal on frame 0. */
export const QuizView: React.FC<{b: QuizBlock; T: Th; t: number}> = ({b, T, t}) => {
  const light = T.kind === 'light' || T.kind === 'tinted';
  const kickerC = T.accent;
  const panelBg = light ? '#0F1A14' : '#141820';
  const ink = light ? '#EAF7EE' : T.ink;
  const sub = light ? '#9BB5A4' : T.sub;
  const aBg = '#24305C';
  const aBd = '#82A0E6';
  const bBg = '#1C4030';
  const bBd = '#6ED2A0';
  const revealed = t >= b.revealAt;
  const revP = pr(t, b.revealAt, 0.45);
  const win = pr(t, 0, 0.3);

  const renderQLine = (line: string, i: number) => {
    if (!b.accentWord || !line.includes(b.accentWord)) {
      return <div key={i} style={{fontSize: 42, fontWeight: 800, color: ink, textAlign: 'center', lineHeight: 1.15}}>{line}</div>;
    }
    const parts = line.split(b.accentWord);
    return (
      <div key={i} style={{fontSize: 42, fontWeight: 800, color: ink, textAlign: 'center', lineHeight: 1.15}}>
        {parts[0]}<span style={{color: T.accent2}}>{b.accentWord}</span>{parts[1] ?? ''}
      </div>
    );
  };

  return (
    <div style={{width: W - 8, display: 'flex', flexDirection: 'column', gap: 22, opacity: win, transform: `translateY(${(1 - win) * 20}px)`}}>
      <div style={{textAlign: 'center', fontFamily: SANS, fontSize: 24, fontWeight: 650, color: kickerC, letterSpacing: 2}}>
        {b.kicker ?? 'GUESS  ·  BEFORE IT ANSWERS'}
      </div>
      {b.promptLabel && (
        <div style={{textAlign: 'center', fontFamily: SANS, fontSize: 32, fontWeight: 650, color: sub}}>{b.promptLabel}</div>
      )}
      {b.cmd && (
        <div style={{
          borderRadius: 18, background: panelBg, border: `3px solid ${T.accent}`,
          padding: '28px 32px', fontFamily: MONO, fontSize: 36, fontWeight: 600, color: ink,
          display: 'flex', alignItems: 'center', gap: 8,
        }}>{b.cmd}<span style={{display: 'inline-block', width: 14, height: 32, background: (Math.floor(t * 2) % 2 === 0) ? T.accent : 'transparent'}}/></div>
      )}
      <div style={{display: 'flex', flexDirection: 'column', gap: 6, marginTop: 4}}>
        {b.question.map(renderQLine)}
      </div>

      {b.options.map((opt, i) => {
        const isCorrect = opt.letter.toUpperCase() === b.correct.toUpperCase();
        const toneA = opt.tone === 'a';
        const baseBg = toneA ? aBg : bBg;
        const baseBd = toneA ? aBd : bBd;
        // After reveal: wrong fades + strike; correct lights up
        const wrongFade = revealed && !isCorrect ? 1 - 0.45 * revP : 1;
        const correctGlow = revealed && isCorrect ? revP : 0;
        const strikeW = revealed && !isCorrect ? revP : 0;
        const idlePulse = !revealed ? 0.02 * Math.sin(t * 3 + i * 1.7) : 0;
        return (
          <div key={opt.letter} style={{
            borderRadius: 22, background: baseBg,
            border: `3px solid ${correctGlow > 0.5 ? T.accent2 : baseBd}`,
            padding: '28px 28px', display: 'flex', alignItems: 'center', gap: 22,
            opacity: wrongFade, transform: `scale(${1 + 0.03 * correctGlow + idlePulse})`,
            boxShadow: correctGlow > 0.3 ? `0 0 40px ${T.accent2}66` : 'none',
            position: 'relative', overflow: 'hidden',
          }}>
            <div style={{
              width: 72, height: 72, borderRadius: 36, background: baseBd,
              display: 'flex', alignItems: 'center', justifyContent: 'center',
              fontFamily: SANS, fontSize: 36, fontWeight: 850, color: '#0C1218', flexShrink: 0,
            }}>{opt.letter}</div>
            <div style={{minWidth: 0, flex: 1}}>
              <div style={{fontFamily: SANS, fontSize: 40, fontWeight: 750, color: ink, lineHeight: 1.1}}>{opt.title}</div>
              <div style={{fontFamily: SANS, fontSize: 26, fontWeight: 500, color: sub, marginTop: 8}}>{opt.sub}</div>
            </div>
            {strikeW > 0.01 && (
              <div style={{
                position: 'absolute', left: 24, right: 24, top: '50%', height: 6, borderRadius: 3,
                background: '#1A1A2E', width: undefined, transform: `scaleX(${strikeW})`, transformOrigin: 'left center',
              }}/>
            )}
            {correctGlow > 0.5 && (
              <div style={{
                fontFamily: SANS, fontSize: 28, fontWeight: 800, color: T.accent2,
                background: T.accent2 + '22', borderRadius: 12, padding: '8px 16px',
              }}>YES</div>
            )}
          </div>
        );
      })}

      <div style={{textAlign: 'center', fontFamily: SANS, fontSize: 28, fontWeight: 600, color: sub, marginTop: 6}}>
        {revealed ? (b.revealHint ?? 'One object per line streams.') : (b.holdHint ?? 'Pick one before it answers.')}
      </div>
    </div>
  );
};

export const FORMAT_TYPES = ['termfull', 'quiz'];
