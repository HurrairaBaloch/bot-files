import React from "react";
import { AbsoluteFill } from "remotion";
import { GOLD, HOOK_A, HOOK_B } from "./config";
import { World } from "./MendShort";
import { useFonts } from "./useFonts";

// Mid-mend beat: three gold seams glowing, two cracks still dark, figure kneeling.
const THUMB_T = 22.2;
const FX = 800;

export const ThumbTall: React.FC = () => {
  useFonts();
  return (
    <AbsoluteFill style={{ backgroundColor: "#050507" }}>
      <World t={THUMB_T} camOverride={{ cx: FX + 215, cy: 1680 - 215, s: 1.5, shakeX: 0, shakeY: 0 }} />
      <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 520, background: "linear-gradient(#050507 40%, rgba(5,5,7,0))" }} />
      <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: 360, background: "linear-gradient(rgba(5,5,7,0), #050507 75%)" }} />
      <div style={{ position: "absolute", top: 110, left: 40, right: 40, textAlign: "center", fontFamily: "BebasNeue", lineHeight: 0.9 }}>
        <div style={{ fontSize: 150, color: "#FFF", WebkitTextStroke: "5px #000", paintOrder: "stroke fill" }}>{HOOK_A}</div>
        <div style={{ fontSize: 210, color: GOLD, textShadow: "0 0 48px rgba(245,183,0,0.6)", WebkitTextStroke: "5px #000", paintOrder: "stroke fill" }}>{HOOK_B}</div>
      </div>
      <div style={{ position: "absolute", top: 1440, left: 0, right: 0, textAlign: "center", fontFamily: "Montserrat", fontSize: 40, letterSpacing: 6, color: "#E4E4E7" }}>THE CRACKS ARE THE GOLD</div>
    </AbsoluteFill>
  );
};

export const ThumbWide: React.FC = () => {
  useFonts();
  return (
    <AbsoluteFill style={{ backgroundColor: "#050507" }}>
      <div style={{ position: "absolute", left: 300, top: -600, width: 1080, height: 1920, transform: "scale(0.9)", transformOrigin: "50% 50%" }}>
        <World t={THUMB_T} camOverride={{ cx: FX + 360, cy: 1540, s: 2.0, shakeX: 0, shakeY: 0 }} />
      </div>
      <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: 760, background: "linear-gradient(90deg, #050507 78%, rgba(5,5,7,0))" }} />
      <div style={{ position: "absolute", top: 120, left: 48, fontFamily: "BebasNeue", lineHeight: 0.9 }}>
        <div style={{ fontSize: 150, color: "#FFF", WebkitTextStroke: "4px #000", paintOrder: "stroke fill" }}>{HOOK_A}</div>
        <div style={{ fontSize: 210, color: GOLD, textShadow: "0 0 40px rgba(245,183,0,0.55)", WebkitTextStroke: "4px #000", paintOrder: "stroke fill" }}>{HOOK_B}</div>
        <div style={{ fontFamily: "Montserrat", fontSize: 30, letterSpacing: 5, color: "#E4E4E7", marginTop: 20 }}>THE CRACKS ARE THE GOLD</div>
      </div>
    </AbsoluteFill>
  );
};
