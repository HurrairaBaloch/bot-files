import React from "react";
import { Composition, Still } from "remotion";
import { LanternShort } from "./short09/LanternShort";
import { ThumbTall, ThumbWide } from "./short09/Thumbs";
import { DURATION_FRAMES, FPS } from "./short09/sim";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="LanternShort" component={LanternShort} durationInFrames={DURATION_FRAMES} fps={FPS} width={1080} height={1920} />
    <Still id="ThumbTall" component={ThumbTall} width={1080} height={1920} />
    <Still id="ThumbWide" component={ThumbWide} width={1280} height={720} />
  </>
);
