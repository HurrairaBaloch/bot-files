import React from 'react';
import {Timing, ToolkitTheme, mergeTheme, useLocal, cl, ce} from './common';
export type DotGridWaveProps = Timing & {theme?: Partial<ToolkitTheme>; cols?: number; rows?: number; gap?: number; top?: number; centerX?: number; speed?: number};
/** Ripple wave across a dot grid (data / "every file" moments). Default 13x15 grid fits inside safe box. */
export const DotGridWave: React.FC<DotGridWaveProps> = ({startFrame, durationFrames, theme, cols = 13, rows = 15, gap = 60, top = 560, centerX = 490, speed = 9}) => {
  const {f, fps, visible, out} = useLocal({startFrame, durationFrames}); if (!visible) return null;
  const T = mergeTheme(theme); const x0 = centerX - (cols - 1) * gap / 2; const mc = (cols - 1) / 2, mr = (rows - 1) / 2;
  const amp = cl(f, 10, 40); const t = f / fps; const dots = [];
  for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
    const d = Math.hypot(c - mc, r - mr); const wave = Math.sin(d * 0.9 - t * speed) * amp; const lit = f > 20 + d * 4 && wave > 0.2;
    dots.push(<div key={r * cols + c} style={{position: 'absolute', left: x0 + c * gap - 9, top: top + r * gap - 9 + wave * 14, width: 18, height: 18 * (1 + Math.max(0, wave) * 0.8), borderRadius: 9, background: lit ? T.accent : T.muted, transform: `rotate(${wave * 35}deg)`, boxShadow: lit ? `0 0 14px ${T.accent}` : 'none', opacity: ce(f, d * 1.5, d * 1.5 + 12)}}/>);
  }
  return <div style={{position: 'absolute', inset: 0, opacity: out}}>{dots}</div>;
};
