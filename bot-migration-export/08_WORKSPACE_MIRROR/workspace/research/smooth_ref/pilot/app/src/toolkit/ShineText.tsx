import React from 'react';
import {Timing, ToolkitTheme, mergeTheme, useLocal, sp, cl, SANS, SAFE} from './common';
export type ShineTextProps = Timing & {text: string; keywords?: string[]; theme?: Partial<ToolkitTheme>; top?: number; fontSize?: number; stagger?: number};
const metalGrad = 'linear-gradient(180deg,#ffffff 0%,#c9ccd3 38%,#6b6f78 52%,#e9ebef 70%,#9aa0aa 100%)';
/** Metallic text with a sweeping shine, plus optional spring-in recap keywords below. */
export const ShineText: React.FC<ShineTextProps> = ({startFrame, durationFrames, text, keywords = [], theme, top = 620, fontSize = 260, stagger = 7}) => {
  const {f, fps, visible, out} = useLocal({startFrame, durationFrames}); if (!visible) return null;
  const T = mergeTheme(theme); const s = sp(f, fps, 0, 7); const shine = cl(f, 10, 80, -100, 200);
  return <div style={{position: 'absolute', left: SAFE.x0, width: SAFE.x1 - SAFE.x0, top, textAlign: 'center', fontFamily: SANS, fontWeight: 900, opacity: out}}>
    <div style={{fontSize, lineHeight: 1.1, letterSpacing: -fontSize * 0.035, color: 'transparent', WebkitBackgroundClip: 'text', backgroundClip: 'text', filter: `drop-shadow(0 0 18px ${T.accent}88)`,
      backgroundImage: `linear-gradient(110deg, transparent ${shine - 20}%, rgba(255,255,255,0.9) ${shine}%, transparent ${shine + 20}%), ${metalGrad}`, transform: `scale(${s})`}}>{text}</div>
    {keywords.map((w, i) => { const p = sp(f, fps, 18 + i * stagger); return <div key={w} style={{fontSize: 80, marginTop: 20, color: i % 2 ? T.accent : T.ink, transform: `translateY(${(1 - p) * 80}px) scale(${p})`}}>{w}</div>; })}
  </div>;
};
