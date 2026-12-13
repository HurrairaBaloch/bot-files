import React from 'react';
import {Timing, ToolkitTheme, mergeTheme, useLocal, sp, ce, MONO} from './common';
type Pt = [number, number];
export type GraphLine = {points: Pt[]; color?: string; delay?: number; nodes?: boolean; label?: string};
export type DrawGraphProps = Timing & {lines: GraphLine[]; theme?: Partial<ToolkitTheme>; strokeWidth?: number; nodeRadius?: number;
  /** frames each line takes to draw; default 60% of duration */ drawFrames?: number};
const len = (a: Pt[]) => { let s = 0; for (let i = 1; i < a.length; i++) s += Math.hypot(a[i][0] - a[i - 1][0], a[i][1] - a[i - 1][1]); return s; };
const at = (a: Pt[], p: number): Pt => { let need = p * len(a); for (let i = 1; i < a.length; i++) { const s = Math.hypot(a[i][0] - a[i - 1][0], a[i][1] - a[i - 1][1]); if (need <= s) { const k = s ? need / s : 0; return [a[i - 1][0] + (a[i][0] - a[i - 1][0]) * k, a[i - 1][1] + (a[i][1] - a[i - 1][1]) * k]; } need -= s; } return a[a.length - 1]; };
/** Self-drawing line/graph with a glowing tracing dot. Points are absolute 1080x1920 coords; keep inside x40-940, y285-1635. */
export const DrawGraph: React.FC<DrawGraphProps> = ({startFrame, durationFrames, lines, theme, strokeWidth = 14, nodeRadius = 30, drawFrames}) => {
  const {f, fps, visible, out} = useLocal({startFrame, durationFrames}); if (!visible) return null;
  const T = mergeTheme(theme); const df = drawFrames ?? Math.round(durationFrames * 0.6);
  return <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0, opacity: out}}>
    {lines.map((l, li) => { const c = l.color ?? (li ? T.accent : T.ink); const d0 = l.delay ?? li * 30; const p = ce(f, d0, d0 + df); const L = len(l.points);
      const dot = at(l.points, p); const path = 'M' + l.points.map(q => q.join(' ')).join(' L');
      return <g key={li}>
        <path d={path} stroke={c} strokeWidth={strokeWidth} fill="none" strokeDasharray={L} strokeDashoffset={L * (1 - p)} strokeLinecap="round" strokeLinejoin="round"/>
        {l.nodes !== false && l.points.map((q, i) => { const tq = len(l.points.slice(0, i + 1)) / (L || 1); const s = sp(f, fps, d0 + tq * df, 9);
          return <circle key={i} cx={q[0]} cy={q[1]} r={nodeRadius * s} fill={T.bg} stroke={c} strokeWidth={10}/>; })}
        {p > 0 && p < 1 && <circle cx={dot[0]} cy={dot[1]} r={18} fill={c} style={{filter: `drop-shadow(0 0 12px ${c})`}}/>}
        {l.label && <text x={l.points[0][0] + 50} y={l.points[0][1] + 14} fontFamily={MONO} fontWeight={700} fontSize={40} fill={c} opacity={ce(f, d0, d0 + 15)}>{l.label}</text>}
      </g>; })}
  </svg>;
};
