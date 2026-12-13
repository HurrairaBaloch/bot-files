import React from "react";
import { Composition } from "remotion";
import { FPS } from "../../lib";
import { data } from "./timeline";
import { HowGitWorksLongVideo } from "./Video";

export const Root16: React.FC = () => (
  <>
    <Composition id="HowGitWorksLong" component={HowGitWorksLongVideo} durationInFrames={data.durationInFrames} fps={FPS} width={1920} height={1080} />
  </>
);
