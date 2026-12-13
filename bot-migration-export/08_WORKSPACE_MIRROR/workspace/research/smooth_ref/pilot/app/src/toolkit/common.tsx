// Motion toolkit shared helpers. Logic copied from scratch/mg_test (MG.tsx/common.tsx); easing from ../patterns/common.
import React from 'react';
import {spring, interpolate, useCurrentFrame, useVideoConfig, staticFile} from 'remotion';
import {ease, SAFE} from '../patterns/common';
export {ease, SAFE};
export const SANS = 'Inter, sans-serif';
export const MONO = '"DejaVu Sans Mono", monospace';
export const fontFace = `@font-face{font-family:Inter;src:url(${staticFile('Inter.ttf')}) format('truetype');font-weight:100 900;}`;
export const FontFace: React.FC = () => <style>{fontFace}</style>;
/** Per-topic palette. Every component accepts a partial override. */
export type ToolkitTheme = {bg: string; ink: string; sub: string; accent: string; accent2: string; muted: string; card: string};
export const defaultTheme: ToolkitTheme = {bg: '#0E0E10', ink: '#FFFFFF', sub: '#9AA0AA', accent: '#FF4D1C', accent2: '#22D3EE', muted: '#2C2C33', card: '#18181C'};
export const mergeTheme = (t?: Partial<ToolkitTheme>): ToolkitTheme => ({...defaultTheme, ...(t || {})});
/** Timing props shared by every component (frames, absolute in the parent timeline). */
export type Timing = {startFrame: number; durationFrames: number};
export const cl = (v: number, a: number, b: number, o0 = 0, o1 = 1) => interpolate(v, [a, b], [o0, o1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
export const ce = (v: number, a: number, b: number, o0 = 0, o1 = 1) => interpolate(v, [a, b], [o0, o1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
/** Local frame + fps; returns null-visibility flag outside [start, start+duration). */
export const useLocal = ({startFrame, durationFrames}: Timing) => {
  const f = useCurrentFrame() - startFrame; const {fps} = useVideoConfig();
  return {f, fps, visible: f >= 0 && f < durationFrames, out: ce(f, durationFrames - 12, durationFrames, 1, 0)};
};
export const sp = (f: number, fps: number, d = 0, damping = 9) => spring({frame: f - d, fps, config: {damping, stiffness: 170, mass: 0.7}});
/** ~155 wpm narration ≈ 2.58 words/s. Frames per word at given fps. */
export const framesPerWord = (fps = 60, wpm = 155) => Math.round(fps * 60 / wpm);
export const clampX = (x: number) => Math.max(SAFE.x0, Math.min(SAFE.x1, x));
export const clampY = (y: number) => Math.max(SAFE.y0, Math.min(SAFE.y1, y));
