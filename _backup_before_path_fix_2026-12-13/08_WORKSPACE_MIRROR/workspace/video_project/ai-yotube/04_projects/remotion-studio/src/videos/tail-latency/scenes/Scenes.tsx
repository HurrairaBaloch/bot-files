import React from "react";
import { Sequence, useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { clamp, eInOut, fmt, lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { Badge, CtaScene, Headline, RecapRows } from "../../../shared/Kit";
import { StampSlam } from "../../../shared/styles";
import { sceneOf, wf } from "../timeline";

const c = brand.color;

/* deterministic pseudo-random */
const rnd = (seed: number) => {
  let s = (seed * 2654435761) >>> 0;
  s = (s * 1103515245 + 12345) >>> 0;
  return ((s >>> 8) & 0xffff) / 0xffff;
};
/* a fixed set of 63 "slow" cells out of 100 */
const ORDER = Array.from({ length: 100 }, (_, i) => i).sort((a, b) => rnd(a + 11) - rnd(b + 11));
const SLOW_RANK = new Map(ORDER.map((v, r) => [v, r]));

/** 10x10 grid of pages; `red` = how many of them are slow (0..63), animated in a stagger. */
const PageGrid: React.FC<{ w: number; red: number; at: number; f: number; label?: string }> = ({ w, red, at, f }) => {
  const gap = 10;
  const cell = (w - gap * 9) / 10;
  return (
    <div style={{ position: "relative", width: w, height: w }}>
      {Array.from({ length: 100 }, (_, i) => {
        const col = i % 10, row = Math.floor(i / 10);
        const p = prog(f, at + (col + row) * 0.6, 10);
        const r = SLOW_RANK.get(i)!;
        const isSlow = r < red;
        return (
          <div
            key={i}
            style={{
              position: "absolute", left: col * (cell + gap), top: row * (cell + gap), width: cell, height: cell, borderRadius: 10,
              background: isSlow ? alpha(c.red, 0.55) : alpha(c.accent, 0.16),
              border: `1.5px solid ${isSlow ? c.red : alpha(c.accent, 0.45)}`,
              opacity: p, transform: `scale(${lerp(0.7, 1, p)})`,
            }}
          />
        );
      })}
    </div>
  );
};

/* ---------------------------------------------------------------------- 01 hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("hook").startFrame;
  const t63 = wf("hook", "63%") - s0;
  const red = Math.round(63 * prog(f, t63 - 2, 30, eInOut));
  const big = pop(f, t63 - 4, 190, 11);
  return (
    <>
      <Headline kicker="01 / THE SLOW TAIL" title="Tail" accent="latency" p={1} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 330, ...card(0.25 + big * 0.4, c.red), padding: "26px 36px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={26} spacing={4} color={c.text} weight={700}>PAGES THAT FEEL SLOW</Mono>
          <Badge text="1 SEC+" col={c.red} size={22} />
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 30, marginTop: 14 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 170, color: c.red, letterSpacing: -6, lineHeight: 1, transform: `scale(${lerp(0.94, 1, big)})`, transformOrigin: "left center", textShadow: `0 0 50px ${alpha(c.red, 0.45)}` }}>
            63%
          </div>
          <div>
            <Mono size={26} color={c.muted} weight={700} spacing={3}>EVERY SERVER</Mono>
            <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 46, color: c.accent }}>99% fast</div>
          </div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 800, height: 470, ...card(0.15), boxSizing: "border-box", display: "flex", alignItems: "center", justifyContent: "center", gap: 40 }}>
        <PageGrid w={420} red={red} at={-30} f={f} />
        <div style={{ width: 300 }}>
          <Mono size={24} color={c.muted} weight={700} spacing={3}>100 PAGES</Mono>
          <div style={{ marginTop: 22, display: "flex", alignItems: "center", gap: 14 }}>
            <div style={{ width: 30, height: 30, borderRadius: 8, background: alpha(c.accent, 0.16), border: `1.5px solid ${c.accent}` }} />
            <Mono size={28} color={c.text} weight={700}>fast</Mono>
          </div>
          <div style={{ marginTop: 16, display: "flex", alignItems: "center", gap: 14 }}>
            <div style={{ width: 30, height: 30, borderRadius: 8, background: alpha(c.red, 0.55), border: `1.5px solid ${c.red}` }} />
            <Mono size={28} color={c.text} weight={700}>slow</Mono>
          </div>
        </div>
      </div>
    </>
  );
};

/* ---------------------------------------------------------------- 02 one server */
export const Server: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("server").startFrame;
  const tMs = wf("server", "10") - s0;
  const tHun = wf("server", "hundred") - s0;
  const tSec = wf("server", "second") - s0;
  const tP = wf("server", "p99") - s0;
  const spike = prog(f, tSec - 4, 14);
  const W = 900, H = 330;
  const bw = W / 100;
  return (
    <>
      <Headline kicker="02 / ONE SERVER" title="Fast, then" accent="not" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 470, ...card(0.2), padding: "26px 30px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={24} spacing={4} color={c.text} weight={700}>100 REQUESTS</Mono>
          <Mono size={24} spacing={2} color={c.muted}>response time</Mono>
        </div>
        <div style={{ position: "relative", width: W, height: H, marginTop: 30 }}>
          {Array.from({ length: 100 }, (_, i) => {
            const p = prog(f, 2 + i * 0.25, 10);
            const tall = i === 82;
            const base = 28 + rnd(i + 5) * 26;
            const h = tall ? lerp(base, H, spike) : base;
            return (
              <div key={i} style={{ position: "absolute", left: i * bw + 1, bottom: 0, width: bw - 2, height: h * p, borderRadius: 3, background: tall && spike > 0.1 ? c.red : alpha(c.accent, 0.75) }} />
            );
          })}
          <div style={{ position: "absolute", left: 0, right: 0, bottom: 70, borderTop: `2px dashed ${alpha(c.accent, 0.5)}`, opacity: prog(f, tMs - 2, 10) }} />
          <div style={{ position: "absolute", left: 6, bottom: 82, opacity: prog(f, tMs - 2, 10) }}>
            <Mono size={26} color={c.accent} weight={700}>~10 ms</Mono>
          </div>
          <div style={{ position: "absolute", left: 82 * bw - 260, top: 0, opacity: spike }}>
            <Mono size={26} color={c.red} weight={700}>1 in 100: 1 s</Mono>
          </div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 940, height: 230, display: "flex", gap: 24 }}>
        {[
          { at: tMs, k: "TYPICAL", v: "10 ms", col: c.accent },
          { at: tHun, k: "1 IN 100", v: "1,000 ms", col: c.red },
        ].map((b) => {
          const p = pop(f, b.at - 4, 180, 13);
          return (
            <div key={b.k} style={{ flex: 1, ...card(p * 0.4, b.col), padding: "26px 30px", boxSizing: "border-box", opacity: Math.max(prog(f, 2, 10) * 0.4, p), transform: `translateY(${(1 - Math.max(p, prog(f, 2, 10))) * 30}px)` }}>
              <Mono size={24} color={c.muted} weight={700} spacing={4}>{b.k}</Mono>
              <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 66, color: b.col, marginTop: 20, opacity: p }}>{b.v}</div>
            </div>
          );
        })}
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 1200, display: "flex", justifyContent: "center" }}>
        <Badge text="P99 = 1 SECOND" col={c.red} solid size={30} p={pop(f, tP - 2, 190, 12)} />
      </div>
    </>
  );
};

/* ------------------------------------------------------------------- 03 fan-out */
export const Fanout: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("fanout").startFrame;
  const tAsk = wf("fanout", "asks") - s0;
  const tWait = wf("fanout", "wait") - s0;
  const tSlow = wf("fanout", "slowest") - s0;
  const draw = prog(f, tAsk - 2, 22);
  const slowP = prog(f, tSlow - 4, 10);
  const gx = 90, gy = 660, cell = 72, gap = 20;
  const pageX = 540, pageY = 560;
  return (
    <>
      <Headline kicker="03 / FAN-OUT" title="One page," accent="100 servers" p={prog(f, 0, 12)} />
      <svg width={1080} height={1920} style={{ position: "absolute", left: 0, top: 0 }}>
        {Array.from({ length: 100 }, (_, i) => {
          const col = i % 10, row = Math.floor(i / 10);
          const x = gx + col * (cell + gap) + cell / 2;
          const y = gy + row * (cell * 0.55 + 10);
          const slow = i === 57;
          return (
            <line key={i} x1={pageX} y1={pageY} x2={lerp(pageX, x, draw)} y2={lerp(pageY, y, draw)} stroke={slow && slowP > 0 ? c.red : alpha(c.accent, 0.22)} strokeWidth={slow && slowP > 0 ? 4 : 1.5} />
          );
        })}
      </svg>
      <div style={{ position: "absolute", left: pageX - 150, top: pageY - 100, width: 300, height: 110, ...card(0.5), display: "flex", alignItems: "center", justifyContent: "center", gap: 16, opacity: prog(f, 2, 10) }}>
        <svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke={c.accent} strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><rect x="3" y="4" width="18" height="16" rx="2" /><path d="M3 9h18" /></svg>
        <Mono size={34} color={c.text} weight={700} spacing={3}>PAGE</Mono>
      </div>
      {Array.from({ length: 100 }, (_, i) => {
        const col = i % 10, row = Math.floor(i / 10);
        const p = prog(f, tAsk - 6 + (col + row) * 0.5, 10);
        const slow = i === 57;
        const sh = cell * 0.55;
        const done = prog(f, tWait - 4 + rnd(i) * 10, 6);
        return (
          <div
            key={i}
            style={{
              position: "absolute", left: gx + col * (cell + gap), top: gy + row * (sh + 10), width: cell, height: sh, borderRadius: 8,
              background: slow && slowP > 0 ? alpha(c.red, 0.6) : alpha(c.accent, 0.12 + (slow ? 0 : done * 0.3)),
              border: `1.5px solid ${slow && slowP > 0 ? c.red : alpha(c.accent, 0.5)}`, opacity: p,
              transform: `scale(${slow ? 1 + slowP * 0.25 : lerp(0.7, 1, p)})`, boxShadow: slow && slowP > 0 ? `0 0 30px ${alpha(c.red, 0.6)}` : "none",
            }}
          />
        );
      })}
      <div style={{ position: "absolute", left: 0, right: 0, top: 1190, display: "flex", justifyContent: "center" }}>
        <Badge text="PAGE WAITS FOR THE SLOWEST" col={c.red} solid size={30} p={pop(f, tSlow - 2, 190, 12)} />
      </div>
    </>
  );
};

/* ---------------------------------------------------------------------- 04 math */
export const MathScene: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("math").startFrame;
  const tFast = wf("math", "fast") - s0;
  const t37 = wf("math", "37%") - s0;
  const t63 = wf("math", "63%") - s0;
  const formula = prog(f, 4, 12);
  const res = pop(f, t37 - 4, 190, 12);
  const split = prog(f, t63 - 4, 22, eInOut);
  const red = Math.round(63 * prog(f, t63 - 2, 26, eInOut));
  return (
    <>
      <Headline kicker="04 / THE MATH" title="All 100" accent="fast?" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 250, ...card(0.2 + res * 0.3), padding: "26px 36px", boxSizing: "border-box", opacity: formula, transform: `scale(${lerp(0.95, 1, formula)})` }}>
        <Mono size={24} spacing={4} color={c.muted} weight={700}>ODDS ALL 100 ARE FAST</Mono>
        <div style={{ display: "flex", alignItems: "baseline", gap: 24, marginTop: 24 }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 84, color: c.text }}>
            0.99<sup style={{ fontSize: 46, color: c.accent }}>100</sup>
          </span>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 70, color: c.muted, opacity: prog(f, tFast, 10) }}>≈</span>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 104, color: c.accent, letterSpacing: -3, opacity: res, transform: `scale(${lerp(0.8, 1, res)})`, display: "inline-block" }}>37%</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 720, height: 96, borderRadius: 22, overflow: "hidden", display: "flex", border: `1.5px solid ${ink(0.14)}`, opacity: prog(f, t37 - 2, 10) }}>
        <div style={{ width: `${lerp(100, 37, split)}%`, background: alpha(c.accent, 0.3), display: "flex", alignItems: "center", paddingLeft: 24 }}>
          <Mono size={28} color={c.text} weight={700}>ALL FAST 37%</Mono>
        </div>
        <div style={{ flex: 1, background: alpha(c.red, 0.5), display: "flex", alignItems: "center", justifyContent: "flex-end", paddingRight: 24 }}>
          <Mono size={28} color={c.text} weight={700} style={{ opacity: split }}>1 SEC 63%</Mono>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 846, height: 420, ...card(0.1), display: "flex", alignItems: "center", justifyContent: "center", gap: 40 }}>
        <PageGrid w={360} red={red} at={-30} f={f + 30} />
        <div style={{ width: 380 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 120, color: c.red, letterSpacing: -4, lineHeight: 1, opacity: prog(f, t63 - 4, 10) }}>{red}%</div>
          <Mono size={26} color={c.muted} weight={700} spacing={3}>OF PAGES WAIT 1 S</Mono>
        </div>
      </div>
    </>
  );
};

/* ------------------------------------------------------------------- 05 rehook */
export const Rehook: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("rehook").startFrame;
  const tNo = wf("rehook", "no") - s0;
  const tG = wf("rehook", "google's") - s0;
  const tMore = wf("rehook", "more") - s0;
  const strike = prog(f, tNo - 2, 8);
  return (
    <>
      <Headline kicker="05 / THE FIX?" title="Faster" accent="servers?" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 460, ...card(strike * 0.5, c.red), padding: "30px 36px", boxSizing: "border-box", opacity: prog(f, 2, 10) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={26} color={c.text} weight={700} spacing={4}>THE OBVIOUS FIX</Mono>
          <Badge text="$$$" col={c.amber} size={22} />
        </div>
        <div style={{ display: "flex", gap: 22, marginTop: 34 }}>
          {[0, 1, 2, 3].map((i) => (
            <div key={i} style={{ flex: 1, height: 280, borderRadius: 18, background: alpha(c.accent, 0.1), border: `1.5px solid ${alpha(c.accent, 0.4)}`, display: "flex", flexDirection: "column", justifyContent: "space-evenly", padding: "0 18px", opacity: pop(f, 4 + i * 3, 180, 13) }}>
              {[0, 1, 2, 3].map((k) => <div key={k} style={{ height: 14, borderRadius: 7, background: alpha(c.accent, 0.45) }} />)}
            </div>
          ))}
        </div>
        <div style={{ position: "absolute", left: 20, right: 20, top: 250, height: 12, borderRadius: 6, background: c.red, transform: `scaleX(${strike}) rotate(-12deg)`, transformOrigin: "left center", boxShadow: `0 0 20px ${alpha(c.red, 0.6)}` }} />
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 905, textAlign: "center", opacity: prog(f, tNo - 2, 8) }}>
        <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 110, color: c.red, letterSpacing: -3 }}>NO.</span>
      </div>
      <Sequence from={Math.max(0, tMore - 10)} layout="none">
        <StampSlam text="SEND MORE REQUESTS" at={4} top={1085} rotate={-3} />
      </Sequence>
      <div style={{ position: "absolute", left: 0, right: 0, top: 1252, textAlign: "center", opacity: prog(f, tG - 2, 10) }}>
        <Mono size={26} color={c.muted} weight={700} spacing={3}>GOOGLE · "THE TAIL AT SCALE" · 2013</Mono>
      </div>
    </>
  );
};

/* -------------------------------------------------------------------- 06 hedge */
export const Hedge: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("hedge").startFrame;
  const tLate = wf("hedge", "late") - s0;
  const tCopy = wf("hedge", "copy") - s0;
  const tFirst = wf("hedge", "first") - s0;
  const L = 250, R = 960;
  const lane = (y: number, label: string, start: number, speed: number, cap: number, col: string, tag: string, tagCol: string, tagAt: number, dim: number) => {
    const w = clamp((f - start) * speed, 0, cap);
    return (
      <div style={{ position: "absolute", left: 60, right: 60, top: y, height: 180, ...card(0.15), opacity: prog(f, start - 6, 10) * lerp(1, 0.45, dim) }}>
        <div style={{ position: "absolute", left: 30, top: 30 }}><Mono size={26} color={c.text} weight={700} spacing={3}>{label}</Mono></div>
        <div style={{ position: "absolute", left: L - 60, top: 96, width: R - L, height: 34, borderRadius: 17, background: ink(0.06) }} />
        <div style={{ position: "absolute", left: L - 60, top: 96, width: (R - L) * w, height: 34, borderRadius: 17, background: col, boxShadow: `0 0 24px ${alpha(col, 0.5)}` }} />
        <div style={{ position: "absolute", right: 30, top: 24 }}><Badge text={tag} col={tagCol} size={22} p={pop(f, tagAt, 190, 12)} /></div>
      </div>
    );
  };
  return (
    <>
      <Headline kicker="06 / THE FIX" title="Hedged" accent="request" p={prog(f, 0, 12)} />
      {lane(440, "SERVER A", 4, 0.012, 0.92, f > tLate - 4 ? c.amber : c.accent, f > tFirst ? "CANCELLED" : "LATE", f > tFirst ? c.muted : c.amber, tLate - 4, prog(f, tFirst, 10))}
      {lane(650, "SERVER B (COPY)", tCopy - 2, 0.05, 1, c.accent, "FIRST ✓", c.accent, tFirst - 4, 0)}
      <div style={{ position: "absolute", left: 60, right: 60, top: 860, height: 400, ...card(0.2), padding: "28px 36px", boxSizing: "border-box", opacity: prog(f, 6, 12) }}>
        <Mono size={24} color={c.muted} weight={700} spacing={4}>THE RULE</Mono>
        {[
          { at: 6, t: "1. Send the request", col: c.text },
          { at: tLate - 4, t: "2. Late? Send a copy", col: c.amber },
          { at: tFirst - 4, t: "3. Use the first reply", col: c.accent },
        ].map((r) => (
          <div key={r.t} style={{ marginTop: 22, fontFamily: brand.font.sans, fontWeight: 800, fontSize: 54, letterSpacing: -1.5, color: r.col, opacity: prog(f, r.at, 10), transform: `translateX(${(1 - prog(f, r.at, 10)) * -40}px)` }}>{r.t}</div>
        ))}
      </div>
    </>
  );
};

/* -------------------------------------------------------------------- 07 proof */
export const Proof: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("proof").startFrame;
  const tBt = wf("proof", "bigtable") - s0;
  const tTen = wf("proof", "10") - s0;
  const t18 = wf("proof", "1800") - s0;
  const t74 = wf("proof", "74") - s0;
  const a = prog(f, t18 - 4, 24, eInOut);
  const b = prog(f, t74 - 4, 16, eInOut);
  return (
    <>
      <Headline kicker="07 / THE PROOF" title="Google" accent="Bigtable" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 170, ...card(0.2), padding: "24px 32px", boxSizing: "border-box", opacity: prog(f, tBt - 4, 10) }}>
        <Mono size={24} color={c.muted} weight={700} spacing={3}>READ 1,000 KEYS · 100 SERVERS</Mono>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 46, color: c.text, marginTop: 18 }}>
          hedge after <span style={{ color: c.accent, opacity: prog(f, tTen - 2, 8) }}>10 ms</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 640, height: 620, ...card(0.15 + b * 0.35), padding: "30px 36px", boxSizing: "border-box" }}>
        <Mono size={24} color={c.muted} weight={700} spacing={3}>SLOWEST READS (P99.9)</Mono>
        <div style={{ marginTop: 40 }}>
          <Mono size={28} color={c.text} weight={700}>NO HEDGE</Mono>
          <div style={{ marginTop: 12, height: 64, width: `${a * 100}%`, borderRadius: 16, background: alpha(c.red, 0.6), border: `2px solid ${c.red}` }} />
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 72, color: c.red, marginTop: 10 }}>{fmt(1800 * a)} ms</div>
        </div>
        <div style={{ marginTop: 40, opacity: prog(f, t74 - 6, 8) }}>
          <Mono size={28} color={c.text} weight={700}>HEDGED</Mono>
          <div style={{ marginTop: 12, height: 64, width: `${b * 4.1}%`, minWidth: 24, borderRadius: 16, background: c.accent, boxShadow: `0 0 26px ${alpha(c.accent, 0.6)}` }} />
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 72, color: c.accent, marginTop: 10 }}>{fmt(74 * b)} ms</div>
        </div>
      </div>
    </>
  );
};

/* --------------------------------------------------------------------- 08 cost */
export const Cost: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("cost").startFrame;
  const t2 = wf("cost", "2%") - s0;
  const p = pop(f, t2 - 4, 190, 11);
  const bar = prog(f, t2 - 2, 18, eInOut);
  return (
    <>
      <Headline kicker="08 / THE COST" title="Just" accent="+2%" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 420, ...card(0.2 + p * 0.4), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", opacity: prog(f, 2, 10) }}>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 230, color: c.accent, letterSpacing: -8, lineHeight: 1, transform: `scale(${lerp(0.9, 1, p)})`, textShadow: `0 0 60px ${alpha(c.accent, 0.45)}` }}>+2%</div>
        <Mono size={30} color={c.muted} weight={700} spacing={5}>MORE REQUESTS</Mono>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 890, height: 370, ...card(0.1), padding: "30px 36px", boxSizing: "border-box", opacity: prog(f, 6, 12) }}>
        <Mono size={24} color={c.muted} weight={700} spacing={3}>LOAD</Mono>
        <div style={{ marginTop: 16, height: 50, borderRadius: 14, background: ink(0.06), position: "relative", overflow: "hidden" }}>
          <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: "96%", background: alpha(c.accent, 0.35) }} />
          <div style={{ position: "absolute", left: "96%", top: 0, bottom: 0, width: `${bar * 2}%`, background: c.amber }} />
        </div>
        <Mono size={24} color={c.muted} weight={700} spacing={3} style={{ display: "block", marginTop: 40 }}>SLOWEST READS</Mono>
        <div style={{ display: "flex", alignItems: "baseline", gap: 24, marginTop: 10 }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 60, color: c.red, textDecoration: "line-through" }}>1,800 ms</span>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 60, color: c.muted }}>→</span>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 60, color: c.accent }}>74 ms</span>
        </div>
      </div>
    </>
  );
};

/* -------------------------------------------------------------------- 09 recap */
export const Recap: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("recap").startFrame;
  return (
    <>
      <RecapRows
        kicker="09 / RECAP"
        title="Three"
        accent="rules"
        rows={[
          { at: wf("recap", "fan-out") - s0, n: "1", t: "FAN-OUT MULTIPLIES THE TAIL", s: "100 servers → 63% slow pages", col: c.red },
          { at: wf("recap", "watch") - s0, n: "2", t: "WATCH P99, NOT THE AVERAGE", s: "the average hides the 1 in 100", col: c.amber },
          { at: wf("recap", "hedge") - s0, n: "3", t: "HEDGE THE SLOW ONES", s: "late? send a copy, take the first", col: c.accent },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1060, height: 200, ...card(0.1), display: "flex", alignItems: "center", justifyContent: "center", gap: 30, opacity: prog(f, 6, 12) }}>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 52, color: c.text }}>
          1 − 0.99<sup style={{ fontSize: 30, color: c.accent }}>100</sup> ≈ <span style={{ color: c.red }}>63%</span>
        </span>
      </div>
    </>
  );
};

export const Cta: React.FC = () => {
  const s0 = sceneOf("cta").startFrame;
  return <CtaScene kicker="10 / YOUR TURN" line1="Where would" accent="you hedge?" typedText="Our search API" tComment={wf("cta", "comment") - s0} tFollow={wf("cta", "follow") - s0} />;
};
