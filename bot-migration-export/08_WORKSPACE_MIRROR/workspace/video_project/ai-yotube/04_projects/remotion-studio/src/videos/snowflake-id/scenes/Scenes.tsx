import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { clamp, eInOut, fmt, lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { Badge, CtaScene, Headline, RealCards, RecapRows } from "../../../shared/Kit";
import { StampSlam } from "../../../shared/styles";
import { sceneOf, wf } from "../timeline";

const c = brand.color;

/* Real Snowflake IDs (Twitter epoch 1288834974657): 2026-11-18 05:00:00.123 UTC, machine 37, seq 0..2 */
const ID0 = "2122917716284297216";
const BITS0 = "0001110101110110000111100110101001001110100000100101000000000000";

/* segment of bit i (0 = sign, 1..41 time, 42..51 machine, 52..63 sequence) */
const segOf = (i: number) => (i === 0 ? 0 : i <= 41 ? 1 : i <= 51 ? 2 : 3);
const segCol = (s: number) => (s === 0 ? c.muted : s === 1 ? c.accent : s === 2 ? c.alt : c.amber);

/** 64-bit word as a 4 x 16 grid; each segment lights up at its own progress value. */
const BitGrid: React.FC<{ bits: string; reveal: [number, number, number]; w?: number; cellH?: number; flash?: number }> = ({ bits, reveal, w = 900, cellH = 56, flash = 0 }) => {
  const gap = 6;
  const cw = (w - gap * 15) / 16;
  return (
    <div style={{ position: "relative", width: w, height: cellH * 4 + gap * 3 }}>
      {bits.split("").map((b, i) => {
        const s = segOf(i);
        const p = s === 0 ? 0 : reveal[s - 1];
        const col = segCol(s);
        const isSeqFlash = s === 3 && i >= 60 ? flash : 0;
        return (
          <div
            key={i}
            style={{
              position: "absolute", left: (i % 16) * (cw + gap), top: Math.floor(i / 16) * (cellH + gap), width: cw, height: cellH, borderRadius: 8,
              background: alpha(col, 0.05 + p * 0.17 + isSeqFlash * 0.3), border: `1.5px solid ${alpha(col, 0.18 + p * 0.7)}`,
              display: "flex", alignItems: "center", justifyContent: "center",
              fontFamily: brand.font.mono, fontWeight: 700, fontSize: cellH * 0.48, color: p > 0.5 || s === 0 ? col : ink(0.45),
            }}
          >
            {b}
          </div>
        );
      })}
    </div>
  );
};

const DbIcon: React.FC<{ col: string; size?: number }> = ({ col, size = 86 }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={col} strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    <ellipse cx="12" cy="5" rx="8" ry="3" />
    <path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5" />
    <path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3" />
  </svg>
);

/** Dark plate so red/amber type always has contrast. */
const plate = (col: string): React.CSSProperties => ({ background: alpha("#000000", 0.55), border: `2px solid ${col}`, borderRadius: 14, padding: "8px 18px" });

/* ---------------------------------------------------------------------- 01 hook */
const STREAM = [ID0, "2122917716284297217", "2122917716284297218", "2122917716284297219", "2122917716288491520", "2122917716288491521", "2122917716292685824", "2122917716292685825"];
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("hook").startFrame;
  const tMil = wf("hook", "million") - s0;
  const tNo = wf("hook", "no") - s0;
  // counter starts on a real value and lands on 4,096,000 as "million" is spoken
  const count = Math.round(lerp(3_900_000, 4_096_000, prog(f, 0, Math.max(10, tMil + 8), eInOut)) / 1000) * 1000;
  const land = pop(f, tMil + 4, 200, 12);
  const noDb = pop(f, tNo - 4, 210, 11);
  const scroll = (f * 2.2) % 72;
  return (
    <>
      <Headline kicker="01 / ONE ID MACHINE" title="Snowflake" accent="IDs" p={1} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 300, ...card(0.3 + land * 0.3), padding: "28px 36px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={26} spacing={4} color={c.text} weight={700}>NEW IDS / SECOND</Mono>
          <Badge text="PER MACHINE" size={22} />
        </div>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 112, color: c.accent, letterSpacing: -2, marginTop: 30, textShadow: `0 0 40px ${alpha(c.accent, 0.4)}` }}>{fmt(count)}</div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 780, height: 470, ...card(0.15), boxSizing: "border-box", overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 36, top: 40 }}><Mono size={24} color={c.muted} weight={700} spacing={4}>UNIQUE · 64-BIT</Mono></div>
        <div style={{ position: "absolute", left: 36, right: 36, top: 120, bottom: 20, overflow: "hidden" }}>
          <div style={{ transform: `translateY(${-scroll}px)` }}>
            {[...STREAM, ...STREAM].map((id, i) => (
              <div key={i} style={{ height: 72, display: "flex", alignItems: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 46, color: i % 8 === 0 ? c.accent : ink(0.75), letterSpacing: 1 }}>
                <span style={{ color: ink(0.35), marginRight: 22, fontSize: 30 }}>id</span>{id}
              </div>
            ))}
          </div>
        </div>
        <div style={{ position: "absolute", right: 30, top: 18, display: "flex", alignItems: "center", gap: 14, ...plate(c.red), background: c.bg, padding: "4px 18px", opacity: noDb, transform: `scale(${lerp(0.9, 1, Math.min(1, noDb))})` }}>
          <div style={{ position: "relative" }}>
            <DbIcon col={c.red} size={52} />
            <div style={{ position: "absolute", left: -4, right: -4, top: 24, height: 5, background: c.red, transform: "rotate(-35deg)", borderRadius: 4 }} />
          </div>
          <Mono size={34} color={c.red} weight={700} spacing={3}>0 DB CALLS</Mono>
        </div>
      </div>
    </>
  );
};

/* ------------------------------------------------------------------- 02 problem */
export const Problem: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("problem").startFrame;
  const tUni = wf("problem", "unique") - s0;
  const tAuto = wf("problem", "auto-increment") - s0;
  const tOne = wf("problem", "one", 1) - s0;
  const tDies = wf("problem", "dies") - s0;
  const tNobody = wf("problem", "nobody") - s0;
  const dead = prog(f, tDies - 2, 8);
  const counter = 1_000_412 + Math.floor(Math.max(0, f - tAuto) / 3) * (dead > 0.5 ? 0 : 1);
  const servers = ["APP 1", "APP 2", "APP 3", "APP 4"];
  const dbCol = dead > 0.5 ? c.red : c.accent;
  return (
    <>
      <Headline kicker="02 / THE OBVIOUS WAY" title="One" accent="counter" p={prog(f, 0, 12)} />
      {servers.map((s, i) => {
        const p = pop(f, 2 + i * 3, 200, 14);
        const waiting = prog(f, tOne - 2 + i * 3, 8);
        return (
          <div key={s} style={{ position: "absolute", left: 60, width: 300, top: 440 + i * 205, height: 175, ...card(0.15), padding: "22px 26px", boxSizing: "border-box", opacity: p, transform: `translateX(${(1 - Math.min(1, p)) * -40}px)` }}>
            <Mono size={28} color={c.text} weight={700} spacing={3}>{s}</Mono>
            <div style={{ marginTop: 18 }}>
              {dead > 0.5 ? (
                <span style={{ ...plate(c.red), display: "inline-block" }}><Mono size={24} color={c.red} weight={700}>CAN'T POST</Mono></span>
              ) : (
                <Mono size={26} color={waiting > 0.5 ? c.amber : c.muted} weight={700}>{waiting > 0.5 ? "WAITING…" : "new tweet"}</Mono>
              )}
            </div>
          </div>
        );
      })}
      {/* arrows */}
      <svg width={1080} height={1920} style={{ position: "absolute", left: 0, top: 0, pointerEvents: "none" }}>
        {servers.map((_, i) => {
          const y = 440 + i * 205 + 88;
          const p = prog(f, tUni - 2 + i * 2, 12);
          const dash = (f * 4) % 40;
          return <path key={i} d={`M 365 ${y} C 470 ${y}, 500 845, 590 845`} fill="none" stroke={alpha(dbCol, 0.6)} strokeWidth={4} strokeDasharray="14 12" strokeDashoffset={-dash} opacity={p} />;
        })}
      </svg>
      <div style={{ position: "absolute", left: 600, right: 60, top: 600, height: 490, ...card(0.3, dbCol), padding: "28px 26px", boxSizing: "border-box", display: "flex", flexDirection: "column", alignItems: "center", opacity: pop(f, 4, 200, 14), transform: dead > 0 ? `translateX(${Math.sin(f * 2.4) * 6 * (1 - prog(f, tDies, 14))}px)` : undefined }}>
        <DbIcon col={dbCol} size={120} />
        <Mono size={26} color={c.text} weight={700} spacing={3} style={{ marginTop: 12 }}>ONE DATABASE</Mono>
        <div style={{ marginTop: 26, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 30, color: c.muted }}>next id</div>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 50, color: dead > 0.5 ? c.red : c.accent, opacity: prog(f, tAuto - 4, 10) }}>{fmt(counter)}</div>
        <div style={{ marginTop: 24, opacity: dead, ...plate(c.red) }}><Mono size={34} color={c.red} weight={700} spacing={4}>DOWN</Mono></div>
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 1150, display: "flex", justifyContent: "center" }}>
        <Badge text="NOBODY CAN POST" col={c.red} solid p={Math.min(1, pop(f, tNobody - 4, 200, 12))} size={32} />
      </div>
    </>
  );
};

/* ---------------------------------------------------------------------- 03 uuid */
export const Uuid: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("uuid").startFrame;
  const tU = wf("uuid", "uuids") - s0;
  const t128 = wf("uuid", "128") - s0;
  const tScat = wf("uuid", "scatter") - s0;
  const tIdx = wf("uuid", "index") - s0;
  const b128 = prog(f, t128 - 2, 18, eInOut);
  const pages = 8;
  // random inserts: every 7 frames a new key lands on a random page
  const hits = Array.from({ length: 24 }, (_, k) => ({ at: tScat - 4 + k * 5, page: [5, 1, 7, 3, 0, 6, 2, 4, 6, 1, 3, 7, 0, 5, 2, 4, 7, 2, 5, 0, 3, 6, 1, 4][k] }));
  return (
    <>
      <Headline kicker="03 / THE RANDOM WAY" title="Random" accent="UUIDs" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 330, ...card(0.2), padding: "26px 34px", boxSizing: "border-box", opacity: pop(f, 0, 200, 14) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={24} color={c.muted} weight={700} spacing={4}>UUID V4</Mono>
          <Badge text="NO COUNTER" size={22} p={Math.min(1, pop(f, tU + 6, 200, 12))} />
        </div>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: c.text, marginTop: 18, letterSpacing: 0.5 }}>f47ac10b-58cc-4372-a567-0e02b2c3d479</div>
        <div style={{ marginTop: 30 }}>
          {[["UUID", 128, c.amber], ["SNOWFLAKE", 64, c.accent]].map(([l, n, col], i) => (
            <div key={String(l)} style={{ display: "flex", alignItems: "center", gap: 18, marginTop: i ? 12 : 0, opacity: i === 0 ? 1 : 0.85 }}>
              <div style={{ width: 210 }}><Mono size={22} color={c.muted} weight={700} spacing={2}>{String(l)}</Mono></div>
              <div style={{ height: 30, width: (Number(n) / 128) * 560 * (i === 0 ? b128 : prog(f, t128 + 6, 16, eInOut)), background: String(col), borderRadius: 8 }} />
              <Mono size={26} color={String(col)} weight={700}>{`${n} bits`}</Mono>
            </div>
          ))}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 810, height: 440, ...card(0.15), padding: "26px 34px", boxSizing: "border-box", opacity: prog(f, 4, 12) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={24} color={c.muted} weight={700} spacing={4}>B-TREE INDEX PAGES</Mono>
          <span style={{ ...plate(c.red), opacity: prog(f, tIdx - 4, 8) }}><Mono size={22} color={c.red} weight={700} spacing={2}>CACHE MISSES</Mono></span>
        </div>
        <div style={{ position: "relative", marginTop: 34, display: "flex", gap: 14 }}>
          {Array.from({ length: pages }, (_, i) => {
            const lit = hits.filter((h) => h.page === i && f >= h.at);
            const last = lit.length ? lit[lit.length - 1].at : -99;
            const flash = 1 - prog(f, last, 10);
            const fill = Math.min(1, lit.length / 4);
            return (
              <div key={i} style={{ flex: 1, height: 230, borderRadius: 10, border: `1.5px solid ${flash > 0.05 ? c.red : ink(0.16)}`, background: ink(0.04), position: "relative", overflow: "hidden", boxShadow: flash > 0.05 ? `0 0 ${24 * flash}px ${alpha(c.red, 0.6)}` : "none" }}>
                <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: `${18 + fill * 70}%`, background: alpha(c.amber, 0.25 + flash * 0.4) }} />
                <div style={{ position: "absolute", top: 8, left: 0, right: 0, textAlign: "center" }}><Mono size={20} color={c.muted} weight={700}>{`P${i + 1}`}</Mono></div>
              </div>
            );
          })}
        </div>
        <div style={{ marginTop: 26, textAlign: "center", opacity: prog(f, tScat, 10) }}>
          <Mono size={26} color={c.amber} weight={700}>each insert lands on a random page</Mono>
        </div>
      </div>
    </>
  );
};

/* ---------------------------------------------------------------------- 04 bits */
const Legend: React.FC<{ n: string; label: string; ex: string; col: string; p: number; top: number }> = ({ n, label, ex, col, p, top }) => (
  <div style={{ position: "absolute", left: 60, right: 60, top, height: 120, ...card(p * 0.5, col), display: "flex", alignItems: "center", gap: 28, padding: "0 34px", boxSizing: "border-box", opacity: Math.max(0.25, Math.min(1, p)), transform: `translateX(${(1 - Math.min(1, p)) * -30}px)` }}>
    <div style={{ width: 120, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 60, color: col }}>{n}</div>
    <div style={{ flex: 1 }}>
      <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: c.text, letterSpacing: -1 }}>{label}</div>
      <Mono size={22} color={c.muted}>{ex}</Mono>
    </div>
  </div>
);
export const Bits: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("bits").startFrame;
  const t64 = wf("bits", "64") - s0;
  const tTime = wf("bits", "41") - s0;
  const tMach = wf("bits", "10") - s0;
  const tSeq = wf("bits", "12") - s0;
  const rT = pop(f, tTime - 4, 200, 14), rM = pop(f, tMach - 4, 200, 14), rS = pop(f, tSeq - 4, 200, 14);
  return (
    <>
      <Headline kicker="04 / THE TRICK" title="Just" accent="64 bits" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 330, ...card(0.2 + prog(f, t64 - 4, 10) * 0.3), padding: "22px 30px", boxSizing: "border-box", opacity: pop(f, 0, 200, 14) }}>
        <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 14 }}>
          <Mono size={22} color={c.muted} weight={700} spacing={3}>ONE ID · 1 SIGN BIT + 63</Mono>
          <Mono size={22} color={c.accent} weight={700} spacing={2}>{ID0}</Mono>
        </div>
        <BitGrid bits={BITS0} reveal={[Math.min(1, rT), Math.min(1, rM), Math.min(1, rS)]} w={900} cellH={56} />
      </div>
      <Legend n="41" label="Timestamp (ms)" ex="milliseconds since a custom epoch" col={c.accent} p={rT} top={810} />
      <Legend n="10" label="Machine ID" ex="which worker made it" col={c.alt} p={rM} top={950} />
      <Legend n="12" label="Sequence" ex="counter inside one millisecond" col={c.amber} p={rS} top={1090} />
    </>
  );
};

/* ---------------------------------------------------------------------- 05 math */
export const MathScene: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("math").startFrame;
  const t69 = wf("math", "69") - s0;
  const tM = wf("math", "1,024") - s0;
  const t4 = wf("math", "4,096") - s0;
  const tEach = wf("math", "each") - s0;
  const rows = [
    { at: t69, pow: "2⁴¹ ms", v: "≈ 69 years", col: c.accent, sub: "of timestamps" },
    { at: tM, pow: "2¹⁰", v: "1,024", col: c.alt, sub: "machines" },
    { at: t4, pow: "2¹²", v: "4,096", col: c.amber, sub: "IDs per ms, each" },
  ];
  const tot = pop(f, tEach - 2, 200, 12);
  return (
    <>
      <Headline kicker="05 / THE MATH" title="Do the" accent="math" p={prog(f, 0, 12)} />
      {rows.map((r, i) => {
        const p = i === 0 ? 1 : pop(f, 4 + i * 4, 200, 14);
        const lit = prog(f, r.at - 4, 8);
        return (
          <div key={i} style={{ position: "absolute", left: 60, right: 60, top: 440 + i * 190, height: 165, ...card(lit * 0.5, r.col), display: "flex", alignItems: "center", padding: "0 36px", boxSizing: "border-box", gap: 30, opacity: Math.min(1, p) * lerp(0.4, 1, lit) }}>
            <div style={{ width: 250, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 52, color: ink(0.7) }}>{r.pow}</div>
            <div style={{ flex: 1 }}>
              <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 64, color: r.col, letterSpacing: -1, opacity: lit }}>{r.v}</div>
              <Mono size={24} color={c.muted}>{r.sub}</Mono>
            </div>
          </div>
        );
      })}
      <div style={{ position: "absolute", left: 60, right: 60, top: 1020, height: 220, ...card(0.2 + tot * 0.5), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", opacity: Math.max(0.3, Math.min(1, tot)) }}>
        <Mono size={24} color={c.muted} weight={700} spacing={4}>PER MACHINE, PER SECOND</Mono>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 76, color: c.accent, letterSpacing: -2, opacity: prog(f, tEach - 4, 8) }}>4,096,000 / s</div>
      </div>
    </>
  );
};

/* -------------------------------------------------------------------- 06 sorted */
export const Sorted: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("sorted").startFrame;
  const tBig = wf("sorted", "bigger") - s0;
  const tTs = wf("sorted", "timestamp") - s0;
  const ids = [
    { id: "2122917716284297216", t: "05:00:00.123" },
    { id: "2122917716288491520", t: "05:00:00.124" },
    { id: "2122917716292685824", t: "05:00:00.125" },
  ];
  const dec = pop(f, tTs - 4, 190, 13);
  return (
    <>
      <Headline kicker="06 / FREE BONUS" title="Sorted by" accent="time" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 425, ...card(0.2), padding: "24px 32px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={3}>ID</Mono>
          <Mono size={22} color={c.muted} weight={700} spacing={3}>MADE AT (UTC)</Mono>
        </div>
        {ids.map((r, i) => {
          const p = pop(f, 2 + i * 5, 200, 14);
          const big = prog(f, tBig - 4 + i * 4, 10);
          return (
            <div key={r.id} style={{ marginTop: 18, display: "flex", justifyContent: "space-between", alignItems: "center", padding: "14px 18px", borderRadius: 12, background: alpha(c.accent, 0.04 + big * 0.06 * (i + 1)), border: `1.5px solid ${alpha(c.accent, 0.15 + big * 0.25 * (i + 1) / 2)}`, opacity: Math.min(1, p) }}>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 38 }}>
                <span style={{ color: c.accent }}>{r.id.slice(0, 13)}</span>
                <span style={{ color: ink(0.5) }}>{r.id.slice(13)}</span>
              </span>
              <Mono size={26} color={c.text} weight={700}>{r.t}</Mono>
            </div>
          );
        })}
        <div style={{ marginTop: 20, textAlign: "center", opacity: prog(f, tBig, 10) }}>
          <Mono size={26} color={c.accent} weight={700}>newer → bigger → sorts by time</Mono>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 900, height: 350, ...card(0.1 + dec * 0.4), padding: "26px 32px", boxSizing: "border-box", opacity: Math.max(0.35, Math.min(1, dec)) }}>
        <Mono size={22} color={c.muted} weight={700} spacing={3}>DECODE THE TIMESTAMP</Mono>
        <div style={{ marginTop: 18, background: brand.t.code, borderRadius: 14, padding: "18px 22px", border: `1px solid ${ink(0.08)}`, fontFamily: brand.font.mono, fontWeight: 500, fontSize: 32, lineHeight: 1.5 }}>
          <div><span style={{ color: c.text }}>ms = (id </span><span style={{ color: c.accent }}>{">> 22"}</span><span style={{ color: c.text }}>)</span></div>
          <div><span style={{ color: c.text }}>   + </span><span style={{ color: c.alt }}>1288834974657</span><span style={{ color: c.muted }}>  // epoch</span></div>
        </div>
        <div style={{ marginTop: 22, textAlign: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 44, color: c.accent, opacity: prog(f, tTs + 6, 10) }}>→ 2026-11-18 05:00:00.123</div>
      </div>
    </>
  );
};

/* --------------------------------------------------------------------- 07 twist */
export const Twist: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("twist").startFrame;
  const tClock = wf("twist", "clock") - s0;
  const tBack = wf("twist", "backwards") - s0;
  const tRepeat = wf("twist", "repeat") - s0;
  const tRef = wf("twist", "refuses") - s0;
  const tCatch = wf("twist", "catches") - s0;
  const back = prog(f, tBack - 2, 14, eInOut);
  const ms = Math.round(lerp(125, 118, back));
  const caught = prog(f, tCatch, 30);
  const msShown = f > tCatch ? Math.round(lerp(118, 126, caught)) : ms;
  const dup = pop(f, tRepeat - 4, 200, 12);
  return (
    <>
      <Headline kicker="07 / THE CATCH" title="Clocks go" accent="backwards" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 260, ...card(0.2 + back * 0.3, back > 0.5 && f < tCatch ? c.amber : c.accent), padding: "24px 34px", boxSizing: "border-box", opacity: pop(f, 0, 200, 14) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={24} color={c.muted} weight={700} spacing={3}>SERVER CLOCK</Mono>
          <span style={{ ...plate(c.amber), opacity: prog(f, tBack, 8) * (1 - caught) }}><Mono size={22} color={c.amber} weight={700}>NTP: −7 MS</Mono></span>
        </div>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 104, color: back > 0.5 && f < tCatch + 20 ? c.amber : c.text, marginTop: 12, letterSpacing: -2, opacity: prog(f, tClock - 6, 8) * 0.7 + 0.3 }}>
          05:00:00.<span style={{ color: back > 0.5 && f < tCatch + 20 ? c.amber : c.accent }}>{String(msShown).padStart(3, "0")}</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 740, height: 300, ...card(dup * 0.4, c.red), padding: "24px 34px", boxSizing: "border-box", opacity: Math.max(0.3, Math.min(1, prog(f, tBack, 10))) }}>
        <Mono size={24} color={c.muted} weight={700} spacing={3}>SAME MS, SAME MACHINE, SEQ 0</Mono>
        {[0, 1].map((i) => (
          <div key={i} style={{ marginTop: 16, display: "flex", justifyContent: "space-between", alignItems: "center" }}>
            <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 42, color: i === 1 && dup > 0.5 ? c.red : c.text }}>2122917716263325696</span>
            <Mono size={24} color={c.muted} weight={700}>{i === 0 ? "first time" : "after rewind"}</Mono>
          </div>
        ))}
        <div style={{ marginTop: 14, display: "flex", justifyContent: "center" }}>
          <Badge text="DUPLICATE ID" col={c.red} solid p={Math.min(1, dup) * (1 - prog(f, tRef - 6, 8))} size={28} />
        </div>
      </div>
      <StampSlam text="REFUSED · WAIT" at={tRef - 4} top={1095} rotate={-6} />
    </>
  );
};

/* ---------------------------------------------------------------------- 08 real */
export const Real: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("real").startFrame;
  const t41 = wf("real", "41") - s0, t13 = wf("real", "13") - s0, t10 = wf("real", "10") - s0;
  const segs = [
    { n: "41", l: "TIME", w: 41, col: c.accent, at: t41 },
    { n: "13", l: "SHARD", w: 13, col: c.alt, at: t13 },
    { n: "10", l: "SEQ", w: 10, col: c.amber, at: t10 },
  ];
  return (
    <>
      <RealCards
        kicker="08 / IN THE WILD"
        tagAt={wf("real", "sequence") - s0}
        items={[
          { at: Math.min(wf("real", "discord") - s0, 8), label: "DISCORD", sub: "every message", tag: "EPOCH 2015", code: [["message.id = ", c.muted], ["1572476446826442759", c.accent]] },
          { at: wf("real", "instagram") - s0, label: "INSTAGRAM", sub: "inside Postgres", tag: "PL/pgSQL", code: [["SELECT ", c.alt], ["next_id()", c.accent], [" -- per shard", c.muted]] },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1075, height: 175, ...card(0.1 + prog(f, t41 - 4, 10) * 0.4), padding: "20px 30px", boxSizing: "border-box", opacity: prog(f, 4, 12) }}>
        <Mono size={22} color={c.muted} weight={700} spacing={3}>INSTAGRAM'S 64 BITS</Mono>
        <div style={{ display: "flex", gap: 8, marginTop: 16, height: 76 }}>
          <div style={{ width: 30, borderRadius: 8, border: `1.5px solid ${ink(0.2)}` }} />
          {segs.map((g) => {
            const p = prog(f, g.at - 4, 10);
            return (
              <div key={g.l} style={{ flex: g.w, borderRadius: 10, background: alpha(g.col, 0.06 + p * 0.22), border: `2px solid ${alpha(g.col, 0.25 + p * 0.75)}`, display: "flex", alignItems: "center", justifyContent: "center", gap: 12 }}>
                <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 38, color: g.col, opacity: p }}>{g.n}</span>
                <Mono size={22} color={p > 0.5 ? c.text : c.muted} weight={700} spacing={2}>{g.l}</Mono>
              </div>
            );
          })}
        </div>
      </div>
    </>
  );
};

/* --------------------------------------------------------------------- 09 recap */
export const Recap: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("recap").startFrame;
  return (
    <>
      <RecapRows
        kicker="09 / RECAP"
        title="Three"
        accent="parts"
        rows={[
          { at: Math.min(wf("recap", "time") - s0, 6), n: "1", t: "TIME FIRST", s: "41 bits · IDs sort by time", col: c.accent },
          { at: wf("recap", "machine") - s0, n: "2", t: "THEN THE MACHINE", s: "10 bits · 1,024 workers", col: c.alt },
          { at: wf("recap", "sequence") - s0, n: "3", t: "THEN A SEQUENCE", s: "12 bits · 4,096 per ms", col: c.amber },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1060, height: 190, ...card(0.1 + prog(f, wf("recap", "64") - s0 - 4, 10) * 0.5), display: "flex", alignItems: "center", justifyContent: "center", gap: 26, opacity: prog(f, 2, 10) }}>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 50, color: c.accent }}>64 bits</span>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 50, color: c.muted }}>·</span>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 50, color: c.text }}>0 DB calls</span>
      </div>
    </>
  );
};

export const Cta: React.FC = () => {
  const s0 = sceneOf("cta").startFrame;
  return <CtaScene kicker="10 / YOUR TURN" line1="Snowflake or" accent="UUID?" typedText="Snowflake, sorted" tComment={wf("cta", "comment") - s0} tFollow={wf("cta", "follow") - s0} />;
};
export const _unused = clamp;
