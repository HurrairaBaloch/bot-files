import React from "react";
import { alpha, brand, ink } from "../../brand";
import { lerp, prog } from "../../lib";
import { card as uiCard, Mono } from "../../ui";
const card = (g = 0, t?: string): React.CSSProperties => ({ ...uiCard(g, t), backdropFilter: undefined });
import { c } from "./Shell16";
import { sceneOf, wf } from "./timeline";

/** frame of `word` relative to the start of scene `id` */
export const at = (id: string, word: string, nth = 0) => wf(id, word, nth) - sceneOf(id).startFrame;
export const len = (id: string) => sceneOf(id).endFrame - sceneOf(id).startFrame;

export type Health = "up" | "slow" | "down" | "drain" | "off";
export const tone = (h: Health, on = false) =>
  h === "down" ? c.red : h === "slow" ? c.amber : h === "drain" ? c.amber : h === "off" ? ink(0.25) : on ? c.accent : ink(0.28);

/** Server card: name, status, load bar, optional count. */
export const Server: React.FC<{
  x: number; y: number; w?: number; h?: number; name: string; health?: Health; load?: number; count?: number | string; on?: boolean; p?: number; sub?: string; children?: React.ReactNode;
}> = ({ x, y, w = 260, h = 150, name, health = "up", load, count, on = false, p = 1, sub, children }) => {
  const t = tone(health, on);
  const status = health === "down" ? "DOWN" : health === "slow" ? "BUSY" : health === "drain" ? "DRAINING" : health === "off" ? "REMOVED" : "HEALTHY";
  return (
    <div
      style={{
        position: "absolute", left: x, top: y, width: w, height: h, boxSizing: "border-box", ...card(on || health !== "up" ? 0.5 : 0, t),
        borderColor: t, borderWidth: 2.5, padding: "16px 20px", opacity: p * (health === "off" ? 0.55 : 1), transform: `scale(${lerp(0.94, on ? 1.03 : 1, p)})`,
        background: health === "down" ? alpha(c.red, 0.12) : on ? alpha(c.accent, 0.1) : undefined,
      }}
    >
      <div style={{ display: "flex", alignItems: "center", gap: 12 }}>
        <svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke={t === ink(0.28) ? c.text : t} strokeWidth="2" strokeLinecap="round">
          <rect x="3" y="4" width="18" height="7" rx="2" /><rect x="3" y="13" width="18" height="7" rx="2" /><path d="M7 7.5h.01M7 16.5h.01" />
        </svg>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 36, color: c.text, letterSpacing: -1 }}>{name}</div>
        <div style={{ flex: 1 }} />
        {count !== undefined && <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: t === ink(0.28) ? c.text : t }}>{count}</div>}
      </div>
      <Mono size={18} color={health === "up" ? c.muted : t} weight={700} spacing={3}>{sub ?? status}</Mono>
      {load !== undefined && (
        <div style={{ marginTop: 14, height: 14, borderRadius: 7, background: ink(0.08), overflow: "hidden" }}>
          <div style={{ width: `${Math.min(1, load) * 100}%`, height: "100%", borderRadius: 7, background: load > 0.85 ? c.red : load > 0.6 ? c.amber : c.accent }} />
        </div>
      )}
      {children}
    </div>
  );
};

/** The balancer node. */
export const LB: React.FC<{ x: number; y: number; w?: number; h?: number; label?: string; sub?: string; p?: number; glow?: number; col?: string }> = ({
  x, y, w = 340, h = 120, label = "LOAD BALANCER", sub, p = 1, glow = 0.5, col,
}) => (
  <div
    style={{
      position: "absolute", left: x, top: y, width: w, height: h, boxSizing: "border-box", ...card(glow, col ?? c.accent), borderColor: col ?? c.accent, borderWidth: 2.5,
      display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 6, opacity: p, transform: `scale(${lerp(0.94, 1, p)})`,
    }}
  >
    <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
      <div style={{ width: 18, height: 18, borderRadius: 18, background: col ?? c.accent, boxShadow: `0 0 16px ${col ?? c.accent}` }} />
      <Mono size={26} color={c.text} weight={700} spacing={3}>{label}</Mono>
    </div>
    {sub && <Mono size={20} color={col ?? c.accent} weight={700} spacing={1}>{sub}</Mono>}
  </div>
);

/** A request dot travelling a→b during [from, from+dur]. */
export const Dot: React.FC<{ f: number; from: number; dur: number; x1: number; y1: number; x2: number; y2: number; col?: string; size?: number }> = ({
  f, from, dur, x1, y1, x2, y2, col = c.accent, size = 18,
}) => {
  if (f < from || f > from + dur + 2) return null;
  const t = prog(f, from, dur, (v) => v);
  return (
    <div
      style={{
        position: "absolute", left: lerp(x1, x2, t) - size / 2, top: lerp(y1, y2, t) - size / 2, width: size, height: size, borderRadius: size,
        background: col, boxShadow: `0 0 14px ${alpha(col, 0.8)}`, opacity: Math.min(1, (1 - t) * 6, t * 8 + 0.3),
      }}
    />
  );
};

/** Straight connector line (SVG overlay coordinates). */
export const Wire: React.FC<{ x1: number; y1: number; x2: number; y2: number; col?: string; w?: number; dash?: boolean; p?: number }> = ({ x1, y1, x2, y2, col, w = 3, dash, p = 1 }) => (
  <line x1={x1} y1={y1} x2={lerp(x1, x2, p)} y2={lerp(y1, y2, p)} stroke={col ?? ink(0.22)} strokeWidth={w} strokeDasharray={dash ? "10 10" : undefined} strokeLinecap="round" />
);

/** Crimson strike line with a DARK label (house rule: dark text on the crimson). */
export const Strike: React.FC<{ x: number; y: number; w: number; label: string; p: number; rot?: number }> = ({ x, y, w, label, p, rot = -6 }) => (
  <div style={{ position: "absolute", left: x, top: y, width: w, height: 0, transform: `rotate(${rot}deg)`, opacity: p > 0 ? 1 : 0 }}>
    <div style={{ position: "absolute", left: 0, top: -4, width: w * p, height: 8, borderRadius: 4, background: c.red, boxShadow: `0 0 18px ${alpha(c.red, 0.6)}` }} />
    <div
      style={{
        position: "absolute", left: w / 2, top: -26, transform: `translateX(-50%) scale(${lerp(0.7, 1, Math.min(1, Math.max(0, (p - 0.6) / 0.4)))})`, opacity: Math.min(1, Math.max(0, (p - 0.6) / 0.4)),
        background: c.red, color: "#160A10", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, letterSpacing: 2, padding: "8px 18px", borderRadius: 10, whiteSpace: "nowrap",
      }}
    >
      {label}
    </div>
  </div>
);

/** Small mono pill. */
export const Pill: React.FC<{ text: string; col?: string; solid?: boolean; p?: number; size?: number; style?: React.CSSProperties }> = ({ text, col, solid, p = 1, size = 24, style }) => {
  const k = col ?? c.accent;
  return (
    <span
      style={{
        display: "inline-block", fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, letterSpacing: 2, whiteSpace: "nowrap",
        color: solid ? "#0C0816" : k, background: solid ? k : alpha(k, 0.12), border: `2px solid ${k}`, padding: "7px 16px", borderRadius: 12,
        opacity: p, transform: `scale(${lerp(0.75, 1, Math.min(1, p))})`, ...style,
      }}
    >
      {text}
    </span>
  );
};

export const Laptop: React.FC<{ x: number; y: number; p?: number; col?: string; label?: string }> = ({ x, y, p = 1, col, label }) => (
  <div style={{ position: "absolute", left: x, top: y, width: 120, textAlign: "center", opacity: p }}>
    <svg width="72" height="60" viewBox="0 0 24 20" fill="none" stroke={col ?? c.text} strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round">
      <rect x="4" y="2" width="16" height="11" rx="1.5" /><path d="M1.5 17h21" />
    </svg>
    {label && <div><Mono size={18} color={c.muted} weight={700}>{label}</Mono></div>}
  </div>
);
