import React from 'react';
import {AbsoluteFill} from 'remotion';
import {FontFace, SpringWords, DrawGraph, TypingTerminal, DotGridWave, RollingCounter, ShineText, DotSphere3D, SliceZoomTransition, ToolkitTheme} from './toolkit';
const dark: Partial<ToolkitTheme> = {bg: '#0B1B2B', accent: '#14B8A6', accent2: '#38BDF8', muted: '#1E3A4C', card: '#10263A'}; // security navy/teal
const light: Partial<ToolkitTheme> = {bg: '#F3EEFB', ink: '#1E1235', sub: '#6B5A88', accent: '#8B5CF6', accent2: '#16A34A', muted: '#DCD3EE', card: '#FFFFFF'}; // AI purple, light
const Bg: React.FC<{c: string}> = ({c}) => <AbsoluteFill style={{background: c}}/>;
const S = [0, 120, 260, 380, 500, 620, 740]; const D = 134;
export const ToolkitDemo: React.FC = () => <AbsoluteFill style={{fontFamily: 'Inter'}}><FontFace/>
  <SliceZoomTransition startFrame={S[0]} durationFrames={D} type="zoom"><Bg c={light.bg!}/><SpringWords startFrame={S[0]} durationFrames={D} text="HOW GIT WORKS" stacked highlight={[1]} theme={light} top={620} fontSize={180}/></SliceZoomTransition>
  <SliceZoomTransition startFrame={S[1]} durationFrames={D + 6} type="slice"><Bg c={dark.bg!}/><TypingTerminal startFrame={S[1]} durationFrames={D + 6} theme={dark} left={130} width={780} lines={[{text: 'git commit -m "fix login"'}, {text: '[main a1b2c3d] fix login', kind: 'out'}]}/></SliceZoomTransition>
  <SliceZoomTransition startFrame={S[2]} durationFrames={D} type="zoom"><Bg c={light.bg!}/><DrawGraph startFrame={S[2]} durationFrames={D} theme={light} lines={[{points: [[140, 1400], [140, 1160], [140, 920], [140, 680]], label: 'main'}, {points: [[140, 1160], [440, 1040], [740, 920], [740, 800], [140, 680]], label: 'feature'}]}/></SliceZoomTransition>
  <SliceZoomTransition startFrame={S[3]} durationFrames={D} type="slice"><Bg c={dark.bg!}/><DotGridWave startFrame={S[3]} durationFrames={D} theme={dark}/></SliceZoomTransition>
  <SliceZoomTransition startFrame={S[4]} durationFrames={D} type="zoom"><Bg c={dark.bg!}/><RollingCounter startFrame={S[4]} durationFrames={D} to={40} label="hex characters" theme={dark}/></SliceZoomTransition>
  <SliceZoomTransition startFrame={S[5]} durationFrames={D} type="zoom"><Bg c={'#0E0E10'}/><DotSphere3D startFrame={S[5]} durationFrames={D} theme={{accent: '#8B5CF6'}}/></SliceZoomTransition>
  <SliceZoomTransition startFrame={S[6]} durationFrames={D} type="slice"><Bg c={'#1A1206'}/><ShineText startFrame={S[6]} durationFrames={D} text="GIT" keywords={['commit', 'branch', 'merge']} theme={{accent: '#F59E0B'}}/></SliceZoomTransition>
</AbsoluteFill>;
