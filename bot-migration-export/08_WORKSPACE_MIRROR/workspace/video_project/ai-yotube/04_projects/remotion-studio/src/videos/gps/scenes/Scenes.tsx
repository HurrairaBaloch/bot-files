import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { CtaScene, Headline } from "../../../shared/Kit";
import { InterviewSayThis, StampSlam } from "../../../shared/styles";
import { sceneOf, wf } from "../timeline";

const c = brand.color;

/* Facts (see meta.json sources):
   - GPS satellites orbit at ~20,200 km (gps.gov/space-segment, NIST, NASA).
   - Each satellite has several atomic clocks and broadcasts its time + position (NIST).
   - Receivers only listen; no data is sent up (Wikipedia: GPS).
   - Distance = travel time x speed of light; 20,200 km / 299,792 km/s = 0.067 s overhead, ~0.07 s typical.
   - At least 4 satellites: 3 position unknowns + the receiver clock error (Wikipedia: GPS).
   - Light travels 299.79 m in 1 microsecond (c = 299,792,458 m/s).
   - Smartphones: typically within a 4.9 m radius under open sky (gps.gov/gps-accuracy). */

/* ------------------------------------------------------------------ icons */
export const Svg: React.FC<{ d: string; col: string; size?: number; sw?: number }> = ({ d, col, size = 64, sw = 1.8 }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={col} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>
);
export const I = {
  sat: "M10 9.5h4v4h-4zM3 10h5v3H3zM16 10h5v3h-5zM8 11.5h2M14 11.5h2M12 13.5v3M9 20a3 3 0 0 1 6 0",
  phone: "M8 2h8a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H8a1 1 0 0 1-1-1V3a1 1 0 0 1 1-1zM11 18.5h2",
  pin: "M12 22s7-7 7-12a7 7 0 0 0-14 0c0 5 7 12 7 12zM12 12.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5z",
  clock: "M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20zM12 6v6l4 2",
  wave: "M4.5 9a10 10 0 0 1 15 0M7.5 12.5a6 6 0 0 1 9 0M12 16.5v.01",
  down: "M12 4v14M6 12l6 6 6-6",
  up: "M12 20V6M6 12l6-6 6 6",
  check: "M5 12l5 5L20 7",
  x: "M6 6l12 12M18 6L6 18",
  arrow: "M5 12h14M13 6l6 6-6 6",
  bolt: "M13 2L4 14h7l-1 8 9-12h-7z",
  sky: "M3 20h18M6 20a6 6 0 0 1 12 0",
};

/** Dark plate so red type always has contrast. */
const plate = (col: string): React.CSSProperties => ({ background: alpha("#000000", 0.72), border: `2px solid ${col}`, borderRadius: 14, padding: "8px 18px" });

const Chip: React.FC<{ text: string; col: string; p: number; solid?: boolean; size?: number }> = ({ text, col, p, solid, size = 26 }) => (
  <span
    style={{
      fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, letterSpacing: 1, whiteSpace: "nowrap",
      color: solid ? c.bg : col, background: solid ? col : alpha(col, 0.12),
      border: `2px solid ${col}`, borderRadius: 12, padding: "8px 14px", opacity: Math.min(1, p),
      transform: `scale(${lerp(0.8, 1, Math.min(1, p))})`, display: "inline-block",
    }}
  >
    {text}
  </span>
);
const RedTag: React.FC<{ text: string; p: number; size?: number }> = ({ text, p, size = 22 }) => (
  <span style={{ opacity: Math.min(1, p), transform: `scale(${lerp(0.85, 1, Math.min(1, p))})`, display: "inline-block", ...plate(c.red), padding: "6px 12px", fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, color: c.red, whiteSpace: "nowrap" }}>{text}</span>
);

const Code: React.FC<{ text: React.ReactNode; on?: number; col?: string; size?: number; w?: number | string; style?: React.CSSProperties }> = ({ text, on = 1, col, size = 34, w, style }) => (
  <div style={{ height: 70, minWidth: 0, width: w, borderRadius: 16, background: brand.t.code, border: `2px solid ${on > 0.5 ? col ?? c.accent : ink(0.15)}`, display: "flex", alignItems: "center", justifyContent: "center", padding: "0 14px", boxSizing: "border-box", fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, color: on > 0.5 ? c.text : ink(0.35), whiteSpace: "nowrap", ...style }}>
    {text}
  </div>
);

/** Tiny space diagram: an arc of Earth, satellites, beams that draw down to a pin. */
export const SkyMap: React.FC<{ w: number; h: number; sats: { x: number; y: number; on: number }[]; pin: { x: number; y: number }; beams: number[]; pinOn: number; f: number }> = ({ w, h, sats, pin, beams, pinOn, f }) => (
  <svg width={w} height={h} viewBox={`0 0 ${w} ${h}`} style={{ position: "absolute", left: 0, top: 0 }}>
    <ellipse cx={w / 2} cy={h + w * 0.9} rx={w * 1.05} ry={w * 1.05} fill={alpha(c.accent, 0.07)} stroke={alpha(c.accent, 0.5)} strokeWidth={3} />
    {sats.map((s, i) => {
      const b = beams[i] ?? 0;
      return (
        <g key={i}>
          <line x1={s.x} y1={s.y + 22} x2={s.x + (pin.x - s.x) * b} y2={s.y + 22 + (pin.y - 64 - s.y - 22) * b} stroke={c.accent} strokeWidth={4} strokeDasharray="12 10" strokeDashoffset={-f * 2} opacity={b > 0 ? 0.9 : 0} />
          <g transform={`translate(${s.x - 42} ${s.y - 42}) scale(3.5)`} opacity={lerp(0.3, 1, s.on)}>
            <path d={I.sat} fill="none" stroke={s.on > 0.5 ? c.accent : c.muted} strokeWidth={1.4} strokeLinecap="round" strokeLinejoin="round" />
          </g>
        </g>
      );
    })}
    <g transform={`translate(${pin.x - 36} ${pin.y - 66}) scale(3)`} opacity={lerp(0.4, 1, pinOn)}>
      <path d={I.pin} fill={pinOn > 0.5 ? alpha(c.accent, 0.25) : "none"} stroke={pinOn > 0.5 ? c.accent : c.muted} strokeWidth={1.6} strokeLinecap="round" strokeLinejoin="round" />
    </g>
  </svg>
);

/* ---------------------------------------------------------------- 01 hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const tKm = wf("hook", "km") - 6;
  const tAway = wf("hook", "away");
  const big = 1 + 0.07 * Math.max(0, 1 - Math.abs(f - tKm - 3) / 10);
  const beam = Math.min(1, 0.35 + 0.65 * prog(f, 0, tAway, (t) => t));
  const found = prog(f, tAway - 2, 6);
  return (
    <>
      <div style={{ position: "absolute", left: 60, right: 60, top: 262 }}>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28, letterSpacing: 5, color: c.accent, marginBottom: 12 }}>01 / FROM SPACE</div>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 76, letterSpacing: -2, color: c.text, lineHeight: 1.02 }}>
          How GPS<span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 88, marginLeft: 18, letterSpacing: -1 }}>works</span>
        </div>
      </div>
      {/* the big number, on screen from frame 0 */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 420, height: 190, ...card(0.55), display: "flex", alignItems: "center", gap: 26, padding: "0 32px", boxSizing: "border-box" }}>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 112, letterSpacing: -5, color: c.accent, lineHeight: 1, transform: `scale(${big})`, transformOrigin: "left center", whiteSpace: "nowrap" }}>20,000+ km</div>
        <div>
          <Mono size={22} color={c.muted} weight={700} spacing={3}>SATELLITES</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: c.text, letterSpacing: -1, lineHeight: 1.1, whiteSpace: "nowrap" }}>up high</div>
        </div>
      </div>
      {/* satellite -> phone */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 640, height: 400, ...card(0.15 + 0.45 * found), overflow: "hidden" }}>
        <SkyMap w={960} h={400} f={f} pin={{ x: 480, y: 345 }} pinOn={found} beams={[beam, beam * 0.9, beam * 0.8]}
          sats={[{ x: 170, y: 140, on: 1 }, { x: 480, y: 80, on: 1 }, { x: 790, y: 130, on: 1 }]} />
        <div style={{ position: "absolute", left: 28, top: 22 }}><Chip text="GPS.GOV: ORBIT ≈ 20,200 KM" col={c.accent} p={1} size={22} /></div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 140, top: 1066, height: 100, ...card(0.1 + 0.4 * found), display: "flex", alignItems: "center", gap: 18, padding: "0 28px", boxSizing: "border-box" }}>
        <Svg d={I.phone} col={found > 0.5 ? c.accent : c.muted} size={44} />
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 30, color: found > 0.5 ? c.text : ink(0.5), whiteSpace: "nowrap" }}>your phone: {found > 0.5 ? "found ✓" : "searching…"}</span>
      </div>
      <StampSlam text="FOUND YOU ✓" at={tAway - 2} rotate={-7} top={1186} />
    </>
  );
};

/* ------------------------------------------------------------- 02 problem */
export const Problem: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("problem").startFrame;
  const tNever = wf("problem", "never") - s0;
  const tListens = wf("problem", "listens") - s0;
  const tNet = wf("problem", "internet") - s0;
  const box = pop(f, -4, 200, 14);
  const nv = prog(f, tNever - 3, 8);
  const ls = prog(f, tListens - 3, 8);
  const nt = pop(f, tNet - 3, 220, 12);
  const wave = (k: number) => ((f * 1.6 + k * 40) % 120) / 120;
  return (
    <>
      <Headline kicker="02 / THE PUZZLE" title="Your phone only" accent="listens" p={prog(f, -4, 10)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 450, height: 470, ...card(0.1 + 0.45 * ls), opacity: Math.min(1, box), transform: `scale(${lerp(0.95, 1, Math.min(1, box))})`, overflow: "hidden" }}>
        {/* satellite at top, waves coming down to the phone */}
        <div style={{ position: "absolute", left: 110, top: 34 }}><Svg d={I.sat} col={c.accent} size={110} sw={1.4} /></div>
        {[0, 1, 2].map((k) => (
          <div key={k} style={{ position: "absolute", left: 150, top: 150 + wave(k) * 170, opacity: (1 - wave(k)) * lerp(0.4, 1, ls) }}>
            <Svg d={I.down} col={c.accent} size={40} sw={2.4} />
          </div>
        ))}
        <div style={{ position: "absolute", left: 100, top: 330 }}><Svg d={I.phone} col={c.text} size={120} sw={1.4} /></div>
        <div style={{ position: "absolute", left: 300, top: 60, right: 30, display: "flex", flexDirection: "column", gap: 22 }}>
          <div style={{ height: 150, borderRadius: 20, background: brand.t.code, border: `2px solid ${ls > 0.5 ? c.accent : ink(0.12)}`, padding: "18px 22px", boxSizing: "border-box", opacity: lerp(0.45, 1, ls) }}>
            <Mono size={22} color={ls > 0.5 ? c.accent : c.muted} weight={700} spacing={3}>RECEIVES ↓</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 42, color: c.text, letterSpacing: -1, marginTop: 10 }}>satellite signals ✓</div>
          </div>
          <div style={{ height: 150, borderRadius: 20, background: brand.t.code, border: `2px solid ${nv > 0.5 ? c.red : ink(0.12)}`, padding: "18px 22px", boxSizing: "border-box", opacity: lerp(0.45, 1, nv) }}>
            <Mono size={22} color={nv > 0.5 ? c.red : c.muted} weight={700} spacing={3}>SENDS UP ↑</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 42, color: c.text, letterSpacing: -1, marginTop: 10 }}>nothing at all</div>
          </div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 140, top: 950, height: 200, ...card(nt * 0.5), padding: "24px 30px", boxSizing: "border-box", opacity: Math.min(1, box), display: "flex", alignItems: "center", gap: 26 }}>
        <Svg d={I.wave} col={nt > 0.5 ? c.accent : c.muted} size={90} />
        <div>
          <Mono size={22} color={nt > 0.5 ? c.accent : c.muted} weight={700} spacing={4}>WORKS OFFLINE</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 46, color: nt > 0.5 ? c.text : ink(0.45), letterSpacing: -1, marginTop: 8 }}>no internet needed</div>
        </div>
      </div>
    </>
  );
};

/* ------------------------------------------------------------ 03 question */
export const Question: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("question").startFrame;
  const tListen = wf("question", "listening") - s0;
  const tAre = wf("question", "are") - s0;
  const tLets = wf("question", "lets") - s0;
  const box = pop(f, -4, 200, 14);
  const q1 = prog(f, tListen - 3, 8);
  const q2 = prog(f, tAre - 3, 8);
  const go = prog(f, tLets - 3, 10);
  return (
    <>
      <Headline kicker="03 / THE QUESTION" title="Find you just by" accent="listening?" p={prog(f, -4, 10)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 450, height: 300, ...card(0.15), display: "flex", alignItems: "center", gap: 30, padding: "0 34px", boxSizing: "border-box", opacity: Math.min(1, box) }}>
        <div style={{ width: 190, height: 190, borderRadius: 40, background: brand.t.code, border: `3px solid ${c.accent}`, display: "flex", alignItems: "center", justifyContent: "center" }}>
          <Svg d={I.pin} col={c.accent} size={116} sw={1.5} />
        </div>
        <div style={{ flex: 1, display: "flex", flexDirection: "column", gap: 26 }}>
          {[
            { t: "Just listening…", p: q1 },
            { t: "…where are you?", p: q2 },
          ].map((r) => (
            <div key={r.t} style={{ display: "flex", alignItems: "center", gap: 16, opacity: lerp(0.4, 1, r.p) }}>
              <div style={{ width: 52, height: 52, borderRadius: 14, background: r.p > 0.5 ? c.accent : brand.t.code, color: r.p > 0.5 ? c.bg : c.muted, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28 }}>?</div>
              <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: r.p > 0.5 ? c.text : ink(0.5), letterSpacing: -1, whiteSpace: "nowrap" }}>{r.t}</span>
            </div>
          ))}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 780, height: 400, ...card(go * 0.5), padding: "30px 34px", boxSizing: "border-box", opacity: Math.min(1, box) * lerp(0.6, 1, go) }}>
        <Mono size={24} color={go > 0.5 ? c.accent : c.muted} weight={700} spacing={4}>LET'S BUILD IT</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 60, color: c.text, letterSpacing: -1.5, lineHeight: 1.05, marginTop: 12 }}>
          in <span style={{ color: c.accent }}>4</span> steps
        </div>
        <div style={{ display: "flex", gap: 16, marginTop: 34 }}>
          {["TIME", "DELAY", "SPOT", "4TH SAT"].map((s, i) => {
            const p = prog(f, tLets - 3 + i * 4, 8);
            return (
              <div key={s} style={{ flex: 1, height: 110, borderRadius: 18, background: p > 0.5 ? alpha(c.accent, 0.14) : brand.t.code, border: `2px solid ${p > 0.5 ? c.accent : ink(0.12)}`, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 6 }}>
                <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, color: p > 0.5 ? c.accent : ink(0.35) }}>{i + 1}</span>
                <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 20, color: p > 0.5 ? c.text : ink(0.3), letterSpacing: 2 }}>{s}</span>
              </div>
            );
          })}
        </div>
      </div>
    </>
  );
};

/* ------------------------------------------------- 04-06 steps one to three */
const ROW = [430, 682, 934];
const ROW_H = 240;
export const Steps: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("time").startFrame;
  const dS = sceneOf("delay").startFrame - s0;
  const pS = sceneOf("spheres").startFrame - s0;
  const w = (sc: string, word: string, n = 0) => wf(sc, word, n) - s0;
  const tAtomic = w("time", "atomic");
  const tAgain = w("time", "again");
  const tTime = w("time", "time");
  const tWhere = w("time", "where");
  const tLate = w("delay", "late");
  const tSec = w("delay", "007");
  const tLight = w("delay", "light");
  const tDist = w("delay", "distance");
  const tSphere = w("spheres", "sphere");
  const tThree = w("spheres", "three", 1);
  const tSpot = w("spheres", "spot");
  const tTri = w("spheres", "trilateration");
  const h1 = Math.min(prog(f, -4, 10), 1 - prog(f, dS - 5, 4));
  const h2 = Math.min(prog(f, dS - 1, 6), 1 - prog(f, pS - 5, 4));
  const h3 = prog(f, pS - 1, 6);
  const ghost = (i: number) => pop(f, -4 + i * 2, 200, 15);
  const act = [prog(f, -2, 8), prog(f, dS - 2, 8), prog(f, pS - 2, 8)];
  const dim = [1 - 0.35 * prog(f, dS, 10), 1 - 0.35 * prog(f, pS, 10), 1];
  const rowStyle = (i: number): React.CSSProperties => ({
    position: "absolute", left: 60, right: 60, top: ROW[i], height: ROW_H, boxSizing: "border-box",
    ...card(act[i] * 0.45 * dim[i]), border: `2px solid ${act[i] > 0.5 ? alpha(c.accent, 0.4 + 0.5 * dim[i]) : ink(0.1)}`,
    padding: "18px 26px", opacity: Math.min(1, ghost(i)) * lerp(0.42, 1, act[i]) * (act[i] > 0.5 ? lerp(0.62, 1, dim[i]) : 1),
    transform: `scale(${lerp(0.97, 1, Math.min(1, ghost(i)))})`, overflow: "hidden",
  });
  const label = (i: number, text: string, d: string) => (
    <div style={{ display: "flex", alignItems: "center", gap: 12, marginBottom: 14 }}>
      <div style={{ width: 40, height: 40, borderRadius: 12, background: act[i] > 0.5 ? c.accent : brand.t.code, color: act[i] > 0.5 ? c.bg : c.muted, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24 }}>{i + 1}</div>
      <Svg d={d} col={act[i] > 0.5 ? c.accent : c.muted} size={32} />
      <Mono size={22} color={act[i] > 0.5 ? c.accent : c.muted} weight={700} spacing={4}>{text}</Mono>
    </div>
  );
  // row 1: atomic clock ticking (microseconds), then the message is sent again and again
  const atP = pop(f, tAtomic - 3, 220, 12);
  const agP = prog(f, tAgain - 3, 8);
  const tmP = prog(f, tTime - 3, 8);
  const whP = prog(f, tWhere - 3, 8);
  const us = Math.max(1, Math.floor(Math.max(0, f - (tAtomic - 3)) * 33333.3) % 1000000);
  const clockTxt = atP > 0.5 ? `12:00:00.${String(us).padStart(6, "0")}` : "--:--:--.------";
  const pulse = agP > 0.5 ? ((f - tAgain) % 20) / 20 : 0;
  // row 2: delay counter starts on its first real value (0.001 s) at "late"
  const lateP = pop(f, tLate - 3, 220, 12);
  const cStart = tLate - 3;
  const cEnd = tSec + 12;
  const delay = f < cStart ? 0 : f >= cEnd ? 0.07 : Math.max(0.001, 0.07 * Math.pow((f - cStart) / (cEnd - cStart), 2));
  const liP = prog(f, tLight - 3, 8);
  const diP = pop(f, tDist - 3, 220, 12);
  // row 3: spheres (drawn as circles) meet at one spot
  const s1 = prog(f, tSphere - 3, 10);
  const s23 = prog(f, tThree - 3, 10);
  const spP = pop(f, tSpot - 3, 220, 12);
  const triP = pop(f, tTri - 3, 220, 12);
  return (
    <>
      <Headline kicker="04 / STEP 1" title="Satellites send the" accent="time" p={h1} />
      <Headline kicker="05 / STEP 2" title="Measure the" accent="delay" p={h2} />
      <Headline kicker="06 / STEP 3" title="Spheres find the" accent="spot" p={h3} />

      {/* STEP 1 */}
      <div style={rowStyle(0)}>
        {label(0, "ATOMIC CLOCKS ON BOARD", I.clock)}
        <div style={{ display: "flex", alignItems: "center", gap: 18 }}>
          <div style={{ position: "relative", width: 80, height: 80, display: "flex", alignItems: "center", justifyContent: "center" }}>
            <div style={{ position: "absolute", inset: 0, borderRadius: 80, border: `3px solid ${c.accent}`, opacity: pulse > 0 ? 1 - pulse : 0, transform: `scale(${lerp(0.6, 1.5, pulse)})` }} />
            <Svg d={I.sat} col={c.accent} size={66} sw={1.5} />
          </div>
          <Code text={clockTxt} on={atP} w={430} size={34} style={{ opacity: Math.max(0.35, Math.min(1, atP)) }} />
          <span style={{ opacity: Math.min(1, agP) }}><Chip text="AGAIN ↻" col={c.accent} p={agP} solid size={20} /></span>
        </div>
        <div style={{ position: "absolute", left: 26, bottom: 16, display: "flex", gap: 10 }}>
          <span style={{ opacity: Math.max(0.3, Math.min(1, tmP)) }}><Chip text="SENDS: EXACT TIME" col={c.accent} p={Math.max(0.3, tmP)} size={20} /></span>
          <span style={{ opacity: Math.max(0.3, Math.min(1, whP)) }}><Chip text="+ WHERE IT IS" col={c.accent} p={Math.max(0.3, whP)} size={20} /></span>
        </div>
      </div>

      {/* STEP 2 */}
      <div style={rowStyle(1)}>
        {label(1, "DELAY × LIGHT = DISTANCE", I.bolt)}
        <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
          <div style={{ width: 300 }}>
            <Mono size={20} color={c.muted} weight={700} spacing={3}>ARRIVES LATE BY</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 70, letterSpacing: -3, lineHeight: 1, color: delay >= 0.07 ? c.accent : delay > 0 ? c.text : ink(0.3) }}>
              {delay > 0 ? `${delay.toFixed(3)} s` : "? s"}
            </div>
          </div>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 48, color: liP > 0.5 ? c.accent : ink(0.3) }}>×</span>
          <div style={{ opacity: Math.max(0.35, liP) }}>
            <Mono size={18} color={c.muted} weight={700} spacing={3}>SPEED OF LIGHT</Mono>
            <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 32, color: liP > 0.5 ? c.text : ink(0.35), marginTop: 6, whiteSpace: "nowrap" }}>300,000 km/s</div>
          </div>
        </div>
        <div style={{ position: "absolute", left: 26, bottom: 16, display: "flex", gap: 10, alignItems: "center" }}>
          <span style={{ opacity: Math.min(1, lateP) }}><Chip text="A LITTLE LATE" col={c.accent} p={lateP} size={20} /></span>
          <span style={{ opacity: Math.min(1, diP) }}><Chip text="= 21,000 KM AWAY" col={c.accent} p={diP} solid size={22} /></span>
        </div>
      </div>

      {/* STEP 3 */}
      <div style={rowStyle(2)}>
        {label(2, "3 DISTANCES → 1 SPOT", I.pin)}
        <div style={{ display: "flex", flexDirection: "column", gap: 12, width: 470 }}>
          <div style={{ display: "flex", alignItems: "center", gap: 12, opacity: Math.max(0.3, s1) }}>
            <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, color: s1 > 0.5 ? c.text : ink(0.4), whiteSpace: "nowrap" }}>1 distance → 1 sphere</span>
          </div>
          <div style={{ display: "flex", alignItems: "center", gap: 12, opacity: Math.max(0.3, s23) }}>
            <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, color: s23 > 0.5 ? c.text : ink(0.4), whiteSpace: "nowrap" }}>3 spheres → <span style={{ color: spP > 0.5 ? c.accent : "inherit" }}>1 spot</span></span>
          </div>
          <div style={{ marginTop: 6, opacity: Math.min(1, triP) }}><Chip text="TRILATERATION" col={c.accent} p={triP} solid size={22} /></div>
        </div>
        <svg width={370} height={250} viewBox="0 0 370 250" style={{ position: "absolute", right: 16, top: 0 }}>
          {[
            { cx: 115, cy: 58, r: 88.4, p: s1 },
            { cx: 262, cy: 55, r: 95.8, p: s23 },
            { cx: 190, cy: 185, r: 73.2, p: prog(f, tThree + 3, 10) },
          ].map((k, i) => (
            <circle key={i} cx={k.cx} cy={k.cy} r={k.r * lerp(0.6, 1, k.p)} fill={alpha(c.accent, 0.05 * k.p)} stroke={c.accent} strokeWidth={3} opacity={k.p} />
          ))}
          <g transform={`translate(${185 - 12 * 1.7} ${112 - 22 * 1.7}) scale(1.7)`} opacity={Math.min(1, spP)}>
            <path d={I.pin} fill={alpha(c.accent, 0.35)} stroke={c.text} strokeWidth={1.8} strokeLinecap="round" strokeLinejoin="round" />
          </g>
        </svg>
      </div>
    </>
  );
};

/* -------------------------------------------------------------- 07 twist */
export const Twist: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("twist").startFrame;
  const tCheap = wf("twist", "cheap") - s0;
  const tMicro = wf("twist", "microsecond") - s0;
  const tMillionth = wf("twist", "millionth") - s0;
  const t300 = wf("twist", "300") - s0;
  const tError = wf("twist", "error") - s0;
  const tStreet = wf("twist", "street") - s0;
  const box = pop(f, -4, 200, 14);
  const ch = prog(f, tCheap - 3, 8);
  const mi = prog(f, tMicro - 3, 8);
  const ml = prog(f, tMillionth - 3, 8);
  // counter starts on its first real value (1 m) at "light moves"
  const cStart = t300 - 12;
  const cEnd = t300 + 10;
  const meters = f < cStart ? 0 : f >= cEnd ? 300 : Math.max(1, Math.round(300 * Math.pow((f - cStart) / (cEnd - cStart), 2)));
  const er = prog(f, tError - 3, 10);
  const st = pop(f, tStreet - 3, 220, 12);
  const shift = lerp(0, 1, er);
  return (
    <>
      <Headline kicker="07 / THE TWIST" title="A cheap" accent="clock" p={prog(f, -4, 10)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 430, height: 230, ...card(0.1 + 0.35 * ch, c.amber), padding: "20px 26px", boxSizing: "border-box", opacity: Math.min(1, box) }}>
        <div style={{ display: "flex", gap: 18 }}>
          {[
            { k: "SATELLITE", v: "atomic clocks", ok: true, p: 1 },
            { k: "YOUR PHONE", v: "cheap clock", ok: false, p: ch },
          ].map((r) => (
            <div key={r.k} style={{ flex: 1, height: 186, borderRadius: 20, background: brand.t.code, border: `2px solid ${r.ok ? c.accent : r.p > 0.5 ? c.amber : ink(0.12)}`, padding: "18px 20px", boxSizing: "border-box", opacity: lerp(0.45, 1, r.p) }}>
              <div style={{ display: "flex", alignItems: "center", gap: 10 }}>
                <Svg d={r.ok ? I.sat : I.phone} col={r.ok ? c.accent : c.amber} size={36} />
                <Mono size={20} color={r.ok ? c.accent : c.amber} weight={700} spacing={3}>{r.k}</Mono>
              </div>
              <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: c.text, letterSpacing: -1, marginTop: 18 }}>{r.v}</div>
              <Mono size={20} color={c.muted} weight={700} spacing={2}>{r.ok ? "very exact" : "drifts a little"}</Mono>
            </div>
          ))}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 690, height: 240, ...card(meters >= 300 ? 0.5 : 0.1), padding: "20px 28px", boxSizing: "border-box", opacity: Math.min(1, box) * lerp(0.5, 1, mi) }}>
        <Mono size={22} color={mi > 0.5 ? c.accent : c.muted} weight={700} spacing={4}>1 MICROSECOND (µs)</Mono>
        <div style={{ display: "flex", alignItems: "center", gap: 18, marginTop: 14 }}>
          <Code text="0.000001 s" on={ml} w={290} size={34} style={{ opacity: Math.max(0.35, ml) }} />
          <Svg d={I.arrow} col={meters > 0 ? c.accent : ink(0.3)} size={40} sw={2.4} />
          <div>
            <Mono size={18} color={c.muted} weight={700} spacing={3}>LIGHT MOVES</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 76, letterSpacing: -3, lineHeight: 1, color: meters >= 300 ? c.accent : meters > 0 ? c.text : ink(0.3) }}>{meters > 0 ? `${meters} m` : "? m"}</div>
          </div>
        </div>
        <div style={{ marginTop: 10 }}><Mono size={20} color={c.muted} weight={700} spacing={2}>a millionth of a second</Mono></div>
      </div>
      {/* map: true pin vs pin from a tiny clock error */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 960, height: 260, ...card(st * 0.5, c.red), boxSizing: "border-box", opacity: Math.min(1, box) * lerp(0.5, 1, Math.max(er, mi)), overflow: "hidden" }}>
        <svg width={960} height={260} viewBox="0 0 960 260" style={{ position: "absolute", left: 0, top: 0 }}>
          {[70, 170].map((y) => <rect key={y} x={0} y={y} width={960} height={34} fill={ink(0.08)} />)}
          {[220, 520, 820].map((x) => <rect key={x} x={x} y={0} width={30} height={260} fill={ink(0.06)} />)}
          <g transform={`translate(${300 - 27} ${87 - 54}) scale(2.25)`}>
            <path d={I.pin} fill={alpha(c.accent, 0.3)} stroke={c.accent} strokeWidth={1.6} strokeLinecap="round" strokeLinejoin="round" />
          </g>
          <g transform={`translate(${300 + 320 * shift - 27} ${87 + 100 * shift - 54}) scale(2.25)`} opacity={er}>
            <path d={I.pin} fill={alpha(c.red, 0.3)} stroke={c.red} strokeWidth={1.6} strokeLinecap="round" strokeLinejoin="round" />
          </g>
          <line x1={300} y1={95} x2={300 + 320 * shift} y2={95 + 100 * shift} stroke={c.red} strokeWidth={3} strokeDasharray="8 8" opacity={er} />
        </svg>
        <div style={{ position: "absolute", left: 26, top: 20 }}><Chip text="YOU" col={c.accent} p={1} size={20} /></div>
        <div style={{ position: "absolute", left: 26, bottom: 18 }}><RedTag text="300 M OFF · WRONG STREET ✗" p={st} /></div>
      </div>
    </>
  );
};

/* ------------------------------------------------------ 08 step 4 fourth */
export const Fourth: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("fourth").startFrame;
  const tFourth = wf("fourth", "fourth") - s0;
  const tClock = wf("fourth", "clock") - s0;
  const tSky = wf("fourth", "sky") - s0;
  const tFive = wf("fourth", "5") - s0;
  const box = pop(f, -4, 200, 14);
  const p4 = pop(f, tFourth - 3, 220, 12);
  const ck = prog(f, tClock - 3, 8);
  const sk = prog(f, tSky - 3, 8);
  const fv = pop(f, tFive - 3, 220, 12);
  const unk = ["X", "Y", "Z", "CLOCK"];
  return (
    <>
      <Headline kicker="08 / STEP 4" title="Add a" accent="4th satellite" p={prog(f, -4, 10)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 430, height: 230, ...card(0.1 + 0.4 * Math.min(1, p4)), padding: "22px 26px", boxSizing: "border-box", opacity: Math.min(1, box) }}>
        <Mono size={22} color={c.accent} weight={700} spacing={4}>SATELLITES HEARD</Mono>
        <div style={{ display: "flex", gap: 16, marginTop: 18 }}>
          {[1, 2, 3, 4].map((n) => {
            const on = n < 4 ? 1 : Math.min(1, p4);
            return (
              <div key={n} style={{ flex: 1, height: 120, borderRadius: 18, background: n === 4 && on > 0.5 ? alpha(c.accent, 0.16) : brand.t.code, border: `2px solid ${on > 0.5 ? c.accent : ink(0.12)}`, display: "flex", alignItems: "center", justifyContent: "center", gap: 10, opacity: lerp(0.35, 1, on), transform: n === 4 ? `scale(${lerp(0.9, 1, on)})` : undefined }}>
                <Svg d={I.sat} col={on > 0.5 ? c.accent : c.muted} size={54} sw={1.5} />
                <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 32, color: on > 0.5 ? c.text : ink(0.35) }}>{n}</span>
              </div>
            );
          })}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 690, height: 230, ...card(ck * 0.5), padding: "22px 26px", boxSizing: "border-box", opacity: Math.min(1, box) * lerp(0.6, 1, Math.max(ck, Math.min(1, p4))) }}>
        <Mono size={22} color={c.accent} weight={700} spacing={4}>4 SATELLITES SOLVE 4 UNKNOWNS</Mono>
        <div style={{ display: "flex", gap: 14, marginTop: 20 }}>
          {unk.map((u, i) => {
            const on = i < 3 ? 1 : ck;
            return (
              <div key={u} style={{ flex: i === 3 ? 1.6 : 1, height: 100, borderRadius: 18, background: i === 3 && on > 0.5 ? c.accent : brand.t.code, border: `2px solid ${on > 0.5 ? c.accent : ink(0.12)}`, display: "flex", alignItems: "center", justifyContent: "center", gap: 10 }}>
                {i === 3 ? <Svg d={on > 0.5 ? I.check : I.clock} col={on > 0.5 ? c.bg : c.muted} size={36} sw={2.4} /> : null}
                <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: i === 3 ? 30 : 38, color: i === 3 && on > 0.5 ? c.bg : on > 0.5 ? c.text : ink(0.35) }}>{i === 3 ? (on > 0.5 ? "CLOCK FIXED" : "CLOCK ?") : u}</span>
              </div>
            );
          })}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 950, height: 270, ...card(Math.min(1, fv) * 0.6), padding: "22px 30px", boxSizing: "border-box", opacity: Math.min(1, box) * lerp(0.5, 1, Math.max(sk, ck)), display: "flex", alignItems: "center", gap: 30 }}>
        <div style={{ width: 170, height: 170, borderRadius: 40, background: brand.t.code, border: `3px solid ${sk > 0.5 ? c.accent : ink(0.15)}`, display: "flex", alignItems: "center", justifyContent: "center", position: "relative" }}>
          <div style={{ position: "absolute", width: 150, height: 150, borderRadius: 150, border: `3px dashed ${alpha(c.accent, 0.6)}`, opacity: Math.min(1, fv), transform: `scale(${lerp(1.6, 1, Math.min(1, fv))})` }} />
          <Svg d={I.pin} col={c.accent} size={96} sw={1.6} />
        </div>
        <div>
          <Mono size={22} color={sk > 0.5 ? c.accent : c.muted} weight={700} spacing={4}>UNDER OPEN SKY</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 96, color: fv > 0.5 ? c.accent : ink(0.35), letterSpacing: -4, lineHeight: 1, marginTop: 6, whiteSpace: "nowrap" }}>~5 meters</div>
          <Mono size={20} color={c.muted} weight={700} spacing={2}>GPS.GOV: PHONES ≈ 4.9 M</Mono>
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
  const tTime = wf("recap", "time") - s0;
  const tDelay = wf("recap", "delay") - s0;
  const tSpot = wf("recap", "spot") - s0;
  const tFourth = wf("recap", "fourth") - s0;
  const tOne = wf("recap", "one") - s0;
  const bar = pop(f, 4, 180, 14);
  const ok = pop(f, tOne - 4, 220, 11);
  return (
    <>
      <InterviewSayThis
        items={[
          { title: "1. Satellites send the time", sub: "atomic clocks + where they are", at: Math.min(tTime - 6, 8) },
          { title: "2. Measure the delay", sub: "delay × speed of light = distance", at: tDelay - 6 },
          { title: "3. 3 spheres find the spot", sub: "this is trilateration", at: tSpot - 6 },
          { title: "4. A 4th fixes the clock", sub: "solves your phone's clock error", at: tFourth - 6 },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1010, height: 190, ...card(0.1 + Math.min(1, ok) * 0.5), padding: "20px 32px", boxSizing: "border-box", opacity: Math.min(1, bar), transform: `scale(${lerp(0.94, 1, Math.min(1, bar))})`, display: "flex", alignItems: "center", gap: 26 }}>
        <div style={{ width: 130, height: 130, borderRadius: 30, background: brand.t.code, border: `3px solid ${c.accent}`, display: "flex", alignItems: "center", justifyContent: "center" }}>
          <div style={{ width: 46, height: 46, borderRadius: 46, background: "#3B82F6", boxShadow: `0 0 0 ${lerp(6, 16, Math.min(1, ok))}px rgba(59,130,246,0.25)` }} />
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 14, opacity: lerp(0.45, 1, Math.min(1, ok)) }}>
          <Svg d={I.check} col={c.accent} size={44} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: c.text, lineHeight: 1.1 }}>Four steps,<br /><span style={{ color: c.accent }}>one blue dot</span></span>
        </div>
      </div>
    </>
  );
};

/* ---------------------------------------------------------------- 10 cta */
export const Cta: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("cta").startFrame - 20;
  const tC = wf("cta", "comment") - s0;
  const tF = wf("cta", "follow") - s0;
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
      <CtaScene kicker="10 / YOUR TURN" line1="Could you explain" accent="GPS?" typedText="time, delay, 4 sats" tComment={tC} tFollow={tF} />
    </>
  );
};
