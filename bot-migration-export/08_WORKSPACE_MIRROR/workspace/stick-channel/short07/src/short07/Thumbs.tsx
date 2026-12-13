import React from "react";
import { AbsoluteFill } from "remotion";
import { GOLD, HOOK_A, HOOK_B } from "./config";
import { World } from "./RopeShort";
import { useFonts } from "./useFonts";

// The big pull: figure lunging against the taut thread, peg behind.
const THUMB_T = 24.2;

export const ThumbTall: React.FC = () => {
  useFonts();
  return (
    <AbsoluteFill style={{ backgroundColor: "#050507" }}>
      <World t={THUMB_T} camOverride={{ cx: 670, cy: 1527, s: 1.9, shakeX: 0, shakeY: 0 }} />
      <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 560, background: "linear-gradient(#050507 45%, rgba(5,5,7,0))" }} />
      <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: 380, background: "linear-gradient(rgba(5,5,7,0), #050507 75%)" }} />
      <div style={{ position: "absolute", top: 110, left: 30, right: 30, textAlign: "center", fontFamily: "BebasNeue", lineHeight: 0.9 }}>
        <div style={{ fontSize: 150, color: "#FFF", WebkitTextStroke: "5px #000", paintOrder: "stroke fill" }}>{HOOK_A}</div>
        <div style={{ fontSize: 190, color: GOLD, textShadow: "0 0 48px rgba(245,183,0,0.6)", WebkitTextStroke: "5px #000", paintOrder: "stroke fill" }}>{HOOK_B}</div>
      </div>
      <div style={{ position: "absolute", top: 1460, left: 0, right: 0, textAlign: "center", fontFamily: "Montserrat", fontSize: 44, letterSpacing: 6, color: "#E4E4E7" }}>IT'S JUST A THREAD.</div>
    </AbsoluteFill>
  );
};

export const ThumbWide: React.FC = () => {
  useFonts();
  return (
    <AbsoluteFill style={{ backgroundColor: "#050507" }}>
      <div style={{ position: "absolute", left: 300, top: -600, width: 1080, height: 1920 }}>
        <World t={THUMB_T} camOverride={{ cx: 690, cy: 1525, s: 1.5, shakeX: 0, shakeY: 0 }} />
      </div>
      <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: 640, background: "linear-gradient(90deg, #050507 70%, rgba(5,5,7,0))" }} />
      <div style={{ position: "absolute", top: 110, left: 48, fontFamily: "BebasNeue", lineHeight: 0.9 }}>
        <div style={{ fontSize: 140, color: "#FFF", WebkitTextStroke: "4px #000", paintOrder: "stroke fill" }}>{HOOK_A}</div>
        <div style={{ fontSize: 190, color: GOLD, textShadow: "0 0 40px rgba(245,183,0,0.55)", WebkitTextStroke: "4px #000", paintOrder: "stroke fill" }}>{HOOK_B}</div>
        <div style={{ fontFamily: "Montserrat", fontSize: 32, letterSpacing: 5, color: "#E4E4E7", marginTop: 20 }}>IT'S JUST A THREAD.</div>
      </div>
    </AbsoluteFill>
  );
};
