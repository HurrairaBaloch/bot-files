import React from "react";
import { Composition } from "remotion";
import { FPS } from "../../lib";
import { H, W } from "./Shell16";
import { Thumb } from "./Thumb";
import { data } from "./timeline";
import { ConsistentHashingLongVideo } from "./Video";

export const Root16: React.FC = () => (
  <>
    <Composition id="ConsistentHashingLong" component={ConsistentHashingLongVideo} durationInFrames={data.durationInFrames} fps={FPS} width={W} height={H} />
    <Composition id="ConsistentHashingThumb" component={Thumb} durationInFrames={1} fps={FPS} width={1280} height={720} />
  </>
);
