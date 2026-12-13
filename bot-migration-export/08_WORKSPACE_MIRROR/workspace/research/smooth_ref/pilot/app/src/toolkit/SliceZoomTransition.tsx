import React from 'react';
import {AbsoluteFill} from 'remotion';
import {Timing, useLocal, cl} from './common';
export type SliceZoomTransitionProps = Timing & {type?: 'zoom' | 'slice'; /** transition-in length in frames */ inFrames?: number; zIndex?: number; children: React.ReactNode};
/** Wraps a scene; children see the normal timeline. Zoom-in (scale+blur) or diagonal slice wipe. Use sparingly. */
export const SliceZoomTransition: React.FC<SliceZoomTransitionProps> = ({startFrame, durationFrames, type = 'zoom', inFrames, zIndex, children}) => {
  const {f, visible} = useLocal({startFrame, durationFrames}); if (!visible) return null;
  let style: React.CSSProperties = {};
  if (type === 'zoom') { const z = cl(f, 0, inFrames ?? 12); style = {transform: `scale(${1.35 - 0.35 * z})`, opacity: cl(f, 0, 5), filter: `blur(${(1 - z) * 10}px)`}; }
  else { const k = cl(f, 0, inFrames ?? 14) * 260; style = {clipPath: `polygon(-60% 0%, ${k - 60}% 0%, ${k - 160}% 100%, -160% 100%)`}; }
  return <AbsoluteFill style={{...style, zIndex}}>{children}</AbsoluteFill>;
};
