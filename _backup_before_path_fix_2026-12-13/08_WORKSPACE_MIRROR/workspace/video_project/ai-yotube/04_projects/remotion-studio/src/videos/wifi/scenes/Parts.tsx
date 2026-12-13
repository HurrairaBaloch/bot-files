import React from "react";
import { alpha, brand, ink } from "../../../brand";
import { lerp } from "../../../lib";

const c = brand.color;

/* Facts (sources in ig_reel_2026-11-30_meta.json, checked 2026-11-29 PKT):
   - Wi-Fi uses the 2.4 GHz and 5 GHz radio bands (Wikipedia: Wi-Fi; List of WLAN channels).
   - 1 GHz = one billion cycles per second, so a 2.4 GHz wave goes up and down about 2.4 billion times a second (Wikipedia: Hertz).
   - Radio waves are electromagnetic waves like light, at frequencies our eyes cannot see (Wikipedia: Radio wave).
   - Data is sent by changing (modulating) the wave's amplitude (height) and phase (timing); QAM symbols carry several bits each
     (Wikipedia: Modulation, Quadrature amplitude modulation). Spoken as "height and timing ... a few ones and zeros".
   - 2.4 GHz: longer range, better through walls, more crowded (also used by Bluetooth / microwave ovens); 5 GHz: faster, shorter range
     (Wikipedia: Wi-Fi, "2.4 GHz vs 5 GHz" section).
   - Devices on one channel take turns: listen before talk, random back-off if busy = CSMA/CA (Wikipedia: Carrier-sense multiple
     access with collision avoidance).
   - Every Wi-Fi frame carries the receiver's MAC address; other devices drop frames not meant for them (Wikipedia: MAC address, IEEE 802.11).
   - WPA2 / WPA3: the Wi-Fi password is used to derive encryption keys; frames are encrypted, so without the key they look like noise
     (Wikipedia: Wi-Fi Protected Access).
   - Edge-case answer (not spoken): switch to a less busy, non-overlapping channel (1, 6 or 11 on 2.4 GHz) or move to 5 GHz
     (Wikipedia: List of WLAN channels).
   - On-screen MAC / text values are made up. */

export const Svg: React.FC<{ d: string; col: string; size?: number; sw?: number; fill?: string; style?: React.CSSProperties }> = ({ d, col, size = 64, sw = 1.8, fill = "none", style }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill={fill} stroke={col} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round" style={style}><path d={d} /></svg>
);
export const I = {
  router: "M3 14h18v6H3zM7 17h.01M10 17h.01M17 17h1M7 14l-2-6M17 14l2-6M8.5 7.5a5 5 0 0 1 7 0M6.5 5.2a8 8 0 0 1 11 0",
  phone: "M7 2h10v20H7zM11 18.5h2",
  laptop: "M4 5h16v11H4zM2 19h20",
  tv: "M3 5h18v12H3zM8 21h8M12 17v4",
  wifi: "M2 8.5a15 15 0 0 1 20 0M5 12a10 10 0 0 1 14 0M8.5 15.5a5 5 0 0 1 7 0M12 19h.01",
  key: "M4 15a4 4 0 1 0 8 0 4 4 0 1 0-8 0M11 12l9-9M17 6l2 2M15 8l2 2",
  lock: "M6 11h12v10H6zM8 11V7a4 4 0 0 1 8 0v4M12 15v2",
  ear: "M7 9a5 5 0 0 1 10 0c0 3-3 4-3 7a3 3 0 0 1-6 0M10 9a2 2 0 0 1 4 0",
  eyeOff: "M3 3l18 18M10.6 10.6a2 2 0 0 0 2.8 2.8M9.9 5.2A9.5 9.5 0 0 1 21.5 12a14 14 0 0 1-2.3 3.2M6.6 6.6A14 14 0 0 0 2.5 12a9.5 9.5 0 0 0 12.5 5.6",
  cable: "M4 20v-5a3 3 0 0 1 3-3h10a3 3 0 0 0 3-3V4M2 20h4M18 4h4",
  play: "M8 5l11 7-11 7z",
  check: "M5 12l5 5L20 7",
  x: "M6 6l12 12M18 6L6 18",
  wall: "M3 4h18v16H3zM3 9h18M3 15h18M9 4v5M15 9v6M9 15v5",
  mail: "M3 6h18v12H3zM3 6l9 7 9-7",
  clock: "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 7v5l3 2",
  user: "M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21v-1a6 6 0 0 1 6-6h4a6 6 0 0 1 6 6v1",
};
/** Flashlight line art for the analogy card (custom AnalogyCard paths). */
export const FLASHLIGHT = ["M2 10h8v4H2z", "M10 9l4-2v10l-4-2z", "M16 8l4-2.5", "M16.5 12h5", "M16 16l4 2.5"] as const;

/** Dark plate so red / amber type always has contrast. */
export const plate = (col: string): React.CSSProperties => ({ background: alpha("#000000", 0.78), border: `2px solid ${col}`, borderRadius: 14, padding: "8px 18px" });

export const Chip: React.FC<{ text: string; col?: string; p: number; solid?: boolean; size?: number }> = ({ text, col = c.accent, p, solid, size = 26 }) => (
  <span
    style={{
      fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, letterSpacing: 1, whiteSpace: "nowrap",
      color: solid ? c.bg : col, background: solid ? col : alpha(col, 0.12),
      border: `2px solid ${col}`, borderRadius: 12, padding: "8px 14px", opacity: Math.min(1, p),
      transform: `scale(${lerp(0.8, 1, Math.min(1, p))})`, display: "inline-block",
    }}
  >
    {text}
  </span>
);
export const RedTag: React.FC<{ text: string; p: number; size?: number; col?: string }> = ({ text, p, size = 24, col = c.red }) => (
  <span style={{ opacity: Math.min(1, p), transform: `scale(${lerp(0.85, 1, Math.min(1, p))})`, display: "inline-block", ...plate(col), padding: "6px 12px", fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, color: col, whiteSpace: "nowrap" }}>{text}</span>
);

/** Round icon node with a label. */
export const Node: React.FC<{ d: string; label: string; col?: string; size?: number; glow?: number; sub?: string; dim?: number }> = ({ d, label, col = c.accent, size = 150, glow = 0, sub, dim = 1 }) => (
  <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 10, width: size + 40, opacity: dim }}>
    <div style={{ width: size, height: size, borderRadius: size / 2, background: brand.t.code, border: `3px solid ${col}`, display: "flex", alignItems: "center", justifyContent: "center", boxShadow: `0 0 ${12 + 26 * glow}px ${alpha(col, 0.25 + 0.4 * glow)}` }}>
      <Svg d={d} col={col} size={size * 0.56} />
    </div>
    <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, letterSpacing: 3, color: c.text, whiteSpace: "nowrap" }}>{label}</span>
    {sub ? <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 19, letterSpacing: 1, color: c.muted, whiteSpace: "nowrap" }}>{sub}</span> : null}
  </div>
);

/**
 * Travelling sine wave (SVG). `phase` in radians (pass frame-based value so it moves), `amp` may vary along x
 * (0..1 position -> amplitude in px), `cycles` = how many full waves across the width.
 */
export const Wave: React.FC<{
  w: number; h: number; cycles?: number; phase?: number; amp?: number | ((u: number) => number);
  col?: string; sw?: number; glow?: number; reveal?: number; shift?: (u: number) => number; opacity?: number;
}> = ({ w, h, cycles = 4, phase = 0, amp = h * 0.38, col = c.accent, sw = 5, glow = 1, reveal = 1, shift, opacity = 1 }) => {
  const N = 160;
  const pts: string[] = [];
  const end = Math.max(1, Math.round(N * Math.min(1, Math.max(0, reveal))));
  for (let i = 0; i <= end; i++) {
    const u = i / N;
    const a = typeof amp === "number" ? amp : amp(u);
    const y = h / 2 - a * Math.sin(u * cycles * Math.PI * 2 - phase + (shift ? shift(u) : 0));
    pts.push(`${i === 0 ? "M" : "L"}${(u * w).toFixed(1)} ${y.toFixed(1)}`);
  }
  return (
    <svg width={w} height={h} style={{ overflow: "visible", opacity, filter: glow > 0 ? `drop-shadow(0 0 ${8 * glow}px ${alpha(col, 0.8)})` : undefined }}>
      <path d={pts.join(" ")} fill="none" stroke={col} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round" />
    </svg>
  );
};

/** One bit chip (1 / 0) that rides along the wave. */
export const Bit: React.FC<{ v: string; p?: number; col?: string; size?: number }> = ({ v, p = 1, col = c.accent, size = 34 }) => (
  <span style={{ display: "inline-flex", alignItems: "center", justifyContent: "center", width: size * 1.5, height: size * 1.5, borderRadius: 10, background: col, color: c.bg, fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, opacity: Math.min(1, p), transform: `scale(${lerp(0.6, 1, Math.min(1, p))})`, boxShadow: `0 0 14px ${alpha(col, 0.7)}` }}>{v}</span>
);

/** Dashed line (for links) with optional moving dashes. */
export const Dash: React.FC<{ l: number; t: number; w: number; f?: number; col?: string }> = ({ l, t, w, f = 0, col = ink(0.28) }) => (
  <div style={{ position: "absolute", left: l, top: t, width: w, height: 4, background: `repeating-linear-gradient(90deg, ${col} 0 16px, transparent 16px 28px)`, backgroundPositionX: -f * 2 }} />
);
