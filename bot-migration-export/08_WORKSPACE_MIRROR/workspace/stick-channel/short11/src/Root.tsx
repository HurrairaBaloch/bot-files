import React from "react";
import { Composition, Still } from "remotion";
import { AxeShort } from "./short11/AxeShort";
import { ThumbTall, ThumbWide } from "./short11/Thumbs";
import { DURATION_FRAMES, FPS } from "./short11/sim";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="AxeShort" component={AxeShort} durationInFrames={DURATION_FRAMES} fps={FPS} width={1080} height={1920} />
    <Still id="ThumbTall" component={ThumbTall} width={1080} height={1920} />
    <Still id="ThumbWide" component={ThumbWide} width={1280} height={720} />
  </>
);
