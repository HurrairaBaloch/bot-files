import React from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig, interpolate, spring } from "remotion";

export const DiagramSlide: React.FC<{
  title: string;
  boxes: string[];
  accent?: string;
  bg?: string;
}> = ({ title, boxes, accent = "#a855f7", bg = "#0a0816" }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const titleY = spring({ frame, fps, config: { damping: 18 } });

  return (
    <AbsoluteFill style={{ background: bg, padding: "280px 70px 420px" }}>
      <div
        style={{
          color: "white",
          fontSize: 58,
          fontWeight: 800,
          fontFamily: "Inter, system-ui, sans-serif",
          opacity: titleY,
          marginBottom: 48,
          maxWidth: 900,
          lineHeight: 1.15,
        }}
      >
        {title}
      </div>
      <div style={{ display: "flex", flexDirection: "column", gap: 22 }}>
        {boxes.map((b, i) => {
          const enter = spring({
            frame: Math.max(0, frame - i * 6),
            fps,
            config: { damping: 16 },
          });
          const x = interpolate(enter, [0, 1], [-80, 0]);
          return (
            <div
              key={b}
              style={{
                transform: `translateX(${x}px)`,
                opacity: enter,
                background: "#18132e",
                border: `2px solid ${accent}`,
                borderRadius: 20,
                padding: "22px 28px",
                color: "white",
                fontSize: 40,
                fontWeight: 700,
                fontFamily: "Inter, system-ui, sans-serif",
              }}
            >
              {b}
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};
