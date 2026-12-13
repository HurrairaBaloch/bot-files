import React from "react";
import { AbsoluteFill } from "remotion";
import { GapLane } from "./GapLane";
import { useFonts } from "./useFonts";
import { LANE_H, LANE_W, discipline, shortcut, SC_FALL } from "./sim";

// Thumbnails reuse the real lanes from the video: Shortcut (white figure, its own lane) falling,
// Discipline finishing the 10th plank next to the glowing door.
const Zoomed: React.FC<{ children: React.ReactNode; s: number; cx: number; w: number }> = ({ children, s, cx, w }) => (
  <div style={{ width: w, height: LANE_H * s, overflow: "hidden", position: "relative", borderRadius: 18 }}>
    <div style={{ position: "absolute", left: w / 2 - cx * s, top: 0, width: LANE_W, height: LANE_H, transform: `scale(${s})`, transformOrigin: "0 0" }}>{children}</div>
  </div>
);

const scT = SC_FALL + 0.25;
const disT = 36.1;

const ShortcutLane = ({ tx }: { tx: number }) => <GapLane id="tsc" title="SHORTCUT" accent="#E03C3C" b={shortcut(scT)} t={scT} titleX={tx} />;
const DisciplineLane = ({ tx }: { tx: number }) => <GapLane id="tdis" title="DISCIPLINE" accent="#F59E0B" b={{ ...discipline(disT), planks: 9, layingPlank: 1 }} t={disT} doorLit={1} titleX={tx} />;

export const ThumbTall: React.FC = () => {
  useFonts();
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 30%, #1A1408 0%, #050507 60%)", alignItems: "center" }}>
      <div style={{ position: "absolute", top: 120, left: 0, right: 0, textAlign: "center", fontFamily: "Anton", lineHeight: 0.98 }}>
        <div style={{ fontSize: 170, color: "#FFF", WebkitTextStroke: "4px #000" }}>ONLY ONE</div>
        <div style={{ fontSize: 196, color: "#F5B841", textShadow: "0 0 50px rgba(245,184,65,0.6)" }}>CROSSES</div>
      </div>
      <div style={{ position: "absolute", top: 560, left: 30 }}><Zoomed s={1.75} cx={430} w={1020}><ShortcutLane tx={160} /></Zoomed></div>
      <div style={{ position: "absolute", top: 1090, left: 30 }}><Zoomed s={1.75} cx={720} w={1020}><DisciplineLane tx={450} /></Zoomed></div>
      <div style={{ position: "absolute", top: 1640, left: 0, right: 0, textAlign: "center", fontFamily: "Anton", fontSize: 92, color: "#FFF", letterSpacing: 2 }}>
        10 PLANKS. <span style={{ color: "#F5B841" }}>10 DAYS.</span>
      </div>
    </AbsoluteFill>
  );
};

export const ThumbWide: React.FC = () => {
  useFonts();
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 70% 40%, #1A1408 0%, #050507 65%)" }}>
      <div style={{ position: "absolute", right: 24, top: 40 }}><Zoomed s={1.05} cx={470} w={700}><ShortcutLane tx={160} /></Zoomed></div>
      <div style={{ position: "absolute", right: 24, top: 370 }}><Zoomed s={1.05} cx={680} w={700}><DisciplineLane tx={370} /></Zoomed></div>
      <div style={{ position: "absolute", top: 110, left: 50, fontFamily: "Anton", lineHeight: 1 }}>
        <div style={{ fontSize: 118, color: "#FFF", WebkitTextStroke: "3px #000" }}>ONLY</div>
        <div style={{ fontSize: 118, color: "#FFF", WebkitTextStroke: "3px #000" }}>ONE</div>
        <div style={{ fontSize: 132, color: "#F5B841", textShadow: "0 0 40px rgba(245,184,65,0.6)" }}>CROSSES</div>
        <div style={{ fontSize: 46, color: "#A1A1AA", marginTop: 18 }}>10 PLANKS. 10 DAYS.</div>
      </div>
    </AbsoluteFill>
  );
};
