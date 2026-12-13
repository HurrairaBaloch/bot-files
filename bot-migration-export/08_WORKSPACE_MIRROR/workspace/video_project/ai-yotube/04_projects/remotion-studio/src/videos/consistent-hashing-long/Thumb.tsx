import React from "react";
import { AbsoluteFill } from "remotion";
import { alpha, brand, ink } from "../../brand";
import { FontsGate } from "../../fonts";
import { applyLbTheme, c } from "./Shell16";

const SC = ["#4FC3FF", "#C3F53C", "#FFC23D", "#B78CFF", "#FF7AC6"];
const pt = (cx: number, cy: number, r: number, a: number) => [cx + r * Math.sin((a * Math.PI) / 180), cy - r * Math.cos((a * Math.PI) / 180)];
export const Thumb: React.FC = () => {
  applyLbTheme();
  const cx = 990, cy = 330, r = 215;
  const srv = [40, 130, 200, 300, 250];
  const keys = Array.from({ length: 26 }, (_, i) => (i * 137.508 + 17) % 360);
  const owner = (k: number) => { const s = [...srv].sort((a, b) => a - b); const o = s.find((a) => a >= k) ?? s[0]; return srv.indexOf(o); };
  return (
    <FontsGate>
      <AbsoluteFill style={{ background: `linear-gradient(160deg, ${c.bg} 0%, ${c.bg2} 60%, #1E1238 100%)`, overflow: "hidden" }}>
        <div style={{ position: "absolute", inset: 0, backgroundImage: `radial-gradient(${ink(0.08)} 1.5px, transparent 1.5px)`, backgroundSize: "36px 36px" }} />
        <div style={{ position: "absolute", left: cx - 360, top: cy - 360, width: 720, height: 720, borderRadius: 720, background: `radial-gradient(circle, ${alpha(c.accent, 0.2)} 0%, transparent 65%)`, filter: "blur(30px)" }} />
        <svg width={1280} height={720} style={{ position: "absolute", left: 0, top: 0 }}>
          <circle cx={cx} cy={cy} r={r} fill="none" stroke={ink(0.3)} strokeWidth={14} />
          {keys.map((k, i) => { const [x, y] = pt(cx, cy, r, k); return <circle key={i} cx={x} cy={y} r={12} fill={SC[owner(k)]} stroke={c.bg} strokeWidth={3} />; })}
          {srv.map((a, i) => { const [x, y] = pt(cx, cy, r, a); return <circle key={i} cx={x} cy={y} r={i === 4 ? 40 : 30} fill={alpha(SC[i], 0.3)} stroke={SC[i]} strokeWidth={i === 4 ? 8 : 6} />; })}
        </svg>
        <div style={{ position: "absolute", left: 50, top: 40 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 210, lineHeight: 0.9, letterSpacing: -8, color: c.red }}>80%</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 86, lineHeight: 1, letterSpacing: -3, color: c.text }}>MOVED?</div>
        </div>
        <div style={{ position: "absolute", left: 56, top: 410, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 46, color: c.bg, background: SC[4], padding: "10px 22px", borderRadius: 14 }}>+1 SERVER</div>
        <div style={{ position: "absolute", left: 0, right: 0, bottom: 34, textAlign: "center", fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, letterSpacing: -2, color: c.text }}>
          CONSISTENT <span style={{ color: c.accent }}>HASHING</span>
        </div>
      </AbsoluteFill>
    </FontsGate>
  );
};
