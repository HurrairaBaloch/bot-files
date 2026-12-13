import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { CtaScene, Headline } from "../../../shared/Kit";
import { StampSlam } from "../../../shared/styles";
import { WORLD_MASK } from "../../geohash/scenes/worldMask";
import { sceneOf, wf } from "../timeline";

const c = brand.color;

/** Dark plate so red / amber type always has contrast. */
const plate = (col: string): React.CSSProperties => ({ background: alpha("#000000", 0.62), border: `2px solid ${col}`, borderRadius: 14, padding: "6px 16px" });

/* ------------------------------------------------------------------ icons */
export const Svg: React.FC<{ d: string; col: string; size?: number; sw?: number }> = ({ d, col, size = 64, sw = 1.8 }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={col} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>
);
export const I = {
  laptop: "M4 5h16v11H4zM2 19h20",
  server: "M4 3h16v7H4zM4 14h16v7H4zM8 6.5h.01M8 17.5h.01",
  globe: "M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zM2 12h20M12 2c3 3 3 17 0 20M12 2c-3 3-3 17 0 20",
  search: "M11 4a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM21 21l-5-5",
  root: "M12 3v5M12 8L5 14M12 8l7 6M12 8v6M5 14v5M12 14v5M19 14v5",
  dotcom: "M4 6h16v12H4zM8 12h.01M11 10v4M14 10v4",
  phone: "M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z",
  clock: "M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zM12 6v6l4 2",
  pin: "M12 22s7-6.5 7-12a7 7 0 0 0-14 0c0 5.5 7 12 7 12zM12 12.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5z",
  check: "M5 12l5 5L20 7",
  x: "M6 6l12 12M18 6L6 18",
};

const LETTERS = "ABCDEFGHIJKLM".split("");
const GOOGLE_IP = "142.250.190.78";

/** The 13 root-server letters as a tile grid (7 + 6). `hot` 0..1 glows them, `warn` 0..1 tints red. */
const RootGrid: React.FC<{ f: number; top: number; hot?: number; warn?: number; enterAt?: number; label?: string }> = ({ f, top, hot = 0, warn = 0, enterAt = -999, label = "ROOT SERVERS" }) => {
  const T = 112;
  const G = 16;
  const tone = warn > 0.5 ? c.red : c.accent;
  return (
    <div style={{ position: "absolute", left: 60, right: 60, top, display: "flex", flexDirection: "column", alignItems: "center", gap: G }}>
      {[LETTERS.slice(0, 7), LETTERS.slice(7)].map((row, ri) => (
        <div key={ri} style={{ display: "flex", gap: G }}>
          {row.map((L, i) => {
            const k = ri * 7 + i;
            const p = enterAt < -100 ? 1 : Math.min(1, pop(f, enterAt + k, 220, 14));
            const shake = warn > 0.5 ? Math.sin((f + k * 3) * 1.7) * 3 * warn : 0;
            return (
              <div
                key={L}
                style={{
                  width: T, height: T, borderRadius: 24, ...card(0.15 + hot * 0.5, tone), border: `2px solid ${alpha(tone, 0.35 + hot * 0.6)}`,
                  display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 4,
                  opacity: p, transform: `translateX(${shake}px) scale(${lerp(0.8, 1, p) * (1 + 0.05 * hot * Math.max(0, Math.sin(f / 5 + k)))})`,
                }}
              >
                <Svg d={I.server} col={tone} size={40} />
                <Mono size={24} color={c.text} weight={700} spacing={1}>{L}</Mono>
              </div>
            );
          })}
        </div>
      ))}
      <Mono size={24} color={c.muted} weight={700} spacing={4}>{label}</Mono>
    </div>
  );
};

/* ---------------------------------------------------------------- 01 hook */
const NAMES = ["google.com", "youtube.com", "wikipedia.org", "github.com", "amazon.com", "bbc.co.uk", "reddit.com", "netflix.com", "openai.com", "stackoverflow.com", "instagram.com", "apple.com"];
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("hook").startFrame;
  const t400 = wf("hook", "400") - s0;
  const t13 = wf("hook", "13") - s0;
  const big = 1 + 0.06 * Math.max(0, 1 - Math.abs(f - t400 - 4) / 10);
  const hot = prog(f, t13 - 3, 8);
  const scroll = (f * 6) % 2400;
  return (
    <>
      <Headline kicker="01 / THE INTERNET'S PHONEBOOK" title="How DNS" accent="works" p={1} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 300, ...card(0.25), padding: "26px 34px", boxSizing: "border-box", overflow: "hidden" }}>
        <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
          <Svg d={I.globe} col={c.accent} size={40} />
          <Mono size={24} color={c.muted} weight={700} spacing={4}>REGISTERED NAMES</Mono>
        </div>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 118, letterSpacing: -4, color: c.accent, lineHeight: 1.05, marginTop: 6, transform: `scale(${big})`, transformOrigin: "left center" }}>
          400,000,000<span style={{ fontSize: 70 }}>+</span>
        </div>
        <div style={{ position: "absolute", left: 0, top: 222, whiteSpace: "nowrap", transform: `translateX(${-scroll}px)`, display: "flex", gap: 18 }}>
          {[...NAMES, ...NAMES, ...NAMES].map((n, i) => (
            <span key={i} style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, color: ink(0.62), background: brand.t.code, borderRadius: 10, padding: "6px 14px" }}>{n}</span>
          ))}
        </div>
      </div>
      {/* funnel arrow */}
      <div style={{ position: "absolute", left: 0, right: 0, top: 752, display: "flex", justifyContent: "center", alignItems: "center", gap: 18 }}>
        <svg width="40" height="56" viewBox="0 0 40 56"><path d="M20 2v44M6 32l14 16 14-16" stroke={c.accent} strokeWidth="5" fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg>
        <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: c.text }}>start at only <span style={{ color: c.accent }}>13</span></span>
      </div>
      <RootGrid f={f} top={832} hot={hot} label="13 ROOT SERVERS · A TO M" />
    </>
  );
};

/* ------------------------------------------------------------- 02 problem */
const BOOK = [
  { n: "google.com", ip: GOOGLE_IP },
  { n: "wikipedia.org", ip: "208.80.154.224" },
  { n: "github.com", ip: "140.82.112.3" },
];
const scramble = (len: number, seed: number) => {
  let s = "";
  let x = seed;
  for (let i = 0; i < len; i++) {
    x = (x * 9301 + 49297) % 233280;
    s += GOOGLE_IP[i] === "." ? "." : String(x % 10);
  }
  return s;
};
export const Problem: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("problem").startFrame;
  const tNum = wf("problem", "number") - s0;
  const tIp = wf("problem", "ip") - s0;
  const tPhone = wf("problem", "phone") - s0;
  const bar = pop(f, -4, 200, 14);
  const ipCard = pop(f, -1, 200, 14);
  const rolling = f >= tNum - 4 && f < tIp - 2;
  const solved = prog(f, tIp - 2, 8);
  const ipText = solved > 0 ? GOOGLE_IP : rolling ? scramble(GOOGLE_IP.length, Math.floor(f / 2)) : "???.???.???.??";
  const book = pop(f, 1, 190, 14);
  const ph = prog(f, tPhone - 3, 10);
  return (
    <>
      <Headline kicker="02 / NAMES VS NUMBERS" title="Computers need" accent="numbers" p={prog(f, -4, 10)} />
      {/* browser bar */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 120, ...card(0.1), display: "flex", alignItems: "center", gap: 22, padding: "0 32px", boxSizing: "border-box", opacity: bar, transform: `scale(${lerp(0.94, 1, Math.min(1, bar))})` }}>
        <Svg d={I.search} col={c.muted} size={46} />
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 52, color: c.text }}>google.com</span>
        <span style={{ marginLeft: "auto" }}><Mono size={22} color={c.muted} weight={700} spacing={3}>YOU TYPE</Mono></span>
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 568, display: "flex", justifyContent: "center", opacity: bar }}>
        <svg width="36" height="52" viewBox="0 0 40 56"><path d="M20 2v44M6 32l14 16 14-16" stroke={c.accent} strokeWidth="5" fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg>
      </div>
      {/* the number */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 630, height: 200, ...card(0.1 + solved * 0.6), padding: "22px 32px", boxSizing: "border-box", opacity: ipCard, transform: `scale(${lerp(0.94, 1, Math.min(1, ipCard)) * (1 + 0.03 * solved * Math.max(0, 1 - (f - tIp) / 12))})` }}>
        <Mono size={24} color={solved > 0.5 ? c.accent : c.muted} weight={700} spacing={4}>{solved > 0.5 ? "IP ADDRESS" : "WHAT THE COMPUTER NEEDS"}</Mono>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 84, letterSpacing: 2, color: solved > 0.5 ? c.accent : ink(0.55), marginTop: 10 }}>{ipText}</div>
      </div>
      {/* phonebook analogy */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 860, height: 390, ...card(ph * 0.4), padding: "24px 32px", boxSizing: "border-box", opacity: book, transform: `scale(${lerp(0.94, 1, Math.min(1, book))})` }}>
        <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
          <div style={{ opacity: lerp(0.35, 1, ph), transform: `rotate(${Math.sin(f / 2) * 8 * ph * Math.max(0, 1 - (f - tPhone) / 30)}deg)` }}><Svg d={I.phone} col={c.accent} size={40} /></div>
          <Mono size={24} color={ph > 0.5 ? c.accent : c.muted} weight={700} spacing={4}>{ph > 0.5 ? "LIKE A PHONEBOOK" : "NAME → NUMBER"}</Mono>
        </div>
        <div style={{ marginTop: 18, display: "flex", flexDirection: "column", gap: 14 }}>
          {BOOK.map((b, i) => {
            const rp = pop(f, 3 + i * 3, 200, 14);
            const shown = i === 0 ? solved : prog(f, tIp + 4 + i * 4, 8);
            return (
              <div key={b.n} style={{ height: 78, borderRadius: 16, background: brand.t.code, display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 26px", opacity: rp, transform: `translateX(${(1 - Math.min(1, rp)) * -40}px)` }}>
                <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 36, color: c.text }}>{b.n}</span>
                <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 36, color: shown > 0.5 ? c.accent : ink(0.3) }}>{shown > 0.5 ? b.ip : "• • •"}</span>
              </div>
            );
          })}
        </div>
      </div>
    </>
  );
};

/* ------------------------------------------------------------ 03 question */
const FAKE = ["shop", "blog", "news", "app", "cloud", "game", "pay", "mail", "food", "learn", "music", "photo", "travel", "code", "live", "home"];
const TLD = [".com", ".org", ".net", ".io", ".pk", ".dev", ".co"];
const fakeName = (i: number) => `${FAKE[(i * 7) % FAKE.length]}${(i * 37) % 97}${TLD[(i * 3) % TLD.length]}`;
export const Question: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("question").startFrame;
  const tFind = wf("question", "find") - s0;
  const tMs = wf("question", "milliseconds") - s0;
  const tFollow = wf("question", "follow") - s0;
  const box = pop(f, -4, 190, 14);
  const found = prog(f, tFind - 2, 10);
  const speed = 14 * (1 - 0.85 * prog(f, tFind, 40));
  const off = (f * speed) % 76;
  const ms = pop(f, tMs - 4, 220, 11);
  const fol = prog(f, tFollow - 4, 10);
  return (
    <>
      <Headline kicker="03 / THE PUZZLE" title="Find one in" accent="400 million" p={prog(f, -4, 10)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 600, ...card(0.1), overflow: "hidden", opacity: box, transform: `scale(${lerp(0.94, 1, Math.min(1, box))})` }}>
        <div style={{ position: "absolute", left: 24, right: 24, top: -off, display: "grid", gridTemplateColumns: "1fr 1fr 1fr", gap: 14 }}>
          {Array.from({ length: 36 }).map((_, i) => (
            <div key={i} style={{ height: 62, borderRadius: 12, background: brand.t.code, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, color: ink(0.4) }}>
              {fakeName(i + Math.floor((f * speed) / 76) * 3)}
            </div>
          ))}
        </div>
        <div style={{ position: "absolute", left: 0, right: 0, top: 0, bottom: 0, background: `linear-gradient(180deg, ${alpha(c.bg, 0.85)} 0%, transparent 22%, transparent 78%, ${alpha(c.bg, 0.85)} 100%)` }} />
        {/* the one we want */}
        <div style={{ position: "absolute", left: 180, right: 180, top: 250, height: 100, borderRadius: 20, background: c.bg, border: `3px solid ${c.accent}`, display: "flex", alignItems: "center", justifyContent: "center", gap: 18, boxShadow: `0 0 ${50 * found}px ${alpha(c.accent, 0.6)}`, opacity: lerp(0.0, 1, found), transform: `scale(${lerp(0.8, 1, found)})` }}>
          <Svg d={I.search} col={c.accent} size={46} sw={2.4} />
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 46, color: c.accent }}>google.com</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1070, height: 180, display: "flex", gap: 22 }}>
        <div style={{ flex: 1, ...card(0.1), display: "flex", flexDirection: "column", justifyContent: "center", padding: "0 30px", opacity: box }}>
          <Mono size={22} color={c.muted} weight={700} spacing={3}>NAMES TO SEARCH</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: c.text, letterSpacing: -2 }}>400M+</div>
        </div>
        <div style={{ flex: 1, ...card(ms * 0.6), display: "flex", alignItems: "center", gap: 20, padding: "0 30px", opacity: lerp(0.4, 1, Math.min(1, ms)) }}>
          <Svg d={I.clock} col={ms > 0.5 ? c.accent : c.muted} size={62} />
          <div>
            <Mono size={22} color={c.muted} weight={700} spacing={3}>TIME LIMIT</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 48, color: ms > 0.5 ? c.accent : ink(0.4), letterSpacing: -1, transform: `scale(${lerp(0.9, 1, Math.min(1, ms))})`, transformOrigin: "left center" }}>{ms > 0.3 ? "milliseconds" : "?"}</div>
          </div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 1012, textAlign: "center", opacity: fol }}>
        <Mono size={22} color={c.accent} weight={700} spacing={4}>▼ FOLLOW ONE LOOKUP</Mono>
      </div>
    </>
  );
};

/* ------------------------------------------- 04-06 the lookup path (one canvas) */
type Node = { n: string; sub: string; d: string };
const NODES: Node[] = [
  { n: "Your computer", sub: "cache · recent answers", d: I.laptop },
  { n: "Resolver", sub: "your ISP, or 1.1.1.1", d: I.search },
  { n: "Root server", sub: "one of 13 · A to M", d: I.root },
  { n: ".com servers", sub: "know every .com name", d: I.dotcom },
  { n: "Google's server", sub: "the final answer", d: I.server },
];
const ROW_TOP = 440;
const ROW_H = 140;
const ROW_GAP = 20;

const Chip: React.FC<{ text: string; col: string; p: number; solid?: boolean; dark?: boolean }> = ({ text, col, p, solid, dark }) => (
  <span
    style={{
      fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, letterSpacing: 1, whiteSpace: "nowrap",
      color: solid ? c.bg : col, background: solid ? col : dark ? alpha("#000000", 0.62) : alpha(col, 0.12),
      border: `2px solid ${col}`, borderRadius: 12, padding: "8px 14px", opacity: Math.min(1, p),
      transform: `scale(${lerp(0.8, 1, Math.min(1, p))})`, display: "inline-block",
    }}
  >
    {text}
  </span>
);

export const Path: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("cache").startFrame;
  const at = (scene: string, w: string, nth = 0) => wf(scene, w, nth) - s0;
  const rS = sceneOf("resolver").startFrame - s0;
  const wS = sceneOf("walk").startFrame - s0;
  // word anchors
  const tCache = at("cache", "cache");
  const tDone = at("cache", "done");
  const tNot = at("resolver", "not");
  const tRes = at("resolver", "resolver");
  const t1111 = at("resolver", "1.1.1.1");
  const tRoot = at("walk", "root");
  const tWho = at("walk", "who");
  const tPoints = at("walk", "points");
  const tDotcom = at("walk", ".com", 1);
  const tPoint = at("walk", "point");
  const tGoogle = at("walk", "googles");
  const tIp = at("walk", "ip");
  // headline: one at a time (out, then in), never two on screen
  const h1 = Math.min(prog(f, -4, 10), 1 - prog(f, rS - 8, 6));
  const h2 = Math.min(prog(f, rS, 8), 1 - prog(f, wS - 8, 6));
  const h3 = prog(f, wS, 8);
  // which nodes are live
  const live = [
    pop(f, -4, 200, 14),
    pop(f, tRes - 4, 200, 13),
    pop(f, tRoot - 4, 200, 13),
    pop(f, tDotcom - 4, 200, 13),
    pop(f, tGoogle - 4, 200, 13),
  ];
  const ghost = (i: number) => (i === 0 ? 1 : pop(f, -3 + i * 2, 200, 15));
  const cacheHit = prog(f, tDone - 3, 8);
  const miss = prog(f, tNot - 3, 8);
  const found = prog(f, tIp - 2, 8);
  // packet travels down the left rail to the newest live node
  const stops = [0, tRes - 8, tRoot - 8, tDotcom - 8, tGoogle - 8];
  let pos = 0;
  let moving = 0;
  stops.forEach((s, i) => {
    if (i === 0) return;
    const q = prog(f, s, 10);
    pos += q;
    if (q > 0.02 && q < 0.98) moving = 1;
  });
  const rowY = (i: number) => ROW_TOP + i * (ROW_H + ROW_GAP);
  const railX = 60 + 30 + 50; // centre of the icon box
  const packetY = rowY(0) + ROW_H / 2 + pos * (ROW_H + ROW_GAP);
  return (
    <>
      <Headline kicker="04 / STEP 1" title="Check the" accent="cache" p={h1} />
      <Headline kicker="05 / STEP 2" title="Ask a" accent="resolver" p={h2} />
      <Headline kicker="06 / STEP 3" title="Walk the" accent="tree" p={h3} />
      {/* rail: only in the gaps between rows, so it never runs through a card */}
      {[0, 1, 2, 3].map((k) => (
        <React.Fragment key={k}>
          <div style={{ position: "absolute", left: railX - 3, top: rowY(k) + ROW_H, width: 6, height: ROW_GAP, background: ink(0.14), borderRadius: 3 }} />
          <div style={{ position: "absolute", left: railX - 3, top: rowY(k) + ROW_H, width: 6, height: ROW_GAP * Math.min(1, Math.max(0, pos - k)), background: c.accent, borderRadius: 3, boxShadow: `0 0 12px ${alpha(c.accent, 0.7)}` }} />
        </React.Fragment>
      ))}
      {NODES.map((nd, i) => {
        const p = Math.min(1, live[i]);
        const g = ghost(i);
        const isLast = i === 4;
        const tone = i === 0 && miss > 0.5 && f < tRes ? c.red : c.accent;
        const glow = isLast ? found : p * (i === Math.round(pos) ? 0.55 : 0.15);
        return (
          <div
            key={nd.n}
            style={{
              position: "absolute", left: 60, right: 60, top: rowY(i), height: ROW_H, boxSizing: "border-box",
              ...card(glow, tone), border: `2px solid ${p > 0.5 ? alpha(tone, isLast ? 0.4 + found * 0.6 : 0.55) : ink(0.1)}`,
              display: "flex", alignItems: "center", gap: 26, padding: "0 30px",
              opacity: lerp(0.5, 1, p) * g, transform: `scale(${lerp(0.97, 1, p)})`,
            }}
          >
            <div style={{ width: 100, height: 100, borderRadius: 26, flexShrink: 0, background: p > 0.5 ? alpha(tone, 0.14) : brand.t.code, border: `2px solid ${p > 0.5 ? tone : ink(0.12)}`, display: "flex", alignItems: "center", justifyContent: "center", position: "relative", zIndex: 2 }}>
              <Svg d={nd.d} col={p > 0.5 ? tone : ink(0.35)} size={54} />
            </div>
            <div style={{ flex: 1, minWidth: 0 }}>
              <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 42, color: p > 0.5 ? c.text : ink(0.4), letterSpacing: -1, lineHeight: 1.1 }}>{p > 0.3 ? nd.n : "?"}</div>
              <Mono size={22} color={c.muted} style={{ opacity: p }}>{nd.sub}</Mono>
            </div>
            <div style={{ display: "flex", flexDirection: "column", alignItems: "flex-end", gap: 8 }}>
              {i === 0 && f < tRes - 4 ? (
                miss > 0 ? <Chip text="NOT HERE ✗" col={c.red} p={miss} dark /> : cacheHit > 0 ? <Chip text="VISITED? DONE ✓" col={c.accent} p={cacheHit} /> : <Chip text="checking…" col={c.muted} p={prog(f, tCache - 4, 8)} />
              ) : null}
              {i === 0 && f >= tRes - 4 ? <Chip text="google.com ?" col={c.muted} p={1} /> : null}
              {i === 1 ? <Chip text="1.1.1.1" col={c.accent} p={prog(f, t1111 - 3, 8)} solid /> : null}
              {i === 2 ? (f < tPoints - 2 ? <Chip text="who knows .com?" col={c.text} p={prog(f, tWho - 3, 8)} /> : <Chip text="→ ask .com" col={c.accent} p={1} />) : null}
              {i === 3 ? (f < tPoint - 2 ? null : <Chip text="→ ask Google's" col={c.accent} p={prog(f, tPoint - 2, 8)} />) : null}
              {i === 4 ? <Chip text={GOOGLE_IP} col={c.accent} p={found} solid /> : null}
            </div>
          </div>
        );
      })}
      {/* moving packet */}
      <div style={{ position: "absolute", left: railX - 15, top: packetY - 15, width: 30, height: 30, borderRadius: 30, background: c.accent, boxShadow: `0 0 26px ${alpha(c.accent, 0.8)}`, opacity: moving * 0.95, zIndex: 3 }} />
      <div style={{ position: "absolute", left: 0, right: 0, top: rowY(4) + ROW_H + 18, textAlign: "center", opacity: found }}>
        <Mono size={24} color={c.accent} weight={700} spacing={4}>google.com = {GOOGLE_IP}</Mono>
      </div>
    </>
  );
};

/* -------------------------------------------------------------- 07 twist */
type City = [number, number];
const COPIES: City[] = [
  [-74, 40.7], [-118, 34], [-87.6, 41.9], [-80, 25.8], [-79, 43.7], [-99, 19.4], [-74, 4.7], [-46.6, -23.5], [-58.4, -34.6], [-70.6, -33.4],
  [-0.1, 51.5], [2.35, 48.9], [8.7, 50.1], [18, 59.3], [-3.7, 40.4], [37.6, 55.8], [29, 41], [31.2, 30], [3.4, 6.5], [36.8, -1.3],
  [28, -26.2], [55.3, 25.2], [67, 24.9], [72.9, 19], [77.2, 28.6], [103.8, 1.35], [114, 22.3], [139.7, 35.7], [127, 37.6], [151.2, -33.9],
  [106.8, -6.2], [115.9, -32], [-122.4, 37.8], [-123.1, 49.3], [174.8, -36.8], [100.5, 13.7], [121.5, 25], [90.4, 23.8],
];
const YOU: City = [74.3, 31.5];
/* the 13 letters, roughly where their operators are based (10 in the US, Stockholm, Amsterdam, Tokyo) */
const HOMES: City[] = [[-77.4, 38.9], [-118.4, 34], [-77, 38.9], [-76.9, 39], [-122.1, 37.4], [-122.2, 37.8], [-83, 40], [-76.2, 39.5], [18, 59.3], [-77.5, 39], [4.9, 52.4], [-118.3, 33.9], [139.7, 35.7]];
const MAP_W = 880;
const CELL = MAP_W / 64;
const xy = ([lon, lat]: City) => [((lon + 180) / 360) * MAP_W, ((90 - lat) / 180) * 32 * CELL] as const;
const nearest = (() => {
  let best = 0;
  let bd = 1e9;
  COPIES.forEach((cc, i) => {
    const d = (cc[0] - YOU[0]) ** 2 + (cc[1] - YOU[1]) ** 2;
    if (d < bd) { bd = d; best = i; }
  });
  return best;
})();

export const Twist: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("twist").startFrame;
  const t13 = wf("twist", "13") - s0;
  const tPlanet = wf("twist", "planet") - s0;
  const tTrick = wf("twist", "trick") - s0;
  const tNames = wf("twist", "names") - s0;
  const t2000 = wf("twist", "2000") - s0;
  const tYou = wf("twist", "you") - s0;
  const tNear = wf("twist", "nearby") - s0;
  const tAny = wf("twist", "anycast") - s0;
  // phase A: the doubt
  const tHeres = wf("twist", "heres") - s0;
  const aOut = 1 - prog(f, tHeres - 5, 5, (t) => t);
  const warn = prog(f, tPlanet - 4, 8);
  // phase B: the trick
  const bIn = prog(f, tHeres, 6);
  const tile = (t: number) => Math.min(1, pop(f, t - 4, 220, 13));
  const mapIn = pop(f, tHeres, 190, 14);
  void tTrick;
  const copiesP = (i: number) => prog(f, t2000 - 4 + i * 0.8, 6);
  const youP = Math.min(1, pop(f, tYou - 4, 220, 12));
  const link = prog(f, tNear - 3, 10);
  const [yx, yy] = xy(YOU);
  const [nx, ny] = xy(COPIES[nearest]);
  const tiles = [
    { v: "13", l: "NAMES", t: Math.min(tHeres + 4, tNames) },
    { v: "2,000+", l: "COPIES", t: t2000 },
    { v: "1", l: "NEARBY ONE", t: tNear },
  ];
  return (
    <>
      {aOut > 0 ? (
        <div style={{ opacity: aOut }}>
          <Headline kicker="07 / BUT WAIT" title="13 for the" accent="planet?" p={prog(f, -4, 8)} />
          <RootGrid f={f} top={450} hot={prog(f, t13 - 3, 8)} warn={warn} enterAt={-8} label="13 ROOT SERVERS" />
          <div style={{ position: "absolute", left: 60, right: 60, top: 860, height: 390, ...card(0.15 + warn * 0.4, c.red), border: `2px solid ${alpha(c.red, 0.25 + warn * 0.5)}`, padding: "26px 34px", boxSizing: "border-box", opacity: Math.min(1, pop(f, -2, 200, 14)) }}>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
              <Mono size={24} color={c.muted} weight={700} spacing={4}>EVERYONE ONLINE</Mono>
              <span style={{ ...plate(c.red), opacity: warn }}><Mono size={24} color={c.red} weight={700} spacing={3}>OVERLOAD?</Mono></span>
            </div>
            <div style={{ display: "grid", gridTemplateColumns: "repeat(16, 1fr)", gap: 12, marginTop: 26 }}>
              {Array.from({ length: 64 }).map((_, i) => {
                const blink = Math.sin(f / 4 + i * 1.3) > 0.2;
                return <div key={i} style={{ height: 34, borderRadius: 34, background: blink ? alpha(warn > 0.5 ? c.red : c.accent, 0.7) : ink(0.12) }} />;
              })}
            </div>
            <div style={{ marginTop: 22, fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: c.text }}>
              Billions of people, <span style={{ color: c.red, ...plate(c.red), padding: "0 10px" }}>13 servers</span>
            </div>
          </div>
        </div>
      ) : null}
      {bIn > 0 ? (
        <div style={{ opacity: bIn }}>
          <Headline kicker="07 / THE TRICK" title="13 names," accent="many copies" p={bIn} />
          <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 220, display: "flex", gap: 20 }}>
            {tiles.map((t) => {
              const p = tile(t.t);
              return (
                <div key={t.l} style={{ flex: t.v.length > 3 ? 1.5 : 1, ...card(p * 0.4), borderRadius: 30, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", opacity: lerp(0.6, 1, p), transform: `scale(${lerp(0.94, 1, p)})` }}>
                  <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 104, color: p > 0.5 ? c.accent : ink(0.35), letterSpacing: -4, lineHeight: 1 }}>{p > 0.3 ? t.v : "?"}</div>
                  <Mono size={22} color={c.muted} weight={700} spacing={3} style={{ marginTop: 10 }}>{t.l}</Mono>
                </div>
              );
            })}
          </div>
          <div style={{ position: "absolute", left: 60, right: 60, top: 690, height: 560, ...card(0.12), boxSizing: "border-box", opacity: Math.min(1, mapIn), transform: `scale(${lerp(0.95, 1, Math.min(1, mapIn))})` }}>
            <div style={{ position: "absolute", left: 30, top: 22 }}><Mono size={22} color={c.muted} weight={700} spacing={4}>ROOT COPIES WORLDWIDE</Mono></div>
            <div style={{ position: "absolute", left: 40, top: 70, width: MAP_W, height: 32 * CELL }}>
              {WORLD_MASK.map((row, ri) =>
                row.split("").map((ch, ci) =>
                  ch === "1" ? <div key={`${ri}-${ci}`} style={{ position: "absolute", left: ci * CELL + 3, top: ri * CELL + 3, width: CELL - 6, height: CELL - 6, borderRadius: CELL, background: ink(0.14) }} /> : null,
                ),
              )}
              {HOMES.map((cc, i) => {
                const [x, y] = xy(cc);
                const p = prog(f, tHeres + 2 + i, 6) * (1 - prog(f, t2000 + 20, 12));
                return <div key={`h${i}`} style={{ position: "absolute", left: x - 9 + (i % 3) * 4, top: y - 9 + (i % 2) * 4, width: 18, height: 18, borderRadius: 18, border: `3px solid ${c.accent}`, opacity: p, boxShadow: `0 0 10px ${alpha(c.accent, 0.7)}` }} />;
              })}
              {COPIES.map((cc, i) => {
                const [x, y] = xy(cc);
                const p = copiesP(i);
                const isNear = i === nearest;
                const r = isNear ? lerp(16, 26, link) : 16;
                return <div key={i} style={{ position: "absolute", left: x - r / 2, top: y - r / 2, width: r, height: r, borderRadius: r, background: c.accent, opacity: p * (link > 0 && !isNear ? 0.45 : 1), boxShadow: `0 0 ${isNear ? 30 * link + 8 : 8}px ${alpha(c.accent, 0.8)}`, transform: `scale(${lerp(0.3, 1, p)})` }} />;
              })}
              <svg style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }} width={MAP_W} height={32 * CELL}>
                <line x1={yx} y1={yy} x2={lerp(yx, nx, link)} y2={lerp(yy, ny, link)} stroke={c.accent} strokeWidth={5} strokeLinecap="round" opacity={link} />
              </svg>
              <div style={{ position: "absolute", left: yx - 26, top: yy - 52, opacity: youP, transform: `scale(${lerp(0.6, 1, youP)})`, transformOrigin: "bottom center" }}>
                <Svg d={I.pin} col={c.text} size={52} sw={2.4} />
              </div>
              <div style={{ position: "absolute", left: yx - 40, top: yy - 96, opacity: youP }}><Mono size={22} color={c.text} weight={700} spacing={3}>YOU</Mono></div>
            </div>
          </div>
          <StampSlam text="ANYCAST" at={tAny - 4} rotate={-7} top={1110} align="right" />
        </div>
      ) : null}
    </>
  );
};

/* ---------------------------------------------------------------- 08 ttl */
export const Ttl: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("ttl").startFrame;
  const tTimer = wf("ttl", "timer") - s0;
  const tTtl = wf("ttl", "ttl") - s0;
  const tReused = wf("ttl", "reused") - s0;
  const tNever = wf("ttl", "never") - s0;
  const box = pop(f, -4, 200, 14);
  const tbl = pop(f, -1, 190, 14);
  const run = prog(f, tTimer - 2, 10);
  const secs = Math.max(1, Math.round(300 - Math.max(0, f - (tTimer - 2)) * 0.6));
  const frac = secs / 300;
  const ttlP = prog(f, tTtl - 3, 8);
  const never = prog(f, tNever - 3, 8);
  const R = 70;
  const C = 2 * Math.PI * R;
  const rows = [
    { n: "1st", asks: [true, true, true], at: 0 },
    { n: "2nd", asks: [false, false, false], at: tReused - 4 },
    { n: "3rd", asks: [false, false, false], at: tReused + 2 },
    { n: "1,000th", asks: [false, false, false], at: tReused + 8 },
  ];
  return (
    <>
      <Headline kicker="08 / THE TIMER" title="Every answer has a" accent="TTL" p={prog(f, -4, 10)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 250, ...card(0.15 + ttlP * 0.4), display: "flex", alignItems: "center", padding: "0 36px", gap: 30, boxSizing: "border-box", opacity: Math.min(1, box), transform: `scale(${lerp(0.94, 1, Math.min(1, box))})` }}>
        <div style={{ flex: 1 }}>
          <Mono size={22} color={c.muted} weight={700} spacing={4}>SAVED ANSWER</Mono>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: c.text, marginTop: 12 }}>google.com</div>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 46, color: c.accent, marginTop: 4 }}>{GOOGLE_IP}</div>
        </div>
        <div style={{ position: "relative", width: 2 * R + 20, height: 2 * R + 20 }}>
          <svg width={2 * R + 20} height={2 * R + 20} style={{ transform: "rotate(-90deg)" }}>
            <circle cx={R + 10} cy={R + 10} r={R} stroke={ink(0.12)} strokeWidth={10} fill="none" />
            <circle cx={R + 10} cy={R + 10} r={R} stroke={c.accent} strokeWidth={10} fill="none" strokeDasharray={C} strokeDashoffset={C * (1 - frac)} strokeLinecap="round" />
          </svg>
          <div style={{ position: "absolute", inset: 0, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center" }}>
            <Mono size={20} color={c.muted} weight={700} spacing={3}>TTL</Mono>
            <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: run > 0 ? c.accent : c.text }}>{secs}s</div>
          </div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 720, height: 530, ...card(0.1), padding: "24px 30px", boxSizing: "border-box", opacity: Math.min(1, tbl), transform: `scale(${lerp(0.94, 1, Math.min(1, tbl))})` }}>
        <div style={{ display: "flex", alignItems: "center" }}>
          <div style={{ flex: 1.3 }}><Mono size={22} color={c.muted} weight={700} spacing={3}>WHO IS ASKED?</Mono></div>
          {["ROOT", ".COM", "GOOGLE"].map((h, i) => (
            <div key={h} style={{ flex: 1, textAlign: "center" }}>
              {i === 0 && never > 0 ? <span style={{ ...plate(c.accent), padding: "4px 10px" }}><Mono size={20} color={c.accent} weight={700} spacing={2}>RESTING</Mono></span> : <Mono size={22} color={c.text} weight={700} spacing={3}>{h}</Mono>}
            </div>
          ))}
        </div>
        <div style={{ marginTop: 18, display: "flex", flexDirection: "column", gap: 14 }}>
          {rows.map((r, ri) => {
            const p = Math.min(1, pop(f, r.at, 200, 14));
            const ghost = pop(f, 1 + ri * 2, 200, 15);
            return (
              <div key={r.n} style={{ height: 92, borderRadius: 16, background: brand.t.code, display: "flex", alignItems: "center", padding: "0 20px", opacity: lerp(0.35, 1, p) * Math.min(1, ghost), border: `2px solid ${ri > 0 && p > 0.5 ? alpha(c.accent, 0.5) : "transparent"}` }}>
                <div style={{ flex: 1.3, display: "flex", alignItems: "center", gap: 12 }}>
                  <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 34, color: c.text }}>{r.n}</span>
                  {ri > 0 && p > 0.5 ? <Chip text="REUSED" col={c.accent} p={p} solid /> : null}
                </div>
                {r.asks.map((a, k) => (
                  <div key={k} style={{ flex: 1, display: "flex", justifyContent: "center", opacity: p > 0.3 ? 1 : 0.25 }}>
                    {ri === 0 || p > 0.3 ? (a ? <Svg d={I.check} col={c.accent} size={44} sw={3} /> : <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: ink(0.35) }}>—</span>) : <span style={{ fontFamily: brand.font.mono, fontSize: 36, color: ink(0.25) }}>?</span>}
                  </div>
                ))}
              </div>
            );
          })}
        </div>
      </div>
    </>
  );
};

/* -------------------------------------------------------------- 09 recap */
const RECAP = [
  { n: "1", t: "Cache", s: "already know it? done", w: "cache", d: I.laptop },
  { n: "2", t: "Resolver", s: "your helper does the asking", w: "resolver", d: I.search },
  { n: "3", t: "Root", s: "\"ask the .com servers\"", w: "root", d: I.root },
  { n: "4", t: ".com", s: "\"ask Google's server\"", w: ".com", d: I.dotcom },
  { n: "5", t: "Google's server", s: "here's the IP address", w: "google", d: I.server },
];
export const Recap: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("recap").startFrame;
  const tOne = wf("recap", "one") - s0;
  const pay = pop(f, tOne - 4, 200, 12);
  return (
    <>
      <Headline kicker="09 / SAY THIS IN THE INTERVIEW" title="Five" accent="stops" p={prog(f, -4, 8)} />
      {RECAP.map((r, i) => {
        const enter = Math.min(1, pop(f, -4 + i * 2, 210, 15));
        const lit = prog(f, wf("recap", r.w) - s0 - 4, 7);
        return (
          <div key={r.n} style={{ position: "absolute", left: 60, right: 60, top: 430 + i * 140, height: 122, ...card(lit * 0.45), border: `2px solid ${lit > 0.5 ? alpha(c.accent, 0.7) : ink(0.1)}`, display: "flex", alignItems: "center", gap: 26, padding: "0 30px", boxSizing: "border-box", opacity: enter * lerp(0.6, 1, lit), transform: `translateX(${(1 - enter) * -60}px)` }}>
            <div style={{ width: 76, height: 76, borderRadius: 22, background: lit > 0.5 ? c.accent : brand.t.code, color: c.bg, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, flexShrink: 0 }}>
              {lit > 0.5 ? r.n : <span style={{ color: c.muted }}>{r.n}</span>}
            </div>
            <div style={{ flex: 1 }}>
              <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 42, color: c.text, letterSpacing: -1, lineHeight: 1.1 }}>{r.t}</div>
              <Mono size={22} color={c.muted}>{r.s}</Mono>
            </div>
            <Svg d={r.d} col={lit > 0.5 ? c.accent : ink(0.3)} size={50} />
          </div>
        );
      })}
      <div style={{ position: "absolute", left: 60, right: 60, top: 1150, height: 100, borderRadius: 24, background: c.accent, display: "flex", alignItems: "center", justifyContent: "center", gap: 20, opacity: Math.min(1, pay), transform: `scale(${lerp(0.94, 1, Math.min(1, pay))})` }}>
        <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: c.bg, letterSpacing: -1 }}>= one IP address</span>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, color: c.bg }}>{GOOGLE_IP}</span>
      </div>
    </>
  );
};

/* ---------------------------------------------------------------- 10 cta */
export const Cta: React.FC = () => {
  const s0 = sceneOf("cta").startFrame;
  return <CtaScene kicker="10 / YOUR TURN" line1="Could you explain" accent="DNS?" typedText="cache, resolver, root" tComment={wf("cta", "comment") - s0} tFollow={wf("cta", "follow") - s0} />;
};

