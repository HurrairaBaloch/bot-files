// 16:9 (1920x1080) adaptation of the project's shared look (ui.tsx / VideoShell.tsx / Kit.tsx):
// same fonts, glass cards, mono kickers, sans + serif-italic headline, segmented top bar, word-synced caption pill.
// Local to this long video so the 9:16 Reel pipeline is untouched.
import React, { useMemo } from "react";
import { AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame } from "remotion";
import { alpha, brand, ink, themes } from "../../brand";
import { FontsGate } from "../../fonts";
import { clamp, eOut, FPS, lerp, prog, VideoData, Word } from "../../lib";

export const W = 1920;
export const H = 1080;
export const c = brand.color;

/** Topic palette for this video: deep plum night + electric sky accent ("traffic lights" for amber/red). */
export const applyLbTheme = () => {
  const base = themes.cyan;
  const t = {
    ...base,
    bg: "#0C0816", bg2: "#171029", text: "#F4F2FA", muted: "#958CAB",
    accent: "#4FC3FF", alt: "#C3F53C", amber: "#FFC23D", red: "#FF4D6A",
    pill: "rgba(12,8,22,0.84)",
  };
  brand.t = t;
  Object.assign(brand.color, {
    bg: t.bg, bg2: t.bg2, text: t.text, muted: t.muted, faint: ink(0.1),
    accent: t.accent, accentDim: alpha(t.accent, 0.16), alt: t.alt, amber: t.amber, red: t.red,
  });
};

export type Cue = { f: number; s: "tick" | "pop" | "whoosh" | "buzz" | "chime"; v?: number };

export const Background16: React.FC = () => {
  const f = useCurrentFrame();
  const drift = Math.sin(f / 90) * 80;
  return (
    <AbsoluteFill style={{ background: `linear-gradient(180deg, ${c.bg} 0%, ${c.bg2} 55%, ${c.bg} 100%)` }}>
      <div
        style={{
          position: "absolute", inset: 0,
          backgroundImage: `linear-gradient(${ink(0.04)} 1px, transparent 1px), linear-gradient(90deg, ${ink(0.04)} 1px, transparent 1px)`,
          backgroundSize: "60px 60px",
          maskImage: "radial-gradient(ellipse 70% 70% at 50% 48%, black 25%, transparent 80%)",
          WebkitMaskImage: "radial-gradient(ellipse 70% 70% at 50% 48%, black 25%, transparent 80%)",
        }}
      />
      <div style={{ position: "absolute", left: 560 + drift, top: 140, width: 800, height: 800, borderRadius: 800, background: `radial-gradient(circle, ${c.accentDim} 0%, transparent 65%)`, opacity: 0.8 }} />
      <div style={{ position: "absolute", left: 1300 - drift, top: 420, width: 560, height: 560, borderRadius: 560, background: `radial-gradient(circle, ${alpha("#9B5CFF", 0.14)} 0%, transparent 65%)` }} />
      <div style={{ position: "absolute", inset: 0, background: `radial-gradient(ellipse at 50% 50%, transparent 55%, rgba(0,0,0,0.55) 100%)` }} />
    </AbsoluteFill>
  );
};

const mmss = (s: number) => `${Math.floor(s / 60)}:${String(Math.round(s % 60)).padStart(2, "0")}`;

export const TopBar16: React.FC<{ data: VideoData }> = ({ data }) => {
  const f = useCurrentFrame();
  return (
    <div style={{ position: "absolute", left: 80, right: 80, top: 44 }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <div style={{ display: "flex", alignItems: "center", gap: 18 }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, letterSpacing: 3, color: c.bg, background: c.accent, padding: "7px 16px", borderRadius: 8 }}>{data.category}</div>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, letterSpacing: 3, color: c.text }}>{brand.handle}</div>
        </div>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 500, fontSize: 22, letterSpacing: 2, color: c.muted }}>
          {data.short} <span style={{ color: c.accent }}>●</span> {mmss(data.durationInFrames / FPS)}
        </div>
      </div>
      <div style={{ display: "flex", gap: 6, marginTop: 18 }}>
        {data.scenes.map((s) => {
          const w = s.endFrame - s.startFrame;
          const fill = clamp((f - s.startFrame) / w);
          return (
            <div key={s.id} style={{ flex: w, height: 5, borderRadius: 3, background: c.faint, overflow: "hidden" }}>
              <div style={{ width: `${fill * 100}%`, height: "100%", background: c.accent }} />
            </div>
          );
        })}
      </div>
    </div>
  );
};

/** kicker + sans title + serif-italic accent, 16:9 sizes */
export const Head: React.FC<{ kicker: string; title: string; accent?: string; p?: number }> = ({ kicker, title, accent, p = 1 }) => (
  <div style={{ position: "absolute", left: 80, right: 80, top: 128, opacity: p, transform: `translateY(${(1 - p) * 24}px)` }}>
    <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, letterSpacing: 5, color: c.accent, marginBottom: 8 }}>{kicker}</div>
    <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, letterSpacing: -2, color: c.text, lineHeight: 1.05, whiteSpace: "nowrap" }}>
      {title}
      {accent && <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 76, marginLeft: 16, letterSpacing: -1 }}>{accent}</span>}
    </div>
  </div>
);

/* ------------------------------------------------------------------ captions (same rules as ui.tsx, 16:9 sizes) */
type Chunk = { words: Word[]; start: number; end: number };
const MAX_WORDS = 6;
const FS = 52;
const LINE_W = 1360;
const wordW = (t: string) =>
  ([...t.replace(/[.,?!;:]+$/, "")].reduce((a, ch) => a + (/[A-Z0-9_]/.test(ch) ? 46 : /[ilj'.,:;!|]/.test(ch) ? 18 : /[mw]/.test(ch) ? 58 : 40) - 1.5, 0) + 22) * (FS / 66);
const fits = (g: Word[]) => g.reduce((a, w) => a + wordW(w.text), 0) <= LINE_W;
const buildChunks = (words: Word[]): Chunk[] => {
  const phrases: Word[][] = [];
  let cur: Word[] = [];
  words.forEach((w, i) => {
    cur.push(w);
    if (/[.?!,;:]$/.test(w.text) || (words[i + 1] && words[i + 1].scene !== w.scene)) {
      phrases.push(cur);
      cur = [];
    }
  });
  if (cur.length) phrases.push(cur);
  for (let i = 0; i < phrases.length; i++) {
    if (phrases[i].length !== 1) continue;
    const sc = phrases[i][0].scene;
    if (phrases[i + 1] && phrases[i + 1][0].scene === sc) {
      phrases[i + 1] = [...phrases[i], ...phrases[i + 1]];
      phrases.splice(i, 1);
      i--;
    } else if (i > 0 && phrases[i - 1][0].scene === sc) {
      phrases[i - 1] = [...phrases[i - 1], ...phrases[i]];
      phrases.splice(i, 1);
      i--;
    }
  }
  const split = (p: Word[], k: number) => {
    const out: Word[][] = [];
    let i = 0;
    for (let g = 0; g < k; g++) {
      const n = Math.floor(p.length / k) + (g < p.length % k ? 1 : 0);
      out.push(p.slice(i, i + n));
      i += n;
    }
    return out;
  };
  const out: Chunk[] = [];
  phrases.forEach((p) => {
    let k = Math.ceil(p.length / MAX_WORDS);
    let groups = split(p, k);
    while (groups.some((g) => !fits(g)) && Math.floor(p.length / (k + 1)) >= 2) {
      k++;
      groups = split(p, k);
    }
    groups.forEach((g) => out.push({ words: g, start: g[0].start, end: g[g.length - 1].end }));
  });
  return out;
};
const strip = (t: string) => t.replace(/[.,?!;:]+$/, "");

export const Captions16: React.FC<{ data: VideoData }> = ({ data }) => {
  const CHUNKS = useMemo(() => buildChunks(data.words), [data]);
  const f = useCurrentFrame();
  const t = f / FPS;
  const idx = CHUNKS.findIndex((ch, i) => {
    const next = CHUNKS[i + 1];
    const until = next ? Math.min(ch.end + 0.45, next.start - 0.02) : ch.end + 0.8;
    return t >= ch.start - 0.05 && t < until;
  });
  if (idx < 0) return null;
  // keep the end-screen zone (last 20 s) clear of the caption pill
  if (t > data.durationInFrames / FPS - 20) return null;
  const ch = CHUNKS[idx];
  const shown = ch.words.filter((w) => t >= w.start - 0.02);
  if (shown.length === 0) return null;
  const age = clamp(((t - (ch.start - 0.05)) * FPS) / 5);
  return (
    <div style={{ position: "absolute", left: 160, right: 160, top: 900, height: 120, display: "flex", justifyContent: "center", alignItems: "center" }}>
      <div
        style={{
          opacity: eOut(age), transform: `translateY(${(1 - eOut(age)) * 14}px)`,
          background: brand.t.pill, border: `1.5px solid ${ink(0.12)}`, borderRadius: 26,
          padding: "14px 30px 18px", textAlign: "center", maxWidth: 1500, whiteSpace: "nowrap",
          boxShadow: "0 18px 50px rgba(0,0,0,0.5)",
        }}
      >
        {shown.map((w, i) => {
          const active = i === shown.length - 1 && t < w.end + 0.25;
          const k = clamp(((t - (w.start - 0.02)) * FPS) / 4);
          return (
            <span
              key={i}
              style={{
                fontFamily: brand.font.sans, fontWeight: 800, fontSize: FS, letterSpacing: -1.2, lineHeight: 1.18,
                color: w.key ? c.accent : c.text, opacity: clamp(((t - (w.start - 0.02)) * FPS) / 3), display: "inline-block", margin: "0 9px",
                transform: `scale(${(active ? 1.04 : 1) * (1 + 0.12 * (1 - k))})`, transformOrigin: i === shown.length - 1 ? "left center" : "center",
                textShadow: w.key ? `0 0 24px ${c.accentDim}` : "none",
              }}
            >
              {i === shown.length - 1 && shown.length === ch.words.length ? strip(w.text) : w.text}
            </span>
          );
        })}
      </div>
    </div>
  );
};

/** Scene with no overlap: fades out over its last 8 frames, next fades in over 8. First scene fully visible on frame 0. */
export const Seq16: React.FC<{ data: VideoData; id: string; children: React.ReactNode }> = ({ data, id, children }) => {
  const s = data.scenes.find((y) => y.id === id);
  if (!s) throw new Error(`scene ${id} missing`);
  const len = s.endFrame - s.startFrame;
  const last = s.endFrame >= data.durationInFrames;
  return (
    <Sequence from={s.startFrame} durationInFrames={len}>
      <Fade16 duration={len} first={s.startFrame === 0} last={last}>{children}</Fade16>
    </Sequence>
  );
};
const Fade16: React.FC<{ duration: number; first: boolean; last: boolean; children: React.ReactNode }> = ({ duration, first, last, children }) => {
  const f = useCurrentFrame();
  const enter = first ? 1 : prog(f, 0, 8);
  const exit = last ? 1 : 1 - prog(f, duration - 8, 8, (t) => t);
  return <AbsoluteFill style={{ opacity: Math.min(enter, exit), transform: `translateY(${(1 - enter) * 18}px)` }}>{children}</AbsoluteFill>;
};

export const Shell16: React.FC<{ data: VideoData; cues?: Cue[]; children: React.ReactNode }> = ({ data, cues = [], children }) => {
  applyLbTheme();
  const all: Cue[] = [...data.scenes.slice(1).map((s) => ({ f: s.startFrame - 2, s: "whoosh" as const, v: 0.2 })), ...cues];
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: c.bg }}>
        <Background16 />
        {children}
        <TopBar16 data={data} />
        <Captions16 data={data} />
        <Audio src={staticFile(`audio/${data.id}-vo.mp3`)} volume={1} />
        <Audio src={staticFile("audio/bed.mp3")} volume={0.1} loop />
        {all.map((q, i) => (
          <Sequence key={i} from={Math.max(0, q.f)} durationInFrames={40}>
            <Audio src={staticFile(`audio/sfx/${q.s}.wav`)} volume={q.v ?? 0.55} />
          </Sequence>
        ))}
      </AbsoluteFill>
    </FontsGate>
  );
};

export { lerp };
