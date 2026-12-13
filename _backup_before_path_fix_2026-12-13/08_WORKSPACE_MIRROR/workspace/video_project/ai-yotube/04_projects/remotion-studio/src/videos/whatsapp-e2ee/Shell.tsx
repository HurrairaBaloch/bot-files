// Local copy of shared/VideoShell.tsx (unchanged look: Background, TopBar, Captions, VO, bed, SFX)
// that applies this Reel's own topic palette instead of a brand.ts theme. brand.ts/ui.tsx are not edited.
import React from "react";
import { AbsoluteFill, Audio, Sequence, staticFile } from "remotion";
import { alpha, applyTheme, brand, ink } from "../../brand";
import { FontsGate } from "../../fonts";
import { VideoData } from "../../lib";
import { Background, Captions, TopBar } from "../../ui";
import { Cue } from "../../shared/VideoShell";

/** "Vault gold": midnight navy + gold key accent, periwinkle alt. Distinct from mint/orange/cyan/lime/plum-sky/magenta/purple. */
export const applyGoldTheme = () => {
  applyTheme("cyan"); // start from a dark glass theme, then override colours
  const t = {
    ...brand.t,
    bg: "#070912", bg2: "#0E1324", text: "#F6F3EA", muted: "#8E94A8",
    accent: "#FFC83D", alt: "#8AA8FF", amber: "#FF9A3C", red: "#FF5468",
    pill: "rgba(7,9,18,0.82)",
  };
  brand.t = t;
  Object.assign(brand.color, {
    bg: t.bg, bg2: t.bg2, text: t.text, muted: t.muted, faint: ink(0.1),
    accent: t.accent, accentDim: alpha(t.accent, 0.15), alt: t.alt, amber: t.amber, red: t.red,
  });
};

export const GoldShell: React.FC<{ data: VideoData; cues?: Cue[]; children: React.ReactNode }> = ({ data, cues = [], children }) => {
  applyGoldTheme();
  const all: Cue[] = [...data.scenes.slice(1).map((s) => ({ f: s.startFrame - 2, s: "whoosh" as const, v: 0.22 })), ...cues];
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
