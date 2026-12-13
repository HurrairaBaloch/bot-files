import React from "react";
import { Composition, Still } from "remotion";
import { MendShort } from "./short06/MendShort";
import { ThumbTall, ThumbWide } from "./short06/Thumbs";
import { DURATION_FRAMES, FPS } from "./short06/sim";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="MendShort" component={MendShort} durationInFrames={DURATION_FRAMES} fps={FPS} width={1080} height={1920} />
      <Still id="ThumbTall" component={ThumbTall} width={1080} height={1920} />
      <Still id="ThumbWide" component={ThumbWide} width={1280} height={720} />
    </>
  );
};
