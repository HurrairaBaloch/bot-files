// Shared motion + look tokens for pattern components. Motion/type identical to pilot.mp4 (Inter, 60fps, ease-out no bounce, 0.09s stagger).
import React from 'react';
import {interpolate, Easing} from 'remotion';
export const ease = Easing.bezier(0.22, 1, 0.36, 1);
export const camEase = Easing.bezier(0.45, 0, 0.2, 1);
export const prog = (t: number, s: number, d = 0.6) => interpolate(t, [s, s + d], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
export const STAGGER = 0.09;
export const SAFE = {x0: 40, x1: 940, y0: 285, y1: 1635}; // content box (4:5 crop + right icon rail)
export type PT = {bg: string; bgGrid: string; card: string; ink: string; sub: string; accent: string; line: string; shadow: string; palette: string[]};
export const rise = (p: number, dy = 40) => ({opacity: p, transform: `translateY(${(1 - p) * dy}px) scale(${0.96 + 0.04 * p})`});
export type IconC = React.ComponentType<{size?: number; color?: string; stroke?: number}>;
// Filled rounded tile with white glyph (Tabler icon set).
export const Tile: React.FC<{I: IconC; c: string; s?: number}> = ({I, c, s = 110}) => (
  <div style={{width: s, height: s, borderRadius: s * 0.26, background: c, display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: `0 8px 20px ${c}55`}}><I size={s * 0.56} color="#fff" stroke={2}/></div>);
export const Heading: React.FC<{t: number; s: number; pre: string; key_: string; T: PT}> = ({t, s, pre, key_, T}) => {
  const p = prog(t, s, 0.6);
  return <div style={{position: 'absolute', left: 0, top: 0, fontSize: 62, fontWeight: 800, color: T.ink, letterSpacing: -1, ...rise(p, 24)}}>{pre} <span style={{color: T.accent}}>{key_}</span></div>;
};
export const card = (T: PT): React.CSSProperties => ({background: T.card, borderRadius: 12, boxShadow: T.shadow});
