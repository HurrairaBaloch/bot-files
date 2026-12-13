import React from 'react';
import {Timing, ToolkitTheme, mergeTheme, useLocal, sp, cl, SANS, SAFE, framesPerWord} from './common';
export type SpringWordsProps = Timing & {text: string; theme?: Partial<ToolkitTheme>; highlight?: number[]; top?: number; fontSize?: number;
  /** frames between words; default = narration pace (~155 wpm) */ stagger?: number; stacked?: boolean};
/** Staggered spring word pop-in ("HOW GIT WORKS" title). Stacked = one word per line. */
export const SpringWords: React.FC<SpringWordsProps> = ({startFrame, durationFrames, text, theme, highlight = [], top = 600, fontSize = 150, stagger, stacked = false}) => {
  const {f, fps, visible, out} = useLocal({startFrame, durationFrames}); if (!visible) return null;
  const T = mergeTheme(theme); const st = stagger ?? Math.min(9, framesPerWord(fps));
  const words = text.split(' ');
  return <div style={{position: 'absolute', left: SAFE.x0, width: SAFE.x1 - SAFE.x0, top, textAlign: 'center', fontFamily: SANS, fontWeight: 900, fontSize, lineHeight: 1.05, letterSpacing: -fontSize * 0.04, opacity: out}}>
    {words.map((w, i) => { const p = sp(f, fps, i * st, 8);
      return <span key={i} style={{display: stacked ? 'block' : 'inline-block', marginRight: stacked ? 0 : fontSize * 0.2, color: highlight.includes(i) ? T.accent : T.ink,
        transform: `translateY(${(1 - p) * 120}px) scale(${0.5 + 0.5 * p})`, opacity: cl(p, 0, 0.25)}}>{w}</span>; })}
  </div>;
};
