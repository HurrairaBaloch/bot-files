import React from "react";
import { AbsoluteFill } from "remotion";
import { GOLD } from "./config";
import { GoldWords, World } from "./DoorShort";
import { useFonts } from "./useFonts";

// Reaching for the door as the PULL sign glows gold.
const THUMB_T = 12.4;

export const ThumbTall: React.FC = () => {
  useFonts();
  return (
    <AbsoluteFill style={{ backgroundColor: "#05070C" }}>
      <World t={THUMB_T} camOverride={{ cx: 860, cy: 1470, s: 1.75, shakeX: 0, shakeY: 0 }} />
      <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 560, background: "linear-gradient(#05070C 45%, rgba(5,7,12,0))" }} />
      <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: 380, background: "linear-gradient(rgba(5,7,12,0), #05070C 75%)" }} />
      <div style={{ position: "absolute", top: 110, left: 30, right: 30, textAlign: "center", fontFamily: "BebasNeue", lineHeight: 0.9 }}>
        <div style={{ fontSize: 160, WebkitTextStroke: "5px #000", paintOrder: "stroke fill" }}><GoldWords text="THE DOOR" gold={["DOOR"]} /></div>
        <div style={{ fontSize: 170, WebkitTextStroke: "5px #000", paintOrder: "stroke fill" }}><GoldWords text="WON'T OPEN." gold={[]} /></div>
      </div>
      <div style={{ position: "absolute", top: 1480, left: 0, right: 0, textAlign: "center", fontFamily: "Montserrat", fontSize: 50, letterSpacing: 6, color: "#E4E4E7" }}><GoldWords text="TRY ANOTHER WAY." gold={["WAY"]} /></div>
      <div style={{ position: "absolute", top: 1400, left: 0, right: 0, height: 4, display: "none", background: GOLD }} />
    </AbsoluteFill>
  );
};

export const ThumbWide: React.FC = () => {
  useFonts();
  return (
    <AbsoluteFill style={{ backgroundColor: "#05070C" }}>
      <div style={{ position: "absolute", left: 260, top: -640, width: 1080, height: 1920 }}>
        <World t={THUMB_T} camOverride={{ cx: 880, cy: 1460, s: 1.45, shakeX: 0, shakeY: 0 }} />
      </div>
      <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: 640, background: "linear-gradient(90deg, #05070C 70%, rgba(5,7,12,0))" }} />
      <div style={{ position: "absolute", top: 110, left: 48, fontFamily: "BebasNeue", lineHeight: 0.9 }}>
        <div style={{ fontSize: 150, WebkitTextStroke: "4px #000", paintOrder: "stroke fill" }}><GoldWords text="THE DOOR" gold={["DOOR"]} /></div>
        <div style={{ fontSize: 150, WebkitTextStroke: "4px #000", paintOrder: "stroke fill" }}><GoldWords text="WON'T OPEN." gold={[]} /></div>
        <div style={{ fontFamily: "Montserrat", fontSize: 36, letterSpacing: 5, color: "#E4E4E7", marginTop: 24 }}><GoldWords text="TRY ANOTHER WAY." gold={["WAY"]} /></div>
      </div>
    </AbsoluteFill>
  );
};
