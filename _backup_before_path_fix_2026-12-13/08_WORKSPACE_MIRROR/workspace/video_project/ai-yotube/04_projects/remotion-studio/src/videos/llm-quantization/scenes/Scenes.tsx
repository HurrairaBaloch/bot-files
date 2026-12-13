import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { clamp, eInOut, lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { Badge, CtaScene, Headline, RealCards, RecapRows } from "../../../shared/Kit";
import { sceneOf, wf } from "../timeline";

const c = brand.color;

const Chip: React.FC<{ size?: number; col?: string }> = ({ size = 70, col = c.accent }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={col} strokeWidth="1.6" strokeLinecap="round">
    <rect x="5" y="5" width="14" height="14" rx="2" /><rect x="9" y="9" width="6" height="6" rx="1" />
    <path d="M9 2v3M15 2v3M9 19v3M15 19v3M2 9h3M2 15h3M19 9h3M19 15h3" />
  </svg>
);

/* ---------------------------------------------------------------------- 01 hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("hook").startFrame;
  const tFour = wf("hook", "four") - s0;
  const shrink = prog(f, tFour - 8, 20, eInOut);
  const gb = Math.round(lerp(140, 40, shrink));
  const done = pop(f, tFour + 8, 190, 12);
  return (
    <>
      <Headline kicker="01 / AI ENGINEERING" title="LLM" accent="quantization" p={1} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 460, height: 560, ...card(0.3 + shrink * 0.5), padding: "30px 36px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", alignItems: "center", gap: 20 }}>
          <Chip size={64} />
          <div>
            <Mono size={26} color={c.text} weight={700} spacing={3}>70B MODEL WEIGHTS</Mono>
            <div style={{ marginTop: 6 }}><Mono size={22}>{shrink < 0.5 ? "FP16 · 16 BITS EACH" : "INT4 · 4 BITS EACH"}</Mono></div>
          </div>
        </div>
        <div style={{ display: "flex", alignItems: "baseline", gap: 18, marginTop: 34 }}>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 200, color: shrink > 0.5 ? c.accent : c.text, letterSpacing: -8, lineHeight: 1 }}>{gb}</span>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 80, color: c.muted }}>GB</span>
        </div>
        <div style={{ height: 40, borderRadius: 12, background: ink(0.07), marginTop: 36, overflow: "hidden" }}>
          <div style={{ width: `${(gb / 140) * 100}%`, height: "100%", background: shrink > 0.5 ? c.accent : c.amber, boxShadow: `0 0 30px ${alpha(shrink > 0.5 ? c.accent : c.amber, 0.5)}` }} />
        </div>
        <div style={{ display: "flex", justifyContent: "space-between", marginTop: 14 }}>
          <Mono size={22}>0</Mono>
          <Mono size={22}>140 GB</Mono>
        </div>
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 1080, display: "flex", justifyContent: "center", gap: 18 }}>
        <Badge text="140 GB → ~40 GB" col={c.accent} solid p={done} size={34} />
      </div>
    </>
  );
};

/* ---------------------------------------------------------------------- 02 size */
const WEIGHTS = ["0.021", "-1.37", "0.84", "-0.06", "1.12", "-0.62", "0.33", "-2.01", "0.57", "0.09", "-0.88", "1.64"];
export const Size: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("size").startFrame;
  const tNum = wf("size", "number") - s0;
  const t16 = wf("size", "16bit") - s0;
  const tBytes = wf("size", "bytes") - s0;
  const t140 = wf("size", "140") - s0;
  const tH = wf("size", "h100") - s0;
  const t80 = wf("size", "80") - s0;
  const bytes = prog(f, tBytes - 4, 10);
  const total = pop(f, t140 - 4, 190, 12);
  const gpu = pop(f, tH - 6, 180, 13);
  const over = prog(f, t80 - 2, 16, eInOut);
  const shake = over > 0 && over < 1 ? Math.sin(f * 1.7) * 5 : 0;
  return (
    <>
      <Headline kicker="02 / THE SIZE" title="2 bytes" accent="per weight" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 450, display: "grid", gridTemplateColumns: "repeat(4, 1fr)", gap: 14 }}>
        {WEIGHTS.map((w, i) => {
          const p = pop(f, 2 + i * 2, 190, 13);
          const lit = f >= t16 + i;
          return (
            <div key={i} style={{ height: 110, ...card(lit ? 0.25 : 0), borderRadius: 16, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", opacity: p, transform: `scale(${lerp(0.7, 1, p)})` }}>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, color: f >= tNum ? c.text : c.muted }}>{w}</span>
              <Mono size={20} color={c.accent} weight={700} style={{ opacity: bytes, marginTop: 4 }}>2 BYTES</Mono>
            </div>
          );
        })}
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 860, ...card(total * 0.5, c.amber), padding: "20px 30px", opacity: total, transform: `scale(${lerp(0.9, 1, total)})`, display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <Mono size={28} color={c.text} weight={700}>70 BILLION × 2 BYTES</Mono>
        <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: c.amber }}>= 140 GB</span>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1010, ...card(over * 0.8, c.red), padding: "22px 30px", opacity: gpu, transform: `translate(${shake}px, ${(1 - gpu) * 40}px)` }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 14 }}>
          <div style={{ display: "flex", alignItems: "center", gap: 14 }}><Chip size={44} col={c.text} /><Mono size={26} color={c.text} weight={700}>1× H100 · 80 GB</Mono></div>
          <Badge text="DOESN'T FIT" col={c.red} solid p={over} size={24} />
        </div>
        <div style={{ position: "relative", height: 30, borderRadius: 10, background: ink(0.07) }}>
          <div style={{ position: "absolute", left: 0, top: 0, height: "100%", width: `${lerp(0, 57, prog(f, tH, 12))}%`, background: c.accent, borderRadius: 10 }} />
          <div style={{ position: "absolute", left: "57%", top: 0, height: "100%", width: `${43 * over}%`, background: c.red, borderRadius: "0 10px 10px 0" }} />
          <div style={{ position: "absolute", left: "57%", top: -8, width: 4, height: 46, background: c.text }} />
        </div>
      </div>
    </>
  );
};

/* ---------------------------------------------------------------------- 03 bits */
const BarRow: React.FC<{ y: number; label: string; gb: number; col: string; p: number; tag: string }> = ({ y, label, gb, col, p, tag }) => (
  <div style={{ position: "absolute", left: 60, right: 60, top: y, opacity: clamp(p * 3) }}>
    <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", marginBottom: 12 }}>
      <Mono size={30} color={c.text} weight={700} spacing={3}>{label}</Mono>
      <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 50, color: col }}>{tag}</span>
    </div>
    <div style={{ height: 62, borderRadius: 14, background: ink(0.06), overflow: "hidden" }}>
      <div style={{ width: `${(gb / 140) * 100 * p}%`, height: "100%", background: alpha(col, 0.85), borderRadius: 14, boxShadow: `0 0 26px ${alpha(col, 0.45)}` }} />
    </div>
  </div>
);
export const Bits: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("bits").startFrame;
  const tFew = wf("bits", "fewer") - s0;
  const t8 = wf("bits", "8bit") - s0;
  const t4 = wf("bits", "4bit") - s0;
  const t40 = wf("bits", "40") - s0;
  const tSc = wf("bits", "scales") - s0;
  const line = prog(f, tFew, 12);
  const LX = 60 + 960 * (80 / 140);
  return (
    <>
      <Headline kicker="03 / FEWER BITS" title="Same model," accent="smaller" p={prog(f, 0, 12)} />
      <BarRow y={470} label="FP16" gb={140} col={c.red} p={prog(f, 4, 16)} tag="140 GB" />
      <BarRow y={660} label="INT8" gb={70} col={c.accent} p={prog(f, t8 - 4, 16)} tag="70 GB" />
      <BarRow y={850} label="INT4" gb={40} col={c.accent} p={prog(f, t4 - 4, 16)} tag={f >= t40 - 2 ? "~40 GB" : "…"} />
      <div style={{ position: "absolute", left: LX - 2, top: 450, width: 4, height: 560, background: `repeating-linear-gradient(180deg, ${c.text} 0 12px, transparent 12px 22px)`, opacity: line * 0.8 }} />
      <div style={{ position: "absolute", left: LX - 200, width: 400, top: 1030, textAlign: "center", whiteSpace: "nowrap", opacity: line }}><Mono size={24} color={c.text} weight={700}>H100 LIMIT · 80 GB</Mono></div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 1110, display: "flex", justifyContent: "center", gap: 16 }}>
        <Badge text="FITS ON ONE GPU" col={c.accent} solid p={pop(f, t8 + 14, 190, 12)} size={28} />
        <Badge text="+ SCALES" col={c.amber} p={pop(f, tSc - 2, 190, 12)} size={28} />
      </div>
    </>
  );
};

/* ------------------------------------------------------- number line (how / twist) */
const NL_X0 = 100, NL_X1 = 980, NL_Y = 760;
const NumberLine: React.FC<{
  range: number; vals: number[]; scale: number; ticksP: number; snapP: number; maxIdx: number; maxP: number;
  zeroCol?: string; colFor?: (v: number, q: number) => string;
}> = ({ range, vals, scale, ticksP, snapP, maxIdx, maxP, colFor }) => {
  const X = (v: number) => lerp(NL_X0, NL_X1, (v + range) / (2 * range));
  const ticks = Array.from({ length: 16 }, (_, k) => (k - 8) * scale).filter((v) => Math.abs(v) <= range);
  return (
    <>
      <div style={{ position: "absolute", left: NL_X0, width: NL_X1 - NL_X0, top: NL_Y, height: 4, background: ink(0.35), borderRadius: 2 }} />
      {ticks.map((v, k) => (
        <div key={k} style={{ position: "absolute", left: X(v) - 2, top: NL_Y - 40, width: 4, height: 84, background: alpha(c.accent, 0.75), opacity: clamp(ticksP * 16 - k), borderRadius: 2 }} />
      ))}
      <div style={{ position: "absolute", left: X(0) - 30, width: 60, top: NL_Y + 56, textAlign: "center" }}><Mono size={22}>0</Mono></div>
      {vals.map((v, i) => {
        const q = Math.max(-8, Math.min(7, Math.round(v / scale))) * scale;
        const x = lerp(X(v), X(q), snapP);
        const isMax = i === maxIdx;
        const col = colFor ? colFor(v, q) : isMax && maxP > 0 ? c.amber : c.text;
        const yOff = (i % 2 === 0 ? -1 : 1) * (i % 4 < 2 ? 80 : 125);
        return (
          <React.Fragment key={i}>
            <div style={{ position: "absolute", left: x - 1, top: Math.min(NL_Y, NL_Y + yOff), width: 2, height: Math.abs(yOff), background: alpha(col, 0.5) }} />
            <div style={{ position: "absolute", left: x - 18, top: NL_Y + yOff - 18, width: 36, height: 36, borderRadius: 36, background: col, boxShadow: `0 0 ${isMax ? 30 * maxP : 12}px ${alpha(col, 0.7)}`, transform: `scale(${isMax ? 1 + 0.3 * maxP : 1})` }} />
          </React.Fragment>
        );
      })}
    </>
  );
};

/** The 16 4-bit codes (-8..7) as a strip; `lit` maps code -> colour. */
const CodeStrip: React.FC<{ y: number; p: number; lit: (code: number) => string | undefined; label: string }> = ({ y, p, lit, label }) => (
  <div style={{ position: "absolute", left: 60, right: 60, top: y, opacity: p }}>
    <Mono size={22} spacing={4}>{label}</Mono>
    <div style={{ display: "flex", gap: 6, marginTop: 12 }}>
      {Array.from({ length: 16 }, (_, k) => {
        const code = k - 8;
        const col = lit(code);
        return (
          <div key={k} style={{ flex: 1, height: 74, borderRadius: 10, display: "flex", alignItems: "center", justifyContent: "center", background: col ? alpha(col, 0.22) : ink(0.05), border: `1.5px solid ${col ?? ink(0.12)}`, boxShadow: col ? `0 0 18px ${alpha(col, 0.45)}` : "none" }}>
            <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, color: col ?? c.muted }}>{code}</span>
          </div>
        );
      })}
    </div>
  </div>
);

const HOW_VALS = [-1.37, -0.62, 0.21, 0.81, -0.05, 1.12, 2.0, -1.84];
export const How: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("how").startFrame;
  const tGroup = wf("how", "group") - s0;
  const tBig = wf("how", "biggest") - s0;
  const tScale = wf("how", "scale") - s0;
  const tRound = wf("how", "round") - s0;
  const t16 = wf("how", "16") - s0;
  const grp = pop(f, tGroup - 4, 180, 13);
  const maxP = prog(f, tBig - 2, 10);
  const sc = pop(f, tScale - 4, 190, 12);
  const ticksP = prog(f, tRound - 6, 26);
  const snapP = prog(f, t16 + 4, 16, eInOut);
  return (
    <>
      <Headline kicker="04 / HOW IT WORKS" title="Scale, then" accent="round" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 470, ...card(grp * 0.3), padding: "18px 28px", opacity: grp, display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <Mono size={24} spacing={4}>ONE GROUP · 8 WEIGHTS</Mono>
        <Mono size={26} color={maxP > 0.5 ? c.amber : c.muted} weight={700}>MAX |w| = 2.0</Mono>
      </div>
      <div style={{ opacity: grp }}>
        <NumberLine range={2.45} vals={HOW_VALS} scale={2 / 7} ticksP={ticksP} snapP={snapP} maxIdx={6} maxP={maxP} />
      </div>
      <CodeStrip y={1145} p={ticksP} label="4-BIT CODES · 16 LEVELS" lit={(code) => (snapP > 0.5 && HOW_VALS.some((v) => Math.round(v / (2 / 7)) === code) ? (code === 3 ? c.accent : c.text) : undefined)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 935, ...card(sc * 0.5), padding: "22px 30px", opacity: sc, transform: `scale(${lerp(0.9, 1, sc)})` }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={26} color={c.text} weight={700}>scale = 2.0 / 7 = 0.286</Mono>
          <Badge text="16 LEVELS · 4 BITS" col={c.accent} solid p={pop(f, t16 - 2, 190, 12)} size={24} />
        </div>
        <div style={{ marginTop: 16, fontFamily: brand.font.mono, fontSize: 30, color: c.muted }}>
          0.81 → <span style={{ color: c.accent }}>3</span> × 0.286 = <span style={{ color: c.text, opacity: snapP }}>0.857</span>
        </div>
      </div>
    </>
  );
};

/* ---------------------------------------------------------------------- 05 cost */
const ErrCard: React.FC<{ y: number; bits: string; q: string; err: string; frac: number; col: string; p: number; tag: string; tagP: number }> = ({ y, bits, q, err, frac, col, p, tag, tagP }) => (
  <div style={{ position: "absolute", left: 60, right: 60, top: y, height: 300, ...card(tagP * 0.6, col), padding: "26px 34px", boxSizing: "border-box", opacity: p, transform: `translateX(${(1 - p) * 80}px)` }}>
    <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
      <Mono size={34} color={c.text} weight={700} spacing={3}>{bits}</Mono>
      <Badge text={tag} col={col} solid p={tagP} size={26} />
    </div>
    <div style={{ fontFamily: brand.font.mono, fontSize: 40, color: c.muted, marginTop: 18 }}>
      0.8137 → <span style={{ color: c.text }}>{q}</span>
    </div>
    <div style={{ display: "flex", alignItems: "center", gap: 20, marginTop: 22 }}>
      <Mono size={24}>ERROR</Mono>
      <div style={{ flex: 1, height: 22, borderRadius: 11, background: ink(0.07), overflow: "hidden" }}>
        <div style={{ width: `${frac * 100 * p}%`, height: "100%", background: col }} />
      </div>
      <Mono size={28} color={col} weight={700}>{err}</Mono>
    </div>
  </div>
);
export const Cost: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("cost").startFrame;
  const t8 = wf("cost", "8bit") - s0;
  const tMoves = wf("cost", "moves") - s0;
  const t4 = wf("cost", "4bit") - s0;
  const tDrop = wf("cost", "drop") - s0;
  return (
    <>
      <Headline kicker="05 / THE COST" title="A little" accent="precision" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 470, ...card(0.3), padding: "22px 34px", display: "flex", justifyContent: "space-between", alignItems: "center", opacity: pop(f, 2, 170, 13) }}>
        <Mono size={26} spacing={4}>ORIGINAL WEIGHT · FP16</Mono>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 56, color: c.text }}>0.8137</span>
      </div>
      <ErrCard y={610} bits="8-BIT" q="0.8189" err="0.005" frac={0.06} col={c.accent} p={pop(f, t8 - 4, 170, 13)} tag="BARELY MOVES" tagP={pop(f, tMoves - 2, 190, 12)} />
      <ErrCard y={935} bits="4-BIT" q="0.8571" err="0.043" frac={0.5} col={c.amber} p={pop(f, t4 - 4, 170, 13)} tag="SMALL DROP" tagP={pop(f, tDrop - 2, 190, 12)} />
    </>
  );
};

/* ---------------------------------------------------------------------- 06 twist */
const TW_VALS = [-1.37, -0.62, 0.21, 0.81, -0.05, 1.12, 40, -1.84];
export const Twist: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("twist").startFrame;
  const tOut = wf("twist", "outlier") - s0;
  const tStr = wf("twist", "stretches") - s0;
  const tZero = wf("twist", "zero") - s0;
  const outP = pop(f, tOut - 4, 200, 11);
  const stretch = prog(f, tStr - 2, 18, eInOut);
  const snapP = prog(f, tZero - 10, 12, eInOut);
  const range = lerp(2.45, 44, stretch);
  const scale = lerp(2 / 7, 40 / 7, stretch);
  const vals = TW_VALS.map((v, i) => (i === 6 ? lerp(2.0, 40, outP) : v));
  const flash = f >= tZero ? Math.max(0, 1 - (f - tZero) / 14) : 0;
  return (
    <>
      <Headline kicker="06 / THE TWIST" title="One huge" accent="outlier" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 470, ...card(0.2), padding: "18px 28px", display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <Mono size={24} spacing={4}>SAME GROUP</Mono>
        <Mono size={26} color={outP > 0.5 ? c.red : c.muted} weight={700}>MAX |w| = {outP > 0.5 ? "40.0" : "2.0"}</Mono>
      </div>
      <NumberLine range={range} vals={vals} scale={scale} ticksP={1} snapP={snapP} maxIdx={6} maxP={outP}
        colFor={(v, q) => (v > 10 ? c.red : snapP > 0.5 && q === 0 ? c.red : c.text)} />
      <CodeStrip y={1145} p={1} label="4-BIT CODES USED" lit={(code) => (code === 7 && outP > 0.5 ? c.red : code === 0 && snapP > 0.5 ? c.red : undefined)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 935, ...card(snapP * 0.8, c.red), padding: "22px 30px" }}>
        <Mono size={26} color={c.text} weight={700}>scale = 40 / 7 = {stretch > 0.5 ? "5.71" : "0.286"}</Mono>
        <div style={{ marginTop: 16, fontFamily: brand.font.mono, fontSize: 30, color: c.muted }}>
          -1.84 … 1.12 → <span style={{ color: c.red, opacity: snapP }}>all 0</span>
        </div>
      </div>
      <div style={{ position: "absolute", right: 90, top: 957 }}>
        <Badge text="7 OF 8 → 0" col={c.red} solid p={pop(f, tZero, 200, 12)} size={28} />
      </div>
      {flash > 0 && <AbsoluteFill style={{ background: alpha(c.red, 0.14 * flash) }} />}
    </>
  );
};

/* ------------------------------------------------------------------------ 07 fix */
const GROUPS = [
  { w: [0.4, -0.8, 0.3, 0.9, -0.5, 0.2], sc: "0.13" },
  { w: [-0.3, 0.7, -0.9, 0.1, 0.6, -0.4], sc: "0.13" },
  { w: [0.2, 0.3, 1.0, -0.2, 0.1, -0.3], sc: "5.71", out: 2 },
  { w: [0.5, -0.6, 0.4, -0.2, 0.8, 0.3], sc: "0.11" },
];
export const Fix: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("fix").startFrame;
  const tGroup = wf("fix", "group") - s0;
  const tOwn = wf("fix", "own") - s0;
  const t32 = wf("fix", "32") - s0;
  const tOut = wf("fix", "outlier") - s0;
  const tOwn2 = wf("fix", "own", 1) - s0;
  return (
    <>
      <Headline kicker="07 / THE FIX" title="A scale per" accent="group" p={prog(f, 0, 12)} />
      {GROUPS.map((g, i) => {
        const p = pop(f, tGroup - 4 + i * 3, 180, 13);
        const scP = pop(f, tOwn + i * 3, 190, 12);
        const bad = g.out !== undefined && f >= tOut - 2;
        const col = bad ? c.amber : c.accent;
        const x = 60 + (i % 2) * 490, y = 470 + Math.floor(i / 2) * 345;
        return (
          <div key={i} style={{ position: "absolute", left: x, top: y, width: 470, height: 320, ...card(bad ? 0.8 : scP * 0.3, col), padding: "20px 26px", boxSizing: "border-box", opacity: p, transform: `scale(${lerp(0.85, 1, p)})` }}>
            <div style={{ display: "flex", justifyContent: "space-between" }}>
              <Mono size={24} color={c.text} weight={700}>GROUP {i + 1}</Mono>
              <Mono size={24} color={col} weight={700} style={{ opacity: scP }}>scale {g.sc}</Mono>
            </div>
            <div style={{ display: "flex", alignItems: "center", gap: 14, height: 170, marginTop: 14, position: "relative" }}>
              <div style={{ position: "absolute", left: 0, right: 0, top: 85, height: 2, background: ink(0.2) }} />
              {g.w.map((v, k) => {
                const h = Math.abs(v) * 80;
                const isOut = g.out === k;
                return <div key={k} style={{ flex: 1, height: 170, position: "relative" }}>
                  <div style={{ position: "absolute", left: 4, right: 4, top: v > 0 ? 85 - h : 87, height: h, borderRadius: 6, background: isOut ? c.red : alpha(col, 0.75) }} />
                </div>;
              })}
            </div>
          </div>
        );
      })}
      <div style={{ position: "absolute", left: 0, right: 0, top: 1180, display: "flex", justifyContent: "center", gap: 16 }}>
        <Badge text="32–128 WEIGHTS / GROUP" col={c.accent} solid p={pop(f, t32 - 2, 190, 12)} size={26} />
        <Badge text="DAMAGE STAYS IN 1 GROUP" col={c.amber} p={pop(f, tOwn2 - 2, 190, 12)} size={26} />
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
      tagAt={wf("real", "squeeze") - s0}
      items={[
        { at: wf("real", "llamacpp") - s0, label: "LLAMA.CPP", sub: "GGUF files", tag: "Q4_K_M", code: [["model-70b.", c.muted], ["Q4_K_M", c.accent], [".gguf", c.muted]] },
        { at: wf("real", "gptq") - s0, label: "GPTQ", sub: "GPU models", tag: "4-BIT", code: [["GPTQConfig(", c.muted], ["bits=4", c.accent], [", group_size=128)", c.muted]] },
        { at: wf("real", "awq") - s0, label: "AWQ", sub: "GPU models", tag: "4-BIT", code: [["{", c.muted], ["\"w_bit\": 4", c.accent], [", \"q_group_size\": 128}", c.muted]] },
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
      accent="rules"
      rows={[
        { at: wf("recap", "bits") - s0, n: "1", t: "FEWER BITS PER WEIGHT", s: "16 → 8 → 4 bits", col: c.accent },
        { at: wf("recap", "scale") - s0, n: "2", t: "A SCALE PER GROUP", s: "every 32–128 weights", col: c.accent },
        { at: wf("recap", "round") - s0, n: "3", t: "ROUND TO NEAREST LEVEL", s: "16 levels at 4-bit", col: c.alt },
        { at: wf("recap", "watch") - s0, n: "4", t: "WATCH THE OUTLIERS", s: "one big value wrecks a scale", col: c.amber },
      ]}
    />
  );
};

export const Cta: React.FC = () => {
  const s0 = sceneOf("cta").startFrame;
  return <CtaScene kicker="10 / YOUR TURN" line1="Which model do" accent="you run locally?" typedText="Llama 3.1 8B" tComment={wf("cta", "comment") - s0} tFollow={wf("cta", "follow") - s0} />;
};
