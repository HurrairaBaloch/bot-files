import React from "react";
import { AbsoluteFill } from "remotion";
import { StickRig } from "./StickRig";
import { useFonts } from "./useFonts";

// A big single-scene illustration: cliff, gap, half-built bridge, builder + a falling figure, golden door.
const Scene: React.FC<{ w: number; h: number }> = ({ w, h }) => {
  const g = h * 0.62; // ground line
  const gl = w * 0.26, gr = w * 0.8;
  const pw = (gr - gl) / 10;
  return (
    <svg width={w} height={h} viewBox={`0 0 ${w} ${h}`}>
      <defs>
        <filter id="rigGlow" x="-50%" y="-50%" width="200%" height="200%">
          <feGaussianBlur stdDeviation="5" result="b" />
          <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
        </filter>
        <radialGradient id="dg" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stopColor="#FFF4C2" stopOpacity="1" />
          <stop offset="40%" stopColor="#F5B841" stopOpacity="0.6" />
          <stop offset="100%" stopColor="#F5B841" stopOpacity="0" />
        </radialGradient>
        <linearGradient id="ab" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#111116" /><stop offset="100%" stopColor="#000" /></linearGradient>
      </defs>
      <rect x={gl} y={g} width={gr - gl} height={h - g} fill="url(#ab)" />
      <path d={`M 0 ${g} L ${gl} ${g} L ${gl - 14} ${h} L 0 ${h} Z`} fill="#1E1E24" stroke="#52525B" strokeWidth={3} />
      <path d={`M ${gr} ${g} L ${w} ${g} L ${w} ${h} L ${gr + 18} ${h} Z`} fill="#1E1E24" stroke="#52525B" strokeWidth={3} />
      {/* door */}
      <circle cx={gr + (w - gr) / 2} cy={g - h * 0.12} r={h * 0.22} fill="url(#dg)" />
      <rect x={gr + (w - gr) / 2 - h * 0.04} y={g - h * 0.2} width={h * 0.08} height={h * 0.2} rx={4} fill="#FFECAA" stroke="#F5B841" strokeWidth={6} />
      {/* bridge: 6 planks laid */}
      {Array.from({ length: 6 }, (_, i) => (
        <rect key={i} x={gl + i * pw + 1} y={g} width={pw - 2} height={h * 0.022} rx={3} fill="#B98149" stroke="#5B3A1E" strokeWidth={3} />
      ))}
      <StickRig x={gl + 5.6 * pw} y={g} pose="kneel_hammer" phase={Math.PI / 2} facing={1} scale={h / 330} />
      {/* falling shortcut figure in the gap (red) */}
      <StickRig x={gl + 8 * pw} y={g + h * 0.34} pose="fall" phase={0.35} facing={1} scale={h / 620} color="#EF4444" />
    </svg>
  );
};

export const ThumbTall: React.FC = () => {
  useFonts();
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 30%, #1A1408 0%, #050507 60%)" }}>
      <div style={{ position: "absolute", top: 170, left: 0, right: 0, textAlign: "center", fontFamily: "Anton", lineHeight: 0.98 }}>
        <div style={{ fontSize: 190, color: "#FFF", WebkitTextStroke: "4px #000" }}>WHO CROSSES</div>
        <div style={{ fontSize: 230, color: "#F5B841", textShadow: "0 0 50px rgba(245,184,65,0.6)" }}>THE GAP?</div>
      </div>
      <div style={{ position: "absolute", top: 760, left: 0 }}><Scene w={1080} h={760} /></div>
      <div style={{ position: "absolute", top: 1560, left: 0, right: 0, textAlign: "center", fontFamily: "Anton", fontSize: 92, color: "#FFF", letterSpacing: 2 }}>
        4 MINDS. <span style={{ color: "#F5B841" }}>1 BRIDGE.</span>
      </div>
    </AbsoluteFill>
  );
};

export const ThumbWide: React.FC = () => {
  useFonts();
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 70% 40%, #1A1408 0%, #050507 65%)" }}>
      <div style={{ position: "absolute", right: -40, top: 60 }}><Scene w={860} h={660} /></div>
      <div style={{ position: "absolute", top: 90, left: 60, fontFamily: "Anton", lineHeight: 1 }}>
        <div style={{ fontSize: 120, color: "#FFF", WebkitTextStroke: "3px #000" }}>WHO</div>
        <div style={{ fontSize: 120, color: "#FFF", WebkitTextStroke: "3px #000" }}>CROSSES</div>
        <div style={{ fontSize: 140, color: "#F5B841", textShadow: "0 0 40px rgba(245,184,65,0.6)" }}>THE GAP?</div>
        <div style={{ fontSize: 54, color: "#A1A1AA", marginTop: 18 }}>4 MINDS. 1 BRIDGE.</div>
      </div>
    </AbsoluteFill>
  );
};
