// Bright whiteboard / doodle look for the How Git Works long video (16:9). Local to this video.
// Cool mint paper + teal accent — distinct from Rate Limiting's warm cream + blue.
import React, { useEffect, useMemo, useState } from "react";
import { AbsoluteFill, Audio, continueRender, delayRender, Sequence, staticFile, useCurrentFrame } from "remotion";
import { clamp, eOut, FPS, pop, prog, VideoData, Word } from "../../lib";
import { data as DATA, sceneOf, wf } from "./timeline";

export const W = 1920, H = 1080;
export const C = {
  paper: "#F3FBF8", ink: "#1E2433", soft: "#5B6475", blue: "#0D9488", red: "#E5383B", green: "#16A34A",
  orange: "#F97316", yellow: "#FDE047", sky: "#CCFBF1", pink: "#FCE7F3", mint: "#D1FAE5", cream: "#FEF3C7", purple: "#7C3AED",
};
export const F = {
  marker: "'Permanent Marker', 'Inter', sans-serif",
  hand: "'Kalam', 'Inter', sans-serif",
  sans: "'Inter', sans-serif",
  mono: "'JetBrains Mono', monospace",
};

const faces: [string, string, string][] = [
  ["Inter", "fonts/inter-latin-700-normal.woff2", "700"],
  ["Inter", "fonts/inter-latin-800-normal.woff2", "800"],
  ["JetBrains Mono", "fonts/jetbrains-mono-latin-700-normal.woff2", "700"],
  ["Kalam", "fonts/kalam-latin-400-normal.woff2", "400"],
  ["Kalam", "fonts/kalam-latin-700-normal.woff2", "700"],
  ["Permanent Marker", "fonts/permanent-marker-latin-400-normal.woff2", "400"],
];
const Fonts: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [h] = useState(() => delayRender("wb fonts"));
  useEffect(() => {
    Promise.all(faces.map(([fam, p, w]) => new FontFace(fam, `url(${staticFile(p)})`, { weight: w }).load().then((f) => document.fonts.add(f))))
      .catch((e) => console.error(e)).finally(() => continueRender(h));
  }, [h]);
  return <>{children}</>;
};

/** relative frame (inside scene `id`) when `word` is spoken; fallback if not found */
export const at = (id: string, word: string, nth = 0, fb = 0) => {
  try { return wf(id, word, nth) - sceneOf(id).startFrame - 3; } catch { return fb; }
};

export const Paper: React.FC = () => (
  <AbsoluteFill style={{ background: C.paper }}>
    <div style={{ position: "absolute", inset: 0, backgroundImage: "radial-gradient(rgba(30,36,51,0.13) 1.6px, transparent 1.7px)", backgroundSize: "36px 36px" }} />
    <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 10, background: `linear-gradient(90deg, ${C.blue}, #0891B2, #22D3EE, ${C.green}, #84CC16, #FDE047)` }} />
  </AbsoluteFill>
);

/** springy pop-in */
export const Pop: React.FC<{ at: number; children: React.ReactNode; style?: React.CSSProperties; from?: number; rot?: number }> = ({ at: a, children, style, from = 0.6, rot = 0 }) => {
  const f = useCurrentFrame();
  const p = pop(f, a);
  return <div style={{ position: "absolute", opacity: clamp(p * 3), transform: `scale(${from + (1 - from) * p}) rotate(${rot}deg)`, ...style }}>{children}</div>;
};

/** marker title with a yellow highlighter swipe */
export const Title: React.FC<{ text: string; kicker?: string; color?: string; size?: number }> = ({ text, kicker, color = C.ink, size = 78 }) => {
  const f = useCurrentFrame();
  const sw = prog(f, 4, 14);
  return (
    <div style={{ position: "absolute", left: 90, top: 70 }}>
      {kicker && <div style={{ fontFamily: F.hand, fontWeight: 700, fontSize: 34, color: C.blue, marginBottom: -6 }}>{kicker}</div>}
      <div style={{ position: "relative", display: "inline-block" }}>
        <div style={{ position: "absolute", left: -10, bottom: 6, height: size * 0.42, width: `calc(${sw * 100}% + 20px)`, background: C.yellow, borderRadius: 8, transform: "rotate(-0.8deg)", opacity: 0.9 }} />
        <div style={{ position: "relative", fontFamily: F.marker, fontSize: size, color, lineHeight: 1.1, whiteSpace: "nowrap" }}>{text}</div>
      </div>
    </div>
  );
};

/** sticky note / doodle card */
export const Note: React.FC<{ x: number; y: number; w: number; h?: number; bg?: string; border?: string; at: number; rot?: number; children: React.ReactNode; pad?: number }> = ({ x, y, w, h, bg = "#fff", border = C.ink, at: a, rot = 0, children, pad = 26 }) => (
  <Pop at={a} rot={rot} style={{ left: x, top: y, width: w, height: h }}>
    <div style={{ width: "100%", height: h ? "100%" : undefined, boxSizing: "border-box", background: bg, border: `4px solid ${border}`, borderRadius: 22, padding: pad, boxShadow: `8px 8px 0 ${border}` }}>{children}</div>
  </Pop>
);

export const Hand: React.FC<{ children: React.ReactNode; size?: number; color?: string; weight?: number; style?: React.CSSProperties }> = ({ children, size = 44, color = C.ink, weight = 700, style }) => (
  <div style={{ fontFamily: F.hand, fontWeight: weight, fontSize: size, color, lineHeight: 1.15, ...style }}>{children}</div>
);
export const Big: React.FC<{ children: React.ReactNode; size?: number; color?: string; style?: React.CSSProperties }> = ({ children, size = 120, color = C.ink, style }) => (
  <div style={{ fontFamily: F.sans, fontWeight: 800, fontSize: size, color, letterSpacing: -3, lineHeight: 1, ...style }}>{children}</div>
);
export const Mono: React.FC<{ children: React.ReactNode; size?: number; color?: string; style?: React.CSSProperties }> = ({ children, size = 34, color = C.ink, style }) => (
  <div style={{ fontFamily: F.mono, fontWeight: 700, fontSize: size, color, ...style }}>{children}</div>
);

/** stamp (rotated outlined label) */
export const Stamp: React.FC<{ at: number; x: number; y: number; text: string; color?: string; size?: number; rot?: number }> = ({ at: a, x, y, text, color = C.red, size = 64, rot = -8 }) => {
  const f = useCurrentFrame();
  const p = pop(f, a, 260, 14);
  return (
    <div style={{ position: "absolute", left: x, top: y, opacity: clamp(p * 3), transform: `scale(${1.8 - 0.8 * p}) rotate(${rot}deg)`, fontFamily: F.marker, fontSize: size, color, border: `6px solid ${color}`, borderRadius: 16, padding: "4px 22px", background: "rgba(243,251,248,0.92)", whiteSpace: "nowrap" }}>{text}</div>
  );
};

/** hand-drawn arrow that draws itself */
export const Arrow: React.FC<{ x1: number; y1: number; x2: number; y2: number; at: number; color?: string; width?: number; dur?: number }> = ({ x1, y1, x2, y2, at: a, color = C.ink, width = 7, dur = 12 }) => {
  const f = useCurrentFrame();
  const p = prog(f, a, dur);
  const len = Math.hypot(x2 - x1, y2 - y1);
  const ang = Math.atan2(y2 - y1, x2 - x1);
  const hx = x2 - 30 * Math.cos(ang - 0.45), hy = y2 - 30 * Math.sin(ang - 0.45);
  const kx = x2 - 30 * Math.cos(ang + 0.45), ky = y2 - 30 * Math.sin(ang + 0.45);
  return (
    <svg style={{ position: "absolute", left: 0, top: 0 }} width={W} height={H}>
      <path d={`M${x1} ${y1} L${x2} ${y2}`} stroke={color} strokeWidth={width} strokeLinecap="round" fill="none" strokeDasharray={len} strokeDashoffset={len * (1 - p)} />
      {p > 0.95 && <path d={`M${hx} ${hy} L${x2} ${y2} L${kx} ${ky}`} stroke={color} strokeWidth={width} strokeLinecap="round" strokeLinejoin="round" fill="none" />}
    </svg>
  );
};

export const Server: React.FC<{ x: number; y: number; label?: string; color?: string; at: number; scale?: number; children?: React.ReactNode }> = ({ x, y, label, color = C.blue, at: a, scale = 1, children }) => (
  <Pop at={a} style={{ left: x, top: y, transform: `scale(${scale})` }}>
    <div style={{ width: 170, display: "flex", flexDirection: "column", alignItems: "center" }}>
      <svg width="150" height="150" viewBox="0 0 100 100">
        {[10, 40, 70].map((yy) => (
          <g key={yy}><rect x="12" y={yy} width="76" height="24" rx="5" fill="#fff" stroke={C.ink} strokeWidth="4" /><circle cx="26" cy={yy + 12} r="4" fill={color} /><line x1="40" y1={yy + 12} x2="76" y2={yy + 12} stroke={C.ink} strokeWidth="3" /></g>
        ))}
      </svg>
      {label && <Hand size={34}>{label}</Hand>}
      {children}
    </div>
  </Pop>
);

export const Person: React.FC<{ x: number; y: number; color?: string; at: number; size?: number; label?: string }> = ({ x, y, color = C.orange, at: a, size = 130, label }) => (
  <Pop at={a} style={{ left: x, top: y }}>
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center" }}>
      <svg width={size} height={size} viewBox="0 0 100 100">
        <circle cx="50" cy="30" r="20" fill={color} stroke={C.ink} strokeWidth="4" />
        <path d="M15 95 Q15 58 50 58 Q85 58 85 95 Z" fill={color} stroke={C.ink} strokeWidth="4" />
      </svg>
      {label && <Hand size={32}>{label}</Hand>}
    </div>
  </Pop>
);

/* --------------------------------------------------------------- top bar + captions */
const TopBar: React.FC<{ data: VideoData }> = ({ data }) => {
  const f = useCurrentFrame();
  const fill = clamp(f / data.durationInFrames);
  return (
    <div style={{ position: "absolute", right: 70, top: 34, display: "flex", alignItems: "center", gap: 16 }}>
      <div style={{ fontFamily: F.sans, fontWeight: 800, fontSize: 22, letterSpacing: 2, color: "#fff", background: C.ink, padding: "6px 14px", borderRadius: 8 }}>HOW GIT WORKS</div>
      <div style={{ width: 160, height: 10, borderRadius: 6, background: "rgba(30,36,51,0.12)", overflow: "hidden" }}><div style={{ width: `${fill * 100}%`, height: "100%", background: C.blue }} /></div>
    </div>
  );
};

type Chunk = { words: Word[]; start: number; end: number };
const buildChunks = (words: Word[]): Chunk[] => {
  const out: Chunk[] = [];
  let cur: Word[] = [];
  words.forEach((w, i) => {
    cur.push(w);
    const nxt = words[i + 1];
    const brk = /[.?!,;:]$/.test(w.text) || !nxt || nxt.scene !== w.scene || cur.length >= 7;
    if (brk && (cur.length >= 2 || !nxt || nxt.scene !== w.scene)) { out.push({ words: cur, start: cur[0].start, end: w.end }); cur = []; }
  });
  if (cur.length) out.push({ words: cur, start: cur[0].start, end: cur[cur.length - 1].end });
  return out;
};
const Captions: React.FC<{ data: VideoData }> = ({ data }) => {
  const CH = useMemo(() => buildChunks(data.words), [data]);
  const t = useCurrentFrame() / FPS;
  if (t > data.durationInFrames / FPS - 20) return null;
  const idx = CH.findIndex((ch, i) => { const n = CH[i + 1]; const until = n ? Math.min(ch.end + 0.45, n.start - 0.02) : ch.end + 0.8; return t >= ch.start - 0.05 && t < until; });
  if (idx < 0) return null;
  const ch = CH[idx];
  const shown = ch.words.filter((w) => t >= w.start - 0.02);
  if (!shown.length) return null;
  const age = eOut(clamp(((t - ch.start + 0.05) * FPS) / 5));
  return (
    <div style={{ position: "absolute", left: 120, right: 120, top: 920, display: "flex", justifyContent: "center" }}>
      <div style={{ opacity: age, background: "#fff", border: `4px solid ${C.ink}`, borderRadius: 20, padding: "8px 28px 12px", boxShadow: `6px 6px 0 ${C.ink}`, whiteSpace: "nowrap" }}>
        {shown.map((w, i) => (
          <span key={i} style={{ fontFamily: F.sans, fontWeight: 800, fontSize: 46, letterSpacing: -1, color: w.key ? C.blue : C.ink, margin: "0 8px", display: "inline-block" }}>{w.text.replace(/[.,;:]+$/, "")}</span>
        ))}
      </div>
    </div>
  );
};

export const Seq: React.FC<{ id: string; children: React.ReactNode }> = ({ id, children }) => {
  const s = sceneOf(id);
  const len = s.endFrame - s.startFrame;
  return (
    <Sequence from={s.startFrame} durationInFrames={len}>
      <Fade len={len} first={s.startFrame === 0} last={s.endFrame >= DATA.durationInFrames}>{children}</Fade>
    </Sequence>
  );
};
const Fade: React.FC<{ len: number; first: boolean; last: boolean; children: React.ReactNode }> = ({ len, first, last, children }) => {
  const f = useCurrentFrame();
  const enter = first ? 1 : prog(f, 0, 4);
  const exit = last ? 1 : 1 - prog(f, len - 4, 4, (x) => x);
  return <AbsoluteFill style={{ opacity: Math.min(enter, exit), transform: `translateX(${(1 - enter) * 40}px)` }}>{children}</AbsoluteFill>;
};

export type Cue = { f: number; s: "tick" | "pop" | "whoosh" | "buzz" | "chime"; v?: number };
export const Shell: React.FC<{ cues: Cue[]; children: React.ReactNode }> = ({ cues, children }) => {
  const all: Cue[] = [...DATA.scenes.slice(1).map((s) => ({ f: s.startFrame - 2, s: "whoosh" as const, v: 0.18 })), ...cues];
  return (
    <Fonts>
      <AbsoluteFill>
        <Paper />
        {children}
        <TopBar data={DATA as VideoData} />
        <Captions data={DATA as VideoData} />
        <Audio src={staticFile(`audio/${DATA.id}-vo.mp3`)} volume={1} />
        <Audio src={staticFile("audio/bed.mp3")} volume={0.08} loop />
        {all.filter((q) => q.f >= 0).map((q, i) => (
          <Sequence key={i} from={q.f} durationInFrames={40}><Audio src={staticFile(`audio/sfx/${q.s}.wav`)} volume={q.v ?? 0.45} /></Sequence>
        ))}
      </AbsoluteFill>
    </Fonts>
  );
};
