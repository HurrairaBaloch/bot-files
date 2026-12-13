import React from "react";
import { AbsoluteFill, Audio, Sequence, staticFile } from "remotion";
import { KaraokeCaptions, Word } from "./KaraokeCaptions";
import { DiagramSlide } from "./DiagramSlide";

/**
 * Production template for @bytecodemedia Reels.
 * - Animated karaoke captions (Whisper word timings)
 * - Sliding diagram scenes (not 2-3 word static cards)
 * - Safe zones baked into caption/diagram layout
 */
export const Explainer: React.FC<{
  words?: Word[];
  audioFile?: string;
  scenes?: { title: string; boxes: string[]; from: number; duration: number; accent?: string }[];
  accent?: string;
}> = ({
  words = [],
  audioFile,
  scenes = [
    {
      title: "MCP is a tool protocol",
      boxes: ["Host app", "MCP client", "MCP server → tools"],
      from: 0,
      duration: 90,
      accent: "#a855f7",
    },
    {
      title: "Not an agent framework",
      boxes: ["Standard interface", "Build once", "Reuse everywhere"],
      from: 90,
      duration: 90,
      accent: "#22d3ee",
    },
  ],
  accent = "#22d3ee",
}) => {
  return (
    <AbsoluteFill style={{ background: "#0a0816" }}>
      {scenes.map((s) => (
        <Sequence key={s.title + s.from} from={s.from} durationInFrames={s.duration}>
          <DiagramSlide title={s.title} boxes={s.boxes} accent={s.accent || accent} />
        </Sequence>
      ))}
      {words.length > 0 && <KaraokeCaptions words={words} accent={accent} />}
      {audioFile ? <Audio src={staticFile(audioFile)} /> : null}
    </AbsoluteFill>
  );
};
