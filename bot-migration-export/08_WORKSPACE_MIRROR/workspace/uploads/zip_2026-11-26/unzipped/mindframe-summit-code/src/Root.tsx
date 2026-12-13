import React from "react";
import { Composition } from "remotion";
import {
  MindFrameSummit,
  MINDFRAME_DURATION_FRAMES,
  MINDFRAME_FPS,
} from "./mindframe/MindFrameSummit";

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="MindFrameSummit"
      component={MindFrameSummit}
      durationInFrames={MINDFRAME_DURATION_FRAMES}
      fps={MINDFRAME_FPS}
      width={1080}
      height={1920}
    />
  );
};
