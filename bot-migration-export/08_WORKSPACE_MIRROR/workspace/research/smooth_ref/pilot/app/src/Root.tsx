import React from 'react';
import {Composition} from 'remotion';
import {Pilot} from './Pilot';
import {PatternsDemo} from './PatternsDemo';
import {ToolkitDemo} from './ToolkitDemo';
import {LinuxFS, LINUXFS_FRAMES} from './linuxfs/LinuxFS';
import {UuidIds, UUID_FRAMES} from './uuid/UuidIds';
import {PortInUse, PORT_FRAMES} from './port/PortInUse';
import {SshLogin, SSH_FRAMES} from './ssh/SshLogin';
export const Root = () => <>
  <Composition id="Pilot" component={Pilot} durationInFrames={1800} fps={60} width={1080} height={1920}/>
  <Composition id="PatternsDemo" component={PatternsDemo} durationInFrames={1200} fps={60} width={1080} height={1920}/>
  <Composition id="ToolkitDemo" component={ToolkitDemo} durationInFrames={880} fps={60} width={1080} height={1920}/>
  <Composition id="LinuxFS" component={LinuxFS} durationInFrames={LINUXFS_FRAMES} fps={60} width={1920} height={1080}/>
  <Composition id="UuidIds" component={UuidIds} durationInFrames={UUID_FRAMES} fps={60} width={1920} height={1080}/>
  <Composition id="PortInUse" component={PortInUse} durationInFrames={PORT_FRAMES} fps={60} width={1920} height={1080}/>
  <Composition id="SshLogin" component={SshLogin} durationInFrames={SSH_FRAMES} fps={60} width={1920} height={1080}/>
</>;
