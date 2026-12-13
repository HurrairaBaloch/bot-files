import React from 'react';
import {Timing, ToolkitTheme, mergeTheme, useLocal, sp, cl, ce, MONO} from './common';
export type TermLine = {text: string; kind?: 'cmd' | 'out' | 'code'; color?: string};
export type TypingTerminalProps = Timing & {lines: TermLine[]; theme?: Partial<ToolkitTheme>; title?: string; top?: number; left?: number; width?: number; height?: number; fontSize?: number;
  /** characters per second while typing (default 18 ≈ narration-friendly) */ cps?: number; prompt?: string};
/** Terminal / code window that types line-by-line with a blinking cursor. Default box 820 wide at x130 (inside safe box). 4-8 lines recommended. */
export const TypingTerminal: React.FC<TypingTerminalProps> = ({startFrame, durationFrames, lines, theme, title = '~/app — zsh', top = 640, left = 130, width = 820, height = 560, fontSize = 38, cps = 18, prompt = '$ '}) => {
  const {f, fps, visible, out} = useLocal({startFrame, durationFrames}); if (!visible) return null;
  const T = mergeTheme(theme); const win = sp(f, fps, 0, 10); const fpc = fps / cps;
  let cursorT = 14; const starts = lines.map(l => { const s = cursorT; cursorT += (l.kind === 'out' ? 8 : l.text.length * fpc) + 10; return s; });
  const typingDone = f >= cursorT; const blink = Math.floor(f / 15) % 2 === 0;
  return <div style={{position: 'absolute', left: Math.max(40, left), top, width: Math.min(width, 940 - Math.max(40, left)), height, borderRadius: 28, background: T.card, border: `2px solid ${T.muted}`, boxShadow: `0 0 30px ${T.accent}55`, transform: `scale(${win}) translateY(${(1 - win) * 80}px)`, opacity: out, overflow: 'hidden'}}>
    <div style={{height: 70, background: T.muted, display: 'flex', alignItems: 'center', gap: 16, paddingLeft: 28}}>
      {['#FF5F57', '#FEBC2E', '#28C840'].map(c => <div key={c} style={{width: 24, height: 24, borderRadius: 12, background: c}}/>)}
      <div style={{marginLeft: 40, color: T.sub, fontFamily: MONO, fontSize: 28}}>{title}</div></div>
    <div style={{padding: 36, fontFamily: MONO, fontSize, color: T.ink, lineHeight: 1.6}}>
      {lines.map((l, i) => { const s = starts[i]; if (f < s) return null;
        if (l.kind === 'out') { const o = ce(f, s, s + 10); return <div key={i} style={{opacity: o, color: l.color ?? T.accent2, transform: `translateY(${(1 - o) * 20}px)`}}>{l.text}</div>; }
        const n = Math.floor(cl(f, s, s + l.text.length * fpc, 0, l.text.length)); const typing = n < l.text.length; const isLast = !starts.some((x, j) => j > i && f >= x);
        return <div key={i} style={{color: l.color ?? T.ink, whiteSpace: 'pre'}}>{l.kind !== 'code' && <span style={{color: T.accent2}}>{prompt}</span>}{l.text.slice(0, n)}
          {(typing || (isLast && typingDone)) && <span style={{display: 'inline-block', width: fontSize * 0.58, height: fontSize * 1.15, background: blink || typing ? T.accent : 'transparent', verticalAlign: 'middle', marginLeft: 4}}/>}</div>; })}
    </div></div>;
};
