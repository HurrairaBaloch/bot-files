import React from "react";
import { AbsoluteFill } from "remotion";
import { GoldWords, World } from "./AxeShort";
import { useFonts } from "./useFonts";

// Right after the sharp chop: the tree is down, the sunrise behind it floods out.
const THUMB_T = 15.2;

export const ThumbTall: React.FC = () => {
  useFonts();
  return (
    <AbsoluteFill style={{ backgroundColor: "#05070C" }}>
      <World t={THUMB_T} camOverride={{ cx: 800, cy: 1330, s: 1.7, shakeX: 0, shakeY: 0 }} />
      <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 560, background: "linear-gradient(#05070C 45%, rgba(5,7,12,0))" }} />
      <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: 300, background: "linear-gradient(rgba(5,7,12,0), #05070C 75%)" }} />
      <div style={{ position: "absolute", top: 110, left: 30, right: 30, textAlign: "center", fontFamily: "BebasNeue", lineHeight: 0.9 }}>
        <div style={{ fontSize: 170, WebkitTextStroke: "5px #000", paintOrder: "stroke fill" }}><GoldWords text="ALL EFFORT." gold={[]} /></div>
        <div style={{ fontSize: 160, WebkitTextStroke: "5px #000", paintOrder: "stroke fill" }}><GoldWords text="NO PROGRESS?" gold={["PROGRESS?"]} /></div>
      </div>
      <div style={{ position: "absolute", top: 1660, left: 0, right: 0, textAlign: "center", fontFamily: "Montserrat", fontSize: 54, letterSpacing: 6, color: "#E4E4E7" }}><GoldWords text="SHARPEN THE AXE." gold={["SHARPEN", "AXE."]} /></div>
    </AbsoluteFill>
  );
};

export const ThumbWide: React.FC = () => {
  useFonts();
  return (
    <AbsoluteFill style={{ backgroundColor: "#05070C" }}>
      <div style={{ position: "absolute", left: 600, top: -700, width: 1080, height: 1920 }}>
        <World t={THUMB_T} camOverride={{ cx: 860, cy: 1480, s: 1.35, shakeX: 0, shakeY: 0 }} />
      </div>
      <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: 620, background: "linear-gradient(90deg, #05070C 70%, rgba(5,7,12,0))" }} />
      <div style={{ position: "absolute", top: 120, left: 48, fontFamily: "BebasNeue", lineHeight: 0.9 }}>
        <div style={{ fontSize: 150, WebkitTextStroke: "4px #000", paintOrder: "stroke fill" }}><GoldWords text="ALL EFFORT." gold={[]} /></div>
        <div style={{ fontSize: 150, WebkitTextStroke: "4px #000", paintOrder: "stroke fill" }}><GoldWords text="NO PROGRESS?" gold={["PROGRESS?"]} /></div>
        <div style={{ fontFamily: "Montserrat", fontSize: 38, letterSpacing: 5, color: "#E4E4E7", marginTop: 24 }}><GoldWords text="SHARPEN THE AXE." gold={["SHARPEN", "AXE."]} /></div>
      </div>
    </AbsoluteFill>
  );
};
