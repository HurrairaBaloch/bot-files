// Dark motion-graphics kit (Cloud X Berry-like presentation, our own design). 16:9.
import React, { useEffect, useState } from "react";
import { AbsoluteFill, Audio, continueRender, delayRender, Sequence, staticFile, useCurrentFrame } from "remotion";
import { clamp, eOut, pop, prog } from "../../lib";
import { data as DATA, sceneOf, wf } from "./timeline";
import script from "./script.json";

export const C = {
  bg: "#050507", card: "#0C0F15", card2: "#121722", line: "#252C3B", text: "#F4F6FA", soft: "#8C95A8",
  purple: "#A774FF", cyan: "#2DE2E6", green: "#4ADE80", red: "#F43F5E", orange: "#FB923C", yellow: "#FACC15",
};
export type Tone = "cyan" | "green" | "purple" | "red" | "orange" | "gray" | "yellow";
export const TONE: Record<Tone, [string, string, string]> = {
  cyan: ["#8EF7F2", "#19C3D3", "#2DE2E6"],
  green: ["#B4F7CB", "#2FC873", "#4ADE80"],
  purple: ["#D2B6FF", "#8752F0", "#A774FF"],
  red: ["#FFA3B1", "#E0244B", "#F43F5E"],
  orange: ["#FFCB94", "#F2711A", "#FB923C"],
  yellow: ["#FFF0A0", "#E7B40C", "#FACC15"],
  gray: ["#3B4354", "#262C38", "#59627A"],
};
export const F = { sans: "'Inter', sans-serif", mono: "'JetBrains Mono', monospace" };

const faces: [string, string, string][] = [
  ["Inter", "fonts/inter-latin-500-normal.woff2", "500"],
  ["Inter", "fonts/inter-latin-700-normal.woff2", "700"],
  ["Inter", "fonts/inter-latin-800-normal.woff2", "800"],
  ["JetBrains Mono", "fonts/jetbrains-mono-latin-500-normal.woff2", "500"],
  ["JetBrains Mono", "fonts/jetbrains-mono-latin-700-normal.woff2", "700"],
];
const Fonts: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [h] = useState(() => delayRender("fonts"));
  useEffect(() => {
    Promise.all(faces.map(([fam, p, w]) => new FontFace(fam, `url(${staticFile(p)})`, { weight: w }).load().then((f) => document.fonts.add(f))))
      .catch((e) => console.error(e)).finally(() => continueRender(h));
  }, [h]);
  return <>{children}</>;
};

/** relative frame inside scene when word is spoken (minus 3f lead); fallback fb */
export const at = (id: string, word: string, nth = 0, fb = 0) => {
  try { return wf(id, word, nth) - sceneOf(id).startFrame - 3; } catch { return fb; }
};
export const slen = (id: string) => { const s = sceneOf(id); return s.endFrame - s.startFrame; };

/** springy pop-in at frame a */
export const Pop: React.FC<{ at: number; x?: number; y?: number; children: React.ReactNode; style?: React.CSSProperties; from?: number }> = ({ at: a, x, y, children, style, from = 0.7 }) => {
  const f = useCurrentFrame();
  const p = pop(f, a, 180, 16);
  return <div style={{ position: "absolute", left: x, top: y, opacity: clamp(p * 2.5), transform: `scale(${from + (1 - from) * p})`, ...style }}>{children}</div>;
};
export const Fade: React.FC<{ at: number; x?: number; y?: number; children: React.ReactNode; style?: React.CSSProperties; dy?: number }> = ({ at: a, x, y, children, style, dy = 18 }) => {
  const f = useCurrentFrame();
  const p = prog(f, a, 10);
  return <div style={{ position: "absolute", left: x, top: y, opacity: p, transform: `translateY(${(1 - p) * dy}px)`, ...style }}>{children}</div>;
};

/** headline: white bold, *accent* words purple */
export const Head: React.FC<{ text: string }> = ({ text }) => {
  const f = useCurrentFrame();
  const p = prog(f, 0, 10);
  const parts = text.split(/(\*[^*]+\*)/).filter(Boolean);
  return (
    <div style={{ position: "absolute", left: 0, right: 0, top: 64, textAlign: "center", opacity: p, transform: `translateY(${(1 - p) * 14}px)` }}>
      <span style={{ fontFamily: F.sans, fontWeight: 800, fontSize: 62, letterSpacing: -1.5, color: C.text }}>
        {parts.map((s, i) => s.startsWith("*") ? <span key={i} style={{ color: C.purple }}>{s.slice(1, -1)}</span> : <span key={i}>{s}</span>)}
      </span>
    </div>
  );
};

/** glowing gradient tile */
export const Tile: React.FC<{ x: number; y: number; w: number; h: number; tone?: Tone; at: number; label?: React.ReactNode; sub?: React.ReactNode; icon?: React.ReactNode; size?: number; glow?: number; dark?: boolean }> = ({ x, y, w, h, tone = "cyan", at: a, label, sub, icon, size = 30, glow = 1, dark = true }) => {
  const [t1, t2, g] = TONE[tone];
  const ink = tone === "gray" ? C.text : dark ? "#06141A" : "#fff";
  return (
    <Pop at={a} x={x} y={y}>
      <div style={{ width: w, height: h, boxSizing: "border-box", borderRadius: 16, background: `linear-gradient(180deg, ${t1}, ${t2})`, boxShadow: `0 0 ${46 * glow}px ${g}55, inset 0 2px 0 rgba(255,255,255,0.45)`, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 8, color: ink, textAlign: "center", padding: 10 }}>
        {icon}
        {label && <div style={{ fontFamily: F.mono, fontWeight: 700, fontSize: size, letterSpacing: 1.5, lineHeight: 1.1 }}>{label}</div>}
        {sub && <div style={{ fontFamily: F.sans, fontWeight: 700, fontSize: size * 0.62, opacity: 0.8 }}>{sub}</div>}
      </div>
    </Pop>
  );
};

/** dark window card with three dots */
export const Win: React.FC<{ x: number; y: number; w: number; h: number; at: number; title?: string; children?: React.ReactNode; border?: string; pad?: number }> = ({ x, y, w, h, at: a, title, children, border = C.line, pad = 28 }) => (
  <Pop at={a} x={x} y={y} from={0.92}>
    <div style={{ width: w, height: h, boxSizing: "border-box", borderRadius: 20, background: C.card, border: `2px solid ${border}`, boxShadow: border !== C.line ? `0 0 40px ${border}40` : "0 20px 60px rgba(0,0,0,0.6)", overflow: "hidden" }}>
      <div style={{ height: 46, display: "flex", alignItems: "center", gap: 9, padding: "0 18px", borderBottom: `1px solid ${C.line}`, background: C.card2 }}>
        {["#F87171", "#FBBF24", "#34D399"].map((c) => <div key={c} style={{ width: 13, height: 13, borderRadius: 13, background: c }} />)}
        {title && <div style={{ marginLeft: 12, fontFamily: F.mono, fontSize: 20, color: C.soft }}>{title}</div>}
      </div>
      <div style={{ padding: pad, position: "relative", height: h - 46, boxSizing: "border-box" }}>{children}</div>
    </div>
  </Pop>
);

export const T: React.FC<{ children: React.ReactNode; size?: number; color?: string; w?: number; mono?: boolean; style?: React.CSSProperties }> = ({ children, size = 34, color = C.text, w = 800, mono, style }) => (
  <div style={{ fontFamily: mono ? F.mono : F.sans, fontWeight: w, fontSize: size, color, lineHeight: 1.2, letterSpacing: mono ? 0.5 : -0.5, ...style }}>{children}</div>
);

export const Pill: React.FC<{ x: number; y: number; at: number; tone?: Tone; children: React.ReactNode; size?: number }> = ({ x, y, at: a, tone = "cyan", children, size = 30 }) => {
  const g = TONE[tone][2];
  return (
    <Pop at={a} x={x} y={y}>
      <div style={{ whiteSpace: "nowrap", padding: "12px 26px", borderRadius: 999, border: `2px solid ${g}`, background: `${g}1F`, color: C.text, fontFamily: F.sans, fontWeight: 800, fontSize: size, boxShadow: `0 0 30px ${g}35` }}>{children}</div>
    </Pop>
  );
};

/** centered big word */
export const Big: React.FC<{ y: number; at: number; text: string; tone?: Tone; size?: number; sub?: string }> = ({ y, at: a, text, tone = "cyan", size = 150, sub }) => {
  const g = TONE[tone][2];
  return (
    <>
      <Pop at={a} x={0} y={y} style={{ width: 1920, textAlign: "center" }}>
        <div style={{ fontFamily: F.sans, fontWeight: 800, fontSize: size, letterSpacing: -4, color: g, textShadow: `0 0 50px ${g}80` }}>{text}</div>
      </Pop>
      {sub && <Fade at={a + 12} x={0} y={y + size * 1.25} style={{ width: 1920, textAlign: "center" }}><T size={42} color={C.soft} w={700}>{sub}</T></Fade>}
    </>
  );
};

/* ---------- icons (simple strokes) ---------- */
type IP = { s?: number; c?: string };
const sv = (s: number, c: string, kids: React.ReactNode) => (
  <svg width={s} height={s} viewBox="0 0 48 48" fill="none" stroke={c} strokeWidth={3.4} strokeLinecap="round" strokeLinejoin="round">{kids}</svg>
);
export const I = {
  pot: ({ s = 56, c = "#06141A" }: IP) => sv(s, c, <><path d="M8 20h32v12a8 8 0 0 1-8 8H16a8 8 0 0 1-8-8z" /><path d="M4 20h40M18 14c0-3 2-3 2-6M26 14c0-3 2-3 2-6" /></>),
  bowl: ({ s = 56, c = "#06141A" }: IP) => sv(s, c, <><path d="M6 22h36a18 14 0 0 1-36 0z" /><path d="M14 22c2-6 6-8 10-8s8 2 10 8M18 40h12" /></>),
  cup: ({ s = 56, c = "#06141A" }: IP) => sv(s, c, <><path d="M8 18h26v12a10 10 0 0 1-10 10h-6A10 10 0 0 1 8 30z" /><path d="M34 22h3a5 5 0 0 1 0 10h-3M16 8c0 3 2 3 2 6M24 8c0 3 2 3 2 6" /></>),
  user: ({ s = 56, c = "#06141A" }: IP) => sv(s, c, <><circle cx="24" cy="16" r="8" /><path d="M8 42c2-9 8-13 16-13s14 4 16 13" /></>),
  file: ({ s = 56, c = "#06141A" }: IP) => sv(s, c, <><path d="M12 4h16l10 10v30H12z" /><path d="M28 4v10h10M18 26h14M18 34h14" /></>),
  photo: ({ s = 56, c = "#06141A" }: IP) => sv(s, c, <><rect x="5" y="9" width="38" height="30" rx="4" /><circle cx="17" cy="20" r="4" /><path d="M5 34l11-10 9 8 6-5 12 9" /></>),
  server: ({ s = 56, c = "#06141A" }: IP) => sv(s, c, <><rect x="7" y="6" width="34" height="14" rx="3" /><rect x="7" y="26" width="34" height="14" rx="3" /><path d="M14 13h2M14 33h2M24 13h10M24 33h10" /></>),
  db: ({ s = 56, c = "#06141A" }: IP) => sv(s, c, <><ellipse cx="24" cy="10" rx="15" ry="5" /><path d="M9 10v28c0 3 7 5 15 5s15-2 15-5V10M9 24c0 3 7 5 15 5s15-2 15-5" /></>),
  lock: ({ s = 56, c = "#06141A" }: IP) => sv(s, c, <><rect x="9" y="21" width="30" height="22" rx="4" /><path d="M15 21v-6a9 9 0 0 1 18 0v6M24 30v5" /></>),
  clock: ({ s = 56, c = "#06141A" }: IP) => sv(s, c, <><circle cx="24" cy="24" r="18" /><path d="M24 13v12l8 5" /></>),
  brain: ({ s = 56, c = "#06141A" }: IP) => sv(s, c, <><circle cx="24" cy="24" r="17" /><circle cx="17" cy="19" r="2.5" /><circle cx="31" cy="19" r="2.5" /><circle cx="24" cy="31" r="2.5" /><path d="M17 19l7 12 7-12M17 19h14" /></>),
  globe: ({ s = 56, c = "#06141A" }: IP) => sv(s, c, <><circle cx="24" cy="24" r="18" /><path d="M6 24h36M24 6c6 6 6 30 0 36M24 6c-6 6-6 30 0 36" /></>),
  check: ({ s = 56, c = "#06141A" }: IP) => sv(s, c, <path d="M10 25l9 9 19-20" />),
  x: ({ s = 56, c = "#06141A" }: IP) => sv(s, c, <path d="M12 12l24 24M36 12L12 36" />),
};

/** CPU core chip */
export const Chip: React.FC<{ x: number; y: number; s?: number; at: number; label?: string; tone?: Tone; busy?: number }> = ({ x, y, s = 180, at: a, label = "CORE", tone = "cyan", busy = 0 }) => {
  const f = useCurrentFrame();
  const g = TONE[tone][2];
  const pins = [0.2, 0.4, 0.6, 0.8];
  const pulse = busy ? 0.6 + 0.4 * Math.sin(f / 4) : 1;
  return (
    <Pop at={a} x={x} y={y}>
      <div style={{ position: "relative", width: s, height: s }}>
        {pins.map((p) => (
          <React.Fragment key={p}>
            <div style={{ position: "absolute", left: p * s - 4, top: -16, width: 8, height: 16, background: g, opacity: 0.7, borderRadius: 2 }} />
            <div style={{ position: "absolute", left: p * s - 4, bottom: -16, width: 8, height: 16, background: g, opacity: 0.7, borderRadius: 2 }} />
            <div style={{ position: "absolute", top: p * s - 4, left: -16, width: 16, height: 8, background: g, opacity: 0.7, borderRadius: 2 }} />
            <div style={{ position: "absolute", top: p * s - 4, right: -16, width: 16, height: 8, background: g, opacity: 0.7, borderRadius: 2 }} />
          </React.Fragment>
        ))}
        <div style={{ position: "absolute", inset: 0, borderRadius: 18, background: C.card2, border: `3px solid ${g}`, boxShadow: `0 0 ${50 * pulse}px ${g}66`, display: "flex", alignItems: "center", justifyContent: "center" }}>
          <div style={{ width: s * 0.56, height: s * 0.56, borderRadius: 10, background: `linear-gradient(180deg, ${TONE[tone][0]}, ${TONE[tone][1]})`, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: F.mono, fontWeight: 700, fontSize: s * 0.12, color: "#06141A", textAlign: "center" }}>{label}</div>
        </div>
      </div>
    </Pop>
  );
};

/** chef figure */
export const Cook: React.FC<{ x: number; y: number; at: number; tone?: Tone; s?: number; label?: string }> = ({ x, y, at: a, tone = "cyan", s = 200, label }) => {
  const g = TONE[tone][2];
  return (
    <Pop at={a} x={x} y={y}>
      <svg width={s} height={s * 1.15} viewBox="0 0 100 115">
        <path d="M30 30 a12 12 0 0 1 8-20 a14 14 0 0 1 24 0 a12 12 0 0 1 8 20 v8 h-40z" fill="#F4F6FA" />
        <circle cx="50" cy="52" r="14" fill={g} />
        <path d="M22 112 c2-26 14-38 28-38 s26 12 28 38z" fill={g} opacity={0.9} />
        <path d="M44 80 l6 10 6-10" stroke="#06141A" strokeWidth={3} fill="none" />
      </svg>
      {label && <div style={{ textAlign: "center", fontFamily: F.mono, fontWeight: 700, fontSize: 24, color: C.soft, marginTop: 6 }}>{label}</div>}
    </Pop>
  );
};

/** timeline lane: segs [t0,t1,tone,label,wait?] in 0..1; draws as playhead passes from frame a over d frames */
export type Seg = [number, number, Tone, string?, boolean?];
export const Lane: React.FC<{ x: number; y: number; w: number; h?: number; segs: Seg[]; a: number; d: number; label?: string; showHead?: boolean; full?: boolean; dim?: number }> = ({ x, y, w, h = 64, segs, a, d, label, showHead = true, full = false, dim = 1 }) => {
  const f = useCurrentFrame();
  const p = full ? 1 : clamp((f - a) / d);
  const op = full ? dim : clamp((f - a + 8) / 8) * dim;
  return (
    <div style={{ position: "absolute", left: x, top: y, opacity: op }}>
      {label && <div style={{ position: "absolute", left: -230, width: 210, top: h / 2 - 18, textAlign: "right", fontFamily: F.mono, fontWeight: 700, fontSize: 26, color: C.soft }}>{label}</div>}
      <div style={{ position: "relative", width: w, height: h, borderRadius: 12, background: C.card, border: `2px solid ${C.line}` }}>
        {segs.map(([t0, t1, tone, lab, wait], i) => {
          if (p <= t0) return null;
          const e = Math.min(p, t1);
          const [c1, c2, g] = TONE[tone];
          const style: React.CSSProperties = wait
            ? { background: `repeating-linear-gradient(135deg, ${g}33 0 10px, transparent 10px 20px)`, border: `2px dashed ${g}aa` }
            : { background: `linear-gradient(180deg, ${c1}, ${c2})`, boxShadow: `0 0 18px ${g}55` };
          return (
            <div key={i} style={{ position: "absolute", left: t0 * w + 2, width: Math.max(0, (e - t0) * w - 4), top: 6, bottom: 6, borderRadius: 8, overflow: "hidden", display: "flex", alignItems: "center", justifyContent: "center", boxSizing: "border-box", ...style }}>
              {lab && (t1 - t0) * w > 60 && <span style={{ fontFamily: F.mono, fontWeight: 700, fontSize: 21, color: wait ? C.text : "#06141A", whiteSpace: "nowrap" }}>{lab}</span>}
            </div>
          );
        })}
        {showHead && !full && p > 0 && p < 1 && <div style={{ position: "absolute", left: p * w - 2, top: -12, bottom: -12, width: 4, borderRadius: 4, background: "#fff", boxShadow: "0 0 14px #fff" }} />}
      </div>
    </div>
  );
};

/** svg arrow drawn from (x1,y1) to (x2,y2) */
export const Arrow: React.FC<{ x1: number; y1: number; x2: number; y2: number; at: number; color?: string; dur?: number; w?: number }> = ({ x1, y1, x2, y2, at: a, color = C.soft, dur = 12, w = 4 }) => {
  const f = useCurrentFrame();
  const p = prog(f, a, dur);
  if (p <= 0) return null;
  const ex = x1 + (x2 - x1) * p, ey = y1 + (y2 - y1) * p;
  const ang = Math.atan2(y2 - y1, x2 - x1);
  const hs = 16;
  return (
    <svg style={{ position: "absolute", left: 0, top: 0 }} width={1920} height={1080}>
      <line x1={x1} y1={y1} x2={ex} y2={ey} stroke={color} strokeWidth={w} strokeLinecap="round" />
      {p > 0.95 && <path d={`M${x2} ${y2} L${x2 - hs * Math.cos(ang - 0.45)} ${y2 - hs * Math.sin(ang - 0.45)} M${x2} ${y2} L${x2 - hs * Math.cos(ang + 0.45)} ${y2 - hs * Math.sin(ang + 0.45)}`} stroke={color} strokeWidth={w} strokeLinecap="round" />}
    </svg>
  );
};

/** bar that fills from frame a over d (track hidden until it starts, so it is never an empty bar) */
export const Bar: React.FC<{ x: number; y: number; w: number; h?: number; a: number; d: number; tone?: Tone; to?: number }> = ({ x, y, w, h = 16, a, d, tone = "cyan", to = 1 }) => {
  const f = useCurrentFrame();
  const p = 0.08 + 0.92 * prog(f, a, d, (t) => t);
  const [c1, c2] = TONE[tone];
  return (
    <div style={{ position: "absolute", left: x, top: y, width: w, height: h, borderRadius: h, background: C.card2, border: `1px solid ${C.line}`, overflow: "hidden", opacity: clamp((f - a + 4) / 6) }}>
      <div style={{ width: `${p * to * 100}%`, height: "100%", background: `linear-gradient(90deg, ${c2}, ${c1})` }} />
    </div>
  );
};

/* ---------- shell ---------- */
const BG: React.FC = () => (
  <AbsoluteFill style={{ background: C.bg }}>
    <div style={{ position: "absolute", inset: 0, background: "radial-gradient(ellipse at 50% 55%, #11131C 0%, #050507 70%)" }} />
  </AbsoluteFill>
);
const Mark: React.FC = () => (
  <div style={{ position: "absolute", right: 40, top: 36, width: 50, height: 50, borderRadius: 12, background: "linear-gradient(180deg,#C2A0FF,#7C3AED)", display: "flex", alignItems: "center", justifyContent: "center", fontFamily: F.mono, fontWeight: 700, fontSize: 22, color: "#fff", boxShadow: "0 0 24px #7C3AED66" }}>{"{B}"}</div>
);
const HEADS: Record<string, string> = Object.fromEntries((script as { scenes: { id: string; head: string }[] }).scenes.map((s) => [s.id, s.head]));

export const Seq: React.FC<{ id: string; children: React.ReactNode }> = ({ id, children }) => {
  const s = sceneOf(id);
  const len = s.endFrame - s.startFrame;
  return (
    <Sequence from={s.startFrame} durationInFrames={len}>
      <SceneFade len={len} first={s.startFrame === 0} last={s.endFrame >= DATA.durationInFrames}>
        {children}
        <Head text={HEADS[id] ?? ""} />
      </SceneFade>
    </Sequence>
  );
};
const SceneFade: React.FC<{ len: number; first: boolean; last: boolean; children: React.ReactNode }> = ({ len, first, last, children }) => {
  const f = useCurrentFrame();
  const enter = first ? 1 : prog(f, 0, 6);
  const exit = last ? 1 : 1 - prog(f, len - 5, 5, (x) => x);
  return <AbsoluteFill style={{ opacity: Math.min(enter, exit) }}>{children}</AbsoluteFill>;
};

export type Cue = { f: number; s: "tick" | "pop" | "whoosh" | "buzz" | "chime" | "click"; v?: number };
export const Shell: React.FC<{ cues: Cue[]; children: React.ReactNode }> = ({ cues, children }) => {
  const all: Cue[] = [...DATA.scenes.slice(1).map((s) => ({ f: s.startFrame - 2, s: "whoosh" as const, v: 0.12 })), ...cues];
  return (
    <Fonts>
      <AbsoluteFill>
        <BG />
        {children}
        <Mark />
        <Audio src={staticFile(`audio/${DATA.id}-vo.mp3`)} volume={1} />
        <Audio src={staticFile("audio/bed.mp3")} volume={0.07} loop />
        {all.filter((q) => q.f >= 0).map((q, i) => (
          <Sequence key={i} from={q.f} durationInFrames={40}><Audio src={staticFile(`audio/sfx/${q.s}.wav`)} volume={q.v ?? 0.4} /></Sequence>
        ))}
      </AbsoluteFill>
    </Fonts>
  );
};
export { eOut };
