import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { clamp, eInOut, fmt, lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { Badge, CtaScene, Headline, RealCards, RecapRows } from "../../../shared/Kit";
import { sceneOf, wf } from "../timeline";

const c = brand.color;

/* deterministic pseudo-random */
const rnd = (seed: number) => {
  let s = (seed * 2654435761) >>> 0;
  s = (s * 1103515245 + 12345) >>> 0;
  return ((s >>> 8) & 0xffff) / 0xffff;
};
/* register value (max leading zeros) for bucket i */
const reg = (i: number, salt = 0) => 1 + Math.floor(Math.pow(rnd(i * 7 + 3 + salt * 131), 2.2) * 12);

/** Grid of buckets (registers) with small value bars. */
const RegisterGrid: React.FC<{ cols: number; rows: number; w: number; h: number; f: number; at: number; showNum?: (i: number) => number; glow?: number; salt?: number }> = ({ cols, rows, w, h, f, at, showNum, glow = 0, salt = 0 }) => {
  const gap = 8;
  const cw = (w - gap * (cols - 1)) / cols;
  const ch = (h - gap * (rows - 1)) / rows;
  return (
    <div style={{ position: "relative", width: w, height: h }}>
      {Array.from({ length: cols * rows }, (_, i) => {
        const col = i % cols, row = Math.floor(i / cols);
        const p = prog(f, at + (col + row) * 0.7, 10);
        const v = reg(i, salt);
        const fill = (v / 13) * prog(f, at + 6 + (col + row) * 0.7, 14);
        const num = showNum ? showNum(i) : 0;
        return (
          <div key={i} style={{ position: "absolute", left: col * (cw + gap), top: row * (ch + gap), width: cw, height: ch, borderRadius: 8, background: alpha(c.accent, 0.06), border: `1.5px solid ${alpha(c.accent, 0.22 + glow * 0.3)}`, opacity: p, overflow: "hidden" }}>
            <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: `${fill * 100}%`, background: alpha(c.accent, 0.35 + glow * 0.25) }} />
            {num > 0 && (
              <div style={{ position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: Math.min(30, ch * 0.5), color: c.text, opacity: num }}>{v}</div>
            )}
          </div>
        );
      })}
    </div>
  );
};

/* ---------------------------------------------------------------------- 01 hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("hook").startFrame;
  const tKb = wf("hook", "12") - s0;
  const tBil = wf("hook", "billion") - s0;
  const count = Math.round(lerp(1e6, 1e9, Math.pow(prog(f, 0, Math.max(12, tBil + 10), eInOut), 1.6)));
  const kb = pop(f, tKb - 4, 190, 11);
  return (
    <>
      <Headline kicker="01 / ONE TINY COUNTER" title="HyperLogLog" accent="in 12 KB" p={1} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 300, ...card(0.3), padding: "28px 36px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={26} spacing={4} color={c.text} weight={700}>UNIQUE USERS</Mono>
          <Badge text="COUNTED" size={22} />
        </div>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 104, color: c.accent, letterSpacing: -2, marginTop: 34, textShadow: `0 0 40px ${alpha(c.accent, 0.4)}` }}>{fmt(count)}</div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 780, height: 490, ...card(0.15 + kb * 0.5), padding: 30, boxSizing: "border-box", overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 30, top: 30, opacity: 0.55 }}>
          <RegisterGrid cols={14} rows={7} w={900} h={430} f={f + 20} at={0} />
        </div>
        <div style={{ position: "absolute", inset: 0, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center" }}>
          <div style={{ background: alpha(c.bg, 0.82), borderRadius: 32, padding: "18px 54px 26px", textAlign: "center", border: `2px solid ${alpha(c.accent, lerp(0.3, 1, kb))}`, transform: `scale(${lerp(0.9, 1, kb)})` }}>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 190, color: c.text, letterSpacing: -6, lineHeight: 1 }}>
              12<span style={{ color: c.accent, fontSize: 130, marginLeft: 14 }}>KB</span>
            </div>
            <Mono size={28} color={c.muted} weight={700} spacing={6}>TOTAL MEMORY</Mono>
          </div>
        </div>
      </div>
    </>
  );
};

/* ------------------------------------------------------------------- 02 problem */
const IDS = ["u_8f21c4", "u_02ab9e", "u_77d310", "u_c4e0f2", "u_19b7aa", "u_e3104d", "u_5a6c08"];
export const Problem: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("problem").startFrame;
  const tUni = wf("problem", "unique") - s0;
  const tId = wf("problem", "ID") - s0;
  const tBit = wf("problem", "64-bit") - s0;
  const tGb = wf("problem", "8") - s0;
  const tCnt = wf("problem", "counter") - s0;
  const bar = prog(f, tGb - 4, 26, eInOut);
  return (
    <>
      <Headline kicker="02 / THE EXACT WAY" title="Store every" accent="ID" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, width: 440, top: 440, height: 520, ...card(0.2), padding: "24px 28px", boxSizing: "border-box", overflow: "hidden" }}>
        <Mono size={24} spacing={4} color={c.text} weight={700}>SEEN USERS SET</Mono>
        {IDS.map((id, i) => {
          const p = pop(f, tUni - 6 + i * 4, 200, 14);
          return (
            <div key={id} style={{ marginTop: 14, padding: "10px 18px", borderRadius: 12, background: alpha(c.accent, 0.08), border: `1px solid ${alpha(c.accent, 0.25)}`, opacity: p, transform: `translateX(${(1 - p) * -40}px)` }}>
              <Mono size={30} color={c.accent} weight={700}>{id}</Mono>
            </div>
          );
        })}
      </div>
      <div style={{ position: "absolute", left: 530, right: 60, top: 440, height: 520, ...card(0.2), padding: "24px 28px", boxSizing: "border-box", display: "flex", flexDirection: "column", justifyContent: "space-between" }}>
        <div style={{ opacity: prog(f, tId - 2, 10) }}>
          <Mono size={24} spacing={3}>EACH ID</Mono>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 64, color: c.text }}>8 bytes</div>
        </div>
        <div style={{ opacity: prog(f, tBit - 2, 10) }}>
          <Mono size={24} spacing={3}>× USERS</Mono>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 52, color: c.text }}>1,000,000,000</div>
        </div>
        <div style={{ opacity: prog(f, tGb - 4, 10) }}>
          <Mono size={24} spacing={3}>= MEMORY</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 96, color: c.red, letterSpacing: -2, lineHeight: 1 }}>8 GB</div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1000, height: 250, ...card(bar * 0.6, c.red), padding: "26px 32px", boxSizing: "border-box", opacity: prog(f, tBit - 6, 10) }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={26} color={c.text} weight={700} spacing={3}>RAM FOR ONE COUNTER</Mono>
          <Mono size={26} color={c.red} weight={700}>{(bar * 8).toFixed(1)} GB</Mono>
        </div>
        <div style={{ marginTop: 26, height: 56, borderRadius: 16, background: ink(0.06), overflow: "hidden" }}>
          <div style={{ width: `${bar * 100}%`, height: "100%", background: `linear-gradient(90deg, ${alpha(c.red, 0.6)}, ${c.red})` }} />
        </div>
        <div style={{ marginTop: 22, display: "flex", justifyContent: "flex-end" }}>
          <Badge text="PER COUNTER, PER DAY" col={c.red} p={pop(f, tCnt - 4, 190, 12)} size={24} />
        </div>
      </div>
    </>
  );
};

/* --------------------------------------------------------------------- 03 coins */
export const Coins: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("coins").startFrame;
  const tFlip = wf("coins", "flip") - s0;
  const tHeads = wf("coins", "heads") - s0;
  const tRare = wf("coins", "rare") - s0;
  const tTh = wf("coins", "thousand") - s0;
  const tries = Math.round(lerp(1, 1024, prog(f, tRare, Math.max(12, tTh - tRare + 8))));
  return (
    <>
      <Headline kicker="03 / THE INTUITION" title="Flip" accent="coins" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 450, height: 420, ...card(0.2), padding: "30px 30px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={26} color={c.text} weight={700} spacing={4}>TEN IN A ROW</Mono>
          <Badge text="1 IN 1,024" col={c.amber} p={pop(f, tRare - 4, 190, 12)} size={24} />
        </div>
        <div style={{ display: "grid", gridTemplateColumns: "repeat(5, 1fr)", gap: 22, marginTop: 40, justifyItems: "center" }}>
          {Array.from({ length: 10 }, (_, i) => {
            const at = tFlip + 2 + i * Math.max(2, (tHeads + 6 - tFlip) / 10);
            const p = pop(f, at, 220, 12);
            const flip = prog(f, at, 8);
            return (
              <div key={i} style={{ width: 120, height: 120, borderRadius: 120, background: `radial-gradient(circle at 35% 30%, ${alpha(c.accent, 0.9)}, ${alpha(c.accent, 0.35)})`, border: `3px solid ${c.accent}`, display: "flex", alignItems: "center", justifyContent: "center", opacity: p, transform: `scaleX(${Math.abs(Math.cos((1 - flip) * Math.PI * 2))})`, boxShadow: `0 0 26px ${alpha(c.accent, 0.35)}` }}>
                <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 60, color: c.bg }}>H</span>
              </div>
            );
          })}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 910, height: 340, ...card(prog(f, tTh - 4, 10) * 0.7), padding: "30px 36px", boxSizing: "border-box", opacity: prog(f, tRare - 6, 10) }}>
        <Mono size={26} spacing={4}>TRIES UNTIL YOU SEE IT</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 150, color: c.accent, letterSpacing: -4, lineHeight: 1.1, marginTop: 20 }}>≈ {fmt(tries)}</div>
        <Mono size={26} color={c.muted}>rare pattern → many attempts</Mono>
      </div>
    </>
  );
};

/* --------------------------------------------------------------------- 04 zeros */
const BitRow: React.FC<{ bits: string; lead: number; p: number; size?: number }> = ({ bits, lead, p, size = 40 }) => (
  <div style={{ display: "flex", flexWrap: "wrap", gap: 6, opacity: p }}>
    {[...bits].map((b, i) => (
      <span key={i} style={{ width: size * 0.78, textAlign: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, color: i < lead ? c.accent : c.muted, background: i < lead ? alpha(c.accent, 0.14) : "transparent", borderRadius: 6, opacity: prog(p * 30, i * 0.6, 4) }}>{b}</span>
    ))}
  </div>
);
export const Zeros: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("zeros").startFrame;
  const tHash = wf("zeros", "hashes") - s0;
  const tLead = wf("zeros", "zeros") - s0;
  const tTw = wf("zeros", "twenty") - s0;
  const tMil = wf("zeros", "million") - s0;
  const a = prog(f, tHash - 4, 12);
  const b = prog(f, tTw - 4, 12);
  const big = pop(f, tMil - 4, 180, 12);
  return (
    <>
      <Headline kicker="04 / HASH IT" title="Count the" accent="zeros" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 330, ...card(prog(f, tLead, 10) * 0.5), padding: "24px 30px", boxSizing: "border-box", opacity: a }}>
        <div style={{ display: "flex", alignItems: "center", gap: 18 }}>
          <Badge text="user_42" col={c.text} size={26} />
          <Mono size={30} color={c.muted}>→ hash →</Mono>
          <Badge text="3 ZEROS" col={c.accent} p={pop(f, tLead - 2, 190, 12)} size={26} solid />
        </div>
        <div style={{ marginTop: 30 }}>
          <BitRow bits="000101101011001011010010" lead={3} p={prog(f, tHash, 14)} size={36} />
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 800, height: 260, ...card(b * 0.8), padding: "24px 30px", boxSizing: "border-box", opacity: lerp(0.45, 1, b) * prog(f, 6, 12) }}>
        <div style={{ display: "flex", alignItems: "center", gap: 18 }}>
          <Badge text="user_9b1" col={c.text} size={26} />
          <Mono size={30} color={c.muted}>→ hash →</Mono>
          {b > 0 ? <Badge text="20 ZEROS" col={c.accent} size={26} solid p={b} /> : <Badge text="?" col={c.muted} size={26} />}
        </div>
        <div style={{ marginTop: 30 }}>
          {b > 0 ? <BitRow bits="000000000000000000001011" lead={20} p={prog(f, tTw - 2, 14)} size={36} /> : <Mono size={36} color={c.muted} weight={700} spacing={8}>? ? ? ? ? ? ? ? ? ? ? ?</Mono>}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1090, height: 170, display: "flex", gap: 20, opacity: prog(f, 10, 12) }}>
        {([["3 ZEROS", "≈ 8", tLead], ["10 ZEROS", "≈ 1K", tTw - 10], ["20 ZEROS", "≈ 1M", tMil - 4]] as [string, string, number][]).map(([k, v, at], i) => {
          const on = i === 2 ? big : prog(f, at, 10);
          return (
            <div key={k} style={{ flex: 1, ...card(on * (i === 2 ? 0.9 : 0.4)), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 6, transform: `scale(${i === 2 ? lerp(1, 1.06, big) : 1})` }}>
              <Mono size={24} spacing={3} color={on > 0.5 ? c.text : c.muted}>{k}</Mono>
              <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: on > 0.5 ? c.accent : c.muted }}>{v}</span>
            </div>
          );
        })}
      </div>
    </>
  );
};

/* ------------------------------------------------------------------- 05 buckets */
export const Buckets: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("buckets").startFrame;
  const tLucky = wf("buckets", "lucky") - s0;
  const tN = wf("buckets", "16,384") - s0;
  const tLong = wf("buckets", "longest") - s0;
  const tAvg = wf("buckets", "averages") - s0;
  const lucky = pop(f, tLucky - 4, 200, 12);
  const out = prog(f, tN - 8, 10);
  const avg = pop(f, tAvg - 4, 180, 12);
  return (
    <>
      <Headline kicker="05 / DON'T TRUST LUCK" title="16,384" accent="buckets" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 450, height: 300, ...card(0.8 * lucky * (1 - out), c.red), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 22, opacity: lucky * (1 - out) }}>
        <Badge text="ONE LUCKY HASH" col={c.red} size={30} solid />
        <Mono size={44} color={c.text} weight={700}>0000000000000000000000001…</Mono>
        <Mono size={30} color={c.red} weight={700}>“I've seen 16 million users!”</Mono>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, opacity: out }}>
        <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 16 }}>
          <Mono size={26} color={c.text} weight={700} spacing={4}>REGISTERS</Mono>
          <Badge text="KEEP LONGEST RUN" p={pop(f, tLong - 4, 190, 12)} size={22} />
        </div>
        <RegisterGrid cols={12} rows={6} w={960} h={430} f={f} at={tN - 4} showNum={() => prog(f, tLong - 2, 10)} glow={prog(f, tLong, 10)} />
        <div style={{ marginTop: 10, textAlign: "right" }}>
          <Mono size={22} color={c.muted}>showing 72 of 16,384</Mono>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1010, height: 250, ...card(avg * 0.8), display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 40px", boxSizing: "border-box", opacity: avg, transform: `translateY(${(1 - avg) * 40}px)` }}>
        <div>
          <Mono size={26} spacing={4}>AVERAGE ALL BUCKETS</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: c.text, marginTop: 10 }}>one stable estimate</div>
        </div>
        <svg width="90" height="90" viewBox="0 0 24 24" fill="none" stroke={c.accent} strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round"><path d="M20 6L9 17l-5-5" /></svg>
      </div>
    </>
  );
};

/* ---------------------------------------------------------------------- 06 size */
export const Size: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("size").startFrame;
  const t6 = wf("size", "6") - s0;
  const tKb = wf("size", "12") - s0;
  const tErr = wf("size", "0.81") - s0;
  const l1 = prog(f, t6 - 4, 10);
  const l2 = prog(f, t6 + 14, 10);
  const l3 = pop(f, tKb - 4, 190, 12);
  const err = pop(f, tErr - 4, 180, 12);
  const row = (p: number, a: string, b: string, col: string, size = 64): React.ReactNode => (
    <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", opacity: p, transform: `translateX(${(1 - p) * -40}px)` }}>
      <Mono size={28} spacing={3}>{a}</Mono>
      <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, color: col }}>{b}</span>
    </div>
  );
  return (
    <>
      <Headline kicker="06 / THE MATH" title="Just" accent="12 KB" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 480, ...card(l3 * 0.6), padding: "36px 40px", boxSizing: "border-box", display: "flex", flexDirection: "column", justifyContent: "space-around" }}>
        {row(prog(f, 0, 12), "BUCKETS", "16,384", c.text)}
        {row(l1, "× BITS EACH", "6 bits", c.text)}
        {row(l2, "= BITS", "98,304", c.muted, 54)}
        <div style={{ height: 2, background: ink(0.12), opacity: l3 }} />
        {row(l3, "= TOTAL", "12 KB", c.accent, 96)}
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 960, height: 300, display: "flex", gap: 30 }}>
        <div style={{ flex: 1, ...card(err * 0.7, c.amber), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 10, opacity: err, transform: `scale(${lerp(0.9, 1, err)})` }}>
          <Mono size={24} spacing={4}>STANDARD ERROR</Mono>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 104, color: c.amber, letterSpacing: -3 }}>0.81%</span>
        </div>
        <div style={{ flex: 1, ...card(0), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 10, opacity: prog(f, tKb + 4, 12) }}>
          <Mono size={24} spacing={4}>VS EXACT SET</Mono>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 104, color: c.red, letterSpacing: -3, textDecoration: "line-through" }}>8 GB</span>
        </div>
      </div>
    </>
  );
};

/* --------------------------------------------------------------------- 07 twist */
const MON = [3, 7, 2, 5, 9, 4, 6, 3];
const TUE = [5, 4, 6, 5, 2, 8, 6, 7];
export const Twist: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("twist").startFrame;
  const tMerge = wf("twist", "merge") - s0;
  const tMax = wf("twist", "max") - s0;
  const tMon = wf("twist", "Monday") - s0;
  const tTwice = wf("twist", "twice") - s0;
  const rowEl = (label: string, vals: number[], p: number, hi?: (i: number) => boolean, col = c.text, y = 0) => (
    <div style={{ position: "absolute", left: 60, right: 60, top: y, height: 170, ...card(0), padding: "18px 26px", boxSizing: "border-box", opacity: p, transform: `translateY(${(1 - p) * 30}px)` }}>
      <Mono size={24} color={c.text} weight={700} spacing={4}>{label}</Mono>
      <div style={{ display: "flex", gap: 10, marginTop: 14 }}>
        {vals.map((v, i) => {
          const h = hi?.(i) ?? false;
          return (
            <div key={i} style={{ flex: 1, height: 84, borderRadius: 12, display: "flex", alignItems: "center", justifyContent: "center", background: h ? alpha(c.accent, 0.2) : ink(0.05), border: `2px solid ${h ? c.accent : ink(0.12)}` }}>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 44, color: h ? c.accent : col }}>{v}</span>
            </div>
          );
        })}
      </div>
    </div>
  );
  const merged = MON.map((m, i) => Math.max(m, TUE[i]));
  const mp = prog(f, tMax - 2, 12);
  return (
    <>
      <Headline kicker="07 / THE TWIST" title="Merge by" accent="max" p={prog(f, 0, 12)} />
      {rowEl("MONDAY", MON, prog(f, 4, 10), (i) => mp > 0.5 && MON[i] >= TUE[i], c.text, 440)}
      {rowEl("TUESDAY", TUE, prog(f, 10, 10), (i) => mp > 0.5 && TUE[i] > MON[i], c.text, 630)}
      <div style={{ position: "absolute", left: 0, right: 0, top: 812, textAlign: "center", opacity: prog(f, tMerge - 2, 10) }}>
        <Mono size={30} color={c.accent} weight={700} spacing={4}>MAX OF EACH BUCKET ↓</Mono>
      </div>
      {rowEl("MON + TUE", merged, prog(f, tMon - 4, 12), () => true, c.accent, 870)}
      <div style={{ position: "absolute", left: 0, right: 0, top: 1080, display: "flex", justifyContent: "center", gap: 18 }}>
        <Badge text="NO DOUBLE COUNTING" solid p={pop(f, tTwice - 4, 190, 12)} size={30} />
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 1170, display: "flex", justifyContent: "center", opacity: prog(f, tTwice + 6, 12) }}>
        <Mono size={26} color={c.muted}>same user on both days = counted once</Mono>
      </div>
    </>
  );
};

/* ------------------------------------------------------------------------ outro */
export const Real: React.FC = () => {
  const s0 = sceneOf("real").startFrame;
  return (
    <RealCards
      kicker="08 / IN THE WILD"
      tagAt={wf("real", "views") - s0}
      items={[
        { at: wf("real", "redis") - s0, label: "REDIS", sub: "12 KB per key", tag: "PFCOUNT", code: [["> ", c.muted], ["PFADD ", c.accent], ["visitors user_42", c.text]] },
        { at: wf("real", "bigquery") - s0, label: "BIGQUERY", sub: "HLL++", tag: "SQL", code: [["APPROX_COUNT_DISTINCT", c.accent], ["(user_id)", c.text]] },
        { at: wf("real", "reddit") - s0, label: "REDDIT", sub: "view counts", tag: "VIEWS", code: [["post.views ", c.text], ["≈ unique users", c.accent]] },
      ]}
    />
  );
};

export const Recap: React.FC = () => {
  const s0 = sceneOf("recap").startFrame;
  return (
    <RecapRows
      kicker="09 / RECAP"
      title="Four"
      accent="steps"
      rows={[
        { at: wf("recap", "hash") - s0, n: "1", t: "HASH EVERY USER", s: "same user, same hash", col: c.accent },
        { at: wf("recap", "zeros") - s0, n: "2", t: "COUNT THE ZEROS", s: "20 zeros ≈ a million", col: c.accent },
        { at: wf("recap", "buckets") - s0, n: "3", t: "SPLIT INTO BUCKETS", s: "16,384 × 6 bits = 12 KB", col: c.alt },
        { at: wf("recap", "merge") - s0, n: "4", t: "MERGE BY MAX", s: "union with no double count", col: c.amber },
      ]}
    />
  );
};

export const Cta: React.FC = () => {
  const s0 = sceneOf("cta").startFrame;
  return <CtaScene kicker="10 / YOUR TURN" line1="What would you" accent="count with it?" typedText="Daily active users" tComment={wf("cta", "comment") - s0} tFollow={wf("cta", "follow") - s0} />;
};
// keep imports used
export const _unused = clamp;
