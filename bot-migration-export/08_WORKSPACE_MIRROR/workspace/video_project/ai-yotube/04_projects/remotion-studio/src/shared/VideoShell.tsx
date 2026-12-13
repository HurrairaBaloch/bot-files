import React from "react";
import { AbsoluteFill, Audio, Sequence, staticFile } from "remotion";
import { applyTheme, brand } from "../brand";
import { FontsGate } from "../fonts";
import { VideoData } from "../lib";
import { Background, Captions, SceneFade, TopBar } from "../ui";

export type SfxName = "tick" | "pop" | "whoosh" | "buzz" | "chime" | "click";
export type Cue = { f: number; s: SfxName; v?: number };

const OVERLAP = 8;

/** One scene (or a run of scenes: id..to) as a Sequence with fade in/out. Overlaps the next scene by 8 frames. */
export const SceneSeq: React.FC<{ data: VideoData; id: string; to?: string; children: React.ReactNode }> = ({ data, id, to, children }) => {
  const find = (x: string) => {
    const s = data.scenes.find((y) => y.id === x);
    if (!s) throw new Error(`scene "${x}" missing in ${data.id}`);
    return s;
  };
  const s = find(id);
  const end = to ? find(to).endFrame : s.endFrame;
  const len = end - s.startFrame + (end >= data.durationInFrames ? 0 : OVERLAP);
  return (
    <Sequence from={s.startFrame} durationInFrames={len}>
      <SceneFade duration={len}>{children}</SceneFade>
    </Sequence>
  );
};

/**
 * Everything every video shares: theme, fonts, background, top bar, captions, voice-over, music bed, SFX.
 * A video only supplies its scenes (children) and optional extra sound cues.
 */
export const VideoShell: React.FC<{ data: VideoData; theme?: string; cues?: Cue[]; whoosh?: boolean; children: React.ReactNode }> = ({
  data, theme, cues = [], whoosh = true, children,
}) => {
  applyTheme(theme ?? data.theme);
  const all: Cue[] = [
    ...(whoosh ? data.scenes.slice(1).map((s) => ({ f: s.startFrame - 2, s: "whoosh" as const, v: 0.22 })) : []),
    ...cues,
  ];
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: brand.color.bg }}>
        <Background />
        {children}
        <TopBar data={data} />
        <Captions data={data} />

        <Audio src={staticFile(`audio/${data.id}-vo.mp3`)} volume={1} />
        <Audio src={staticFile("audio/bed.mp3")} volume={0.13} />
        {all.map((c, i) => (
          <Sequence key={i} from={Math.max(0, c.f)} durationInFrames={40}>
            <Audio src={staticFile(`audio/sfx/${c.s}.wav`)} volume={c.v ?? 0.6} />
          </Sequence>
        ))}
      </AbsoluteFill>
    </FontsGate>
  );
};
