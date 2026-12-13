import React from "react";
import { Composition, Still } from "remotion";
import { SeedShort } from "./short03/SeedShort";
import { ThumbTall, ThumbWide } from "./short03/Thumbs";
import { DURATION_FRAMES, FPS } from "./short03/sim";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="SeedShort" component={SeedShort} durationInFrames={DURATION_FRAMES} fps={FPS} width={1080} height={1920} />
      <Still id="ThumbTall" component={ThumbTall} width={1080} height={1920} />
      <Still id="ThumbWide" component={ThumbWide} width={1280} height={720} />
    </>
  );
};
