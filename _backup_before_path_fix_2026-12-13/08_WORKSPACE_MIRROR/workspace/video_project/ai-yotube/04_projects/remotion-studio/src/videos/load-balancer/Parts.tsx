import React from "react";
import { alpha, brand } from "../../brand";
import { lerp } from "../../lib";

const c = brand.color;

/* Facts (sources in ig_reel_2026-12-02_meta.json):
   - A load balancer spreads incoming requests over a group of servers so no single server is overloaded
     (Wikipedia: Load balancing (computing); nginx docs "Using nginx as HTTP load balancer").
   - Round robin hands requests to servers in turn; least connections sends the next request to the server with the
     fewest active connections (nginx docs: round-robin is the default, least_conn = least-connected).
   - 1,000,000 requests / 4 servers = 250,000 each is plain arithmetic for an equal round-robin split (illustrative load).
   - If one of 4 servers is down and round robin keeps sending to it, 1 in 4 requests go to the dead server.
   - Health checks: the balancer checks each server on an interval and stops sending traffic to a server that fails,
     then adds it back when it passes again (HAProxy docs: "inter" defaults to 2000 ms; AWS ALB target-group health checks).
   - Users talk to one address (the balancer's); the servers sit behind it (Wikipedia: Load balancing (computing)).
   - Edge-case answer (not spoken): keep sessions in a shared store (e.g. a cache/database) or use sticky sessions.
   - Server names S1-S4, shop.example.com and all counts on screen are made-up examples. */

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
