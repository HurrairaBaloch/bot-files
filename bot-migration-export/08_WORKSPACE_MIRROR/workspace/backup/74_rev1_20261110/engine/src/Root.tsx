import React from 'react';
import {Composition} from 'remotion';
import {Pilot} from './Pilot';
import {Reel, Spec, END_CARD} from './Reel';
import {Cover} from './Cover';
import {PatternReel} from './Patterns';
import {Beats, END74} from './Beats';
export const Root = () => (<>
  <Composition id="Pilot" component={Pilot} durationInFrames={1800} fps={60} width={1080} height={1920}/>
  <Composition id="Reel" component={Reel as any} durationInFrames={2700} fps={60} width={1080} height={1920} defaultProps={{} as any}
    calculateMetadata={({props}: any) => ({durationInFrames: Math.ceil((((props as Spec).dur ?? 45) + ((props as Spec).endCard === false ? 0 : END_CARD)) * 60)})}/>
  <Composition id="Cover" component={Cover as any} durationInFrames={1} fps={60} width={1080} height={1920} defaultProps={{} as any}/>
  <Composition id="PatternReel" component={PatternReel as any} durationInFrames={600} fps={60} width={1080} height={1920} defaultProps={{} as any}
    calculateMetadata={({props}: any) => ({durationInFrames: Math.ceil(((props.dur ?? 10)) * 60)})}/>
  <Composition id="Beats" component={Beats as any} durationInFrames={600} fps={60} width={1080} height={1920} defaultProps={{} as any}
    calculateMetadata={({props}: any) => ({durationInFrames: Math.ceil(((props.dur ?? 10) + END74) * 60)})}/>
</>);
