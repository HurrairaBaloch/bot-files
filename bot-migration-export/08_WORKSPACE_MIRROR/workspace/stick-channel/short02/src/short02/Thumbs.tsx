import React from "react";
import { AbsoluteFill } from "remotion";
import { GOLD, HOOK_A, HOOK_B, SUBTITLE } from "./config";
import { World } from "./RockShort";
import { useFonts } from "./useFonts";

// Mid first-swing: hammer high / starting down, rock still intact. Wording matches the video hook.
const THUMB_T = 3.92;

export const ThumbTall: React.FC = () => {
  useFonts();
  return (
    <AbsoluteFill style={{ backgroundColor: "#050507" }}>
      <div style={{ position: "absolute", inset: 0, transform: "translateY(40px) scale(1.08)", transformOrigin: "50% 70%" }}>
        <World t={THUMB_T} />
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 520, background: "linear-gradient(#050507 70%, rgba(5,5,7,0))" }} />
      <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: 280, background: "linear-gradient(rgba(5,5,7,0), #050507 70%)" }} />
      <div style={{ position: "absolute", top: 86, left: 40, right: 40, textAlign: "center", fontFamily: "BebasNeue", lineHeight: 0.9 }}>
        <div style={{ fontSize: 130, color: "#FFF", WebkitTextStroke: "4px #000", paintOrder: "stroke fill" }}>{HOOK_A}</div>
        <div style={{ fontSize: 130, color: GOLD, textShadow: "0 0 48px rgba(245,183,0,0.65)", WebkitTextStroke: "4px #000", paintOrder: "stroke fill" }}>{HOOK_B}</div>
        <div style={{ fontFamily: "Montserrat", fontSize: 34, letterSpacing: 5, color: "#A1A1AA", marginTop: 18 }}>{SUBTITLE}</div>
      </div>
    </AbsoluteFill>
  );
};

export const ThumbWide: React.FC = () => {
  useFonts();
  return (
    <AbsoluteFill style={{ backgroundColor: "#050507" }}>
      <div
        style={{
          position: "absolute",
          right: -80,
          top: -420,
          width: 1080,
          height: 1920,
          transform: "scale(0.62)",
          transformOrigin: "right center",
        }}
      >
        <World t={THUMB_T} />
      </div>
      <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: 640, background: "linear-gradient(90deg, #050507 70%, rgba(5,5,7,0))" }} />
      <div style={{ position: "absolute", top: 150, left: 48, fontFamily: "BebasNeue", lineHeight: 0.92 }}>
        <div style={{ fontSize: 118, color: "#FFF", WebkitTextStroke: "3px #000", paintOrder: "stroke fill" }}>{HOOK_A}</div>
        <div style={{ fontSize: 118, color: GOLD, textShadow: "0 0 40px rgba(245,183,0,0.6)", WebkitTextStroke: "3px #000", paintOrder: "stroke fill" }}>{HOOK_B}</div>
        <div style={{ fontFamily: "Montserrat", fontSize: 28, letterSpacing: 4, color: "#A1A1AA", marginTop: 20 }}>{SUBTITLE}</div>
      </div>
    </AbsoluteFill>
  );
};
