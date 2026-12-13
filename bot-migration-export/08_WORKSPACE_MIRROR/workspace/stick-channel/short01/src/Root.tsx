import React from "react";
import { Composition, Still } from "remotion";
import { MindFrameSummit, MINDFRAME_DURATION_FRAMES, MINDFRAME_FPS } from "./mindframe/MindFrameSummit";
import { GapShort } from "./short01/GapShort";
import { ThumbTall, ThumbWide } from "./short01/Thumbs";
import { DURATION_FRAMES, FPS } from "./short01/sim";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="MindFrameSummit" component={MindFrameSummit} durationInFrames={MINDFRAME_DURATION_FRAMES} fps={MINDFRAME_FPS} width={1080} height={1920} />
      <Composition id="GapShort" component={GapShort} durationInFrames={DURATION_FRAMES} fps={FPS} width={1080} height={1920} />
      <Still id="ThumbTall" component={ThumbTall} width={1080} height={1920} />
      <Still id="ThumbWide" component={ThumbWide} width={1280} height={720} />
    </>
  );
};
