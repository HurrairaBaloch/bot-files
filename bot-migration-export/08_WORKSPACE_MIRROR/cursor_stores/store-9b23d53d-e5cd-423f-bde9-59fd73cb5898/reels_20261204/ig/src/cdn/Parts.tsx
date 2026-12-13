import React from "react";
import { alpha, brand } from "../../brand";
import { lerp } from "../../lib";

const c = brand.color;

/* Facts (sources in ig_reel_2026-12-03_meta.json):
   - A CDN is a geographically distributed network of proxy servers that serves content from servers closer to the
     user ("edge servers") (Wikipedia: Content delivery network).
   - Light in optical fiber travels at roughly 200,000 km per second (Wikipedia: Optical fiber, "rule of thumb").
   - 12,000 km away -> 24,000 km there and back / 200,000 km/s = 0.12 s = 120 ms per round trip (light travel only).
   - A new HTTPS page load over TCP + TLS 1.3 needs about 3 round trips before the first byte: TCP handshake (1),
     TLS 1.3 handshake (1, RFC 8446), HTTP request/response (1). 3 x 120 ms = 360 ms.
   - 20 km -> 40 km / 200,000 km/s = 0.2 ms, i.e. under 1 ms.
   - Cache hit / miss, max-age expiry (TTL), shared caches and the 'private' directive: MDN HTTP caching + Cache-Control.
   - Purge / invalidation removes cached copies (Wikipedia: Cache invalidation).
   - Edge-case answer (not spoken): don't store personal pages in the shared CDN cache (Cache-Control: private / no-store),
     send them to the main server; cache only the shared parts.
   - 12,000 km, 20 km, the 1-hour TTL and file names (logo.png) are made-up example values. */

export const Svg: React.FC<{ d: string; col: string; size?: number; sw?: number; fill?: string; style?: React.CSSProperties }> = ({ d, col, size = 64, sw = 1.8, fill = "none", style }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill={fill} stroke={col} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round" style={style}><path d={d} /></svg>
);
export const I = {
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
  bank: "M3 10l9-6 9 6M5 10v8M9.5 10v8M14.5 10v8M19 10v8M3 21h18",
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
