import React from "react";
import { Composition, Still } from "remotion";
import { DoorShort } from "./short10/DoorShort";
import { ThumbTall, ThumbWide } from "./short10/Thumbs";
import { DURATION_FRAMES, FPS } from "./short10/sim";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="DoorShort" component={DoorShort} durationInFrames={DURATION_FRAMES} fps={FPS} width={1080} height={1920} />
    <Still id="ThumbTall" component={ThumbTall} width={1080} height={1920} />
    <Still id="ThumbWide" component={ThumbWide} width={1280} height={720} />
  </>
);
