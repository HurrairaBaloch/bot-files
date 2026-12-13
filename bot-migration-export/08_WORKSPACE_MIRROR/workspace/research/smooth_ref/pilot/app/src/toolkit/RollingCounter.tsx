import React from 'react';
import {Timing, ToolkitTheme, mergeTheme, useLocal, cl, SANS, SAFE} from './common';
export type RollingCounterProps = Timing & {from?: number; to: number; theme?: Partial<ToolkitTheme>; top?: number; fontSize?: number; prefix?: string; suffix?: string; decimals?: number; label?: string;
  /** frames to count; default 50% of duration */ countFrames?: number};
/** Glowing rolling number (ease-out cubic), tabular digits. */
export const RollingCounter: React.FC<RollingCounterProps> = ({startFrame, durationFrames, from = 0, to, theme, top = 560, fontSize = 380, prefix = '', suffix = '', decimals = 0, label, countFrames}) => {
  const {f, visible, out} = useLocal({startFrame, durationFrames}); if (!visible) return null;
  const T = mergeTheme(theme); const p = cl(f, 8, 8 + (countFrames ?? Math.round(durationFrames * 0.5))); const e = 1 - Math.pow(1 - p, 3);
  const v = (from + (to - from) * e).toFixed(decimals);
  return <div style={{position: 'absolute', left: SAFE.x0, width: SAFE.x1 - SAFE.x0, top, textAlign: 'center', fontFamily: SANS, opacity: out}}>
    <div style={{fontWeight: 900, fontSize, lineHeight: 1, color: T.accent, textShadow: `0 0 60px ${T.accent}99`, fontVariantNumeric: 'tabular-nums', whiteSpace: 'nowrap'}}>{prefix}{v}{suffix}</div>
    {label && <div style={{marginTop: 40, fontWeight: 800, fontSize: 56, color: T.ink, opacity: cl(f, 20, 34)}}>{label}</div>}
  </div>;
};
