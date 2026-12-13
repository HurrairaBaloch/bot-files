import React from "react";
import { alpha, brand, ink } from "../../../brand";
import { lerp } from "../../../lib";

const c = brand.color;

/* Facts (sources in ig_reel_2026-11-29_meta.json, checked 2026-11-28 PKT):
   - RFC 6265 6.1: browsers should allow at least 4096 bytes per cookie (so "about 4 KB" is the size a site can count on).
   - HTTP is a stateless protocol: each request is handled on its own (Wikipedia: HTTP / Stateless protocol).
   - The server sets a cookie with the Set-Cookie response header; the browser stores it and sends it back in the Cookie
     request header on later requests to the same site (RFC 6265 / MDN "Using HTTP cookies").
   - Session cookies usually carry a session ID; the session data lives on the server (Wikipedia: Session (computer science), HTTP cookie).
   - Cookie theft / session hijacking, e.g. via cross-site scripting (Wikipedia: Session hijacking, HTTP cookie).
   - HttpOnly: not readable from JavaScript (document.cookie); Secure: only sent over HTTPS; SameSite: limits sending the cookie
     on cross-site requests (MDN Set-Cookie, RFC 6265 4.1.2.5/4.1.2.6).
   - Edge-case answer (not spoken): short expiry + server-side logout / session rotation, re-check on sensitive actions.
   - Domain on screen is shop.example (reserved .example TLD, RFC 2606); session ID is made up. */

export const Svg: React.FC<{ d: string; col: string; size?: number; sw?: number; fill?: string }> = ({ d, col, size = 64, sw = 1.8, fill = "none" }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill={fill} stroke={col} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>
);
export const I = {
  browser: "M3 4h18v16H3zM3 8.5h18M6 6.2h.01M8.5 6.2h.01M11 6.2h.01",
  server: "M4 3h16v6H4zM4 10.5h16v6H4zM7.5 6h.01M7.5 13.5h.01M12 16.5v4M8 20.5h8",
  cookie: "M12 3a9 9 0 1 0 9 9 3 3 0 0 1-3.5-3A3 3 0 0 1 14 5.5 3 3 0 0 1 12 3zM8.5 10h.01M11 15h.01M15.5 14.5h.01M7.8 14.6h.01",
  user: "M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21v-1a6 6 0 0 1 6-6h4a6 6 0 0 1 6 6v1",
  lock: "M6 11h12v10H6zM8 11V7a4 4 0 0 1 8 0v4M12 15v2",
  code: "M8 6l-6 6 6 6M16 6l6 6-6 6M14 4l-4 16",
  x: "M6 6l12 12M18 6L6 18",
  check: "M5 12l5 5L20 7",
  arrow: "M5 12h14M13 6l6 6-6 6",
  eyeOff: "M3 3l18 18M10.6 10.6a2 2 0 0 0 2.8 2.8M9.9 5.2A9.5 9.5 0 0 1 21.5 12a14 14 0 0 1-2.3 3.2M6.6 6.6A14 14 0 0 0 2.5 12a9.5 9.5 0 0 0 12.5 5.6",
  shield: "M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z",
  globe: "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18",
  ticket: "M3 7h18v3a2 2 0 0 0 0 4v3H3v-3a2 2 0 0 0 0-4zM14 7v10",
  key: "M4 15a4 4 0 1 0 8 0 4 4 0 1 0-8 0M11 12l9-9M17 6l2 2M15 8l2 2",
  jar: "M7 3h10v3H7zM6 6h12l-1 14a1 1 0 0 1-1 1H8a1 1 0 0 1-1-1z",
  copy: "M8 8h12v12H8zM4 16V4h12",
};

/** Dark plate so red / amber type always has contrast (orange is a warm theme). */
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

/** Round icon node with a label (browser / server / attacker). */
export const Node: React.FC<{ d: string; label: string; col?: string; size?: number; glow?: number; sub?: string }> = ({ d, label, col = c.accent, size = 150, glow = 0, sub }) => (
  <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 10, width: size + 40 }}>
    <div style={{ width: size, height: size, borderRadius: size / 2, background: brand.t.code, border: `3px solid ${col}`, display: "flex", alignItems: "center", justifyContent: "center", boxShadow: `0 0 ${12 + 26 * glow}px ${alpha(col, 0.25 + 0.4 * glow)}` }}>
      <Svg d={d} col={col} size={size * 0.56} />
    </div>
    <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, letterSpacing: 3, color: c.text }}>{label}</span>
    {sub ? <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 19, letterSpacing: 1, color: c.muted, whiteSpace: "nowrap" }}>{sub}</span> : null}
  </div>
);

/** The cookie token that travels (ticket shape with a cookie icon + id). */
export const Token: React.FC<{ text?: string; col?: string; scale?: number; glow?: number }> = ({ text = "sid=7f3a9c", col = c.accent, scale = 1, glow = 1 }) => (
  <div style={{ display: "inline-flex", alignItems: "center", gap: 10, padding: "8px 16px 8px 10px", borderRadius: 14, background: col, boxShadow: `0 0 ${18 * glow}px ${alpha(col, 0.85)}`, transform: `scale(${scale})`, transformOrigin: "center", whiteSpace: "nowrap" }}>
    <Svg d={I.cookie} col={c.bg} size={34} sw={2.2} />
    <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, color: c.bg }}>{text}</span>
  </div>
);

/** Code-ish line used for headers. */
export const CodeLine: React.FC<{ k: string; v: string; on: number; col?: string; size?: number }> = ({ k, v, on, col = c.accent, size = 32 }) => (
  <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, whiteSpace: "nowrap", padding: "6px 12px", borderRadius: 10, background: on > 0.5 ? alpha(col, 0.14) : "transparent", border: `2px solid ${on > 0.5 ? alpha(col, 0.7) : "transparent"}`, opacity: lerp(0.45, 1, Math.min(1, on)) }}>
    <span style={{ color: on > 0.5 ? col : c.muted }}>{k}</span>
    <span style={{ color: on > 0.5 ? c.text : ink(0.45) }}>{v}</span>
  </div>
);
