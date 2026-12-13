import React from "react";
import { alpha, brand } from "../../brand";
import { lerp } from "../../lib";

const c = brand.color;

/* Facts (sources in ig_reel_2026-12-11_meta.json):
   - Classic Bluetooth (BR/EDR, used for earbud music) splits the 2.4 GHz band into 79 channels of 1 MHz and
     usually hops 1,600 times per second (Wikipedia: Bluetooth). Wi-Fi and microwave ovens use the same 2.4 GHz band.
   - Discovery: a phone sends an inquiry (search); discoverable devices answer with their address and name.
   - Pairing creates a shared secret link key; bonded devices store it and reconnect later (Wikipedia: Bluetooth).
   - Packets carry a CRC check; ACL packets that fail are retransmitted (Wikipedia: Bluetooth).
   Sample data below is made up for illustration. */

export const Svg: React.FC<{ d: string; col: string; size?: number; sw?: number; fill?: string; style?: React.CSSProperties }> = ({ d, col, size = 64, sw = 1.8, fill = "none", style }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill={fill} stroke={col} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round" style={style}><path d={d} /></svg>
);
export const I = {
  earbuds: "M6 4a3 3 0 0 1 3 3v4a2 2 0 0 1-2 2H6a3 3 0 0 1 0-6zM7 13v7M18 4a3 3 0 0 0-3 3v4a2 2 0 0 0 2 2h1a3 3 0 0 0 0-6zM17 13v7",
  music: "M9 18V5l12-2v13M6 21a3 3 0 1 0 .01 0M18 19a3 3 0 1 0 .01 0",
  wifi: "M2 9a15 15 0 0 1 20 0M5 12.5a10 10 0 0 1 14 0M8.5 16a5 5 0 0 1 7 0M12 20h.01",
  microwave: "M2 5h20v14H2zM5 8h10v8H5zM18 8v.01M18 12v.01M18 16h.01",
  bt: "M7 7l10 10-5 5V2l5 5L7 17",
  case: "M4 10h16v7a3 3 0 0 1-3 3H7a3 3 0 0 1-3-3zM4 10a3 3 0 0 1 3-3h10a3 3 0 0 1 3 3M11 13h2",
  wall: "M3 4h18v16H3zM3 9h18M3 15h18M9 4v5M15 9v6M9 15v5",
  hop: "M3 17c3-8 6-8 9 0s6 8 9 0",
  packet: "M3 7l9-4 9 4v10l-9 4-9-4zM3 7l9 4 9-4M12 11v10",
  wireOff: "M4 4l16 16M8 3v4M16 3v4M7 7h10v4a5 5 0 0 1-5 5 5 5 0 0 1-5-5zM12 16v5",
  server: "M4 4h16v6H4zM4 14h16v6H4zM8 7h.01M8 17h.01",
  user: "M8 7a4 4 0 1 0 8 0 4 4 0 1 0-8 0M4 21v-1a6 6 0 0 1 12 0v1",
  globe: "M3 12a9 9 0 1 0 18 0 9 9 0 1 0-18 0M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18",
  lb: "M12 3v5M12 8l-7 6M12 8l7 6M12 8v6M3 14h4v4H3zM10 14h4v4h-4zM17 14h4v4h-4z",
  heart: "M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z",
  pulse: "M2 12h5l2-5 4 10 2-5h7",
  check: "M5 12l5 5L20 7",
  x: "M6 6l12 12M18 6L6 18",
  cart: "M3 4h2l2.4 11h11l2-8H6.2M9 20a1 1 0 1 0 0 .1M18 20a1 1 0 1 0 0 .1",
  lock: "M6 11h12v10H6zM8 11V7a4 4 0 0 1 8 0v4",
  arrowDown: "M12 4v15M6 13l6 6 6-6",
  file: "M6 2h8l4 4v16H6zM14 2v4h4",
  image: "M4 5h16v14H4zM4 15l5-5 5 5 2-2 4 4M15 9h.01",
  clock: "M3 12a9 9 0 1 0 18 0 9 9 0 1 0-18 0M12 7v5l3 2",
  trash: "M4 7h16M10 11v6M14 11v6M6 7l1 13h10l1-13M9 7V4h6v3",
  pin: "M12 21s-7-6.2-7-12a7 7 0 0 1 14 0c0 5.8-7 12-7 12zM9.5 9a2.5 2.5 0 1 0 5 0 2.5 2.5 0 1 0-5 0",
  bolt: "M13 2L4 14h7l-1 8 9-12h-7z",
  key: "M14.5 9.5a4 4 0 1 0 .01 0M12 12l-8 8M7 17l2 2M5 19l2 2",
  mail: "M3 6h18v12H3zM3 6l9 7 9-7",
  eye: "M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12zM9 12a3 3 0 1 0 6 0 3 3 0 1 0-6 0",
  db: "M4 6c0-1.7 3.6-3 8-3s8 1.3 8 3-3.6 3-8 3-8-1.3-8-3zM4 6v12c0 1.7 3.6 3 8 3s8-1.3 8-3V6M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3",
  shield: "M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z",
  seal: "M12 2l2.4 2.1 3.1-.4.9 3 2.7 1.6-1 3 1 3-2.7 1.6-.9 3-3.1-.4L12 22l-2.4-2.1-3.1.4-.9-3L2.9 15.7l1-3-1-3 2.7-1.6.9-3 3.1.4zM8.5 12l2.5 2.5 4.5-5",
  browser: "M3 4h18v16H3zM3 9h18M6 6.5h.01M9 6.5h.01",
  refresh: "M20 11a8 8 0 0 0-14.6-4.4L3 9M3 4v5h5M4 13a8 8 0 0 0 14.6 4.4L21 15M21 20v-5h-5",
  logout: "M9 21H5V3h4M16 17l5-5-5-5M21 12H9",
  box: "M3 7l9-4 9 4v10l-9 4-9-4zM3 7l9 4 9-4M12 11v10",
  code: "M8 8l-4 4 4 4M16 8l4 4-4 4M14 5l-4 14",
  list: "M8 6h12M8 12h12M8 18h12M4 6h.01M4 12h.01M4 18h.01",
  broom: "M19 3l-7 7M9 9l6 6-3 6-9-9zM6 15l-2 2",
  pause: "M8 5v14M16 5v14",
  play: "M7 4l13 8-13 8z",
  fridge: "M6 2h12v20H6zM6 9h12M9 4.5v2.5M9 12v4",
  milk: "M8 8l2-4h4l2 4v13H8zM8 12h8",
  store: "M3 9l2-5h14l2 5M4 9v11h16V9M3 9h18M9 20v-6h6v6",
  bank: "M3 10l9-6 9 6M5 10v8M9.5 10v8M14.5 10v8M19 10v8M3 21h18",
  locker: "M4 3h16v18H4zM12 3v18M8 8h1M15 8h1M8 12h1M15 12h1",
  hash: "M9 3L7 21M17 3l-2 18M4 8h17M3 16h17",
  search: "M4 11a7 7 0 1 0 14 0 7 7 0 1 0-14 0M16 16l5 5",
  grow: "M4 20V10M10 20V6M16 20V3M3 21h18",
  phone: "M7 2h10v20H7zM11 18h2",
  plane: "M2 16l8-3V6a2 2 0 0 1 4 0v7l8 3v2l-8-2v4l2 2v1l-4-1-4 1v-1l2-2v-4l-8 2z",
  qr: "M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h3v3h-3zM18 18h3v3h-3zM6 6h1M17 6h1M6 17h1",
  users: "M2 21v-1a5 5 0 0 1 10 0v1M4 7a3 3 0 1 0 6 0 3 3 0 1 0-6 0M12 21v-1a5 5 0 0 1 10 0v1M14 7a3 3 0 1 0 6 0 3 3 0 1 0-6 0",
  recipe: "M5 3h11l3 3v15H5zM8 8h8M8 12h8M8 16h5",
  blender: "M7 3h10l-2 11H9zM9 14h6l1 7H8zM12 17h.01",
  card: "M2 6h20v12H2zM2 10h20M6 15h4",
  wave: "M12 9a3 3 0 0 1 0 6M15 6a7 7 0 0 1 0 12M18 3a11 11 0 0 1 0 18",
  reader: "M5 2h14v20H5zM8 5h8v6H8zM8 14h2M11 14h2M14 14h2M8 17h2M11 17h2M14 17h2",
  coffee: "M4 8h12v6a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5zM16 10h2a2 2 0 0 1 0 4h-2M8 3v2M12 3v2",
  battery: "M3 8h15v8H3zM18 11h2v2h-2M5 5l14 14",
  network: "M12 3a2 2 0 1 0 .01 0M5 17a2 2 0 1 0 .01 0M19 17a2 2 0 1 0 .01 0M12 5v6M12 11l-6 5M12 11l6 5",
  dice: "M4 4h16v16H4zM8 8h.01M16 8h.01M12 12h.01M8 16h.01M16 16h.01",
  counter: "M4 6h16v12H4zM8 10v4M12 10v4M16 10v4",
  money: "M3 6h18v12H3zM12 9a3 3 0 1 0 .01 0M6 9v6M18 9v6",
  whisper: "M7 7a3 3 0 1 0 .01 0M17 7a3 3 0 1 0 .01 0M3 21v-3a4 4 0 0 1 8 0v3M13 21v-3a4 4 0 0 1 8 0v3M10 9h1M12.5 8.5h1",
  thief: "M4 10h16M7 10a5 5 0 0 1 10 0M8 14h3M13 14h3M6 21c0-3 3-5 6-5s6 2 6 5",
};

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

export const Node: React.FC<{ d: string; label: string; col?: string; size?: number; glow?: number; sub?: string; dim?: number }> = ({ d, label, col = c.accent, size = 150, glow = 0, sub, dim = 1 }) => (
  <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 10, width: size + 40, opacity: dim }}>
    <div style={{ width: size, height: size, borderRadius: size / 2, background: brand.t.code, border: `3px solid ${col}`, display: "flex", alignItems: "center", justifyContent: "center", boxShadow: `0 0 ${12 + 26 * glow}px ${alpha(col, 0.25 + 0.4 * glow)}` }}>
      <Svg d={d} col={col} size={size * 0.56} />
    </div>
    <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, letterSpacing: 3, color: c.text, whiteSpace: "nowrap" }}>{label}</span>
    {sub ? <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 19, letterSpacing: 1, color: c.muted, whiteSpace: "nowrap" }}>{sub}</span> : null}
  </div>
);
