import React from 'react';
import {AbsoluteFill, useCurrentFrame, interpolate, staticFile} from 'remotion';
import * as I from '@tabler/icons-react';
import {PT, SAFE, camEase, Stack, CardShuffle, SplitVS, TileGrid, RankLadder, HubOrbit, EndCard} from './patterns';
const FPS = 60, SCENE = 3, GAP = 1500, END = 6 * SCENE;
const T: PT = {bg: '#F6F7FB', bgGrid: 'rgba(40,50,90,0.07)', card: '#FFFFFF', ink: '#141B34', sub: '#5E6787', accent: '#6D4AFF', line: '#8D96B5',
  shadow: '0 10px 30px rgba(20,27,52,0.10), 0 2px 6px rgba(20,27,52,0.06)', palette: ['#3B6CF6', '#F2711C', '#12A594', '#D6336C', '#7C4DFF', '#F59F00']};
const fontFace = `@font-face{font-family:Inter;src:url(${staticFile('Inter.ttf')}) format('truetype');font-weight:100 900;}`;
export const PatternsDemo: React.FC = () => {
  const t = useCurrentFrame() / FPS; const sc = Math.min(5, Math.floor(t / SCENE));
  const p = sc === 0 ? 0 : interpolate(t, [sc * SCENE, sc * SCENE + 1.1], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: camEase});
  const camY = ((sc - 1) + p) * GAP * (sc === 0 ? 0 : 1);
  const lt = (i: number) => t - i * SCENE - (i ? 0.35 : 0);
  const scenes = [
    <Stack t={lt(0)} T={T} title={['Every', 'layer']} activeAt={[9, 9, 2.0, 9, 9]} layers={[
      {label: 'Frontend', sub: 'what users touch', I: I.IconDeviceDesktop}, {label: 'API', sub: 'the front door', I: I.IconApi}, {label: 'Services', sub: 'business logic', I: I.IconServer2},
      {label: 'Cache', sub: 'fast answers', I: I.IconBolt}, {label: 'Database', sub: 'the truth', I: I.IconDatabase}]}/>,
    <CardShuffle t={lt(1)} T={T} title={['Tools', 'one by one']} cards={[{label: 'Git', sub: 'every change, saved', I: I.IconGitBranch}, {label: 'Docker', sub: 'same app, any machine', I: I.IconBrandDocker}, {label: 'Terminal', sub: 'speak to the OS', I: I.IconTerminal2}, {label: 'Browser', sub: 'devtools are gold', I: I.IconWorld}]}/>,
    <SplitVS t={lt(2)} T={T} title={['SQL', 'vs NoSQL']} a={{label: 'SQL', I: I.IconTable}} b={{label: 'NoSQL', I: I.IconBraces}} rows={[['shape', 'Fixed tables', 'Flexible docs'], ['scale', 'Scale up', 'Scale out'], ['best for', 'Money, orders', 'Feeds, logs'], ['query', 'JOINs', 'Key lookups']]}/>,
    <TileGrid t={lt(3)} T={T} title={['One', 'factory']} I={I.IconFileText} HI={I.IconSettings} cols={5} rows={4} hi={[1, 2]} hiAt={1.4} caption="CREATE IN ONE PLACE"/>,
    <RankLadder t={lt(4)} T={T} title={['Easiest', 'to hardest']} unit="%" items={[{label: 'Python', v: 25, I: I.IconBrandPython}, {label: 'JavaScript', v: 45, I: I.IconBrandJavascript}, {label: 'Java', v: 62, I: I.IconCoffee}, {label: 'C++', v: 84, I: I.IconBrandCpp}, {label: 'Rust', v: 93, I: I.IconSettingsBolt}]}/>,
    <HubOrbit t={lt(5)} T={T} title={['Everything', 'talks to it']} hub={{label: 'API Gateway', I: I.IconRoute}} sats={[{label: 'Auth', I: I.IconLock}, {label: 'Users', I: I.IconUsers}, {label: 'Payments', I: I.IconCreditCard}, {label: 'Search', I: I.IconSearch}, {label: 'Email', I: I.IconMail}, {label: 'Files', I: I.IconFolder}]}/>,
  ];
  return <AbsoluteFill style={{background: T.bg, fontFamily: 'Inter'}}><style>{fontFace}</style>
    <AbsoluteFill style={{backgroundImage: `radial-gradient(${T.bgGrid} 2.2px, transparent 2.2px)`, backgroundSize: '44px 44px', backgroundPosition: `0px ${-camY}px`}}/>
    <div style={{position: 'absolute', left: SAFE.x0, top: SAFE.y0 - camY}}>
      {scenes.map((s, i) => Math.abs(i - sc) <= 1 ? <div key={i} style={{position: 'absolute', left: 0, top: i * GAP, width: 900, height: 1350}}>{s}</div> : null)}</div>
    {t >= END && <EndCard T={T} t={t - END}/>}
  </AbsoluteFill>;
};
