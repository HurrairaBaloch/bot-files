import React from 'react';
import {Timing, ToolkitTheme, mergeTheme, useLocal, sp} from './common';
export type DotSphere3DProps = Timing & {theme?: Partial<ToolkitTheme>; radius?: number; centerX?: number; centerY?: number; speed?: number; tilt?: number; nodes?: number; glow?: boolean};
/** Rotating 3D dot sphere (distributed / global topics). Radius<=300 at centre keeps it inside safe box. */
export const DotSphere3D: React.FC<DotSphere3DProps> = ({startFrame, durationFrames, theme, radius = 300, centerX = 490, centerY = 1000, speed = 0.03, tilt = 0.4, nodes = 5, glow = true}) => {
  const {f, fps, visible, out} = useLocal({startFrame, durationFrames}); if (!visible) return null;
  const T = mergeTheme(theme); const R = Math.min(radius, 440); const rot = f * speed; const g = sp(f, fps, 0, 12); const dots = [];
  for (let la = -80; la <= 80; la += 20) for (let lo = 0; lo < 360; lo += 12) {
    const a = la * Math.PI / 180, b = lo * Math.PI / 180 + rot;
    const x = Math.cos(a) * Math.sin(b), y = Math.sin(a), z = Math.cos(a) * Math.cos(b);
    const y2 = y * Math.cos(tilt) - z * Math.sin(tilt), z2 = y * Math.sin(tilt) + z * Math.cos(tilt); const s = (z2 + 1.6) / 2.6;
    dots.push(<div key={la + '_' + lo} style={{position: 'absolute', left: centerX + x * R * g - 5, top: centerY + y2 * R * g - 5, width: 10 * s, height: 10 * s, borderRadius: 6, background: la === 0 ? T.accent : T.ink, opacity: 0.25 + 0.75 * s}}/>);
  }
  const ns = Array.from({length: nodes}, (_, i) => { const b = i * (Math.PI * 2 / nodes) + rot; return [centerX + Math.sin(b) * R * g, centerY, Math.cos(b)]; });
  return <div style={{position: 'absolute', inset: 0, opacity: out}}>
    {glow && <div style={{position: 'absolute', left: centerX - R * 1.2, top: centerY - R * 1.2, width: R * 2.4, height: R * 2.4, borderRadius: '50%', background: `radial-gradient(circle, ${T.accent}59 0%, ${T.accent}00 65%)`}}/>}
    {dots}
    {ns.map((n, i) => <div key={i} style={{position: 'absolute', left: n[0] - 22, top: n[1] - 22, width: 44, height: 44, borderRadius: 22, background: T.accent, boxShadow: `0 0 30px ${T.accent}`, opacity: n[2] > -0.2 ? 1 : 0.3, transform: `scale(${sp(f, fps, 20 + i * 5)})`}}/>)}
  </div>;
};
