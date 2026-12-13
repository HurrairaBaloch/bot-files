import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { clamp, eInOut, fmt, lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { Badge, CtaScene, Headline, RecapRows } from "../../../shared/Kit";
import { TitleSlam } from "../../../shared/styles";
import { atOf } from "../timeline";

const c = brand.color;
const BILLION = 1_000_000_000;
/** names left after k comparisons */
const leftAfter = (k: number) => Math.max(1, Math.ceil(BILLION / Math.pow(2, k)));
/** dark plate so red type always has contrast */
const plate = (col: string): React.CSSProperties => ({ background: alpha("#000000", 0.6), border: `2px solid ${col}`, borderRadius: 14, padding: "6px 18px" });
const big = (size: number, col: string): React.CSSProperties => ({ fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, color: col, letterSpacing: -2, lineHeight: 1 });

/** the shrinking search range: full list bar with the live [low, high] window */
const RangeBar: React.FC<{ k: number; w?: number; h?: number; mid?: boolean }> = ({ k, w = 900, h = 70, mid = true }) => {
  const frac = Math.pow(0.5, k);
  const ww = Math.max(6, w * frac);
  const x = (w - ww) * 0.62; // window drifts right like a real search for a late name
  return (
    <div style={{ position: "relative", width: w, height: h, borderRadius: 14, background: ink(0.06), border: `1.5px solid ${ink(0.12)}` }}>
      <div style={{ position: "absolute", left: x, width: ww, top: 0, bottom: 0, borderRadius: 14, background: alpha(c.accent, 0.35), border: `2px solid ${c.accent}`, boxShadow: `0 0 30px ${alpha(c.accent, 0.4)}` }} />
      {mid && <div style={{ position: "absolute", left: x + ww / 2 - 2, width: 4, top: -14, bottom: -14, background: c.text, borderRadius: 2 }} />}
    </div>
  );
};

/* ---------------------------------------------------------------------- 01 hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const at = atOf("hook");
  const t30 = at("30");
  // the search plays out live during the hook: 1 billion names -> 1, landing as "30" is spoken
  const k = Math.round(lerp(0, 30, prog(f, 4, Math.max(20, t30 + 4 - 4), eInOut)));
  const land = pop(f, t30 - 2, 200, 12);
  return (
    <>
      <Headline kicker="01 / 1 ARAB NAMES" title="Binary" accent="search" p={1} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 300, ...card(0.3 + land * 0.4), padding: "30px 36px", boxSizing: "border-box", display: "flex", alignItems: "center", justifyContent: "space-between" }}>
        <div>
          <Mono size={24} color={c.muted} weight={700} spacing={4}>SORTED NAMES</Mono>
          <div style={{ ...big(66, c.text), marginTop: 18 }}>1,000,000,000</div>
        </div>
        <div style={{ textAlign: "right" }}>
          <Mono size={24} color={c.accent} weight={700} spacing={4}>STEPS</Mono>
          <div style={{ ...big(150, c.accent), marginTop: 6, textShadow: `0 0 50px ${alpha(c.accent, 0.5)}`, transform: `scale(${1 + land * 0.06 - Math.max(0, land - 1) * 0.06})` }}>30</div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 780, height: 460, ...card(0.15), padding: "34px 30px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 40 }}>
          <Mono size={26} color={c.text} weight={700} spacing={3}>STEP {k} / 30</Mono>
          <Badge text={k >= 30 ? "FOUND" : "SEARCHING"} col={k >= 30 ? c.accent : c.alt} size={22} solid={k >= 30} />
        </div>
        <RangeBar k={k} w={900} h={80} />
        <div style={{ marginTop: 54 }}>
          <Mono size={24} color={c.muted} weight={700} spacing={3}>NAMES LEFT</Mono>
          <div style={{ ...big(84, k >= 30 ? c.accent : c.text), marginTop: 14 }}>{fmt(leftAfter(k))}</div>
        </div>
      </div>
    </>
  );
};

/* ------------------------------------------------------------------- 02 problem */
const NAMES = ["Aamir", "Bilal", "Danish", "Fatima", "Hamza", "Maryam", "Sana", "Usman", "Zara"];
export const Problem: React.FC = () => {
  const f = useCurrentFrame();
  const at = atOf("problem");
  const tCheck = at("check");
  const tArab = at("arab");
  // checks counter starts on a real value and climbs to 1 billion as "arab" is spoken
  const p = prog(f, 0, Math.max(20, tArab + 2), (t) => Math.pow(t, 3.2));
  const checks = Math.round(lerp(1, BILLION, p));
  const worst = pop(f, tArab - 4, 200, 12);
  const cursor = Math.floor(f / 5) % NAMES.length;
  return (
    <>
      <Headline kicker="02 / SEEDHA TAREEQA" title="Ek ek" accent="check" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 330, ...card(0.15 + prog(f, tCheck - 4, 10) * 0.3), padding: "26px 30px", boxSizing: "border-box", opacity: pop(f, 0, 200, 14) }}>
        <Mono size={22} color={c.muted} weight={700} spacing={3}>ONE BY ONE · LEFT TO RIGHT</Mono>
        <div style={{ display: "flex", flexWrap: "wrap", gap: 14, marginTop: 24 }}>
          {NAMES.map((n, i) => {
            const on = i === cursor;
            const done = i < cursor;
            return (
              <div key={n} style={{ padding: "14px 20px", borderRadius: 14, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 30, color: on ? c.bg : done ? c.muted : c.text, background: on ? c.alt : ink(0.06), border: `1.5px solid ${on ? c.alt : ink(0.14)}` }}>{n}</div>
            );
          })}
          <div style={{ padding: "14px 20px", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 30, color: c.muted }}>…</div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 810, height: 430, ...card(worst * 0.5, c.red), padding: "30px 36px", boxSizing: "border-box", opacity: pop(f, 2, 200, 14) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={26} color={c.text} weight={700} spacing={4}>CHECKS</Mono>
          <span style={{ ...plate(c.red), opacity: worst }}><Mono size={24} color={c.red} weight={700} spacing={3}>WORST CASE</Mono></span>
        </div>
        <div style={{ ...big(108, p > 0.98 ? c.red : c.text), marginTop: 50 }}>{fmt(checks)}</div>
        <div style={{ marginTop: 40, opacity: worst }}><Mono size={26} color={c.muted} weight={700} spacing={2}>1 arab names = 1 arab checks</Mono></div>
      </div>
    </>
  );
};

/* -------------------------------------------------------------------- 03 sorted */
const SHUFFLED = ["Sana", "Bilal", "Zara", "Hamza", "Aamir", "Usman", "Fatima", "Maryam", "Danish"];
export const Sorted: React.FC = () => {
  const f = useCurrentFrame();
  const at = atOf("sorted");
  const s = prog(f, at("sorted") - 6, 16, eInOut);
  const trick = pop(f, at("trick") - 4, 200, 12);
  const cols = 3, cw = 286, ch = 92, gap = 14;
  return (
    <>
      <Headline kicker="03 / SHART" title="Agar list" accent="sorted" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 400, ...card(0.15 + s * 0.35), padding: "28px 30px", boxSizing: "border-box", opacity: pop(f, 0, 200, 14) }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={3}>{s > 0.5 ? "A → Z" : "RANDOM ORDER"}</Mono>
          <Badge text={s > 0.5 ? "SORTED" : "MESSY"} col={s > 0.5 ? c.accent : c.amber} size={20} />
        </div>
        <div style={{ position: "relative", marginTop: 24, height: 3 * ch + 2 * gap }}>
          {NAMES.map((n) => {
            const i0 = SHUFFLED.indexOf(n), i1 = NAMES.indexOf(n);
            const x = lerp((i0 % cols) * (cw + gap), (i1 % cols) * (cw + gap), s);
            const y = lerp(Math.floor(i0 / cols) * (ch + gap), Math.floor(i1 / cols) * (ch + gap), s);
            return (
              <div key={n} style={{ position: "absolute", left: x, top: y, width: cw, height: ch, borderRadius: 14, display: "flex", alignItems: "center", gap: 14, padding: "0 20px", boxSizing: "border-box", background: alpha(c.accent, 0.04 + s * 0.08), border: `1.5px solid ${alpha(c.accent, 0.15 + s * 0.4)}` }}>
                <Mono size={22} color={c.muted} weight={700}>{s > 0.5 ? String(i1 + 1).padStart(2, "0") : "··"}</Mono>
                <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 32, color: c.text }}>{n}</span>
              </div>
            );
          })}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 880, height: 360, ...card(trick * 0.5), padding: "34px 36px", boxSizing: "border-box", opacity: Math.max(0.55, Math.min(1, trick)), display: "flex", flexDirection: "column", justifyContent: "center", gap: 26 }}>
        <Mono size={26} color={c.accent} weight={700} spacing={4}>THE TRICK</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: c.text, letterSpacing: -2, lineHeight: 1.05 }}>
          Har step pe list
          <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 76, marginLeft: 16 }}>aadhi</span>
        </div>
      </div>
    </>
  );
};

/* --------------------------------------------------------------------- 04 trick */
export const Trick: React.FC = () => {
  const f = useCurrentFrame();
  const at = atOf("trick");
  const tMid = at("beech");
  const tCmp = at("pehle");
  const tBaad = at("baad");
  const tGone = at("gayab");
  const mid = 4; // Hamza
  const target = 6; // Sana
  const gone = prog(f, tGone - 4, 12);
  const rowH = 74, top0 = 440;
  return (
    <>
      <Headline kicker="04 / THE TRICK" title="Beech se" accent="shuru" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, top: top0, width: 560, height: 9 * rowH + 40, ...card(0.15), padding: "20px 22px", boxSizing: "border-box" }}>
        {NAMES.map((n, i) => {
          const isMid = i === mid;
          const midOn = isMid ? pop(f, tMid - 4, 200, 12) : 0;
          const out = i <= mid ? gone : 0;
          const isT = i === target;
          return (
            <div key={n} style={{ position: "relative", height: rowH - 10, marginBottom: 10, borderRadius: 12, display: "flex", alignItems: "center", gap: 16, padding: "0 18px", background: isMid ? alpha(c.accent, 0.08 + Math.min(1, midOn) * 0.25) : ink(0.04), border: `1.5px solid ${isMid ? alpha(c.accent, 0.3 + Math.min(1, midOn) * 0.7) : isT ? alpha(c.alt, 0.7) : ink(0.1)}`, opacity: 1 - out * 0.82 }}>
              <Mono size={20} color={c.muted} weight={700}>{String(i + 1).padStart(2, "0")}</Mono>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 32, color: isT ? c.alt : c.text, textDecoration: out > 0.5 ? "line-through" : "none" }}>{n}</span>
              {isMid && <span style={{ marginLeft: "auto", opacity: Math.min(1, midOn) }}><Badge text="MID" solid size={18} /></span>}
              {isT && <span style={{ marginLeft: "auto" }}><Badge text="FIND" col={c.alt} size={18} /></span>}
            </div>
          );
        })}
      </div>
      {/* compare card on the right */}
      <div style={{ position: "absolute", left: 650, right: 60, top: top0, height: 300, ...card(0.2), padding: "24px 22px", boxSizing: "border-box", opacity: pop(f, 2, 200, 14), display: "flex", flexDirection: "column", justifyContent: "space-between" }}>
        <Mono size={20} color={c.muted} weight={700} spacing={3}>FIND</Mono>
        <div style={{ ...big(56, c.alt) }}>Sana</div>
        <Mono size={20} color={c.muted} weight={700} spacing={3}>vs MID</Mono>
        <div style={{ ...big(56, c.accent), opacity: prog(f, tMid - 2, 8) }}>Hamza</div>
      </div>
      <div style={{ position: "absolute", left: 650, right: 60, top: top0 + 330, height: 170, ...card(pop(f, tBaad - 4, 200, 12) * 0.5), padding: "22px 22px", boxSizing: "border-box", opacity: Math.max(0.3, Math.min(1, pop(f, tCmp - 4, 200, 12))) }}>
        <Mono size={20} color={c.muted} weight={700} spacing={3}>S &gt; H</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: c.text, marginTop: 14, letterSpacing: -1 }}>{f >= tBaad - 4 ? "Baad mein →" : "Pehle ya baad?"}</div>
      </div>
      <div style={{ position: "absolute", left: 650, right: 60, top: top0 + 530, height: 216, ...card(gone * 0.5), padding: "22px 22px", boxSizing: "border-box", opacity: Math.max(0.3, gone) }}>
        <Mono size={20} color={c.muted} weight={700} spacing={3}>REMOVED</Mono>
        <div style={{ ...big(72, c.accent), marginTop: 18 }}>½</div>
        <Mono size={22} color={c.text} weight={700} spacing={2}>aadhi list gayab</Mono>
      </div>
    </>
  );
};

/* --------------------------------------------------------------------- 05 halve */
export const Halve: React.FC = () => {
  const f = useCurrentFrame();
  const at = atOf("halve");
  const rows = [
    { at: Math.min(at("100") - 4, 8), l: "100 crore", k: 0 },
    { at: at("50") - 4, l: "50 crore", k: 1 },
    { at: at("25") - 4, l: "25 crore", k: 2 },
  ];
  const t30 = at("30");
  const tNaam = at("naam");
  const k = Math.round(lerp(2, 30, prog(f, t30 - 10, Math.max(12, tNaam - t30 + 10), eInOut)));
  const done = k >= 30;
  return (
    <>
      <Headline kicker="05 / HAR STEP" title="List" accent="aadhi" p={prog(f, 0, 12)} />
      {rows.map((r, i) => {
        const p = pop(f, r.at, 200, 13);
        return (
          <div key={r.l} style={{ position: "absolute", left: 60, right: 60, top: 440 + i * 120, height: 100, ...card(0.12), display: "flex", alignItems: "center", gap: 24, padding: "0 26px", boxSizing: "border-box", opacity: Math.max(0.25, Math.min(1, p)) }}>
            <div style={{ width: 230 }}><Mono size={30} color={c.text} weight={700}>{r.l}</Mono></div>
            <div style={{ flex: 1, height: 40, borderRadius: 10, background: ink(0.06), position: "relative" }}>
              <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: `${100 * Math.pow(0.5, r.k) * clamp(p)}%`, borderRadius: 10, background: alpha(c.accent, 0.45), border: `2px solid ${c.accent}` }} />
            </div>
          </div>
        );
      })}
      <div style={{ position: "absolute", left: 60, right: 60, top: 820, height: 420, ...card(done ? 0.6 : 0.2), padding: "30px 36px", boxSizing: "border-box", opacity: pop(f, 4, 200, 14) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={26} color={c.text} weight={700} spacing={3}>STEP {k} / 30</Mono>
          <Badge text={done ? "1 NAAM" : "HALVING"} col={done ? c.accent : c.alt} solid={done} size={22} />
        </div>
        <div style={{ marginTop: 36 }}><RangeBar k={k} /></div>
        <div style={{ marginTop: 44, display: "flex", alignItems: "baseline", gap: 20 }}>
          <div style={{ ...big(96, done ? c.accent : c.text) }}>{fmt(leftAfter(k))}</div>
          <Mono size={26} color={c.muted} weight={700} spacing={2}>LEFT</Mono>
        </div>
      </div>
    </>
  );
};

/* ---------------------------------------------------------------------- 06 math */
export const MathScene: React.FC = () => {
  const f = useCurrentFrame();
  const at = atOf("math");
  const tDouble = at("double");
  const tArab = at("arab");
  const tData = at("data");
  const tStep = at("step");
  // 2^n climbs from 2^20 to 2^30 while "30 baar double" is spoken
  const n = Math.round(lerp(20, 30, prog(f, at("2") - 4, Math.max(12, tArab - at("2") + 4), eInOut)));
  const land = pop(f, tArab - 4, 200, 12);
  const tiles = [
    { at: Math.min(tData - 8, tArab + 6), v: "30", l: "1 ARAB" },
    { at: tData + 4, v: "31", l: "2 ARAB" },
    { at: tStep - 6, v: "32", l: "4 ARAB" },
  ];
  return (
    <>
      <Headline kicker="06 / KYUN 30?" title="2 ki power" accent="30" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 320, ...card(0.2 + land * 0.4), padding: "30px 36px", boxSizing: "border-box", opacity: pop(f, 0, 200, 14) }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={24} color={c.muted} weight={700} spacing={3}>{f >= tDouble - 4 ? "2 × 2 × 2 …" : "DOUBLE IT"}</Mono>
          <Badge text={`2^${n}`} size={22} solid={n >= 30} />
        </div>
        <div style={{ ...big(104, n >= 30 ? c.accent : c.text), marginTop: 40 }}>{fmt(Math.pow(2, n))}</div>
        <div style={{ marginTop: 24, opacity: land }}><Mono size={26} color={c.text} weight={700} spacing={2}>&gt; 1,000,000,000 ✓</Mono></div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 800, display: "flex", gap: 22 }}>
        {tiles.map((t) => {
          const p = pop(f, t.at, 190, 13);
          return (
            <div key={t.l} style={{ flex: 1, height: 300, ...card(Math.min(1, p) * 0.35), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", opacity: Math.max(0.45, Math.min(1, p)), transform: `scale(${lerp(0.94, 1, clamp(p))})` }}>
              <Mono size={22} color={c.muted} weight={700} spacing={3}>{t.l}</Mono>
              <div style={{ ...big(110, c.accent), marginTop: 14 }}>{t.v}</div>
              <Mono size={20} color={c.text} weight={700} spacing={3}>STEPS</Mono>
            </div>
          );
        })}
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1130, height: 110, ...card(0.1), display: "flex", alignItems: "center", justifyContent: "center", opacity: Math.max(0.3, prog(f, tStep - 6, 10)) }}>
        <Mono size={30} color={c.text} weight={700} spacing={3}>DATA × 2 → SIRF +1 STEP</Mono>
      </div>
    </>
  );
};

/* --------------------------------------------------------------------- 07 twist */
export const Twist: React.FC = () => {
  const f = useCurrentFrame();
  const at = atOf("twist");
  const tBug = at("bug");
  const b = pop(f, tBug - 4, 200, 12);
  return (
    <>
      <TitleSlam line1="9 SAAL" line2="KA BUG" sub="JAVA · Arrays.binarySearch" tone="bad" />
      <div style={{ position: "absolute", left: 60, right: 60, top: 900, height: 300, ...card(0.15 + Math.min(1, b) * 0.4, c.red), padding: "28px 34px", boxSizing: "border-box", opacity: pop(f, 6, 200, 14) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={3}>1 LINE</Mono>
          <span style={{ ...plate(c.red), opacity: Math.min(1, b) }}><Mono size={22} color={c.red} weight={700} spacing={3}>BUG</Mono></span>
        </div>
        <div style={{ background: brand.t.code, borderRadius: 16, padding: "22px 26px", marginTop: 26, border: `1px solid ${ink(0.08)}` }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 600, fontSize: 40, color: c.text }}>
            <span style={{ color: c.alt }}>int</span> mid = <span style={{ color: Math.min(1, b) > 0.5 ? c.red : c.text }}>(low + high)</span> / 2;
          </span>
        </div>
      </div>
    </>
  );
};

/* ----------------------------------------------------------------------- 08 bug */
const LOW = 1_500_000_000, HIGH = 1_600_000_000, INT_MAX = 2_147_483_647;
export const Bug: React.FC = () => {
  const f = useCurrentFrame();
  const at = atOf("bug");
  const tLow = at("low"), tHigh = at("high");
  const tSum = at("sum"), t21 = at("21"), tNeg = at("negative");
  // sum starts at the real low value and climbs past INT_MAX as "2.1 arab" is spoken
  const g0 = tSum - 4, gDur = Math.max(12, Math.round((t21 + 6 - g0) / 0.4));
  const grow = prog(f, g0, gDur, (t) => t);
  const sum = lerp(LOW, LOW + HIGH, grow);
  const neg = f >= tNeg - 3;
  const shown = neg ? -1_194_967_296 : sum;
  const negP = pop(f, tNeg - 3, 220, 11);
  const maxW = 900, scale = maxW / (LOW + HIGH);
  return (
    <>
      <Headline kicker="08 / THE BUG" title="low +" accent="high" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 260, ...card(0.15), padding: "26px 34px", boxSizing: "border-box", opacity: pop(f, 0, 200, 14), display: "flex", flexDirection: "column", justifyContent: "space-around" }}>
        {[{ k: "low", v: LOW, t: tLow }, { k: "high", v: HIGH, t: tHigh }].map((r) => (
          <div key={r.k} style={{ display: "flex", alignItems: "baseline", gap: 22, opacity: Math.max(0.35, prog(f, r.t - 6, 8)) }}>
            <span style={{ width: 120, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 38, color: c.alt }}>{r.k}</span>
            <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 52, color: c.text }}>{fmt(r.v)}</span>
          </div>
        ))}
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 740, height: 500, ...card(0.15 + negP * 0.4, neg ? c.red : c.accent), padding: "28px 34px", boxSizing: "border-box", opacity: pop(f, 4, 200, 14) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={24} color={c.text} weight={700} spacing={3}>low + high</Mono>
          <Badge text="INT · 32 BIT" col={c.alt} size={20} />
        </div>
        <div style={{ position: "relative", height: 120, marginTop: 40 }}>
          <div style={{ position: "absolute", left: 0, right: 0, top: 40, height: 60, borderRadius: 12, background: ink(0.06) }} />
          <div style={{ position: "absolute", left: 0, top: 40, height: 60, width: Math.max(0, sum * scale), borderRadius: 12, background: alpha(sum > INT_MAX ? c.red : c.accent, 0.4), border: `2px solid ${sum > INT_MAX ? c.red : c.accent}` }} />
          <div style={{ position: "absolute", left: INT_MAX * scale - 2, top: 0, width: 4, height: 120, background: c.amber, opacity: Math.max(0.4, prog(f, t21 - 6, 8)) }} />
          <div style={{ position: "absolute", left: INT_MAX * scale - 400, top: -12, width: 390, whiteSpace: "nowrap", textAlign: "right", opacity: Math.max(0.4, prog(f, t21 - 6, 8)) }}><Mono size={20} color={c.amber} weight={700} spacing={2}>LIMIT 2,147,483,647</Mono></div>
        </div>
        <div style={{ marginTop: 40, display: "flex", alignItems: "center", gap: 20 }}>
          {neg ? (
            <span style={{ ...plate(c.red), transform: `scale(${lerp(0.9, 1, clamp(negP))})` }}><span style={{ ...big(76, c.red) }}>{fmt(shown)}</span></span>
          ) : (
            <span style={{ ...big(76, sum > INT_MAX ? c.amber : c.text) }}>{fmt(shown)}</span>
          )}
        </div>
        <div style={{ marginTop: 26, opacity: negP > 0 ? Math.min(1, negP) : 0 }}><Mono size={24} color={c.muted} weight={700} spacing={2}>mid = −597,483,648 → crash</Mono></div>
      </div>
    </>
  );
};

/* ----------------------------------------------------------------------- 09 fix */
export const Fix: React.FC = () => {
  const f = useCurrentFrame();
  const at = atOf("fix");
  const tRight = at("low");
  const tHalf = at("aadha");
  const tSafe = at("jata");
  const r = pop(f, Math.min(tRight - 6, 12), 190, 13);
  const s = pop(f, Math.min(tSafe - 6, tHalf + 20), 190, 13);
  return (
    <>
      <Headline kicker="09 / THE FIX" title="Ek line ka" accent="fix" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 190, ...card(0.1, c.red), padding: "24px 34px", boxSizing: "border-box", opacity: lerp(1, 0.55, prog(f, tRight, 12)) }}>
        <Mono size={22} color={c.red} weight={700} spacing={3}>PEHLE · OVERFLOW</Mono>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 600, fontSize: 44, color: c.text, marginTop: 22, textDecoration: "line-through", textDecorationColor: c.red }}>(low + high) / 2</div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 670, height: 250, ...card(0.2 + clamp(r) * 0.45), padding: "26px 34px", boxSizing: "border-box", opacity: Math.max(0.2, Math.min(1, r)), transform: `scale(${lerp(0.95, 1, clamp(r))})` }}>
        <Mono size={22} color={c.accent} weight={700} spacing={3}>AB · SAFE</Mono>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 50, color: c.text, marginTop: 26 }}>
          low + <span style={{ color: c.accent }}>(high − low) / 2</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 960, height: 280, ...card(clamp(s) * 0.4), padding: "26px 34px", boxSizing: "border-box", opacity: Math.max(0.5, Math.min(1, s)) }}>
        <Mono size={22} color={c.muted} weight={700} spacing={3}>SAME low · high</Mono>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: c.text, marginTop: 22 }}>1,500,000,000 + 50,000,000</div>
        <div style={{ ...big(64, c.accent), marginTop: 20 }}>= 1,550,000,000 ✓</div>
      </div>
    </>
  );
};

/* ---------------------------------------------------------------------- 10 real */
const TERM: { t: string; col: "p" | "o" | "a" }[] = [
  { t: "$ git bisect start", col: "p" },
  { t: "$ git bisect bad", col: "p" },
  { t: "$ git bisect good v1.0", col: "p" },
  { t: "Bisecting: 499 revisions left to test", col: "o" },
  { t: "after this (roughly 9 steps)", col: "o" },
];
export const Real: React.FC = () => {
  const f = useCurrentFrame();
  const at = atOf("real");
  const tBisect = at("bisect");
  const t1000 = at("1000");
  const t10 = at("10");
  const lineAt = (i: number) => Math.min(4, tBisect - 8) + i * Math.max(4, Math.round((t1000 - tBisect + 4) / 4));
  const ten = pop(f, t10 - 4, 200, 12);
  return (
    <>
      <Headline kicker="10 / REAL LIFE" title="git" accent="bisect" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 430, ...card(0.15), padding: "26px 30px", boxSizing: "border-box", opacity: pop(f, 0, 200, 14) }}>
        <div style={{ display: "flex", gap: 10, marginBottom: 22 }}>
          {[c.red, c.amber, c.accent].map((col, i) => <div key={i} style={{ width: 16, height: 16, borderRadius: 16, background: alpha(col, 0.8) }} />)}
        </div>
        <div style={{ background: brand.t.code, borderRadius: 16, padding: "20px 22px", border: `1px solid ${ink(0.08)}` }}>
          {TERM.map((ln, i) => (
            <div key={i} style={{ fontFamily: brand.font.mono, fontWeight: 600, fontSize: 29, lineHeight: 1.6, color: ln.col === "p" ? c.text : c.accent, opacity: prog(f, lineAt(i), 6) }}>{ln.t}</div>
          ))}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 910, height: 330, ...card(clamp(ten) * 0.5), display: "flex", alignItems: "center", justifyContent: "space-around", padding: "0 30px", boxSizing: "border-box", opacity: Math.max(0.6, prog(f, t1000 - 6, 10)) }}>
        <div style={{ textAlign: "center" }}>
          <div style={{ ...big(100, c.text) }}>1,000</div>
          <Mono size={22} color={c.muted} weight={700} spacing={3}>COMMITS</Mono>
        </div>
        <Mono size={60} color={c.muted} weight={700}>→</Mono>
        <div style={{ textAlign: "center", opacity: Math.max(0.45, Math.min(1, ten)) }}>
          <div style={{ ...big(130, c.accent), textShadow: `0 0 40px ${alpha(c.accent, 0.45)}` }}>~10</div>
          <Mono size={22} color={c.muted} weight={700} spacing={3}>TESTS</Mono>
        </div>
      </div>
    </>
  );
};

/* --------------------------------------------------------------------- 11 recap */
export const Recap: React.FC = () => {
  const at = atOf("recap");
  return (
    <RecapRows
      kicker="11 / RECAP"
      title="Chaar"
      accent="baatein"
      rows={[
        { at: Math.min(at("sorted"), 6), n: "1", t: "LIST SORTED", s: "warna trick kaam nahi karti", col: c.accent },
        { at: Math.min(at("beech") - 4, 12), n: "2", t: "BEECH SE SHURU", s: "low + (high − low) / 2", col: c.alt },
        { at: Math.min(at("aadha") - 6, 18), n: "3", t: "HAR STEP AADHA", s: "100 → 50 → 25 crore", col: c.amber },
        { at: Math.min(at("30") - 8, 24), n: "4", t: "30 STEPS", s: "1 arab names · 2^30", col: c.accent },
      ]}
    />
  );
};

/* ------------------------------------------------------------------------ 12 cta */
export const Cta: React.FC = () => {
  const at = atOf("cta");
  return <CtaScene kicker="12 / AAP KI BAARI" line1="1 lakh items," accent="kitne steps?" typedText="Mera guess: __ steps" tComment={at("comment")} tFollow={at("follow")} />;
};
