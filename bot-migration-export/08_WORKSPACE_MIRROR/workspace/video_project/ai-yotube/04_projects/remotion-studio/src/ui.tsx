import React, { useMemo } from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { alpha, brand, HEIGHT, ink, WIDTH } from "./brand";
import { clamp, eOut, FPS, prog, VideoData, Word } from "./lib";

const c = brand.color;

/* ---------------------------------------------------------------- background */
export const Background: React.FC = () => {
  const f = useCurrentFrame();
  const drift = Math.sin(f / 90) * 60;
  return (
    <AbsoluteFill style={{ background: `linear-gradient(180deg, ${c.bg} 0%, ${c.bg2} 55%, ${c.bg} 100%)` }}>
      <div
        style={{
          position: "absolute", left: 0, top: 0, width: WIDTH, height: HEIGHT,
          backgroundImage:
            `linear-gradient(${ink(0.04)} 1px, transparent 1px), linear-gradient(90deg, ${ink(0.04)} 1px, transparent 1px)`,
          backgroundSize: "60px 60px",
          maskImage: "radial-gradient(ellipse 80% 55% at 50% 42%, black 20%, transparent 78%)",
          WebkitMaskImage: "radial-gradient(ellipse 80% 55% at 50% 42%, black 20%, transparent 78%)",
        }}
      />
      <div
        style={{
          position: "absolute", left: 140 + drift, top: 520, width: 800, height: 800, borderRadius: 800,
          background: `radial-gradient(circle, ${c.accentDim} 0%, transparent 65%)`, filter: "blur(40px)", opacity: brand.t.glowOpacity,
        }}
      />
      <div
        style={{
          position: "absolute", left: 0, top: 0, width: WIDTH, height: HEIGHT,
          background: `radial-gradient(ellipse at 50% 50%, transparent 55%, rgba(0,0,0,${brand.t.vignette}) 100%)`,
        }}
      />
    </AbsoluteFill>
  );
};

/* ------------------------------------------------------------------- top bar */
export const TopBar: React.FC<{ data: VideoData }> = ({ data }) => {
  const f = useCurrentFrame();
  const intro = prog(f, 0, 14);
  const scenes = data.scenes;
  return (
    <div style={{ position: "absolute", left: 60, right: 60, top: 118, opacity: intro, transform: `translateY(${(1 - intro) * -16}px)` }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <div
          style={{
            fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, letterSpacing: 3, color: c.bg,
            background: c.accent, padding: "8px 18px", borderRadius: 8,
          }}
        >
          {data.category}
        </div>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 500, fontSize: 24, letterSpacing: 2, color: c.muted }}>
          {data.short} <span style={{ color: c.accent }}>●</span> {Math.round(data.durationInFrames / FPS)} SEC
        </div>
      </div>
      <div style={{ display: "flex", gap: 6, marginTop: 22 }}>
        {scenes.map((s) => {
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

/* ------------------------------------------------------------ scene headline */
export const SceneTitle: React.FC<{ kicker: string; title: string; accent?: string; at?: number }> = ({ kicker, title, accent, at = 0 }) => {
  const f = useCurrentFrame();
  const p = prog(f, at, 16);
  return (
    <div style={{ position: "absolute", left: 60, right: 60, top: 262, opacity: p, transform: `translateY(${(1 - p) * 30}px)` }}>
      <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28, letterSpacing: 5, color: c.accent, marginBottom: 12 }}>{kicker}</div>
      <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 76, letterSpacing: -2, color: c.text, lineHeight: 1 }}>
        {title}
        {accent && (
          <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 88, marginLeft: 18, letterSpacing: -1 }}>
            {accent}
          </span>
        )}
      </div>
    </div>
  );
};

/* ------------------------------------------------------------ glass surfaces */
export const card = (glow = 0, tint: string = c.accent): React.CSSProperties => ({
  background: `linear-gradient(180deg, ${brand.t.cardTop}, ${brand.t.cardBottom})`,
  border: `1.5px solid ${glow > 0 ? tint : brand.t.cardBorder}`,
  borderRadius: 26,
  boxShadow: `${brand.t.cardShadow}${glow > 0 ? `, 0 0 ${40 * glow}px ${alpha(tint, 0.4)}` : ""}`,
  backdropFilter: "blur(6px)",
});

export const Mono: React.FC<{ children: React.ReactNode; size?: number; color?: string; weight?: number; spacing?: number; style?: React.CSSProperties }> = ({
  children, size = 28, color = c.muted, weight = 500, spacing = 2, style,
}) => (
  <span style={{ fontFamily: brand.font.mono, fontSize: size, color, fontWeight: weight, letterSpacing: spacing, ...style }}>{children}</span>
);

/* --------------------------------------------------------------- scene fades */
export const SceneFade: React.FC<{ duration: number; children: React.ReactNode }> = ({ duration, children }) => {
  const f = useCurrentFrame();
  const enter = prog(f, 0, 10);
  const exit = 1 - prog(f, duration - 9, 9, (t) => t);
  return <AbsoluteFill style={{ opacity: Math.min(enter, exit), transform: `translateY(${(1 - enter) * 22}px)` }}>{children}</AbsoluteFill>;
};

/* ------------------------------------------------------------------ captions */
type Chunk = { words: Word[]; start: number; end: number };

// Split at punctuation, merge one-word phrases into a neighbour, then split long phrases into evenly sized
// groups that each fit on ONE caption line (so a single word is never left alone on a line or in a chunk).
const MAX_WORDS = 5;
const LINE_W = 840; // usable pill width (940 max - 2x36 padding), minus a small safety margin
const wordW = (t: string) =>
  [...t.replace(/[.,?!;:]+$/, "")].reduce((a, ch) => a + (/[A-Z0-9_]/.test(ch) ? 46 : /[ilj'.,:;!|]/.test(ch) ? 18 : /[mw]/.test(ch) ? 58 : 40) - 1.5, 0) + 22;
const fits = (g: Word[]) => g.reduce((a, w) => a + wordW(w.text), 0) <= LINE_W;
const buildChunks = (words: Word[]): Chunk[] => {
  const phrases: Word[][] = [];
  let cur: Word[] = [];
  words.forEach((w, i) => {
    cur.push(w);
    const boundary = /[.?!,;:]$/.test(w.text) || (words[i + 1] && words[i + 1].scene !== w.scene);
    if (boundary) {
      phrases.push(cur);
      cur = [];
    }
  });
  if (cur.length) phrases.push(cur);

  // no one-word phrases: glue to the next phrase in the same scene, else to the previous one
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

export const Captions: React.FC<{ data: VideoData }> = ({ data }) => {
  const CHUNKS = useMemo(() => buildChunks(data.words), [data]);
  const f = useCurrentFrame();
  const t = f / FPS;
  const idx = CHUNKS.findIndex((ch, i) => {
    const next = CHUNKS[i + 1];
    const until = next ? Math.min(ch.end + 0.45, next.start - 0.02) : ch.end + 0.8;
    return t >= ch.start - 0.05 && t < until;
  });
  if (idx < 0) return null;
  const ch = CHUNKS[idx];
  // pill is sized to the words spoken so far: unspoken words are not laid out at all (fully hidden)
  const shown = ch.words.filter((w) => t >= w.start - 0.02);
  if (shown.length === 0) return null;
  const age = clamp((t - (ch.start - 0.05)) * FPS / 5);
  const lift = (1 - eOut(age)) * 18;

  return (
    <div style={{ position: "absolute", left: 70, right: 70, top: HEIGHT - brand.safe.bottom - 190, height: 190, display: "flex", justifyContent: "center", alignItems: "center" }}>
      <div
        style={{
          opacity: eOut(age), transform: `translateY(${lift}px)`,
          background: brand.t.pill, border: `1.5px solid ${ink(0.12)}`, borderRadius: 30,
          padding: "22px 36px 26px", textAlign: "center", maxWidth: 940,
          boxShadow: `0 18px 50px rgba(0,0,0,${brand.t.mode === "dark" ? 0.5 : 0.12})`, backdropFilter: "blur(10px)",
        }}
      >
        {shown.map((w, i) => {
          const spoken = true;
          const lastSpoken = shown.length - 1;
          const active = i === lastSpoken && t < w.end + 0.25;
          const base = w.key ? c.accent : c.text;
          return (
            <span
              key={i}
              style={{
                fontFamily: brand.font.sans, fontWeight: 800, fontSize: 66, letterSpacing: -1.5, lineHeight: 1.18,
                color: base, opacity: spoken ? clamp((t - (w.start - 0.02)) * FPS / 3) : 0, display: "inline-block", margin: "0 11px",
                transform: `scale(${spoken ? (active ? 1.04 : 1) * (1 + 0.12 * (1 - clamp((t - (w.start - 0.02)) * FPS / 4))) : 1})`, transition: "none", transformOrigin: i === shown.length - 1 ? "left center" : "center",
                textShadow: w.key && spoken ? `0 0 28px ${c.accentDim}` : "none",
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
