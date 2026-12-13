import React from "react";
import { Composition, Still } from "remotion";
import { FearShort } from "./short13/FearShort";
import { ThumbTall, ThumbWide } from "./short13/Thumbs";
import { DURATION_FRAMES, FPS } from "./short13/sim";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="FearShort" component={FearShort} durationInFrames={DURATION_FRAMES} fps={FPS} width={1080} height={1920} />
    <Still id="ThumbTall" component={ThumbTall} width={1080} height={1920} />
    <Still id="ThumbWide" component={ThumbWide} width={1280} height={720} />
  </>
);
