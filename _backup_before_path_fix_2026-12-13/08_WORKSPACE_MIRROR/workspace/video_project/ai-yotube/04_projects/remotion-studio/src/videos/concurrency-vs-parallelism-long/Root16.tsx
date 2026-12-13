import React from "react";
import { Composition } from "remotion";
import { FPS } from "../../lib";
import { data } from "./timeline";
import { CvpVideo } from "./Video";
export const Root16: React.FC = () => (
  <Composition id="ConcurrencyVsParallelism" component={CvpVideo} durationInFrames={data.durationInFrames} fps={FPS} width={1920} height={1080} />
);
