import React from "react";
import { Composition, Still } from "remotion";
import { StairsShort } from "./short04/StairsShort";
import { ThumbTall, ThumbWide } from "./short04/Thumbs";
import { DURATION_FRAMES, FPS } from "./short04/sim";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="StairsShort" component={StairsShort} durationInFrames={DURATION_FRAMES} fps={FPS} width={1080} height={1920} />
      <Still id="ThumbTall" component={ThumbTall} width={1080} height={1920} />
      <Still id="ThumbWide" component={ThumbWide} width={1280} height={720} />
    </>
  );
};
