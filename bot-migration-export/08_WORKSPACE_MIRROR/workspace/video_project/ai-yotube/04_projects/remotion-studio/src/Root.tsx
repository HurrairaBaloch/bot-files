import React from "react";
import { Composition } from "remotion";
import { HEIGHT, WIDTH } from "./brand";
import { FPS } from "./lib";
import { videos } from "./videos";
import { AnalogyGallery, ReelUpgradesDemo } from "./videos/reel-upgrades-demo/Video";
import { data as jpegData } from "./videos/jpeg/timeline";
import { StyleDemos, STYLE_DEMOS_DURATION, StyleDemos15, STYLE_DEMOS15_DURATION, StyleDemos15b, STYLE_DEMOS15B_DURATION } from "./videos/style-demos/Video";

export const RemotionRoot: React.FC = () => (
  <>
    {videos.map((v) => (
      <Composition
        key={v.compositionId}
        id={v.compositionId}
        component={v.Component}
        durationInFrames={v.data.durationInFrames}
        fps={FPS}
        width={WIDTH}
        height={HEIGHT}
      />
    ))}
    <Composition
      id="ReelUpgradesDemo"
      component={ReelUpgradesDemo}
      durationInFrames={jpegData.durationInFrames}
      fps={FPS}
      width={WIDTH}
      height={HEIGHT}
    />
    <Composition id="AnalogyGallery" component={AnalogyGallery} durationInFrames={60} fps={FPS} width={WIDTH} height={HEIGHT} />
    <Composition
      id="StyleDemos"
      component={StyleDemos}
      durationInFrames={STYLE_DEMOS_DURATION}
      fps={FPS}
      width={WIDTH}
      height={HEIGHT}
    />
    <Composition
      id="StyleDemos15"
      component={StyleDemos15}
      durationInFrames={STYLE_DEMOS15_DURATION}
      fps={FPS}
      width={WIDTH}
      height={HEIGHT}
    />
    <Composition
      id="StyleDemos15b"
      component={StyleDemos15b}
      durationInFrames={STYLE_DEMOS15B_DURATION}
      fps={FPS}
      width={WIDTH}
      height={HEIGHT}
    />
  </>
);
