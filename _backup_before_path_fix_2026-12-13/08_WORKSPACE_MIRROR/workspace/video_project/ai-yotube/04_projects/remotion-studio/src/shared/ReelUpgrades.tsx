/**
 * Reel upgrades from Waqas's 4 reference Reels (2026-11-27). ADDITIVE: the locked template, themes, TopBar and
 * CtaScene are unchanged; old videos keep using VideoShell. New Reels use ReelShell + the pieces below.
 * Guide: 08_docs/REEL_UPGRADES_2026-11-27.md (linked from STYLE_GUIDE.md).
 *
 *  ReelShell          VideoShell + word-synced KeywordCaptions (1-3 words) + INTERVIEW PREP badge + looped, ducked music bed
 *  KeywordCaptions    1-3 words at a time, pop in as spoken, unspoken words hidden, keywords in the accent colour
 *  InterviewPrepBadge small persistent badge in the top-bar row, never on the right edge
 *  HookStage          "INTERVIEWER ASKED" chip + "How X works" title + big-number card, already moving at frame 0
 *  AnalogyCard        a real-life analogy drawn on screen (kitchen, waiter, bouncer, mail, library, toll, lock, ...)
 *  Camera / PushIn / Drift / warnMotionGaps   pan-zoom flow instead of hard cuts; "something moves every 1.5-2 s"
 *  SaveForInterview   the "save this for your next interview" beat just before the recap
 *  CliffhangerCard    the edge-case comment question that goes before the existing CtaScene
 *  sfx / SFX_VOL      cue builder with standard levels (pop text, whoosh move, click UI, buzz wrong, chime fix)
 */
import React, { useMemo } from "react";
import { AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame } from "remotion";
import { alpha, applyTheme, brand, HEIGHT, ink, WIDTH } from "../brand";
import { FontsGate } from "../fonts";
import { clamp, eInOut, eOut, FPS, lerp, pop, prog, VideoData, Word } from "../lib";
import { Background, Captions as LegacyCaptions, card, TopBar } from "../ui";
import { Cue, SfxName } from "./VideoShell";

const c = () => brand.color;

/* ============================================================== SFX + music */

/** Standard SFX levels (relative to voice at 1.0). Measured so the mix stays voice-led at -14 LUFS after finalize. */
export const SFX_VOL: Record<SfxName, number> = { pop: 0.5, whoosh: 0.35, click: 0.5, buzz: 0.4, chime: 0.55, tick: 0.45 };
/** Lead (frames before the visual change) so the transient lands on the change, not after it. */
const SFX_LEAD: Record<SfxName, number> = { pop: 3, whoosh: 2, click: 2, buzz: 3, chime: 3, tick: 3 };
/**
 * One sound cue on a visual change at absolute frame `f`.
 *   pop = text/card appears · whoosh = camera move / scene change · click = UI press/toggle/typing
 *   buzz = wrong/error state · chime = fix / success / big number · tick = counter / small step
 */
export const sfx = (f: number, s: SfxName, v?: number): Cue => ({ f: f - SFX_LEAD[s], s, v: v ?? SFX_VOL[s] });

/** Music bed levels. bed.mp3 measures -24 LUFS; VO measures ~-20.5 LUFS. 0.13 => bed ~21 dB under voice. */
export const MUSIC = { underVoice: 0.13, inGaps: 0.19, fadeOutFrames: 24 } as const;

const useBedVolume = (data: VideoData, under: number, gaps: number) =>
  useMemo(() => {
    const n = data.durationInFrames;
    const raw = new Array<number>(n).fill(gaps);
    data.words.forEach((w) => {
      const a = Math.max(0, Math.floor((w.start - 0.2) * FPS));
      const b = Math.min(n - 1, Math.ceil((w.end + 0.35) * FPS));
      for (let i = a; i <= b; i++) raw[i] = under;
    });
    // 9-frame moving average = smooth ducking ramps (no zipper noise)
    const out = raw.map((_, i) => {
      let s = 0, k = 0;
      for (let j = i - 4; j <= i + 4; j++) if (j >= 0 && j < n) { s += raw[j]; k++; }
      return s / k;
    });
    return out;
  }, [data, under, gaps]);

/* ================================================================= captions */

type Chunk = { words: Word[]; start: number; end: number };
const stripP = (t: string) => t.replace(/[.,?!;:]+$/, "");
/** Rough Inter-800 width at 66 px (same calibration as ui.tsx captions). */
const w66 = (t: string) =>
  [...stripP(t)].reduce((a, ch) => a + (/[A-Z0-9_]/.test(ch) ? 46 : /[ilj'.,:;!|]/.test(ch) ? 18 : /[mw]/.test(ch) ? 58 : 40) - 1.5, 0);

/** Phrases split at punctuation / scene change, one-word phrases glued to a neighbour, then balanced groups of <= 3 words. */
export const buildKeywordChunks = (words: Word[], max = 3): Chunk[] => {
  const phrases: Word[][] = [];
  let cur: Word[] = [];
  words.forEach((w, i) => {
    cur.push(w);
    const nx = words[i + 1];
    if (/[.?!,;:]$/.test(w.text) || !nx || nx.scene !== w.scene || nx.start - w.end > 0.6) {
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
      phrases.splice(i--, 1);
    } else if (i > 0 && phrases[i - 1][0].scene === sc) {
      phrases[i - 1] = [...phrases[i - 1], ...phrases[i]];
      phrases.splice(i--, 1);
    }
  }
  const out: Chunk[] = [];
  phrases.forEach((p) => {
    const k = Math.ceil(p.length / max);
    let i = 0;
    for (let g = 0; g < k; g++) {
      const n = Math.floor(p.length / k) + (g < p.length % k ? 1 : 0);
      const grp = p.slice(i, i + n);
      i += n;
      out.push({ words: grp, start: grp[0].start, end: grp[grp.length - 1].end });
    }
  });
  return out;
};

export type KeywordCaptionProps = {
  data: VideoData;
  /** base font size (auto-shrinks so a chunk always fits on ONE line; never wraps a lone word) */
  size?: number;
  /** "color" = keyword in accent + glow (default) · "box" = accent block behind the keyword (ref4 style) */
  keyStyle?: "color" | "box";
  /** also highlight words that contain digits (numbers are usually the point) */
  keyNumbers?: boolean;
  /** centre line of the caption band (default 1405 = middle of y 1310-1500, inside the bottom safe zone) */
  centerY?: number;
  /** hide captions in these frame ranges (e.g. while a full-screen stamp is up) */
  hide?: [number, number][];
};

/**
 * Word-synced keyword captions: 1-3 words at a time, each word pops in exactly when spoken, unspoken words are
 * invisible (laid out but hidden, so the line never jumps), keywords (*starred* in the script) in the accent colour.
 * No long pill: just heavy type with a dark outline/shadow so it reads on any diagram.
 */
export const KeywordCaptions: React.FC<KeywordCaptionProps> = ({ data, size = 84, keyStyle = "color", keyNumbers = true, centerY = HEIGHT - brand.safe.bottom - 95, hide = [] }) => {
  const CHUNKS = useMemo(() => buildKeywordChunks(data.words), [data]);
  const f = useCurrentFrame();
  if (hide.some(([a, b]) => f >= a && f < b)) return null;
  const t = f / FPS;
  const idx = CHUNKS.findIndex((ch, i) => {
    const next = CHUNKS[i + 1];
    const until = next ? Math.min(ch.end + 0.45, next.start - 0.02) : ch.end + 0.8;
    return t >= ch.start - 0.04 && t < until;
  });
  if (idx < 0) return null;
  const ch = CHUNKS[idx];
  const col = c();
  const dark = brand.t.mode === "dark";
  const LINE = 920;
  const est = ch.words.reduce((a, w) => a + w66(w.text) * (size / 66) + size * 0.42, 0);
  const fs = Math.max(56, Math.min(size, (size * LINE) / est));
  const outline = dark ? "rgba(0,0,0,0.92)" : "rgba(255,255,255,0.95)";
  return (
    <div style={{ position: "absolute", left: 60, right: 60, top: centerY - 95, height: 190, display: "flex", justifyContent: "center", alignItems: "center", whiteSpace: "nowrap" }}>
      {ch.words.map((w, i) => {
        // optional capStart (data.json): display-only start, e.g. so a chunk's first word pops together with the second
        const at = Math.round((((w as Word & { capStart?: number }).capStart ?? w.start) - 0.03) * FPS);
        const on = f >= at;
        const p = pop(f, at, 320, 14);
        const isKey = w.key || (keyNumbers && /\d/.test(w.text));
        const last = i === ch.words.length - 1;
        const txt = last ? stripP(w.text) : w.text.replace(/[.;:]+$/, "");
        const box = isKey && keyStyle === "box";
        return (
          <span
            key={`${idx}-${i}`}
            style={{
              display: "inline-block", margin: `0 ${fs * 0.13}px`, visibility: on ? "visible" : "hidden",
              fontFamily: brand.font.sans, fontWeight: 800, fontSize: fs, letterSpacing: -fs * 0.025, lineHeight: 1.1,
              color: box ? col.bg : isKey ? col.accent : col.text,
              background: box ? col.accent : "transparent", borderRadius: box ? 14 : 0, padding: box ? `0 ${fs * 0.14}px` : 0,
              opacity: Math.min(1, p * 1.4),
              transform: `translateY(${(1 - Math.min(1, p)) * 18}px) scale(${lerp(0.86, 1, Math.min(1, p))})`,
              WebkitTextStroke: box ? "0" : `${Math.round(fs * 0.07)}px ${outline}`, paintOrder: "stroke fill",
              textShadow: box ? "none" : isKey ? `0 0 26px ${alpha(col.accent, 0.55)}, 0 6px 22px ${outline}` : `0 6px 22px ${outline}`,
              boxShadow: box ? `0 0 30px ${alpha(col.accent, 0.45)}` : "none",
            }}
          >
            {txt}
          </span>
        );
      })}
    </div>
  );
};

/* ==================================================================== badge */

const MONO_W = 0.6; // JetBrains Mono advance width (em)
/**
 * Small persistent "INTERVIEW PREP" badge. Sits in the top-bar row right after the category pill (left half of the
 * frame), so it never touches the right edge where IG puts like / comment / share. If the row is too crowded it
 * drops below the progress bar at the left margin. A pulsing dot keeps a little motion on screen.
 */
export const InterviewPrepBadge: React.FC<{ data: VideoData; text?: string }> = ({ data, text = "INTERVIEW PREP" }) => {
  const f = useCurrentFrame();
  const col = c();
  const pillW = data.category.length * (26 * MONO_W + 3) + 36;
  const rightW = `${data.short} ● ${Math.round(data.durationInFrames / FPS)} SEC`.length * (24 * MONO_W + 2);
  const badgeW = text.length * (20 * MONO_W + 2) + 28 + 22;
  let left = 60 + pillW + 16;
  let top = 124;
  if (left + badgeW > WIDTH - 60 - rightW - 24) { left = 60; top = 200; }
  const intro = prog(f, 0, 14); // same entrance as TopBar
  const pulse = 0.5 + 0.5 * Math.sin((f / FPS) * Math.PI * 1.6);
  return (
    <div
      style={{
        position: "absolute", left, top, display: "flex", alignItems: "center", gap: 10, padding: "6px 14px",
        background: brand.t.mode === "dark" ? "rgba(0,0,0,0.6)" : "rgba(255,255,255,0.85)",
        border: `1.5px solid ${alpha(col.accent, 0.7)}`, borderRadius: 10, opacity: intro, transform: `translateY(${(1 - intro) * -16}px)`,
        boxShadow: `0 0 ${10 + 10 * pulse}px ${alpha(col.accent, 0.25)}`,
      }}
    >
      <div style={{ width: 12, height: 12, borderRadius: 12, background: col.accent, opacity: lerp(0.45, 1, pulse), boxShadow: `0 0 ${6 + 8 * pulse}px ${col.accent}` }} />
      <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 20, letterSpacing: 2, color: col.accent, whiteSpace: "nowrap" }}>{text}</span>
    </div>
  );
};

/* ==================================================================== shell */

/**
 * The shell for every new Reel: theme, fonts, background, TopBar (unchanged), INTERVIEW PREP badge,
 * KeywordCaptions, voice, looped + ducked music bed, a soft whoosh on every scene change, and your SFX cues.
 */
export const ReelShell: React.FC<{
  data: VideoData; theme?: string; cues?: Cue[]; whoosh?: boolean;
  badge?: string | false; captions?: "keyword" | "pill" | "none"; captionProps?: Omit<KeywordCaptionProps, "data">;
  children: React.ReactNode;
}> = ({ data, theme, cues = [], whoosh = true, badge = "INTERVIEW PREP", captions = "keyword", captionProps, children }) => {
  applyTheme(theme ?? data.theme);
  const bed = useBedVolume(data, MUSIC.underVoice, MUSIC.inGaps);
  const n = data.durationInFrames;
  const all: Cue[] = [
    ...(whoosh ? data.scenes.slice(1).map((s) => ({ f: s.startFrame - 2, s: "whoosh" as const, v: 0.22 })) : []),
    ...cues,
  ];
  return (
    <FontsGate>
      <AbsoluteFill style={{ backgroundColor: brand.color.bg }}>
        <Background />
        {children}
        <TopBar data={data} />
        {badge ? <InterviewPrepBadge data={data} text={badge} /> : null}
        {captions === "keyword" ? <KeywordCaptions data={data} {...captionProps} /> : captions === "pill" ? <LegacyCaptions data={data} /> : null}
        <Audio src={staticFile(`audio/${data.id}-vo.mp3`)} volume={1} />
        <Audio
          src={staticFile("audio/bed.mp3")}
          loop
          volume={(fr) => (bed[Math.min(n - 1, Math.max(0, fr))] ?? MUSIC.underVoice) * (1 - prog(fr, n - MUSIC.fadeOutFrames, MUSIC.fadeOutFrames, (t) => t))}
        />
        {all.map((cu, i) => (
          <Sequence key={i} from={Math.max(0, cu.f)} durationInFrames={40}>
            <Audio src={staticFile(`audio/sfx/${cu.s}.wav`)} volume={cu.v ?? SFX_VOL[cu.s]} />
          </Sequence>
        ))}
      </AbsoluteFill>
    </FontsGate>
  );
};

/* ================================================================ hook */

/**
 * Frame-0 hook stage (locked template): "INTERVIEWER ASKED" chip, "How X works" title, the big checkable number card,
 * and an optional topic visual (children, y ~650-1250). Everything is readable on frame 0 AND already moving:
 * a push-in that started before frame 0, a light sweep across the number card, a blinking caret on the chip.
 * Pass asked={false} to drop the chip for hooks where "Interviewer asked" does not fit.
 */
export const HookStage: React.FC<{
  title: string; accent?: string; number: string; label: string; sub?: string;
  asked?: string | false; numberAt?: number; children?: React.ReactNode;
}> = ({ title, accent = "works", number, label, sub, asked = "INTERVIEWER ASKED", numberAt, children }) => {
  const f = useCurrentFrame();
  const col = c();
  const sweep = ((f + 12) % 75) / 75; // starts mid-sweep on frame 0
  const bump = numberAt === undefined ? 0 : 0.07 * Math.max(0, 1 - Math.abs(f - numberAt - 3) / 10);
  const caret = Math.floor(f / 8) % 2 === 0;
  return (
    <PushIn from={1.06} to={1} start={-12} dur={66}>
      <div style={{ position: "absolute", left: 60, right: 60, top: 250 }}>
        {asked && (
          <div style={{ display: "inline-flex", alignItems: "center", gap: 10, padding: "6px 14px", borderRadius: 10, background: brand.t.mode === "dark" ? "rgba(0,0,0,0.6)" : "rgba(255,255,255,0.85)", border: `1.5px solid ${alpha(col.accent, 0.6)}` }}>
            <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, letterSpacing: 4, color: col.accent }}>{asked}:</span>
            <span style={{ width: 4, height: 26, background: caret ? col.accent : "transparent" }} />
          </div>
        )}
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 76, letterSpacing: -2, color: col.text, lineHeight: 1.02, marginTop: asked ? 14 : 0 }}>
          {title}
          {accent && <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: col.accent, fontSize: 88, marginLeft: 18, letterSpacing: -1 }}>{accent}</span>}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 190, ...card(0.55), display: "flex", alignItems: "center", gap: 30, padding: "0 34px", boxSizing: "border-box", overflow: "hidden" }}>
        <div style={{ position: "absolute", top: 0, bottom: 0, width: 160, left: lerp(-200, 1000, sweep), background: `linear-gradient(90deg, transparent, ${alpha(col.accent, 0.12)}, transparent)`, transform: "skewX(-18deg)" }} />
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 130, letterSpacing: -6, color: col.accent, lineHeight: 1, transform: `scale(${1 + bump})`, transformOrigin: "left center", whiteSpace: "nowrap" }}>{number}</div>
        <div>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, letterSpacing: 3, color: col.muted }}>{label}</div>
          {sub && <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 52, color: col.text, letterSpacing: -2, lineHeight: 1.1, whiteSpace: "nowrap" }}>{sub}</div>}
        </div>
      </div>
      {children}
    </PushIn>
  );
};

/* ============================================================ flow helpers */

/** Slow zoom from `from` to `to` between frames start..start+dur (start may be negative so frame 0 is mid-move). */
export const PushIn: React.FC<{ from?: number; to?: number; start?: number; dur?: number; originY?: number; children: React.ReactNode }> = ({
  from = 1.06, to = 1, start = 0, dur = 60, originY = 820, children,
}) => {
  const f = useCurrentFrame();
  const z = lerp(from, to, eOut(clamp((f - start) / dur)));
  return <AbsoluteFill style={{ transform: `scale(${z})`, transformOrigin: `540px ${originY}px` }}>{children}</AbsoluteFill>;
};

/** Gentle continuous float so a held board never sits dead still (amp px, period in frames). */
export const Drift: React.FC<{ amp?: number; period?: number; phase?: number; children: React.ReactNode; style?: React.CSSProperties }> = ({
  amp = 6, period = 90, phase = 0, children, style,
}) => {
  const f = useCurrentFrame();
  const a = ((f + phase) / period) * Math.PI * 2;
  return <div style={{ transform: `translate(${Math.cos(a) * amp * 0.5}px, ${Math.sin(a) * amp}px) rotate(${Math.sin(a * 0.5) * 0.3}deg)`, ...style }}>{children}</div>;
};

export type CamKey = { at: number; x: number; y: number; zoom?: number; dur?: number };
/**
 * Pan/zoom camera over ONE big board (instead of hard cuts between steps). Children are laid out in board
 * coordinates (absolute positions, any size, e.g. 1080 x 3200). Each key moves the camera so board point (x, y)
 * sits at the viewport centre with `zoom`, easing over `dur` frames (default 20) starting at `at`.
 * The viewport is y 380-1270 by default with soft masked edges, so the headline, top bar and captions stay put.
 */
export const Camera: React.FC<{ keys: CamKey[]; top?: number; bottom?: number; drift?: number; children: React.ReactNode }> = ({
  keys, top = 380, bottom = 1270, drift = 3, children,
}) => {
  const f = useCurrentFrame();
  const ks = [...keys].sort((a, b) => a.at - b.at);
  let x = ks[0].x, y = ks[0].y, z = ks[0].zoom ?? 1;
  for (let i = 1; i < ks.length; i++) {
    const k = ks[i];
    const p = eInOut(clamp((f - k.at) / (k.dur ?? 20)));
    if (p <= 0) break;
    x = lerp(x, k.x, p); y = lerp(y, k.y, p); z = lerp(z, k.zoom ?? 1, p);
  }
  const h = bottom - top;
  const dx = Math.cos(f / 47) * drift, dy = Math.sin(f / 61) * drift;
  const mask = "linear-gradient(180deg, transparent 0, black 50px, black calc(100% - 50px), transparent 100%)";
  return (
    <div style={{ position: "absolute", left: 0, top, width: WIDTH, height: h, overflow: "hidden", maskImage: mask, WebkitMaskImage: mask }}>
      <div style={{ position: "absolute", left: 0, top: 0, transformOrigin: "0 0", transform: `translate(${WIDTH / 2 - x * z + dx}px, ${h / 2 - y * z + dy}px) scale(${z})` }}>
        {children}
      </div>
    </div>
  );
};

/**
 * Dev check for "something moves every 1.5-2 s": pass every frame where a visual change starts (cue frames,
 * pop/whoosh times, camera keys). Logs and returns gaps longer than maxGap frames (default 60 = 2 s).
 */
export const warnMotionGaps = (label: string, frames: number[], duration: number, maxGap = 60) => {
  const s = [0, ...frames.filter((x) => x >= 0 && x < duration).sort((a, b) => a - b), duration];
  const gaps: [number, number][] = [];
  for (let i = 1; i < s.length; i++) if (s[i] - s[i - 1] > maxGap) gaps.push([s[i - 1], s[i]]);
  if (gaps.length) console.warn(`[motion] ${label}: ${gaps.length} gap(s) > ${maxGap}f: ${gaps.map(([a, b]) => `${a}-${b}`).join(", ")}`);
  return gaps;
};

/* ============================================================ rich text */

/** "*word*" -> accent span (same convention as scripts). */
export const Rich: React.FC<{ text: string; accent?: string }> = ({ text, accent }) => (
  <>
    {text.split(/(\*[^*]+\*)/g).map((part, i) =>
      part.startsWith("*") && part.endsWith("*") ? <span key={i} style={{ color: accent ?? c().accent }}>{part.slice(1, -1)}</span> : <React.Fragment key={i}>{part}</React.Fragment>,
    )}
  </>
);

/* ================================================================ analogy */

/** Line-art icons (24x24, drawn with stroke-dashoffset). Add more freely: a list of SVG path strings. */
export const ANALOGY_ICONS = {
  kitchen: ["M7 11a3 3 0 0 1 .6-5.9A4.5 4.5 0 0 1 16.4 5.1 3 3 0 0 1 17 11v4H7z", "M7 15h10v3H7z", "M10 8v3M14 8v3"],
  cook: ["M8 8.5a2 2 0 0 1 .6-3.9 3.4 3.4 0 0 1 6.8 0A2 2 0 0 1 16 8.5V10H8z", "M9.5 13a2.5 2.5 0 0 0 5 0v-3h-5z", "M6 22v-2.5a6 6 0 0 1 12 0V22"],
  waiter: ["M9.5 6a2.5 2.5 0 1 0 5 0 2.5 2.5 0 1 0-5 0", "M7 22v-6a5 5 0 0 1 10 0v6", "M17 14h5", "M18 14a1.5 1.5 0 0 1 3 0", "M12 11v3"],
  bouncer: ["M5 6a2.5 2.5 0 1 0 5 0 2.5 2.5 0 1 0-5 0", "M3 22v-6a4.5 4.5 0 0 1 9 0v6", "M15 22v-9M22 22v-9", "M15 14q3.5 3.5 7 0", "M14 22h9"],
  mail: ["M3 6h18v12H3z", "M3 6l9 7 9-7"],
  mailbox: ["M4 21V11a4 4 0 0 1 8 0v10", "M8 7h10a4 4 0 0 1 4 4v10H4", "M15 11V4h4v2h-4"],
  library: ["M4 4h4v16H4z", "M9 4h4v16H9z", "M14.5 5l3.8-1 3.4 15-3.8 1z", "M3 21h19"],
  toll: ["M3 21V9h4v12", "M7 11h14", "M10 11l2 2M14 11l2 2M18 11l2 2", "M2 21h20"],
  lock: ["M6 11h12v10H6z", "M8 11V7a4 4 0 0 1 8 0v4", "M12 15v2"],
  key: ["M4 15a4 4 0 1 0 8 0 4 4 0 1 0-8 0", "M11 12l9-9", "M17 6l2 2M15 8l2 2"],
  phonebook: ["M5 3h13v18H5z", "M5 3a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2", "M9 8h6M9 12h6M9 16h4"],
  receipt: ["M6 2h12v20l-3-2-3 2-3-2-3 2z", "M9 7h6M9 11h6M9 15h4"],
  queue: ["M3 8a2 2 0 1 0 4 0 2 2 0 1 0-4 0M10 8a2 2 0 1 0 4 0 2 2 0 1 0-4 0M17 8a2 2 0 1 0 4 0 2 2 0 1 0-4 0", "M2 20v-4a3 3 0 0 1 6 0v4M9 20v-4a3 3 0 0 1 6 0v4M16 20v-4a3 3 0 0 1 6 0v4"],
  map: ["M3 6l6-3 6 3 6-3v15l-6 3-6-3-6 3z", "M9 3v15M15 6v15"],
  shelf: ["M3 5h18M3 12h18M3 19h18", "M5 5v14M19 5v14", "M8 8h3v4H8zM13 15h3v4h-3z"],
} as const;
export type AnalogyPreset = keyof typeof ANALOGY_ICONS;

/**
 * A real-life analogy drawn on screen (use ONE per Reel, early in step 1). The icon draws itself, the real-life line
 * pops in, then the "≈ tech" line maps it to the concept. `real` / `tech` accept *accent* words.
 * e.g. <AnalogyCard preset="waiter" real="A *waiter* takes orders to the kitchen" tech="An *API* takes requests to the server" at={wf(...)-s0} />
 */
export const AnalogyCard: React.FC<{
  preset?: AnalogyPreset; paths?: readonly string[]; count?: number; real: string; tech: string;
  label?: string; at?: number; techAt?: number; top?: number;
}> = ({ preset = "kitchen", paths, count = 1, real, tech, label = "REAL-LIFE ANALOGY", at = 0, techAt, top = 640 }) => {
  const f = useCurrentFrame();
  const col = c();
  const ps = paths ?? ANALOGY_ICONS[preset];
  const box = pop(f, at, 180, 14);
  const realP = pop(f, at + 10, 200, 13);
  const tA = techAt ?? at + 30;
  const techP = pop(f, tA, 200, 13);
  const n = Math.max(1, Math.min(4, count));
  const icon = n === 1 ? 170 : n === 2 ? 120 : 92;
  return (
    <div style={{ position: "absolute", left: 60, right: 60, top, ...card(Math.min(1, box) * 0.45), padding: "26px 32px", boxSizing: "border-box", opacity: Math.min(1, box), transform: `scale(${lerp(0.94, 1, Math.min(1, box))})` }}>
      <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, letterSpacing: 4, color: col.accent }}>{label}</div>
      <div style={{ display: "flex", alignItems: "center", gap: 26, marginTop: 16 }}>
        <div style={{ width: 230, minHeight: 190, borderRadius: 26, background: brand.t.code, border: `2px solid ${alpha(col.accent, 0.45)}`, display: "flex", flexWrap: "wrap", alignItems: "center", justifyContent: "center", gap: 6, padding: 10, boxSizing: "border-box", flexShrink: 0 }}>
          {Array.from({ length: n }).map((_, k) => {
            const d = prog(f, at + 2 + k * 6, 26);
            const bob = Math.sin((f + k * 13) / 14) * 3 * d;
            return (
              <svg key={k} width={icon} height={icon} viewBox="0 0 24 24" fill="none" stroke={col.accent} strokeWidth={1.5} strokeLinecap="round" strokeLinejoin="round" style={{ transform: `translateY(${bob}px)`, filter: `drop-shadow(0 0 6px ${alpha(col.accent, 0.5)})` }}>
                {ps.map((p, j) => <path key={j} d={p} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - d} />)}
              </svg>
            );
          })}
        </div>
        <div style={{ flex: 1 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 46, color: col.text, letterSpacing: -1, lineHeight: 1.12, opacity: Math.min(1, realP), transform: `translateX(${(1 - Math.min(1, realP)) * 24}px)` }}>
            <Rich text={real} />
          </div>
          <div style={{ height: 2, background: ink(0.14), margin: "16px 0", width: `${Math.min(1, techP) * 100}%` }} />
          <div style={{ display: "flex", alignItems: "baseline", gap: 12, opacity: Math.min(1, techP), transform: `translateY(${(1 - Math.min(1, techP)) * 14}px)` }}>
            <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 54, color: col.accent, lineHeight: 1 }}>≈</span>
            <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: col.text, letterSpacing: -1, lineHeight: 1.15 }}><Rich text={tech} /></span>
          </div>
        </div>
      </div>
    </div>
  );
};

/* ===================================================== save-for-interview */

/**
 * The "save this for your next interview" beat, right BEFORE the recap (own short scene "save", ~2 s).
 * `at` = frame (scene-local) of the spoken word "save". The bookmark draws, then fills on "save".
 */
export const SaveForInterview: React.FC<{ at?: number; line?: string; top?: number }> = ({ at = 0, line = "for your next interview", top = 470 }) => {
  const f = useCurrentFrame();
  const col = c();
  const draw = prog(f, Math.max(0, at - 8), 14);
  const fill = pop(f, at, 260, 12);
  const txt = pop(f, at + 2, 200, 13);
  const glow = 0.5 + 0.5 * Math.sin(f / 6);
  return (
    <div style={{ position: "absolute", left: 60, right: 60, top, display: "flex", flexDirection: "column", alignItems: "center", gap: 26 }}>
      <svg width={220} height={220} viewBox="0 0 24 24" fill={alpha(col.accent, 0.9 * Math.min(1, fill))} stroke={col.accent} strokeWidth={1.4} strokeLinejoin="round" style={{ transform: `scale(${lerp(0.85, 1, Math.min(1, fill))}) rotate(${(1 - Math.min(1, fill)) * -8}deg)`, filter: `drop-shadow(0 0 ${14 + 14 * glow}px ${alpha(col.accent, 0.55)})` }}>
        <path d="M6 3h12v18l-6-4-6 4z" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - draw} />
      </svg>
      <div style={{ textAlign: "center", opacity: Math.min(1, txt), transform: `translateY(${(1 - Math.min(1, txt)) * 26}px)` }}>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 120, color: col.text, letterSpacing: -4, lineHeight: 1 }}>Save this</div>
        <div style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 84, color: col.accent, lineHeight: 1.1, marginTop: 6 }}>{line}</div>
      </div>
    </div>
  );
};

/* ============================================================ cliffhanger */

/**
 * Edge-case comment question (own short scene "edge", placed after the recap and BEFORE the existing CtaScene).
 * `question` accepts *accent* words. `at` = scene-local frame of the first question word; `promptAt` = "comment".
 * The EDGE CASE tag uses amber on a dark plate (warm-theme contrast rule).
 */
export const CliffhangerCard: React.FC<{ question: string; at?: number; promptAt?: number; prompt?: string; label?: string; top?: number }> = ({
  question, at = 0, promptAt, prompt = "Comment how you'd fix it", label = "EDGE CASE", top = 300,
}) => {
  const f = useCurrentFrame();
  const col = c();
  const tag = pop(f, Math.max(0, at - 6), 220, 12);
  const q = pop(f, at, 170, 14);
  const pA = promptAt ?? at + 45;
  const pr = pop(f, pA, 200, 13);
  const bounce = Math.abs(Math.sin(f / 7)) * 14 * Math.min(1, pr);
  const qmark = 1 + 0.06 * Math.sin(f / 5);
  return (
    <div style={{ position: "absolute", left: 60, right: 60, top }}>
      <span style={{ display: "inline-flex", alignItems: "center", gap: 10, background: "rgba(0,0,0,0.78)", border: `2px solid ${col.amber}`, borderRadius: 12, padding: "8px 16px", opacity: Math.min(1, tag), transform: `scale(${lerp(0.8, 1, Math.min(1, tag))})` }}>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, letterSpacing: 4, color: col.amber }}>⚠ {label}</span>
      </span>
      <div style={{ ...card(Math.min(1, q) * 0.5), marginTop: 26, padding: "36px 40px", display: "flex", gap: 26, alignItems: "flex-start", opacity: Math.min(1, q), transform: `scale(${lerp(0.94, 1, Math.min(1, q))})` }}>
        <div style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 150, color: col.accent, lineHeight: 0.8, transform: `scale(${qmark})` }}>?</div>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 62, color: col.text, letterSpacing: -1.5, lineHeight: 1.12 }}><Rich text={question} /></div>
      </div>
      <div style={{ marginTop: 34, display: "flex", alignItems: "center", gap: 20, ...card(Math.min(1, pr) * 0.4), padding: "22px 30px", opacity: Math.min(1, pr), transform: `translateY(${(1 - Math.min(1, pr)) * 24}px)` }}>
        <svg width={56} height={56} viewBox="0 0 24 24" fill="none" stroke={col.accent} strokeWidth={2} strokeLinecap="round" strokeLinejoin="round"><path d="M21 12a8 8 0 0 1-11.6 7.1L3 21l1.9-6.4A8 8 0 1 1 21 12z" /></svg>
        <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 46, color: col.text, letterSpacing: -1 }}>{prompt}</span>
        <svg width={44} height={44} viewBox="0 0 24 24" fill="none" stroke={col.accent} strokeWidth={2.6} strokeLinecap="round" strokeLinejoin="round" style={{ marginLeft: "auto", transform: `translateY(${bounce}px)` }}><path d="M12 4v15M6 13l6 6 6-6" /></svg>
      </div>
    </div>
  );
};

