import React from "react";
import { AbsoluteFill, Audio, Easing, Img, Loop, OffthreadVideo, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import type { CapPhrase, SceneSpec, TimelineSpec, TitleSpec } from "./types";
import { useFonts } from "./fonts";

const clamp = { extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const };
const DEFAULT_GOLD = "#F5B700";

// ---------- visual layer: one scene (image/video + motion + grade) ----------
const motionTransform = (m: SceneSpec["motion"], k: number, amt: number) => {
  const e = Easing.inOut(Easing.sin)(k);
  switch (m) {
    case "push-out": return `scale(${1 + amt * (1 - e)})`;
    case "pan-left": return `scale(${1 + amt}) translateX(${(0.5 - k) * amt * 100}%)`;
    case "pan-right": return `scale(${1 + amt}) translateX(${(k - 0.5) * amt * 100}%)`;
    case "pan-up": return `scale(${1 + amt}) translateY(${(0.5 - k) * amt * 100}%)`;
    case "pan-down": return `scale(${1 + amt}) translateY(${(k - 0.5) * amt * 100}%)`;
    case "drift": return `scale(${1 + amt * 0.6}) translate(${Math.sin(k * 3.1) * amt * 40}%, ${Math.cos(k * 2.3) * amt * 25}%)`;
    case "static": return "none";
    case "push-in": default: return `scale(${1 + amt * e})`;
  }
};

const SceneVisual: React.FC<{ s: SceneSpec; lead: number; fps: number }> = ({ s, lead, fps }) => {
  const f = useCurrentFrame();
  const total = Math.max(1, Math.round((s.end - s.start) * fps) + lead);
  const k = Math.min(1, f / total);
  const amt = s.motionAmount ?? 0.12;
  const tr = s.transition ?? "crossfade";
  const td = tr === "cut" ? 0 : Math.round((s.transitionDur ?? 0.5) * fps);
  const opacity = tr === "crossfade" && td > 0 ? interpolate(f, [0, td], [0, 1], clamp) : 1;
  const g = s.grade ?? {};
  const filter = `brightness(${g.brightness ?? 1}) contrast(${g.contrast ?? 1.05}) saturate(${g.saturate ?? 1.05})` +
    (g.blur ? ` blur(${g.blur}px)` : "") + (g.grayscale ? ` grayscale(${g.grayscale})` : "");
  const base = `${s.flip ? "scaleX(-1) " : ""}scale(${s.zoom ?? 1})`;
  const style: React.CSSProperties = { width: "100%", height: "100%", objectFit: "cover", transform: `${base} ${motionTransform(s.motion, k, amt)}`, transformOrigin: s.origin ?? "50% 50%", filter };
  const isVideo = (s.kind ?? (/\.(mp4|mov|webm|mkv)$/i.test(s.asset) ? "video" : "image")) === "video";
  const src = staticFile(s.asset);
  const vid = <OffthreadVideo src={src} muted startFrom={Math.round((s.videoStartFrom ?? 0) * fps)} playbackRate={s.playbackRate ?? 1} style={style} />;
  return (
    <AbsoluteFill style={{ opacity, overflow: "hidden", background: "#000" }}>
      {isVideo ? (s.clipDur ? <Loop durationInFrames={Math.round(s.clipDur * fps)}>{vid}</Loop> : vid) : <Img src={src} style={style} />}
      {g.tint && <AbsoluteFill style={{ background: g.tint, mixBlendMode: "multiply" }} />}
      {(s.dim ?? 0) > 0 && <AbsoluteFill style={{ background: `rgba(0,0,0,${s.dim})` }} />}
      {tr === "dip" && td > 0 && <AbsoluteFill style={{ background: "#000", opacity: interpolate(f, [0, td], [1, 0], clamp) }} />}
    </AbsoluteFill>
  );
};

// ---------- text layer: kinetic titles ----------
const isEmph = (w: string, em?: string[]) => !!em?.some((e) => e.toLowerCase() === w.replace(/[^\w']/g, "").toLowerCase());

const Title: React.FC<{ t: TitleSpec; gold: string; fps: number }> = ({ t, gold, fps }) => {
  const f = useCurrentFrame();
  const dur = Math.round((t.end - t.start) * fps);
  const out = interpolate(f, [dur - 8, dur], [1, 0], clamp);
  const style = t.style ?? "kinetic";
  const words = t.text.split(/\s+/);
  const size = t.size ?? (style === "kinetic" ? 170 : style === "quote" ? 70 : 120);
  const pos = t.position ?? "center";
  const justify = pos === "top" ? "flex-start" : pos === "bottom" ? "flex-end" : "center";
  const pad = pos === "top" ? 150 : pos === "bottom" ? 300 : 0;
  const stroke = "6px #000";

  if (style === "lowerthird") {
    const slide = spring({ frame: f, fps, config: { damping: 18, stiffness: 120 } });
    return (
      <div style={{ position: "absolute", left: 110, bottom: 330, opacity: out, transform: `translateX(${(1 - slide) * -120}px)`, display: "flex", gap: 22, alignItems: "stretch" }}>
        <div style={{ width: 10, background: gold, borderRadius: 4 }} />
        <div>
          <div style={{ fontFamily: "BebasNeue", fontSize: 92, color: "#fff", lineHeight: 1, letterSpacing: 2, textShadow: "0 4px 18px rgba(0,0,0,.8)" }}>
            {words.map((w, i) => <span key={i} style={{ color: isEmph(w, t.emphasis) ? gold : "#fff" }}>{w}{" "}</span>)}
          </div>
          {t.sub && <div style={{ fontFamily: "MontserratSemi", fontSize: 32, color: "#E4E4E7", marginTop: 6, letterSpacing: 3 }}>{t.sub}</div>}
        </div>
      </div>
    );
  }
  if (style === "chapter") {
    const a = interpolate(f, [0, 12], [0, 1], clamp);
    return (
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", opacity: a * out }}>
        <div style={{ fontFamily: "MontserratSemi", fontSize: 34, letterSpacing: 12, color: gold }}>{t.sub ?? ""}</div>
        <div style={{ fontFamily: "BebasNeue", fontSize: size, color: "#fff", letterSpacing: 4, textShadow: "0 6px 30px rgba(0,0,0,.85)", transform: `scale(${interpolate(f, [0, dur], [0.96, 1.04], clamp)})` }}>{t.text}</div>
        <div style={{ width: interpolate(f, [4, 24], [0, 360], clamp), height: 6, background: gold, borderRadius: 3, marginTop: 10 }} />
      </AbsoluteFill>
    );
  }
  if (style === "card") {
    const lines = t.text.split("|");
    return (
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-end", paddingBottom: 250, opacity: out }}>
        {lines.map((ln, li) => {
          const ls = t.lineStarts ? Math.round((t.lineStarts[li] ?? 0) * fps) : li * 6;
          const a = interpolate(f, [ls, ls + 12], [0, 1], clamp);
          return (
            <div key={li} style={{ opacity: a, transform: `translateY(${(1 - a) * 18}px)`, fontFamily: "BebasNeue", fontSize: size, letterSpacing: 3, lineHeight: 1.04, textAlign: "center", maxWidth: 1700 }}>
              {ln.trim().split(/\s+/).map((w, i) => (
                <span key={i} style={{ color: isEmph(w, t.emphasis) ? gold : "#fff", WebkitTextStroke: "5px #000", paintOrder: "stroke fill", textShadow: isEmph(w, t.emphasis) ? `0 0 34px ${gold}77` : "0 6px 26px rgba(0,0,0,.85)" }}>{w}{" "}</span>
              ))}
            </div>
          );
        })}
        {t.sub && <div style={{ fontFamily: "MontserratSemi", fontSize: 40, color: "#fff", marginTop: 14, textShadow: "0 3px 14px #000", WebkitTextStroke: "4px #000", paintOrder: "stroke fill" }}>{t.sub}</div>}
      </AbsoluteFill>
    );
  }
  if (style === "quote") {
    const a = interpolate(f, [0, 14], [0, 1], clamp);
    return (
      <AbsoluteFill style={{ alignItems: "center", justifyContent: justify, paddingTop: pad, opacity: a * out }}>
        <div style={{ maxWidth: 1400, textAlign: "center", fontFamily: "Montserrat", fontSize: size, lineHeight: 1.18, color: "#fff", textShadow: "0 4px 24px rgba(0,0,0,.9)" }}>
          {words.map((w, i) => <span key={i} style={{ color: isEmph(w, t.emphasis) ? gold : "#fff" }}>{w}{" "}</span>)}
          {t.sub && <div style={{ fontFamily: "MontserratSemi", fontSize: 36, color: gold, marginTop: 24, letterSpacing: 4 }}>{t.sub}</div>}
        </div>
      </AbsoluteFill>
    );
  }
  // kinetic / center: staggered pop-in words
  const stagger = style === "kinetic" ? 4 : 2;
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: justify, paddingTop: pad, opacity: out }}>
      <div style={{ display: "flex", flexWrap: "wrap", justifyContent: "center", gap: `0 ${size * 0.22}px`, maxWidth: 1600, fontFamily: "BebasNeue", fontSize: size, lineHeight: 0.98, letterSpacing: 3 }}>
        {words.map((w, i) => {
          if (w === "|") return <div key={i} style={{ flexBasis: "100%", height: 0 }} />;
          const p = spring({ frame: f - i * stagger, fps, config: { damping: 11, stiffness: 160, mass: 0.7 } });
          const e = isEmph(w, t.emphasis);
          return (
            <span key={i} style={{ display: "inline-block", opacity: Math.min(1, p * 1.6), transform: `translateY(${(1 - p) * 50}px) scale(${0.7 + 0.3 * p})`, color: e ? gold : "#fff", WebkitTextStroke: stroke, paintOrder: "stroke fill", textShadow: e ? `0 0 40px ${gold}88` : "0 8px 30px rgba(0,0,0,.7)" }}>{w}</span>
          );
        })}
      </div>
      {t.sub && <div style={{ fontFamily: "MontserratSemi", fontSize: 38, letterSpacing: 8, color: "#E4E4E7", marginTop: 18, textShadow: "0 3px 14px #000" }}>{t.sub}</div>}
    </AbsoluteFill>
  );
};

// ---------- lower-third synced captions (fixed overlay) ----------
// deterministic 1-2 line split: break near the middle, prefer after punctuation / before conjunctions, never leave a weak last word or a 1-word line
const WEAK = new Set(["a", "an", "the", "to", "of", "and", "in", "on", "for", "his", "her", "my", "your", "i", "he", "she", "it", "was", "struck", "heavy"]);
const CONJ = new Set(["and", "but", "then", "while", "so", "because", "until", "how"]);
const nw = (w: string) => w.toLowerCase().replace(/[^a-z']/g, "");
function splitLines<T extends { w: string }>(ws: T[], maxChars: number): T[][] {
  const txt = (a: T[]) => a.map((x) => x.w).join(" ");
  if (txt(ws).length <= maxChars || ws.length < 4) return [ws];
  let best = -1, bestScore = Infinity;
  for (let i = 2; i <= ws.length - 2; i++) {
    const l = txt(ws.slice(0, i)).length, r = txt(ws.slice(i)).length;
    let sc = Math.abs(l - r);
    if (/[,;:.!?]$/.test(ws[i - 1].w)) sc -= 14;
    if (CONJ.has(nw(ws[i].w))) sc -= 10;
    if (WEAK.has(nw(ws[i - 1].w))) sc += 25;
    if (Math.max(l, r) > maxChars + 6) sc += 40;
    if (sc < bestScore) { bestScore = sc; best = i; }
  }
  return [ws.slice(0, best), ws.slice(best)];
}
const titleCase = (w: string) => w.replace(/^([^A-Za-z]*)([a-z])/, (_m, a, b) => a + b.toUpperCase());
const Captions: React.FC<{ phrases: CapPhrase[]; gold: string; bottom: number; size: number; tc: boolean; pop: boolean; font: string; stroke: number; hidden: (t: number) => boolean; maxChars?: number; bottomAt?: (t: number) => number | undefined }> = ({ phrases, gold, bottom, size, tc, pop, font, stroke, hidden, maxChars = 40, bottomAt }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = f / fps;
  // active phrase (hold until next one starts or 0.25s after end)
  let cur: CapPhrase | null = null;
  for (let i = 0; i < phrases.length; i++) {
    const p = phrases[i];
    const nextStart = phrases[i + 1]?.start ?? Infinity;
    if (t >= p.start - 0.04 && t < Math.min(p.end + 0.25, nextStart)) { cur = p; break; }
  }
  if (!cur || hidden(t)) return null;
  const inK = interpolate(t, [cur.start - 0.04, cur.start + 0.08], [0, 1], clamp);
  return (
    <div style={{ position: "absolute", left: 0, right: 0, bottom: bottomAt?.(t) ?? bottom, display: "flex", justifyContent: "center", opacity: inK, transform: `translateY(${(1 - inK) * 10}px)` }}>
      <div style={{ textAlign: "center", fontFamily: font, fontSize: size, lineHeight: 1.22, letterSpacing: 0.5 }}>
        {splitLines(cur.words, maxChars).map((line, li) => (
          <div key={li} style={{ whiteSpace: "nowrap" }}>
            {line.map((w, i) => {
              const active = t >= w.start && t < w.end;
              return (
                <span key={i} style={{ display: "inline-block", marginRight: i < line.length - 1 ? size * 0.32 : 0, color: w.gold ? gold : "#FFFFFF", WebkitTextStroke: `${stroke}px rgba(0,0,0,.92)`, paintOrder: "stroke fill", textShadow: "0 4px 16px rgba(0,0,0,.6)", transform: `scale(${pop && active ? 1.07 : 1})` }}>{tc ? titleCase(w.w) : w.w}</span>
              );
            })}
          </div>
        ))}
      </div>
    </div>
  );
};

// subtle animated film grain: 4 pre-rendered noise tiles, random offset per frame
const Grain: React.FC<{ amount: number }> = ({ amount }) => {
  const f = useCurrentFrame();
  const tile = f % 4;
  const ox = (f * 137) % 512, oy = (f * 251) % 512;
  return <AbsoluteFill style={{ backgroundImage: `url(${staticFile(`fx/grain${tile}.png`)})`, backgroundPosition: `${ox}px ${oy}px`, opacity: amount, mixBlendMode: "overlay", pointerEvents: "none" }} />;
};

export const Long: React.FC<{ timeline: TimelineSpec; captions: CapPhrase[] }> = ({ timeline: tl, captions }) => {
  useFonts();
  const { fps } = useVideoConfig();
  const st = tl.style ?? {};
  const gold = st.gold ?? DEFAULT_GOLD;
  const capBottom = st.captionBottom ?? 170; // >= 140px so YouTube's player controls never cover captions
  const lead = (s: SceneSpec) => ((s.transition ?? "crossfade") === "crossfade" ? Math.round((s.transitionDur ?? 0.5) * fps) : 0);
  const allTitles: TitleSpec[] = [...(tl.titles ?? []), ...tl.scenes.flatMap((s) => s.titles ?? [])];
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <Audio src={staticFile(tl.audio)} />
      {tl.scenes.map((s, i) => {
        const L = lead(s);
        const from = Math.max(0, Math.round(s.start * fps) - L);
        const dur = Math.round(s.end * fps) - from + 1;
        return (
          <Sequence key={s.id ?? i} from={from} durationInFrames={Math.max(1, dur)} layout="none">
            <Sequence from={0} durationInFrames={Math.max(1, dur)}><SceneVisual s={s} lead={L} fps={fps} /></Sequence>
          </Sequence>
        );
      })}
      {/* legibility: vignette + bottom scrim */}
      <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,${st.vignette ?? 0.45}) 100%)` }} />
      <AbsoluteFill style={{ background: `linear-gradient(to top, rgba(0,0,0,${st.scrim ?? 0.5}) 0%, rgba(0,0,0,0) 32%)` }} />
      {allTitles.map((t, i) => (
        <Sequence key={`t${i}`} from={Math.round(t.start * fps)} durationInFrames={Math.max(1, Math.round((t.end - t.start) * fps))} layout="none">
          <Title t={t} gold={gold} fps={fps} />
        </Sequence>
      ))}
      {(st.grain ?? 0) > 0 && <Grain amount={st.grain ?? 0} />}
      <Captions phrases={captions} gold={gold} bottom={capBottom} size={st.captionSize ?? 60} tc={!!st.titleCase} pop={st.wordPop ?? true}
        font={st.captionFont ?? "Montserrat"} stroke={st.captionStroke ?? 7}
        hidden={(t) => allTitles.some((x) => x.hideCaptions && t >= x.start && t < x.end)}
        bottomAt={(t) => tl.scenes.find((sc) => t >= sc.start && t < sc.end)?.captionBottom} />
    </AbsoluteFill>
  );
};
