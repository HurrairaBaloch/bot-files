import React from "react";
import { Composition, Still } from "remotion";
import { RockShort } from "./short02/RockShort";
import { ThumbTall, ThumbWide } from "./short02/Thumbs";
import { DURATION_FRAMES, FPS } from "./short02/sim";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="RockShort" component={RockShort} durationInFrames={DURATION_FRAMES} fps={FPS} width={1080} height={1920} />
      <Still id="ThumbTall" component={ThumbTall} width={1080} height={1920} />
      <Still id="ThumbWide" component={ThumbWide} width={1280} height={720} />
    </>
  );
};
