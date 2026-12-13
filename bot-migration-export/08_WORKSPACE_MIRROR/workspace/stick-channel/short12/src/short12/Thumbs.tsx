import React from "react";
import { AbsoluteFill } from "remotion";
import { GoldWords, World } from "./WallShort";
import { useFonts } from "./useFonts";

// He has just stood up on top of the wall; the sunrise floods over it.
const THUMB_T = 15.4;

export const ThumbTall: React.FC = () => {
  useFonts();
  return (
    <AbsoluteFill style={{ backgroundColor: "#05070C" }}>
      <World t={THUMB_T} tightMotes camOverride={{ cx: 1064, cy: 1016, s: 1.35, shakeX: 0, shakeY: 0 }} />
      <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 400, background: "linear-gradient(#05070C 50%, rgba(5,7,12,0))" }} />
      <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: 300, background: "linear-gradient(rgba(5,7,12,0), #05070C 75%)" }} />
      <div style={{ position: "absolute", top: 110, left: 30, right: 30, textAlign: "center", fontFamily: "BebasNeue", lineHeight: 0.9 }}>
        <div style={{ fontSize: 170, WebkitTextStroke: "5px #000", paintOrder: "stroke fill" }}><GoldWords text="WALL TOO HIGH?" gold={["WALL"]} /></div>
      </div>
      <div style={{ position: "absolute", top: 1640, left: 0, right: 0, textAlign: "center", fontFamily: "BebasNeue", fontSize: 110, letterSpacing: 3, WebkitTextStroke: "4px #000", paintOrder: "stroke fill" }}><GoldWords text="STEP BACK. THEN RUN." gold={["BACK.", "RUN."]} /></div>
    </AbsoluteFill>
  );
};

export const ThumbWide: React.FC = () => {
  useFonts();
  return (
    <AbsoluteFill style={{ backgroundColor: "#05070C" }}>
      <div style={{ position: "absolute", left: 560, top: -560, width: 1080, height: 1920 }}>
        <World t={THUMB_T} tightMotes camOverride={{ cx: 1175, cy: 937, s: 1.2, shakeX: 0, shakeY: 0 }} />
      </div>
      <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: 640, background: "linear-gradient(90deg, #05070C 70%, rgba(5,7,12,0))" }} />
      <div style={{ position: "absolute", top: 120, left: 48, fontFamily: "BebasNeue", lineHeight: 0.9 }}>
        <div style={{ fontSize: 150, WebkitTextStroke: "4px #000", paintOrder: "stroke fill" }}><GoldWords text="WALL TOO" gold={["WALL"]} /></div>
        <div style={{ fontSize: 150, WebkitTextStroke: "4px #000", paintOrder: "stroke fill" }}><GoldWords text="HIGH?" gold={[]} /></div>
        <div style={{ fontSize: 84, letterSpacing: 2, marginTop: 30, WebkitTextStroke: "3px #000", paintOrder: "stroke fill" }}><GoldWords text="STEP BACK. THEN RUN." gold={["BACK.", "RUN."]} /></div>
      </div>
    </AbsoluteFill>
  );
};
