import React from "react";
import { useCurrentFrame } from "remotion";
import { brand } from "../brand";
import { FPS, lerp, pop, prog, VideoData } from "../lib";
import { card, Mono } from "../ui";

const c = () => brand.color;

/**
 * STARTER layout used by freshly scaffolded videos: shows a scene's accent words (the *starred* ones in the
 * script) as big type that pops in exactly when spoken. It is a working placeholder - replace it with a
 * topic-specific diagram (see src/videos/hash-table for a full example).
 */
export const KeywordScene: React.FC<{ data: VideoData; id: string }> = ({ data, id }) => {
  const f = useCurrentFrame();
  const scene = data.scenes.find((s) => s.id === id)!;
  const idx = data.scenes.findIndex((s) => s.id === id) + 1;
  const words = data.words.filter((w) => w.scene === id);
  const keys = words.filter((w) => w.key);
  const shown = (keys.length ? keys : words.slice(0, 3)).map((w) => ({ text: w.text.replace(/[.,?!;:]+$/, ""), at: Math.round(w.start * FPS) - scene.startFrame }));
  const size = shown.length > 4 ? 120 : shown.length > 2 ? 150 : 190;
  const col = c();
  const head = prog(f, 0, 16);

  return (
    <>
      <div style={{ position: "absolute", left: 60, right: 60, top: 262, opacity: head, transform: `translateY(${(1 - head) * 30}px)` }}>
        <Mono size={28} color={col.accent} weight={700} spacing={5}>{String(idx).padStart(2, "0")} / {id.toUpperCase()}</Mono>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 400, height: 860, display: "flex", flexDirection: "column", justifyContent: "center", gap: 18 }}>
        {shown.map((w, i) => {
          const p = pop(f, Math.max(0, w.at - 4), 170, 13);
          const accent = i % 2 === 0;
          return (
            <div
              key={i}
              style={{
                ...card(accent ? p * 0.35 : 0), padding: "10px 40px", opacity: p, alignSelf: i % 2 === 0 ? "flex-start" : "flex-end",
                transform: `translateX(${(1 - p) * (i % 2 === 0 ? -80 : 80)}px) scale(${lerp(0.9, 1, p)})`,
              }}
            >
              <span
                style={{
                  fontFamily: accent ? brand.font.sans : brand.font.serif, fontStyle: accent ? "normal" : "italic",
                  fontWeight: accent ? 800 : 400, fontSize: size, letterSpacing: -4, color: accent ? col.text : col.accent, lineHeight: 1.05,
                }}
              >
                {w.text}
              </span>
            </div>
          );
        })}
      </div>
    </>
  );
};
