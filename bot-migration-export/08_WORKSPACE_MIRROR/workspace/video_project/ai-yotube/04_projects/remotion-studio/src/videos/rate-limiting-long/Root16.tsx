import React from "react";
import { Composition } from "remotion";
import { FPS } from "../../lib";
import { data } from "./timeline";
import { RateLimitingLongVideo } from "./Video";

export const Root16: React.FC = () => (
  <>
    <Composition id="RateLimitingLong" component={RateLimitingLongVideo} durationInFrames={data.durationInFrames} fps={FPS} width={1920} height={1080} />
  </>
);
