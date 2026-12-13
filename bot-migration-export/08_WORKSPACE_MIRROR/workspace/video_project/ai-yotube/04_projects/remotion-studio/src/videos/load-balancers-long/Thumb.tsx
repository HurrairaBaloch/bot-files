import React from "react";
import { AbsoluteFill } from "remotion";
import { alpha, brand, ink } from "../../brand";
import { FontsGate } from "../../fonts";
import { applyLbTheme, c } from "./Shell16";

const Srv: React.FC<{ x: number; y: number; state: "pick" | "dead" | "idle"; label: string }> = ({ x, y, state, label }) => {
  const col = state === "pick" ? c.accent : state === "dead" ? c.red : ink(0.35);
  return (
    <div style={{ position: "absolute", left: x, top: y, width: 250, height: 118, borderRadius: 22, border: `5px solid ${col}`, background: state === "pick" ? alpha(c.accent, 0.16) : state === "dead" ? alpha(c.red, 0.14) : "rgba(255,255,255,0.05)", boxShadow: state === "pick" ? `0 0 50px ${alpha(c.accent, 0.6)}` : "none", display: "flex", alignItems: "center", gap: 18, padding: "0 24px", boxSizing: "border-box" }}>
      <svg width="54" height="54" viewBox="0 0 24 24" fill="none" stroke={state === "idle" ? c.text : col} strokeWidth="2.2" strokeLinecap="round"><rect x="3" y="4" width="18" height="7" rx="2" /><rect x="3" y="13" width="18" height="7" rx="2" /><path d="M7 7.5h.01M7 16.5h.01" /></svg>
      <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 54, color: state === "idle" ? c.text : col }}>{label}</div>
      {state === "dead" && <div style={{ marginLeft: "auto", fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: c.red }}>✕</div>}
      {state === "pick" && <div style={{ marginLeft: "auto", fontFamily: brand.font.sans, fontWeight: 800, fontSize: 60, color: c.accent }}>✓</div>}
    </div>
  );
};

export const Thumb: React.FC = () => {
  applyLbTheme();
  const lbx = 400, lby = 400;
  const srv = [
    { y: 240, s: "dead" as const, l: "S1" },
    { y: 400, s: "pick" as const, l: "S2" },
    { y: 560, s: "idle" as const, l: "S3" },
  ];
  return (
    <FontsGate>
      <AbsoluteFill style={{ background: `linear-gradient(160deg, ${c.bg} 0%, ${c.bg2} 60%, #1E1238 100%)`, overflow: "hidden" }}>
        <div style={{ position: "absolute", inset: 0, backgroundImage: `radial-gradient(${ink(0.08)} 1.5px, transparent 1.5px)`, backgroundSize: "36px 36px" }} />
        <div style={{ position: "absolute", left: 700, top: 260, width: 700, height: 700, borderRadius: 700, background: `radial-gradient(circle, ${alpha(c.accent, 0.22)} 0%, transparent 65%)`, filter: "blur(30px)" }} />
        <div style={{ position: "absolute", left: 56, top: 34, right: 40 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 150, lineHeight: 0.95, letterSpacing: -6, color: c.text }}>
            WHICH <span style={{ color: c.accent }}>SERVER?</span>
          </div>
        </div>
        <svg width={1280} height={720} style={{ position: "absolute", left: 0, top: 0 }}>
          {srv.map((s, i) => (
            <line key={i} x1={lbx + 300} y1={lby + 60} x2={900} y2={s.y + 59} stroke={s.s === "pick" ? c.accent : s.s === "dead" ? alpha(c.red, 0.7) : ink(0.3)} strokeWidth={s.s === "pick" ? 10 : 6} strokeDasharray={s.s === "dead" ? "16 14" : undefined} strokeLinecap="round" />
          ))}
          <line x1={150} y1={lby + 60} x2={lbx} y2={lby + 60} stroke={c.accent} strokeWidth={10} strokeLinecap="round" />
        </svg>
        <div style={{ position: "absolute", left: 60, top: lby + 18, width: 90, height: 84, display: "flex", alignItems: "center", justifyContent: "center" }}>
          <svg width="90" height="76" viewBox="0 0 24 20" fill="none" stroke={c.text} strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round"><rect x="4" y="2" width="16" height="11" rx="1.5" /><path d="M1.5 17h21" /></svg>
        </div>
        <div style={{ position: "absolute", left: lbx, top: lby, width: 300, height: 120, borderRadius: 24, border: `5px solid ${c.accent}`, background: alpha(c.accent, 0.12), boxShadow: `0 0 40px ${alpha(c.accent, 0.45)}`, display: "flex", alignItems: "center", justifyContent: "center", flexDirection: "column" }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: c.text, letterSpacing: 2 }}>LOAD</div>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: c.text, letterSpacing: 2 }}>BALANCER</div>
        </div>
        {srv.map((s, i) => <Srv key={i} x={900} y={s.y} state={s.s} label={s.l} />)}
        <div style={{ position: "absolute", left: 60, top: 660, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, color: c.muted, letterSpacing: 2 }}>@bytecodemedia</div>
      </AbsoluteFill>
    </FontsGate>
  );
};
