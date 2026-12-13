import React from "react";
import { AbsoluteFill } from "remotion";
import { HOOK_A, HOOK_B, HOOK_GOLD } from "./config";
import { GoldWords, World } from "./LanternShort";
import { useFonts } from "./useFonts";

// Holding the lantern out into the fog, the rock lit gold ahead.
const THUMB_T = 23.6;

export const ThumbTall: React.FC = () => {
  useFonts();
  return (
    <AbsoluteFill style={{ backgroundColor: "#050507" }}>
      <World t={THUMB_T} camOverride={{ cx: 730, cy: 1540, s: 1.9, shakeX: 0, shakeY: 0 }} />
      <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 560, background: "linear-gradient(#050507 45%, rgba(5,5,7,0))" }} />
      <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: 380, background: "linear-gradient(rgba(5,5,7,0), #050507 75%)" }} />
      <div style={{ position: "absolute", top: 110, left: 30, right: 30, textAlign: "center", fontFamily: "BebasNeue", lineHeight: 0.9 }}>
        <div style={{ fontSize: 150, WebkitTextStroke: "5px #000", paintOrder: "stroke fill" }}><GoldWords text={HOOK_A} gold={HOOK_GOLD} /></div>
        <div style={{ fontSize: 190, WebkitTextStroke: "5px #000", paintOrder: "stroke fill" }}><GoldWords text={HOOK_B} gold={HOOK_GOLD} /></div>
      </div>
      <div style={{ position: "absolute", top: 1460, left: 0, right: 0, textAlign: "center", fontFamily: "Montserrat", fontSize: 44, letterSpacing: 6, color: "#E4E4E7" }}><GoldWords text="JUST LIGHT THE NEXT STEP." gold={["LIGHT","STEP"]} /></div>
    </AbsoluteFill>
  );
};

export const ThumbWide: React.FC = () => {
  useFonts();
  return (
    <AbsoluteFill style={{ backgroundColor: "#050507" }}>
      <div style={{ position: "absolute", left: 300, top: -600, width: 1080, height: 1920 }}>
        <World t={THUMB_T} camOverride={{ cx: 740, cy: 1530, s: 1.5, shakeX: 0, shakeY: 0 }} />
      </div>
      <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: 640, background: "linear-gradient(90deg, #050507 70%, rgba(5,5,7,0))" }} />
      <div style={{ position: "absolute", top: 110, left: 48, fontFamily: "BebasNeue", lineHeight: 0.9 }}>
        <div style={{ fontSize: 140, WebkitTextStroke: "4px #000", paintOrder: "stroke fill" }}><GoldWords text={HOOK_A} gold={HOOK_GOLD} /></div>
        <div style={{ fontSize: 190, WebkitTextStroke: "4px #000", paintOrder: "stroke fill" }}><GoldWords text={HOOK_B} gold={HOOK_GOLD} /></div>
        <div style={{ fontFamily: "Montserrat", fontSize: 32, letterSpacing: 5, color: "#E4E4E7", marginTop: 20 }}><GoldWords text="JUST LIGHT THE NEXT STEP." gold={["LIGHT","STEP"]} /></div>
      </div>
    </AbsoluteFill>
  );
};
