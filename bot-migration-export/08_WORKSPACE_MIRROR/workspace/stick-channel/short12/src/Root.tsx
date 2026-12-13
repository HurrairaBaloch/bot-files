import React from "react";
import { Composition, Still } from "remotion";
import { WallShort } from "./short12/WallShort";
import { ThumbTall, ThumbWide } from "./short12/Thumbs";
import { DURATION_FRAMES, FPS } from "./short12/sim";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="WallShort" component={WallShort} durationInFrames={DURATION_FRAMES} fps={FPS} width={1080} height={1920} />
    <Still id="ThumbTall" component={ThumbTall} width={1080} height={1920} />
    <Still id="ThumbWide" component={ThumbWide} width={1280} height={720} />
  </>
);
