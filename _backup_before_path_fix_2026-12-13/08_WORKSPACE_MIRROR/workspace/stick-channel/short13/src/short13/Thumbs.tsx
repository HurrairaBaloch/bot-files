import React from "react";
import { AbsoluteFill } from "remotion";
import { GoldWords, World } from "./FearShort";
import { useFonts } from "./useFonts";

// Step 1: he has turned around and stomps toward the towering red-eyed fear.
const THUMB_T = 9.3;

export const ThumbTall: React.FC = () => {
  useFonts();
  return (
    <AbsoluteFill style={{ backgroundColor: "#05060C" }}>
      <World t={THUMB_T} camOverride={{ cx: 470, cy: 930, s: 1.08, shakeX: 0, shakeY: 0 }} />
      <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 380, background: "linear-gradient(#05060C 50%, rgba(5,6,12,0))" }} />
      <div style={{ position: "absolute", top: 100, left: 30, right: 30, textAlign: "center", fontFamily: "BebasNeue", lineHeight: 0.9 }}>
        <div style={{ fontSize: 160, WebkitTextStroke: "5px #000", paintOrder: "stroke fill" }}><GoldWords text="FEAR GROWING?" gold={["FEAR"]} /></div>
      </div>
      <div style={{ position: "absolute", top: 1500, left: 0, right: 0, textAlign: "center", fontFamily: "BebasNeue", fontSize: 120, letterSpacing: 3, WebkitTextStroke: "4px #000", paintOrder: "stroke fill" }}><GoldWords text="TURN AROUND. FACE IT." gold={["FACE"]} /></div>
    </AbsoluteFill>
  );
};

export const ThumbWide: React.FC = () => {
  useFonts();
  return (
    <AbsoluteFill style={{ backgroundColor: "#05060C" }}>
      <div style={{ position: "absolute", left: 420, top: -520, width: 1080, height: 1920 }}>
        <World t={THUMB_T} camOverride={{ cx: 470, cy: 900, s: 0.85, shakeX: 0, shakeY: 0 }} />
      </div>
      <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: 560, background: "linear-gradient(90deg, #05060C 70%, rgba(5,6,12,0))" }} />
      <div style={{ position: "absolute", top: 110, left: 48, fontFamily: "BebasNeue", lineHeight: 0.9 }}>
        <div style={{ fontSize: 150, WebkitTextStroke: "4px #000", paintOrder: "stroke fill" }}><GoldWords text="FEAR" gold={["FEAR"]} /></div>
        <div style={{ fontSize: 150, WebkitTextStroke: "4px #000", paintOrder: "stroke fill" }}><GoldWords text="GROWING?" gold={[]} /></div>
        <div style={{ fontSize: 80, letterSpacing: 2, marginTop: 30, WebkitTextStroke: "3px #000", paintOrder: "stroke fill" }}><GoldWords text="TURN AROUND. FACE IT." gold={["FACE"]} /></div>
      </div>
    </AbsoluteFill>
  );
};
