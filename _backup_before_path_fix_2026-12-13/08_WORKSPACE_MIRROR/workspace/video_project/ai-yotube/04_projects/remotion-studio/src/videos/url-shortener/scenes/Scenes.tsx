import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { fmt, lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { CtaScene, Headline } from "../../../shared/Kit";
import { InterviewSayThis, StampSlam } from "../../../shared/styles";
import { sceneOf, wf } from "../timeline";

const c = brand.color;

/* ------------------------------------------------------------------ icons */
export const Svg: React.FC<{ d: string; col: string; size?: number; sw?: number }> = ({ d, col, size = 64, sw = 1.8 }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={col} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>
);
export const I = {
  page: "M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8zM14 2v6h6M8 13h8M8 17h6",
  link: "M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7",
  db: "M12 3c4.4 0 8 1.3 8 3s-3.6 3-8 3-8-1.3-8-3 3.6-3 8-3zM4 6v12c0 1.7 3.6 3 8 3s8-1.3 8-3V6M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3",
  server: "M4 3h16v7H4zM4 14h16v7H4zM8 6.5h.01M8 17.5h.01",
  bolt: "M13 2L3 14h9l-1 8 10-12h-9l1-8z",
  cursor: "M4 3l7 17 2.5-7.5L21 10z",
  globe: "M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zM2 12h20M12 2c3 3 3 17 0 20M12 2c-3 3-3 17 0 20",
  check: "M5 12l5 5L20 7",
  x: "M6 6l12 12M18 6L6 18",
  arrow: "M5 12h14M13 6l6 6-6 6",
  down: "M12 5v14M6 13l6 6 6-6",
};

/** Dark plate so red / amber type always has contrast on the warm orange theme. */
const plate = (col: string): React.CSSProperties => ({ background: alpha("#000000", 0.72), border: `2px solid ${col}`, borderRadius: 14, padding: "8px 18px" });

const Chip: React.FC<{ text: string; col: string; p: number; solid?: boolean; dark?: boolean; size?: number }> = ({ text, col, p, solid, dark, size = 26 }) => (
  <span
    style={{
      fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, letterSpacing: 1, whiteSpace: "nowrap",
      color: solid ? c.bg : col, background: solid ? col : dark ? alpha("#000000", 0.72) : alpha(col, 0.12),
      border: `2px solid ${col}`, borderRadius: 12, padding: "8px 14px", opacity: Math.min(1, p),
      transform: `scale(${lerp(0.8, 1, Math.min(1, p))})`, display: "inline-block",
    }}
  >
    {text}
  </span>
);

const CODE = "aB3xK9q".split("");
const LONG = "https://shop.example.com/products/shoes/running/mens/trail-runner-x?color=orange&size=42&width=wide&utm_source=instagram&utm_medium=reel&utm_campaign=winter_sale_2026&utm_content=video_7&ref=a8f3k2p9q1&session=7f3e9c21b4d6a8e0&lang=en-US&currency=PKR&promo=FIRST10&track=1&fbclid=IwAR2xT9kq7Lm3Pz8Vb1Nc4Rd6Ws0Yf5Hj2Ku8Qa&gclid=Cj0KCQiA7xZ4bRk2LmPq9TnWv3HsYd8EaFg6JcUo1Ri5&affiliate=partner_4471&click_id=9b2e7f1c3a5d8e0f";
const DEST = "shop.example.com/products/shoes/…";

/** 7 code tiles. `lit` 0..1 per tile via `litAt` (frame) or all lit. */
const CodeTiles: React.FC<{ f: number; litAt?: number; size?: number; chars?: string[]; spin?: number; spinFrom?: number }> = ({ f, litAt = -999, size = 96, chars = CODE, spin = 0, spinFrom = 0 }) => {
  const POOL = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ";
  return (
    <div style={{ display: "flex", gap: 12 }}>
      {chars.map((ch, i) => {
        const lit = prog(f, litAt + i * 2, 6);
        const bump = 1 + 0.12 * Math.max(0, 1 - Math.abs(f - (litAt + i * 2) - 3) / 5);
        const spinning = spin > 0 && f >= spinFrom + i * 3 && f < spinFrom + i * 3 + spin;
        const shown = spinning ? POOL[(f * 7 + i * 13) % 62] : ch;
        return (
          <div
            key={i}
            style={{
              width: size, height: size * 1.18, borderRadius: 18, ...card(0.1 + lit * 0.5),
              border: `2px solid ${alpha(c.accent, 0.35 + lit * 0.65)}`,
              display: "flex", alignItems: "center", justifyContent: "center",
              fontFamily: brand.font.mono, fontWeight: 700, fontSize: size * 0.58, color: lit > 0.5 || spinning ? c.accent : c.text,
              transform: `scale(${bump})`,
            }}
          >
            {shown}
          </div>
        );
      })}
    </div>
  );
};

/* ---------------------------------------------------------------- 01 hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("hook").startFrame;
  const t7 = wf("hook", "7") - s0;
  const t35 = wf("hook", "35") - s0;
  const big = 1 + 0.06 * Math.max(0, 1 - Math.abs(f - t35 - 4) / 10);
  const lit = prog(f, t35 - 3, 8);
  return (
    <>
      <Headline kicker="01 / ONE TINY LINK" title="How short links" accent="work" p={1} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 430, height: 210, ...card(0.3), padding: "24px 30px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", alignItems: "center", gap: 14, marginBottom: 16 }}>
          <Svg d={I.link} col={c.accent} size={36} />
          <Mono size={22} color={c.muted} weight={700} spacing={4}>A SHORT LINK · 7 CHARACTERS</Mono>
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 44, color: c.muted }}>bit.ly/</span>
          <CodeTiles f={f} litAt={t7 - 4} size={88} />
        </div>
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 655, display: "flex", justifyContent: "center", alignItems: "center", gap: 18 }}>
        <Svg d={I.down} col={c.accent} size={48} sw={2.6} />
        <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: c.text }}>room for</span>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 730, height: 230, ...card(0.2 + lit * 0.6), padding: "24px 30px", boxSizing: "border-box" }}>
        <Mono size={22} color={c.muted} weight={700} spacing={4}>POSSIBLE LINKS</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 90, letterSpacing: -3, color: c.accent, lineHeight: 1.1, marginTop: 8, transform: `scale(${big})`, transformOrigin: "left center", whiteSpace: "nowrap" }}>
          3,521,614,606,208
        </div>
        <div style={{ marginTop: 6 }}>
          <Mono size={26} color={c.text} weight={700} spacing={2}>≈ <span style={{ color: c.accent }}>3.5 TRILLION</span> · ONE FOR EACH PAGE</Mono>
        </div>
      </div>
      {/* a sea of pages fills the lower half from frame 0 */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 990, height: 262, display: "flex", flexWrap: "wrap", gap: 10, justifyContent: "center", overflow: "hidden" }}>
        {Array.from({ length: 52 }).map((_, i) => {
          const tw = 0.25 + 0.35 * Math.max(0, Math.sin(f / 6 + i * 1.7));
          return (
            <div key={i} style={{ opacity: tw + lit * 0.25 }}>
              <Svg d={I.page} col={i % 5 === 2 ? c.accent : c.text} size={56} sw={1.4} />
            </div>
          );
        })}
      </div>
    </>
  );
};

/* ------------------------------------------------------------- 02 problem */
export const Problem: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("problem").startFrame;
  const t2000 = wf("problem", "2000") - s0;
  const tHard = wf("problem", "hard") - s0;
  const tUgly = wf("problem", "ugly") - s0;
  const tShort = wf("problem", "url") - s0;
  const tBitly = wf("problem", "bitly") - s0;
  const box = pop(f, -4, 200, 14);
  const typed = Math.min(LONG.length, 360, 150 + Math.max(0, f) * 3);
  const count = prog(f, t2000 - 4, 8);
  const hard = pop(f, tHard - 3, 220, 13);
  const ugly = pop(f, tUgly - 3, 220, 13);
  const shortP = prog(f, tShort - 4, 10);
  const bitly = prog(f, tBitly - 3, 8);
  const strike = shortP;
  return (
    <>
      <Headline kicker="02 / THE PROBLEM" title="Long links are" accent="messy" p={prog(f, -4, 10)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 430, height: 430, ...card(0.1, c.amber), padding: "24px 30px", boxSizing: "border-box", overflow: "hidden", opacity: Math.min(1, box) * lerp(1, 0.55, strike), transform: `scale(${lerp(0.95, 1, Math.min(1, box))})` }}>
        <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", marginBottom: 14 }}>
          <Mono size={22} color={c.muted} weight={700} spacing={4}>A REAL LONG LINK</Mono>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, color: count > 0.5 ? c.amber : c.muted }}>{count > 0.5 ? "UP TO 2,000+ CHARS" : `${typed} CHARS`}</span>
        </div>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 500, fontSize: 30, lineHeight: 1.35, color: ink(0.82), wordBreak: "break-all" }}>
          {LONG.slice(0, typed)}
          <span style={{ color: c.amber }}>…</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 878, display: "flex", justifyContent: "center", gap: 24 }}>
        <span style={{ ...plate(c.red), fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28, color: c.red, opacity: Math.min(1, hard), transform: `scale(${lerp(0.85, 1, Math.min(1, hard))})`, display: "inline-block" }}>HARD TO TYPE ✗</span>
        <span style={{ ...plate(c.red), fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28, color: c.red, opacity: Math.min(1, ugly), transform: `scale(${lerp(0.85, 1, Math.min(1, ugly))})`, display: "inline-block" }}>UGLY IN A CHAT ✗</span>
      </div>
      {/* the short version: a ghost placeholder from frame 0, filled when "URL shortener" is said */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 970, height: 230, ...card(shortP * 0.7), border: `2px ${shortP > 0.5 ? "solid" : "dashed"} ${alpha(c.accent, 0.3 + shortP * 0.7)}`, padding: "22px 30px", boxSizing: "border-box", opacity: Math.min(1, lerp(0.55, 1, shortP) * Math.min(1, box)) }}>
        <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
          <Svg d={I.link} col={shortP > 0.5 ? c.accent : c.muted} size={34} />
          <Mono size={22} color={shortP > 0.5 ? c.accent : c.muted} weight={700} spacing={4}>{shortP > 0.5 ? "URL SHORTENER" : "SHORTER?"}</Mono>
          <span style={{ marginLeft: "auto", opacity: bitly }}><Chip text="LIKE BITLY" col={c.accent} p={bitly} /></span>
        </div>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 76, color: shortP > 0.5 ? c.text : ink(0.25), marginTop: 18, letterSpacing: -1 }}>
          bit.ly/<span style={{ color: shortP > 0.5 ? c.accent : ink(0.25) }}>{shortP > 0.5 ? CODE.join("") : "???????"}</span>
        </div>
      </div>
    </>
  );
};

/* ------------------------------------------------------------ 03 question */
export const Question: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("question").startFrame;
  const tRight = wf("question", "right") - s0;
  const tTril = wf("question", "trillions") - s0;
  const tLets = wf("question", "lets") - s0;
  const right = prog(f, tRight - 3, 8);
  const tril = prog(f, tTril - 3, 10);
  const one = pop(f, tLets - 4, 200, 14);
  const COLS = 9;
  const ROWS = 5;
  const pick = 2 * COLS + 6;
  return (
    <>
      <Headline kicker="03 / THE PUZZLE" title="Which page" accent="is it?" p={prog(f, -4, 10)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 430, height: 170, ...card(0.25), display: "flex", alignItems: "center", justifyContent: "center", gap: 14 }}>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: c.muted }}>bit.ly/</span>
        <CodeTiles f={f} size={80} />
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 618, display: "flex", justifyContent: "center" }}>
        <Svg d={I.down} col={c.accent} size={54} sw={2.6} />
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 690, height: 400, ...card(0.08), padding: "26px 30px", boxSizing: "border-box" }}>
        <div style={{ display: "grid", gridTemplateColumns: `repeat(${COLS}, 1fr)`, rowGap: 8, justifyItems: "center" }}>
          {Array.from({ length: COLS * ROWS }).map((_, i) => {
            const isPick = i === pick;
            const op = isPick ? lerp(0.35, 1, right) : lerp(0.45, 0.18, right);
            return (
              <div key={i} style={{ opacity: op, transform: `scale(${isPick ? 1 + 0.25 * right : 1})` }}>
                <Svg d={I.page} col={isPick && right > 0.5 ? c.accent : c.text} size={58} sw={isPick ? 2 : 1.3} />
              </div>
            );
          })}
        </div>
        <div style={{ position: "absolute", right: 30, bottom: 18, opacity: tril }}>
          <Chip text="× 3.5 TRILLION" col={c.accent} p={tril} solid size={28} />
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1118, height: 120, ...card(0.3), display: "flex", alignItems: "center", gap: 18, padding: "0 28px", boxSizing: "border-box", opacity: lerp(0.4, 1, Math.min(1, one)), transform: `scale(${lerp(0.96, 1, Math.min(1, one))})` }}>
        <Mono size={22} color={one > 0.5 ? c.accent : c.muted} weight={700} spacing={3}>LET'S SHORTEN</Mono>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 30, color: one > 0.5 ? c.text : ink(0.4), whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis" }}>{DEST}</span>
      </div>
    </>
  );
};

/* ------------------------------------------------- 04-06 the three steps */
const ROW = [430, 682, 934];
const ROW_H = 240;
export const Steps: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("save").startFrame;
  const eS = sceneOf("encode").startFrame - s0;
  const rS = sceneOf("redirect").startFrame - s0;
  const w = (sc: string, word: string, n = 0) => wf(sc, word, n) - s0;
  const tSaves = w("save", "saves");
  const tDb = w("save", "database");
  const tId = w("save", "id");
  const tMil = w("save", "million");
  const tBase = w("encode", "base");
  const tSmall = w("encode", "small");
  const tCap = w("encode", "capital");
  const tZero = w("encode", "0");
  const tMil2 = w("encode", "million");
  const t4c = w("encode", "4c92");
  const tClick = w("redirect", "click");
  const tLook = w("redirect", "4c92");
  const tFinds = w("redirect", "finds");
  const tSends = w("redirect", "sends");
  const tRedir = w("redirect", "redirect");
  // headlines never overlap: the old one is gone before the new one starts
  const h1 = Math.min(prog(f, -4, 10), 1 - prog(f, eS - 8, 6));
  const h2 = Math.min(prog(f, eS, 8), 1 - prog(f, rS - 8, 6));
  const h3 = prog(f, rS, 8);
  const ghost = (i: number) => pop(f, -4 + i * 2, 200, 15);
  const act = [prog(f, -2, 8), prog(f, eS - 2, 8), prog(f, rS - 2, 8)];
  const dim = [1 - 0.35 * prog(f, eS, 10), 1 - 0.35 * prog(f, rS, 10), 1];
  const rowStyle = (i: number): React.CSSProperties => ({
    position: "absolute", left: 60, right: 60, top: ROW[i], height: ROW_H, boxSizing: "border-box",
    ...card(act[i] * (i === 0 ? 0.35 : 0.45) * dim[i]), border: `2px solid ${act[i] > 0.5 ? alpha(c.accent, 0.4 + 0.5 * dim[i]) : ink(0.1)}`,
    padding: "18px 26px", opacity: Math.min(1, ghost(i)) * lerp(0.42, 1, act[i]) * (act[i] > 0.5 ? lerp(0.62, 1, dim[i]) : 1),
    transform: `scale(${lerp(0.97, 1, Math.min(1, ghost(i)))})`,
  });
  const label = (i: number, text: string, d: string) => (
    <div style={{ display: "flex", alignItems: "center", gap: 12, marginBottom: 10 }}>
      <div style={{ width: 40, height: 40, borderRadius: 12, background: act[i] > 0.5 ? c.accent : brand.t.code, color: act[i] > 0.5 ? c.bg : c.muted, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24 }}>{i + 1}</div>
      <Svg d={d} col={act[i] > 0.5 ? c.accent : c.muted} size={32} />
      <Mono size={22} color={act[i] > 0.5 ? c.accent : c.muted} weight={700} spacing={4}>{text}</Mono>
    </div>
  );
  // row 1: database table
  const newRow = prog(f, tSaves - 3, 10);
  const idP = prog(f, tId - 3, 8);
  const milP = pop(f, tMil - 3, 220, 12);
  const DB = [
    { id: "999,998", url: "news.example.org/…" },
    { id: "999,999", url: "blog.example.net/…" },
  ];
  // row 2: base 62
  const baseP = prog(f, tBase - 3, 8);
  const sets = [{ t: "a–z", at: tSmall }, { t: "A–Z", at: tCap }, { t: "0–9", at: tZero }];
  const res = pop(f, t4c - 3, 220, 12);
  const milIn = prog(f, tMil2 - 3, 8);
  // row 3: redirect
  const clickP = prog(f, tClick - 3, 8);
  const lookP = prog(f, tLook - 3, 8);
  const findP = prog(f, tFinds - 3, 8);
  const sendP = prog(f, tSends - 3, 10);
  const redP = pop(f, tRedir - 3, 220, 12);
  return (
    <>
      <Headline kicker="04 / STEP 1" title="Save it in a" accent="database" p={h1} />
      <Headline kicker="05 / STEP 2" title="Write it in" accent="base 62" p={h2} />
      <Headline kicker="06 / STEP 3" title="Then," accent="redirect" p={h3} />

      {/* STEP 1 */}
      <div style={rowStyle(0)}>
        {label(0, "SAVE · DATABASE", I.db)}
        <div style={{ display: "flex", fontFamily: brand.font.mono, fontSize: 20, color: c.muted, fontWeight: 700, letterSpacing: 2, padding: "0 6px" }}>
          <span style={{ width: 200 }}>ID</span><span>LONG LINK</span>
        </div>
        {DB.map((r) => (
          <div key={r.id} style={{ display: "flex", fontFamily: brand.font.mono, fontSize: 26, color: ink(0.5), padding: "3px 6px", height: 34, overflow: "hidden" }}>
            <span style={{ width: 200 }}>{r.id}</span><span>{r.url}</span>
          </div>
        ))}
        <div style={{ display: "flex", alignItems: "center", fontFamily: brand.font.mono, fontSize: 28, fontWeight: 700, color: c.text, padding: "4px 6px", borderRadius: 10, background: alpha(c.accent, 0.16 * newRow), border: `2px solid ${alpha(c.accent, newRow)}`, opacity: newRow, transform: `translateX(${(1 - newRow) * 40}px)` }}>
          <span style={{ width: 200, color: c.accent, opacity: idP, transform: `scale(${1 + 0.15 * Math.max(0, 1 - Math.abs(f - tMil - 3) / 6)})`, display: "inline-block", transformOrigin: "left center" }}>1,000,000</span>
          <span style={{ whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis", flex: 1 }}>{DEST}</span>
        </div>
        <div style={{ position: "absolute", right: 26, top: 18, opacity: Math.min(1, milP) }}>
          <Chip text="ID NUMBER" col={c.accent} p={milP} solid size={22} />
        </div>
        <div style={{ position: "absolute", right: 26, top: 18, opacity: prog(f, tDb - 3, 8) * (1 - Math.min(1, milP)) }}>
          <Chip text="NEW ROW" col={c.accent} p={1} size={22} />
        </div>
      </div>

      {/* STEP 2 */}
      <div style={rowStyle(1)}>
        {label(1, "ENCODE · BASE 62", I.bolt)}
        <div style={{ position: "absolute", right: 26, top: 22, opacity: prog(f, t4c + 8, 10) }}>
          <Mono size={20} color={c.muted} weight={700}>= 4·62³ + 12·62² + 9·62 + 2</Mono>
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 12, marginTop: 4 }}>
          {sets.map((s) => {
            const p = prog(f, s.at - 3, 8);
            return (
              <span key={s.t} style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 30, padding: "6px 14px", borderRadius: 12, border: `2px solid ${alpha(c.accent, 0.25 + 0.75 * p)}`, background: alpha(c.accent, 0.18 * p), color: p > 0.5 ? c.accent : ink(0.45) }}>{s.t}</span>
            );
          })}
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 34, color: baseP > 0.5 ? c.text : ink(0.4), marginLeft: 6 }}>= <span style={{ color: baseP > 0.5 ? c.accent : ink(0.4) }}>62</span> symbols</span>
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 18, marginTop: 18 }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 52, color: milIn > 0.5 ? c.text : ink(0.35) }}>1,000,000</span>
          <Svg d={I.arrow} col={res > 0.3 ? c.accent : ink(0.3)} size={52} sw={2.6} />
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 72, color: c.accent, opacity: Math.min(1, res), transform: `scale(${lerp(0.7, 1, Math.min(1, res))})`, display: "inline-block", textShadow: `0 0 26px ${alpha(c.accent, 0.5)}` }}>4c92</span>
        </div>
      </div>

      {/* STEP 3 */}
      <div style={rowStyle(2)}>
        {label(2, "CLICK · LOOK UP · REDIRECT", I.globe)}
        <div style={{ display: "flex", alignItems: "center", gap: 14, marginTop: 8 }}>
          <div style={{ display: "flex", alignItems: "center", gap: 10, padding: "10px 16px", borderRadius: 14, background: brand.t.code, border: `2px solid ${alpha(c.accent, 0.2 + 0.8 * clickP)}` }}>
            <Svg d={I.cursor} col={clickP > 0.5 ? c.accent : c.muted} size={30} />
            <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 32, color: clickP > 0.5 ? c.text : ink(0.4) }}>sho.rt/<span style={{ color: clickP > 0.5 ? c.accent : ink(0.4) }}>4c92</span></span>
          </div>
          <Svg d={I.arrow} col={lookP > 0.5 ? c.accent : ink(0.25)} size={40} sw={2.4} />
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", opacity: lerp(0.35, 1, lookP) }}>
            <Svg d={I.server} col={lookP > 0.5 ? c.accent : c.muted} size={50} />
            <Mono size={18} color={findP > 0.5 ? c.accent : c.muted} weight={700}>{findP > 0.5 ? "FOUND ✓" : "LOOK UP"}</Mono>
          </div>
          <Svg d={I.arrow} col={sendP > 0.5 ? c.accent : ink(0.25)} size={40} sw={2.4} />
          <div style={{ flex: 1, minWidth: 0, opacity: lerp(0.3, 1, sendP) }}>
            <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, color: sendP > 0.5 ? c.text : ink(0.4), whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis" }}>shop.example.com/…</div>
            <Mono size={18} color={c.muted}>the long link</Mono>
          </div>
        </div>
        <div style={{ marginTop: 16, display: "flex", alignItems: "center", gap: 12, padding: "8px 16px", borderRadius: 14, background: brand.t.code, border: `2px solid ${alpha(c.accent, 0.15 + 0.6 * sendP)}`, opacity: lerp(0.35, 1, sendP) }}>
          <Svg d={I.globe} col={sendP > 0.5 ? c.accent : c.muted} size={28} />
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, color: sendP > 0.5 ? c.text : ink(0.4), whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis", flex: 1 }}>shop.example.com/products/shoes/running/…</span>
          {sendP > 0.5 ? <Svg d={I.check} col={c.accent} size={30} sw={3} /> : null}
        </div>
        <div style={{ position: "absolute", right: 26, top: 18, opacity: Math.min(1, redP) }}>
          <Chip text="HTTP 301 REDIRECT" col={c.accent} p={redP} solid size={22} />
        </div>
      </div>
    </>
  );
};

/* -------------------------------------------------------------- 07 twist */
const POW = [62, 3844, 238328, 14776336, 916132832, 56800235584, 3521614606208];
export const Twist: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("twist").startFrame;
  const tEach = wf("twist", "each") - s0;
  const t62a = wf("twist", "62", 0) - s0;
  const t62b = wf("twist", "62", 1) - s0;
  const t35b = wf("twist", "35", 1) - s0;
  const tEnough = wf("twist", "enough") - s0;
  const t7 = wf("twist", "7", 0) - s0;
  const spots = prog(f, t7 - 3, 8);
  const lab = prog(f, t62a - 3, 8);
  // product counter: steps 62^1 .. 62^7 between "62 times" and the second "3.5 trillion"
  const span = Math.max(14, t35b - 2 - t62b);
  const k = f < t62b - 2 ? 0 : Math.min(7, 1 + Math.floor(((f - (t62b - 2)) / span) * 7));
  const done = k >= 7 ? prog(f, t35b - 2, 8) : 0;
  const box = pop(f, -4, 200, 14);
  const LEN = [
    { n: 5, v: "916 million" },
    { n: 6, v: "56.8 billion" },
    { n: 7, v: "3.5 trillion" },
  ];
  return (
    <>
      <Headline kicker="07 / THE MATH" title="Why 7 is" accent="enough" p={prog(f, -4, 10)} />
      {/* 7 dials, like a bike lock: each spins through 62 symbols */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 430, height: 200, ...card(0.15 + spots * 0.3), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 10, opacity: Math.min(1, box) }}>
        <CodeTiles f={f} litAt={t7 - 4} size={84} spin={18} spinFrom={tEach - 2} />
        <div style={{ display: "flex", gap: 12 }}>
          {CODE.map((_, i) => (
            <div key={i} style={{ width: 84, textAlign: "center", opacity: prog(f, t62a - 3 + i * 2, 6) }}>
              <Mono size={22} color={c.accent} weight={700}>62</Mono>
            </div>
          ))}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 650, textAlign: "center", opacity: lerp(0.35, 1, lab) }}>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, color: c.text }}>
          {Array.from({ length: 7 }).map((_, i) => (
            <span key={i} style={{ color: i < k ? c.accent : ink(0.35) }}>{i > 0 ? " × " : ""}62</span>
          ))}
        </span>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 720, height: 230, ...card(0.2 + done * 0.7), padding: "22px 30px", boxSizing: "border-box", opacity: Math.min(1, box) }}>
        <Mono size={22} color={c.muted} weight={700} spacing={4}>{k > 0 ? `62 TO THE POWER ${k}` : "WHERE DOES IT COME FROM?"}</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 90, letterSpacing: -3, lineHeight: 1.15, marginTop: 6, whiteSpace: "nowrap", color: k > 0 ? c.accent : c.text, transform: `scale(${1 + 0.05 * done * Math.max(0, 1 - (f - t35b) / 12)})`, transformOrigin: "left center" }}>
          {k > 0 ? fmt(POW[k - 1]) : <>3.5 trillion<span style={{ color: c.amber }}>?</span></>}
        </div>
      </div>
      {/* how long the code is vs how many links fit: visible (dim) from frame 0, the 7 row lights at the payoff */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 975, display: "flex", flexDirection: "column", gap: 10, opacity: Math.min(1, box) }}>
        {LEN.map((r) => {
          const hot = r.n === 7 ? done : 0;
          const wPct = r.n === 5 ? 26 : r.n === 6 ? 52 : 100;
          return (
            <div key={r.n} style={{ display: "flex", alignItems: "center", gap: 16, height: 52 }}>
              <Mono size={22} color={hot > 0.5 ? c.accent : c.muted} weight={700} style={{ width: 130 }}>{r.n} CHARS</Mono>
              <div style={{ flex: 1, height: 34, borderRadius: 10, background: brand.t.code, overflow: "hidden" }}>
                <div style={{ width: `${wPct}%`, height: "100%", borderRadius: 10, background: hot > 0.5 ? c.accent : alpha(c.accent, 0.3) }} />
              </div>
              <Mono size={22} color={hot > 0.5 ? c.text : c.muted} weight={700} style={{ width: 190, textAlign: "right" }}>{r.v}</Mono>
            </div>
          );
        })}
      </div>
      <StampSlam text="ENOUGH ✓" at={tEnough - 4} rotate={-6} top={1150} />
    </>
  );
};

/* -------------------------------------------------------------- 08 cache */
export const Cache: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("cache").startFrame;
  const tCache = wf("cache", "cache") - s0;
  const tMillions = wf("cache", "millions") - s0;
  const tNever = wf("cache", "never") - s0;
  const box = pop(f, -4, 200, 14);
  const hot = prog(f, tCache - 3, 8);
  const never = prog(f, tNever - 3, 8);
  const clicks = 48210 + Math.max(0, f) * Math.max(0, f) * 32 + (f > tMillions ? (f - tMillions) * 40000 : 0);
  return (
    <>
      <Headline kicker="08 / ONE MORE TRICK" title="Hot links live in" accent="cache" p={prog(f, -4, 10)} />
      {/* clicks raining in */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 430, height: 120, display: "flex", justifyContent: "space-around", alignItems: "center", opacity: Math.min(1, box) }}>
        {Array.from({ length: 6 }).map((_, i) => (
          <div key={i} style={{ transform: `translateY(${Math.sin(f / 5 + i) * 6}px)` }}>
            <Svg d={I.cursor} col={c.text} size={52} />
          </div>
        ))}
      </div>
      <svg width={1080} height={220} style={{ position: "absolute", left: 0, top: 540 }}>
        {Array.from({ length: 18 }).map((_, i) => {
          const x = 150 + (i % 6) * 156;
          const y = ((f * 9 + i * 41) % 200);
          return <circle key={i} cx={x} cy={y} r={7} fill={c.accent} opacity={0.75} />;
        })}
      </svg>
      <div style={{ position: "absolute", left: 60, right: 60, top: 760, height: 210, ...card(0.25 + hot * 0.6), padding: "22px 30px", boxSizing: "border-box", opacity: Math.min(1, box) }}>
        <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
          <Svg d={I.bolt} col={c.accent} size={40} />
          <Mono size={24} color={c.accent} weight={700} spacing={4}>CACHE · FAST MEMORY</Mono>
        </div>
        <div style={{ display: "flex", alignItems: "baseline", gap: 18, marginTop: 10 }}>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 88, letterSpacing: -3, color: c.text }}>{fmt(Math.min(clicks, 2400000))}</span>
          <Mono size={24} color={c.muted} weight={700}>CLICKS SERVED</Mono>
        </div>
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 985, display: "flex", justifyContent: "center", opacity: lerp(0.4, 1, never) }}>
        <span style={{ ...plate(c.accent), fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, color: c.accent }}>NO DATABASE TRIP</span>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1060, height: 170, ...card(0), padding: "20px 30px", boxSizing: "border-box", opacity: Math.min(1, box) * lerp(0.85, 0.6, never), display: "flex", alignItems: "center", gap: 22 }}>
        <Svg d={I.db} col={c.muted} size={64} />
        <div>
          <Mono size={22} color={c.muted} weight={700} spacing={4}>DATABASE</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 46, color: c.text, marginTop: 4 }}>
            {never > 0.5 ? <>resting <span style={{ color: c.accent }}>✓</span></> : "1 lookup, then quiet"}
          </div>
        </div>
      </div>
    </>
  );
};

/* -------------------------------------------------------------- 09 recap */
export const Recap: React.FC = () => {
  const f = useCurrentFrame();
  // rendered 14 frames ahead (Video.tsx) so the say-this card + first row are already in on the first recap frame
  const s0 = sceneOf("recap").startFrame - 14;
  const tSave = wf("recap", "save") - s0;
  const tNum = wf("recap", "number") - s0;
  const tBase = wf("recap", "base") - s0;
  const tRed = wf("recap", "redirect") - s0;
  const tOne = wf("recap", "one") - s0;
  const bar = pop(f, 4, 180, 14);
  const ok = pop(f, tOne - 4, 220, 11);
  return (
    <>
      <InterviewSayThis
        items={[
          { title: "1. Save the long link", sub: "one new row in a database", at: Math.min(tSave - 4, 8) },
          { title: "2. Get an ID number", sub: "like 1,000,000", at: tNum - 6 },
          { title: "3. Write it in base 62", sub: "1,000,000 → 4c92", at: tBase - 6 },
          { title: "4. Look it up, redirect", sub: "HTTP 301 to the long link", at: tRed - 6 },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 950, height: 220, ...card(0.1 + Math.min(1, ok) * 0.5), padding: "24px 32px", boxSizing: "border-box", opacity: Math.min(1, bar), transform: `scale(${lerp(0.94, 1, Math.min(1, bar))})` }}>
        <div style={{ display: "flex", alignItems: "center", justifyContent: "center", gap: 18 }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: c.text }}>sho.rt/<span style={{ color: c.accent }}>4c92</span></span>
          <Svg d={I.arrow} col={c.accent} size={44} sw={2.4} />
          <Svg d={I.page} col={c.text} size={60} sw={1.5} />
        </div>
        <div style={{ marginTop: 18, display: "flex", alignItems: "center", justifyContent: "center", gap: 14, opacity: lerp(0.4, 1, Math.min(1, ok)) }}>
          <Svg d={I.check} col={c.accent} size={40} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 42, color: c.text }}>Four steps, <span style={{ color: c.accent }}>one short link</span></span>
        </div>
      </div>
    </>
  );
};

/* ---------------------------------------------------------------- 10 cta */
export const Cta: React.FC = () => {
  // rendered 20 frames ahead (Video.tsx) so the title + comment box are already in on the first CTA frame
  const f = useCurrentFrame();
  const s0 = sceneOf("cta").startFrame - 20;
  const tC = wf("cta", "comment") - s0;
  const tF = wf("cta", "follow") - s0;
  // faint placeholders under Save / Share / Follow so the lower half is never empty before they pop in
  const ghosts = [
    { l: "SAVE", d: "M6 3h12v18l-6-4-6 4z", at: tC + 10 },
    { l: "SHARE", d: "M22 2L11 13M22 2l-7 20-4-9-9-4z", at: tC + 22 },
    { l: "FOLLOW", d: "M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM19 8v6M22 11h-6", at: tF - 2 },
  ];
  return (
    <>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1000, display: "flex", justifyContent: "center", gap: 70 }}>
        {ghosts.map((g) => (
          <div key={g.l} style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 16, opacity: 0.4 * (1 - prog(f, g.at, 6)) * prog(f, 0, 8) }}>
            <div style={{ width: 150, height: 150, ...card(0), borderStyle: "dashed", display: "flex", alignItems: "center", justifyContent: "center", borderRadius: 38 }}>
              <Svg d={g.d} col={c.muted} size={70} />
            </div>
            <Mono size={28} color={c.muted} weight={700} spacing={4}>{g.l}</Mono>
          </div>
        ))}
      </div>
      <CtaInner />
    </>
  );
};
const CtaInner: React.FC = () => {
  const s0 = sceneOf("cta").startFrame - 20;
  return <CtaScene kicker="10 / YOUR TURN" line1="Could you explain" accent="short links?" typedText="save, ID, base 62" tComment={wf("cta", "comment") - s0} tFollow={wf("cta", "follow") - s0} />;
};
