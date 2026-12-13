import React from "react";
import { Composition, Still } from "remotion";
import { WindShort } from "./short08/WindShort";
import { ThumbTall, ThumbWide } from "./short08/Thumbs";
import { DURATION_FRAMES, FPS } from "./short08/sim";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="WindShort" component={WindShort} durationInFrames={DURATION_FRAMES} fps={FPS} width={1080} height={1920} />
    <Still id="ThumbTall" component={ThumbTall} width={1080} height={1920} />
    <Still id="ThumbWide" component={ThumbWide} width={1280} height={720} />
  </>
);
