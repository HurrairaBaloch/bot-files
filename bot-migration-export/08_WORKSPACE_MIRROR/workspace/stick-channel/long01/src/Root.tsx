import React from "react";
import { Composition } from "remotion";
import { Long } from "./Long";
import timeline from "../timeline.json";
import captions from "../captions.json";
import type { TimelineSpec, CapPhrase } from "./types";

const tl = timeline as unknown as TimelineSpec;
export const Root: React.FC = () => (
  <Composition
    id="Long"
    component={Long}
    width={tl.width || 1920}
    height={tl.height || 1080}
    fps={tl.fps || 30}
    durationInFrames={Math.max(30, Math.round(tl.duration * (tl.fps || 30)))}
    defaultProps={{ timeline: tl, captions: captions as unknown as CapPhrase[] }}
    calculateMetadata={({ props }) => ({
      durationInFrames: Math.max(30, Math.round(props.timeline.duration * props.timeline.fps)),
      fps: props.timeline.fps, width: props.timeline.width, height: props.timeline.height,
    })}
  />
);
