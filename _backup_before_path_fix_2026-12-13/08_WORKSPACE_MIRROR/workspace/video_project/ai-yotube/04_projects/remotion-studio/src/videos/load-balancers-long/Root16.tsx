import React from "react";
import { Composition } from "remotion";
import { FPS } from "../../lib";
import { H, W } from "./Shell16";
import { Thumb } from "./Thumb";
import { data } from "./timeline";
import { LoadBalancersLongVideo } from "./Video";

export const Root16: React.FC = () => (
  <>
    <Composition id="LoadBalancersLong" component={LoadBalancersLongVideo} durationInFrames={data.durationInFrames} fps={FPS} width={W} height={H} />
    <Composition id="LoadBalancersThumb" component={Thumb} durationInFrames={1} fps={FPS} width={1280} height={720} />
  </>
);
