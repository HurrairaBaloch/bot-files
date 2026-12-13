import React from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig, interpolate } from "remotion";

export type Word = { word: string; start: number; end: number };

export const KaraokeCaptions: React.FC<{
  words: Word[];
  safeBottom?: number;
  accent?: string;
}> = ({ words, safeBottom = 360, accent = "#22d3ee" }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;

  // Show a rolling window of ~6 words around current speech
  let idx = words.findIndex((w) => t >= w.start && t <= w.end);
  if (idx < 0) {
    idx = words.reduce((best, w, i) => (w.start <= t ? i : best), 0);
  }
  const start = Math.max(0, idx - 2);
  const window = words.slice(start, start + 6);

  return (
    <AbsoluteFill
      style={{
        justifyContent: "flex-end",
        alignItems: "center",
        paddingBottom: safeBottom,
        paddingLeft: 70,
        paddingRight: 70,
      }}
    >
      <div
        style={{
          display: "flex",
          flexWrap: "wrap",
          justifyContent: "center",
          gap: 10,
          maxWidth: 940,
        }}
      >
        {window.map((w, i) => {
          const active = t >= w.start && t <= w.end + 0.05;
          const spoken = t > w.end;
          return (
            <span
              key={`${start + i}-${w.word}`}
              style={{
                fontSize: 54,
                fontWeight: 800,
                fontFamily: "Inter, system-ui, sans-serif",
                color: active ? accent : spoken ? "#e2e8f0" : "#94a3b8",
                background: active ? "rgba(0,0,0,0.55)" : "transparent",
                padding: active ? "4px 10px" : "4px 2px",
                borderRadius: 10,
                transform: active ? "scale(1.08)" : "scale(1)",
                transition: "all 0.05s linear",
                lineHeight: 1.25,
              }}
            >
              {w.word}
            </span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};
