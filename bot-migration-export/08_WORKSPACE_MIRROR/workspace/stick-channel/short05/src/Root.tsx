import React from "react";
import { Composition, Still } from "remotion";
import { LoadShort } from "./short05/LoadShort";
import { ThumbTall, ThumbWide } from "./short05/Thumbs";
import { DURATION_FRAMES, FPS } from "./short05/sim";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="LoadShort" component={LoadShort} durationInFrames={DURATION_FRAMES} fps={FPS} width={1080} height={1920} />
      <Still id="ThumbTall" component={ThumbTall} width={1080} height={1920} />
      <Still id="ThumbWide" component={ThumbWide} width={1280} height={720} />
    </>
  );
};
