import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../brand";
import { lerp, pop, prog, VideoData } from "../lib";
import { card, Mono } from "../ui";

const c = brand.color;

/**
 * Scene (or run of scenes id..to) with NO overlap with its neighbours: fades out over its last 8 frames,
 * the next one fades in over its first 8 frames, so badges of two scenes are never on screen together.
 * The very first scene starts fully visible (frame 0 reads as a thumbnail).
 */
export const CleanSeq: React.FC<{ data: VideoData; id: string; to?: string; children: React.ReactNode }> = ({ data, id, to, children }) => {
  const find = (x: string) => {
    const s = data.scenes.find((y) => y.id === x);
    if (!s) throw new Error(`scene "${x}" missing in ${data.id}`);
    return s;
  };
  const s = find(id);
  const end = to ? find(to).endFrame : s.endFrame;
  const len = end - s.startFrame;
  const last = end >= data.durationInFrames;
  return (
    <Sequence from={s.startFrame} durationInFrames={len}>
      <Fade duration={len} first={s.startFrame === 0} last={last}>{children}</Fade>
    </Sequence>
  );
};

const Fade: React.FC<{ duration: number; first: boolean; last: boolean; children: React.ReactNode }> = ({ duration, first, last, children }) => {
  const f = useCurrentFrame();
  const enter = first ? 1 : prog(f, 0, 8);
  const exit = last ? 1 : 1 - prog(f, duration - 8, 8, (t) => t);
  return <AbsoluteFill style={{ opacity: Math.min(enter, exit), transform: `translateY(${(1 - enter) * 18}px)` }}>{children}</AbsoluteFill>;
};

/** Headline swap inside one long canvas: kicker + sans title + serif-italic accent, crossfading by frame. */
export const Headline: React.FC<{ kicker: string; title: string; accent?: string; p: number; top?: number }> = ({ kicker, title, accent, p, top = 262 }) => (
  <div style={{ position: "absolute", left: 60, right: 60, top, opacity: p, transform: `translateY(${(1 - p) * 24}px)` }}>
    <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28, letterSpacing: 5, color: c.accent, marginBottom: 12 }}>{kicker}</div>
    <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 76, letterSpacing: -2, color: c.text, lineHeight: 1 }}>
      {title}
      {accent && <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 88, marginLeft: 18, letterSpacing: -1 }}>{accent}</span>}
    </div>
  </div>
);

/** Small mono pill badge. */
export const Badge: React.FC<{ text: string; col?: string; p?: number; size?: number; solid?: boolean; style?: React.CSSProperties }> = ({ text, col = c.accent, p = 1, size = 26, solid = false, style }) => (
  <span
    style={{
      fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, letterSpacing: 2, color: solid ? c.bg : col,
      background: solid ? col : alpha(col, 0.12), border: `2px solid ${col}`, padding: "6px 16px", borderRadius: 12,
      opacity: p, transform: `scale(${lerp(0.7, 1, p)})`, display: "inline-block", whiteSpace: "nowrap", ...style,
    }}
  >
    {text}
  </span>
);

export type RecapRow = { at: number; n: string; t: string; s: string; col: string };
export const RecapRows: React.FC<{ kicker: string; title: string; accent: string; rows: RecapRow[] }> = ({ kicker, title, accent, rows }) => {
  const f = useCurrentFrame();
  return (
    <>
      <Headline kicker={kicker} title={title} accent={accent} p={prog(f, 0, 14)} />
      {rows.map((r, i) => {
        const p = pop(f, r.at - 4, 180, 13);
        const done = prog(f, r.at + 10, 10);
        return (
          <div
            key={r.n}
            style={{
              position: "absolute", left: 60, right: 60, top: 470 + i * 195, height: 165, ...card(done * 0.6, r.col),
              display: "flex", alignItems: "center", gap: 30, padding: "0 36px", opacity: p, transform: `translateX(${(1 - p) * -90}px)`,
            }}
          >
            <div style={{ width: 84, height: 84, borderRadius: 24, background: r.col, color: c.bg, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 48, flexShrink: 0 }}>{r.n}</div>
            <div style={{ flex: 1 }}>
              <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 42, color: c.text, letterSpacing: -1, lineHeight: 1.1 }}>{r.t}</div>
              <Mono size={24} color={c.muted}>{r.s}</Mono>
            </div>
          </div>
        );
      })}
    </>
  );
};

export type RealItem = { at: number; label: string; sub: string; code: [string, string][]; tag: string };
export const RealCards: React.FC<{ kicker: string; items: RealItem[]; tagAt: number }> = ({ kicker, items, tagAt }) => {
  const f = useCurrentFrame();
  const used = prog(f, tagAt, 10);
  const H = items.length > 2 ? 220 : 270;
  return (
    <>
      <Headline kicker={kicker} title="Used in" accent="production" p={prog(f, 0, 14)} />
      {items.map((it, i) => {
        const p = pop(f, it.at - 6, 170, 13);
        return (
          <div
            key={it.label}
            style={{
              position: "absolute", left: 60, right: 60, top: 470 + i * (H + 30), height: H, ...card(used * 0.5),
              padding: "22px 34px", opacity: p, transform: `translateX(${(1 - p) * 90}px) scale(${lerp(0.96, 1, p)})`,
              display: "flex", flexDirection: "column", justifyContent: "space-between", boxSizing: "border-box",
            }}
          >
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
              <div style={{ display: "flex", alignItems: "baseline", gap: 16 }}>
                <Mono size={30} color={c.accent} weight={700} spacing={3}>{it.label}</Mono>
                <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 38, color: c.text }}>{it.sub}</span>
              </div>
              <Badge text={it.tag} solid size={22} p={p} />
            </div>
            <div style={{ background: brand.t.code, borderRadius: 16, padding: "16px 24px", border: `1px solid ${ink(0.08)}` }}>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 500, fontSize: 31 }}>
                {it.code.map(([t, col], k) => <span key={k} style={{ color: col }}>{t}</span>)}
              </span>
            </div>
          </div>
        );
      })}
    </>
  );
};

const Icon: React.FC<{ d: string; label: string; at: number; f: number }> = ({ d, label, at, f }) => {
  const p = pop(f, at, 190, 11);
  const pulse = f > at + 20 ? 1 + Math.sin((f - at) / 7) * 0.03 : 1;
  return (
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 16, opacity: p, transform: `scale(${lerp(0.5, 1, p) * pulse})` }}>
      <div style={{ width: 150, height: 150, ...card(p * 0.5), display: "flex", alignItems: "center", justifyContent: "center", borderRadius: 38 }}>
        <svg width="70" height="70" viewBox="0 0 24 24" fill="none" stroke={c.accent} strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>
      </div>
      <Mono size={28} color={c.text} weight={700} spacing={4}>{label}</Mono>
    </div>
  );
};

export const CtaScene: React.FC<{ kicker: string; line1: string; accent: string; typedText: string; tComment: number; tFollow: number }> = ({ kicker, line1, accent, typedText, tComment, tFollow }) => {
  const f = useCurrentFrame();
  const q = prog(f, 0, 14);
  const box = pop(f, 8, 170, 13);
  const typed = Math.floor(Math.max(0, f - (tComment + 2)) / 2);
  const caret = Math.floor(f / 8) % 2 === 0;
  const sendP = prog(f, tComment + 2 + typedText.length * 2 + 4, 10);
  return (
    <>
      <div style={{ position: "absolute", left: 60, right: 60, top: 268, opacity: q, transform: `translateY(${(1 - q) * 30}px)` }}>
        <Mono size={28} color={c.accent} weight={700} spacing={5}>{kicker}</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 84, color: c.text, letterSpacing: -2.5, lineHeight: 1.02, marginTop: 14 }}>
          {line1} <br />
          <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 100 }}>{accent}</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 640, ...card(box * 0.4), padding: "30px 36px", opacity: box, transform: `scale(${lerp(0.92, 1, box)})` }}>
        <div style={{ display: "flex", alignItems: "center", gap: 18, marginBottom: 22 }}>
          <div style={{ width: 54, height: 54, borderRadius: 54, background: `linear-gradient(135deg, ${c.accent}, ${c.alt})` }} />
          <Mono size={26} color={c.muted} spacing={3}>YOUR COMMENT</Mono>
        </div>
        <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between" }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 70, color: c.text, letterSpacing: -1.5 }}>
            {typedText.slice(0, typed)}
            <span style={{ display: "inline-block", width: 5, height: 62, background: caret ? c.accent : "transparent", marginLeft: 4, verticalAlign: "middle" }} />
          </div>
          <div style={{ width: 84, height: 84, borderRadius: 84, background: c.accent, display: "flex", alignItems: "center", justifyContent: "center", transform: `scale(${lerp(1, 1.12, sendP)})`, boxShadow: sendP > 0 ? `0 0 ${40 * sendP}px ${alpha(c.accent, 0.55)}` : "none" }}>
            <svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke={c.bg} strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round"><path d="M22 2L11 13M22 2l-7 20-4-9-9-4z" /></svg>
          </div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1000, display: "flex", justifyContent: "center", gap: 70 }}>
        <Icon f={f} at={tComment + 10} label="SAVE" d="M6 3h12v18l-6-4-6 4z" />
        <Icon f={f} at={tComment + 22} label="SHARE" d="M22 2L11 13M22 2l-7 20-4-9-9-4z" />
        <Icon f={f} at={tFollow - 2} label="FOLLOW" d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM19 8v6M22 11h-6" />
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 1225, textAlign: "center", opacity: prog(f, tFollow, 14) }}>
        <Mono size={32} color={c.accent} weight={700} spacing={3}>{brand.handle}</Mono>
      </div>
    </>
  );
};
