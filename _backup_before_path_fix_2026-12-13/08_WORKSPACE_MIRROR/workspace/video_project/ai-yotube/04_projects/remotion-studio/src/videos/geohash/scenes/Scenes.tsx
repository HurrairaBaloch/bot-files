import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { clamp, fmt, lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { Badge, CtaScene, Headline, RecapRows } from "../../../shared/Kit";
import { StampSlam, StatTiles } from "../../../shared/styles";
import { sceneOf, wf } from "../timeline";
import { WORLD_MASK } from "./worldMask";

const c = brand.color;
/** frame of a spoken word, relative to the start of its scene */
const r = (scene: string, word: string, nth = 0) => wf(scene, word, nth) - sceneOf(scene).startFrame;

/* All codes below were computed with the standard geohash algorithm (and checked against
   Wikipedia's example 57.64911,10.40744 -> u4pruydqqvj).
   Minar-e-Pakistan, Lahore: 31.592518, 74.309503 -> ttsgdznxbbjq (Wikipedia lists 31.5925, 74.3095).
   Rider 508 m away: 31.5950, 74.3050 -> ttsgdzenpyzu.  Mazar-e-Quaid, Karachi 24.875354, 67.040835 -> tkrtt83tkwjf (1,031 km).
   Greenwich, lat 51.47787: lon -0.0001 -> gcpuzgrbmdmr, lon +0.0001 -> u10hb520666x (13.9 m apart). */
const LAT = 31.592518;
const LON = 74.309503;
const CODE = "ttsgdznxbbjq";
const BITS = "110011100111000011110110011111101001110101010010101000110110";

const plate = (col: string): React.CSSProperties => ({ background: alpha("#000000", 0.6), border: `2px solid ${col}`, borderRadius: 14, padding: "8px 18px" });

/* ------------------------------------------------------------------ world map */
const MW = 960;
const MH = 480;
const lonX = (lon: number) => ((lon + 180) / 360) * MW;
const latY = (lat: number) => ((90 - lat) / 180) * MH;
type Rect = { x0: number; y0: number; x1: number; y1: number };

/** Cell (in map px) after k halvings, following the bits of CODE (lon first, then lat, alternating). */
const cellAt = (k: number): Rect => {
  let lo0 = -180, lo1 = 180, la0 = -90, la1 = 90;
  for (let i = 0; i < k; i++) {
    const b = BITS[i] === "1";
    if (i % 2 === 0) { const m = (lo0 + lo1) / 2; if (b) lo0 = m; else lo1 = m; }
    else { const m = (la0 + la1) / 2; if (b) la0 = m; else la1 = m; }
  }
  return { x0: lonX(lo0), x1: lonX(lo1), y0: latY(la1), y1: latY(la0) };
};

const DotMap: React.FC<{ S?: number; cx?: number; cy?: number; hi?: Rect | null; hiP?: number; dim?: number; mapOpacity?: number }> = ({
  S = 1, cx = MW / 2, cy = MH / 2, hi = null, hiP = 0, dim = 0, mapOpacity = 1,
}) => {
  const step = MW / 64;
  const tx = (mx: number) => MW / 2 + (mx - cx) * S;
  const ty = (my: number) => MH / 2 + (my - cy) * S;
  const dots: React.ReactNode[] = [];
  const size = step * 0.6 * Math.min(S, 2.2);
  WORLD_MASK.forEach((row, ri) => {
    for (let ci = 0; ci < 64; ci++) {
      if (row[ci] !== "1") continue;
      const mx = (ci + 0.5) * step;
      const my = (ri + 0.5) * step;
      const x = tx(mx);
      const y = ty(my);
      if (x < -size || x > MW + size || y < -size || y > MH + size) continue;
      const inside = hi ? mx >= hi.x0 && mx <= hi.x1 && my >= hi.y0 && my <= hi.y1 : false;
      const col = inside ? alpha(c.accent, lerp(0.35, 0.95, hiP)) : ink(lerp(0.3, 0.12, dim));
      dots.push(<div key={`${ri}-${ci}`} style={{ position: "absolute", left: x - size / 2, top: y - size / 2, width: size, height: size, borderRadius: size, background: col }} />);
    }
  });
  return (
    <div style={{ position: "absolute", left: 0, top: 0, width: MW, height: MH, overflow: "hidden", opacity: mapOpacity }}>
      {dots}
      {hi && (
        <div
          style={{
            position: "absolute", left: tx(hi.x0), top: ty(hi.y0), width: (hi.x1 - hi.x0) * S, height: (hi.y1 - hi.y0) * S,
            background: alpha(c.accent, 0.1 * hiP), border: `3px solid ${alpha(c.accent, hiP)}`, borderRadius: 6, boxSizing: "border-box",
          }}
        />
      )}
    </div>
  );
};

const Pin: React.FC<{ x: number; y: number; f: number; col?: string; size?: number }> = ({ x, y, f, col = c.accent, size = 26 }) => {
  const ring = (f % 40) / 40;
  return (
    <>
      <div style={{ position: "absolute", left: x - size * 1.6 * (0.5 + ring), top: y - size * 1.6 * (0.5 + ring), width: size * 3.2 * (0.5 + ring), height: size * 3.2 * (0.5 + ring), borderRadius: 999, border: `3px solid ${alpha(col, 0.7 * (1 - ring))}` }} />
      <div style={{ position: "absolute", left: x - size / 2, top: y - size / 2, width: size, height: size, borderRadius: size, background: col, border: `4px solid ${c.bg}`, boxShadow: `0 0 24px ${alpha(col, 0.9)}` }} />
    </>
  );
};

const LetterTiles: React.FC<{ code: string; f: number; lit?: number; w?: number; shared?: number; fs?: number }> = ({ code, f, lit = 12, w = 900, shared = -1, fs = 58 }) => {
  const gap = 8;
  const tw = (w - gap * (code.length - 1)) / code.length;
  return (
    <div style={{ display: "flex", gap }}>
      {code.split("").map((ch, i) => {
        const on = i < lit;
        const sh = shared >= 0 && i < shared;
        const wave = 1 + 0.06 * Math.max(0, Math.sin((f - i * 3) / 6)) * (on ? 1 : 0) * 0;
        return (
          <div
            key={i}
            style={{
              width: tw, height: tw * 1.3, borderRadius: 12, display: "flex", alignItems: "center", justifyContent: "center",
              background: sh ? alpha(c.accent, 0.22) : on ? alpha(c.accent, 0.1) : ink(0.04),
              border: `2px solid ${sh ? c.accent : on ? alpha(c.accent, 0.55) : ink(0.12)}`,
              fontFamily: brand.font.mono, fontWeight: 700, fontSize: fs, color: on ? (sh || shared < 0 ? c.accent : c.text) : ink(0.25), transform: `scale(${wave})`,
            }}
          >
            {ch}
          </div>
        );
      })}
    </div>
  );
};

/* ---------------------------------------------------------------------- 01 hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const t12 = r("hook", "12");
  const lit = Math.round(lerp(12, 12, 1));
  const flash = prog(f, t12 - 2, 8);
  const cell = cellAt(8);
  return (
    <>
      <Headline kicker="01 / ANY SPOT ON EARTH" title="12" accent="letters" p={1} />
      <div style={{ position: "absolute", left: 60, top: 430, width: MW, height: MH, ...card(0.15), overflow: "hidden" }}>
        <DotMap hi={cell} hiP={1} />
        <Pin x={lonX(LON)} y={latY(LAT)} f={f + 20} />
        <div style={{ position: "absolute", left: 22, bottom: 16, ...plate(ink(0.25)), padding: "4px 12px" }}><Mono size={22} color={c.muted} weight={700} spacing={3}>WHOLE EARTH</Mono></div>
        <div style={{ position: "absolute", left: lonX(LON) - 330, top: latY(LAT) - 120, ...plate(c.accent), padding: "6px 14px" }}>
          <Mono size={24} color={c.accent} weight={700} spacing={2}>MINAR-E-PAKISTAN</Mono>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 940, height: 300, ...card(0.25 + flash * 0.45), padding: "26px 30px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 20 }}>
          <Mono size={24} color={c.text} weight={700} spacing={3}>GEOHASH</Mono>
          <Mono size={24} color={c.muted} weight={700} spacing={1}>{LAT}, {LON}</Mono>
        </div>
        <LetterTiles code={CODE} f={f} lit={lit} w={900} fs={60} />
        <div style={{ marginTop: 16, display: "flex", justifyContent: "flex-end" }}>
          <Badge text="12 LETTERS" p={1} size={22} solid={flash > 0.5} />
        </div>
      </div>
    </>
  );
};

/* ------------------------------------------------------------------- 02 problem */
const RIDERS = Array.from({ length: 34 }, (_, i) => {
  const a = Math.sin(i * 12.9898) * 43758.5453;
  const b = Math.sin(i * 78.233) * 12345.678;
  return { x: 40 + (a - Math.floor(a)) * 880, y: 40 + (b - Math.floor(b)) * 360, km: (2 + ((a * 7) % 1 + 1) % 1 * 40).toFixed(1) };
});
export const Problem: React.FC = () => {
  const f = useCurrentFrame();
  const tNear = r("problem", "near");
  const tCheck = r("problem", "checking");
  const tSlow = r("problem", "slow");
  const scanning = f >= 6;
  const idx = scanning ? Math.floor((f - 6) / 3) % RIDERS.length : -1;
  const checked = 1 + Math.max(0, Math.floor((f - 6) / 3)) * 3 + Math.max(0, f - tCheck) * 37;
  const slow = pop(f, tSlow - 4, 210, 12);
  const you = { x: 480, y: 220 };
  const nearP = prog(f, tNear - 3, 10);
  return (
    <>
      <Headline kicker="02 / THE QUESTION" title="Who is" accent="near me?" p={prog(f, 0, 6)} />
      <div style={{ position: "absolute", left: 60, top: 430, width: 960, height: 460, ...card(0.12), overflow: "hidden", opacity: prog(f, 0, 5) }}>
        {RIDERS.map((d, i) => {
          const on = i === idx;
          return (
            <div key={i} style={{ position: "absolute", left: d.x - 13, top: d.y - 13, width: 26, height: 26, borderRadius: 26, background: on ? c.amber : alpha(c.alt, 0.55), boxShadow: on ? `0 0 24px ${c.amber}` : "none" }} />
          );
        })}
        {idx >= 0 && (
          <svg width={960} height={460} style={{ position: "absolute", left: 0, top: 0 }}>
            <line x1={you.x} y1={you.y} x2={RIDERS[idx].x} y2={RIDERS[idx].y} stroke={c.amber} strokeWidth={3} strokeDasharray="10 8" />
          </svg>
        )}
        <div style={{ position: "absolute", left: you.x - 360 * nearP / 2, top: you.y - 360 * nearP / 2, width: 360 * nearP, height: 360 * nearP, borderRadius: 999, border: `3px dashed ${alpha(c.accent, 0.8 * nearP)}` }} />
        <Pin x={you.x} y={you.y} f={f} size={32} />
        <div style={{ position: "absolute", left: you.x + 30, top: you.y - 66 }}><Mono size={26} color={c.accent} weight={700} spacing={3}>YOU</Mono></div>
        <div style={{ position: "absolute", left: 24, bottom: 18 }}><Mono size={22} color={c.muted} weight={700} spacing={3}>● RIDERS ON THE MAP</Mono></div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 920, height: 320, ...card(slow * 0.5, c.red), padding: "26px 32px", boxSizing: "border-box", opacity: prog(f, 0, 5) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={24} color={c.text} weight={700} spacing={3}>CHECK EVERY RIDER</Mono>
          <Mono size={24} color={c.muted} weight={700} spacing={2}>ONE BY ONE</Mono>
        </div>
        <div style={{ marginTop: 14, height: 120, overflow: "hidden" }}>
          {[0, 1, 2].map((k) => {
            const i = Math.max(0, idx - k);
            return (
              <div key={k} style={{ fontFamily: brand.font.mono, fontWeight: 600, fontSize: 32, color: k === 0 ? c.amber : ink(0.45 - k * 0.12), lineHeight: "40px" }}>
                rider #{String(1 + ((Math.max(0, Math.floor((f - 6) / 3)) - k + 9000) % 9000)).padStart(4, "0")} · distance? {RIDERS[i].km} km
              </div>
            );
          })}
        </div>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginTop: 6 }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 52, color: c.text }}>{fmt(checked)} <span style={{ fontSize: 26, color: c.muted }}>CHECKED</span></span>
          <div style={{ ...plate(c.red), opacity: slow, transform: `scale(${lerp(0.9, 1, Math.min(1, slow))}) rotate(-3deg)` }}>
            <Mono size={40} color={c.red} weight={700} spacing={3}>TOO SLOW</Mono>
          </div>
        </div>
      </div>
    </>
  );
};

/* --------------------------------------------------------------------- 03 halve */
export const Halve: React.FC = () => {
  const f = useCurrentFrame();
  const tEast = r("halve", "east");
  const tWest = r("halve", "west");
  const tBit = r("halve", "bit");
  const tNorth = r("halve", "north");
  const tBit2 = r("halve", "bit", 1);
  const k = f < tNorth - 3 ? (f < tEast - 3 ? 0 : 1) : 2;
  const westFlash = f >= tWest - 3 && f < tBit - 3 ? prog(f, tWest - 3, 6) : 0;
  const hiP = k === 0 ? 0 : prog(f, (k === 1 ? tEast : tNorth) - 3, 8);
  const b1 = pop(f, tBit - 4, 200, 12);
  const b2 = pop(f, tBit2 - 4, 200, 12);
  return (
    <>
      <Headline kicker="03 / A GUESSING GAME" title="East or" accent="west?" p={prog(f, 0, 6)} />
      <div style={{ position: "absolute", left: 60, top: 430, width: MW, height: MH, ...card(0.12), overflow: "hidden", opacity: prog(f, 0, 5) }}>
        <DotMap hi={k ? cellAt(k) : null} hiP={hiP} dim={k ? hiP : 0} />
        {westFlash > 0 && <div style={{ position: "absolute", left: 0, top: 0, width: MW / 2, height: MH, background: alpha(c.alt, 0.12 * westFlash), border: `3px solid ${alpha(c.alt, westFlash)}`, boxSizing: "border-box", borderRadius: 6 }} />}
        <div style={{ position: "absolute", left: MW / 2 - 1, top: 0, width: 2, height: MH, background: ink(0.35) }} />
        <div style={{ position: "absolute", left: MW / 2, top: MH / 2 - 1, width: MW / 2, height: 2, background: ink(0.35 * prog(f, tNorth - 3, 8)) }} />
        <Pin x={lonX(LON)} y={latY(LAT)} f={f} />
        <div style={{ position: "absolute", left: 22, top: 16 }}><Mono size={24} color={westFlash > 0 ? c.alt : c.muted} weight={700} spacing={3}>WEST</Mono></div>
        <div style={{ position: "absolute", right: 22, top: 16 }}><Mono size={24} color={k ? c.accent : c.muted} weight={700} spacing={3}>EAST</Mono></div>
        <div style={{ position: "absolute", right: 22, top: MH / 2 + 12, opacity: prog(f, tNorth - 3, 8) }}><Mono size={22} color={c.muted} weight={700} spacing={3}>SOUTH</Mono></div>
        <div style={{ position: "absolute", left: MW / 2 + 22, top: 16, opacity: prog(f, tNorth - 3, 8) }}><Mono size={22} color={c.accent} weight={700} spacing={3}>NORTH</Mono></div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 940, height: 300, ...card(0.15), padding: "26px 32px", boxSizing: "border-box", opacity: prog(f, 0, 5) }}>
        <Mono size={24} color={c.text} weight={700} spacing={3}>EACH ANSWER = 1 BIT</Mono>
        <div style={{ display: "flex", gap: 24, marginTop: 26 }}>
          {[{ p: b1, b: "1", l: "EAST" }, { p: b2, b: "1", l: "NORTH" }, { p: 0, b: "?", l: "" }, { p: 0, b: "?", l: "" }].map((x, i) => (
            <div key={i} style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 10 }}>
              <div style={{ width: 150, height: 130, borderRadius: 20, display: "flex", alignItems: "center", justifyContent: "center", background: x.p > 0.3 ? alpha(c.accent, 0.16) : ink(0.04), border: `2px solid ${x.p > 0.3 ? c.accent : ink(0.14)}`, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 84, color: x.p > 0.3 ? c.accent : ink(0.22), transform: `scale(${lerp(0.9, 1, Math.min(1, Math.max(x.p, 0.0001)))})` }}>
                {x.p > 0.3 ? x.b : "?"}
              </div>
              <Mono size={22} color={c.muted} weight={700} spacing={3}>{x.l || " "}</Mono>
            </div>
          ))}
        </div>
      </div>
    </>
  );
};

/* ---------------------------------------------------------------------- 04 zoom */
const widthLabel = (cuts: number) => {
  const lonBits = Math.ceil(cuts / 2);
  const m = 40_075_000 / Math.pow(2, lonBits);
  if (m >= 1000) return `${fmt(m / 1000)} km`;
  if (m >= 1) return `${m.toFixed(m >= 10 ? 0 : 1)} m`;
  return `${(m * 100).toFixed(1)} cm`;
};
const levelLabel = (cuts: number) => {
  const m = 40_075_000 / Math.pow(2, Math.ceil(cuts / 2));
  return m >= 2_000_000 ? "CONTINENT" : m >= 200_000 ? "COUNTRY" : m >= 20_000 ? "CITY" : m >= 1_000 ? "NEIGHBOURHOOD" : m >= 50 ? "STREET" : m >= 2 ? "ROOM" : m >= 0.2 ? "DESK" : "FINGERTIP";
};
export const Zoom: React.FC = () => {
  const f = useCurrentFrame();
  const t60 = r("zoom", "60");
  const t4 = r("zoom", "4");
  const tMatch = r("zoom", "matchbox");
  // cuts climb from 2 (where the last scene stopped): slow world zoom first (2 -> 16), then a fast run to 60 landing on "60"
  const kf = f < 44 ? lerp(2, 16, prog(f, 0, 44, (t) => t)) : lerp(16, 60, prog(f, 44, Math.max(8, t60 + 4 - 44), (t) => t * t));
  const k = Math.floor(kf);
  const kMap = Math.min(kf, 16);
  const S = Math.pow(2, (kMap - 2) / 2);
  const cell = cellAt(Math.min(k, 16));
  const px = lonX(LON);
  const py = latY(LAT);
  const mapFade = clamp((kf - 9) / 2);
  const fine = clamp((kf - 10) / 1.5);
  const zf = (((kf - 2) / 2) % 1 + 1) % 1;
  const gs = 60 * Math.pow(2, zf);
  const showBox = prog(f, t4 - 4, 10);
  const match = pop(f, tMatch - 6, 190, 13);
  const sub = (kf % 1);
  return (
    <>
      <Headline kicker="04 / KEEP CUTTING" title="Half, then" accent="half again" p={prog(f, 0, 6)} />
      <div style={{ position: "absolute", left: 60, top: 430, width: MW, height: MH, ...card(0.12), overflow: "hidden", opacity: prog(f, 0, 5) }}>
        <div style={{ opacity: 1 - showBox }}>
          <DotMap S={S} cx={px} cy={py} hi={cell} hiP={1} dim={0.6} mapOpacity={1} />
          <div style={{ position: "absolute", left: 0, top: 0, width: MW, height: MH, opacity: mapFade, background: c.bg2 }} />
          {mapFade > 0 && (
            <div style={{ position: "absolute", left: 0, top: 0, width: MW, height: MH, opacity: mapFade * 0.9, backgroundImage: `linear-gradient(${ink(0.07)} 1.5px, transparent 1.5px), linear-gradient(90deg, ${ink(0.07)} 1.5px, transparent 1.5px)`, backgroundSize: `${gs}px ${gs}px`, backgroundPosition: `${MW / 2}px ${MH / 2}px` }} />
          )}
          {fine > 0 && (
            <div style={{ position: "absolute", left: MW / 2 - 240, top: MH / 2 - 120, width: 480, height: 240, border: `3px solid ${c.accent}`, borderRadius: 8, background: alpha(c.accent, 0.08), opacity: fine, boxSizing: "border-box" }}>
              {k % 2 === 0
                ? <div style={{ position: "absolute", left: 238, top: 0, width: 3, height: 240 * sub, background: c.accent }} />
                : <div style={{ position: "absolute", left: 0, top: 118, height: 3, width: 480 * sub, background: c.accent }} />}
            </div>
          )}
          <Pin x={MW / 2} y={MH / 2} f={f} />
          <div style={{ position: "absolute", left: 22, top: 18, ...plate(c.accent), padding: "4px 14px" }}>
            <Mono size={24} color={c.accent} weight={700} spacing={3}>{levelLabel(k)}</Mono>
          </div>
        </div>
        {showBox > 0 && (
          <div style={{ position: "absolute", left: 0, top: 0, width: MW, height: MH, opacity: showBox }}>
            {/* to scale: 1 cm = 60 px. Geohash cell 3.7 x 1.9 cm vs a standard matchbox ~5.3 x 3.6 cm */}
            <div style={{ position: "absolute", left: 120, top: 120, width: 5.3 * 60, height: 3.6 * 60, borderRadius: 10, border: `3px dashed ${alpha(c.amber, match)}`, background: alpha(c.amber, 0.06 * match), opacity: match }} />
            <div style={{ position: "absolute", left: 120, top: 120 + 3.6 * 60 + 14, opacity: match }}><Mono size={22} color={c.amber} weight={700} spacing={3}>MATCHBOX</Mono></div>
            <div style={{ position: "absolute", left: 140, top: 140, width: 3.73 * 60, height: 1.86 * 60, borderRadius: 6, border: `4px solid ${c.accent}`, background: alpha(c.accent, 0.18), boxShadow: `0 0 30px ${alpha(c.accent, 0.5)}` }} />
            <Pin x={140 + 1.86 * 60} y={140 + 0.93 * 60} f={f} size={18} />
            <div style={{ position: "absolute", left: 520, top: 120, width: 380 }}>
              <Mono size={24} color={c.muted} weight={700} spacing={3}>ONE BOX AFTER 60 CUTS</Mono>
              <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 64, color: c.accent, marginTop: 12 }}>3.7 × 1.9</div>
              <Mono size={30} color={c.text} weight={700} spacing={2}>centimeters</Mono>
            </div>
            <div style={{ position: "absolute", left: 120, right: 60, bottom: 40, display: "flex", alignItems: "center", gap: 12 }}>
              <div style={{ width: 300, height: 4, background: ink(0.4) }} />
              <Mono size={20} color={c.muted} spacing={2}>5 CM · DRAWN TO SCALE</Mono>
            </div>
          </div>
        )}
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 940, height: 300, display: "flex", gap: 24, opacity: prog(f, 0, 5) }}>
        <div style={{ flex: 1, ...card(0.15), padding: "26px 30px", boxSizing: "border-box" }}>
          <Mono size={24} color={c.text} weight={700} spacing={3}>CUTS</Mono>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 120, color: c.accent, marginTop: 20, lineHeight: 1 }}>{k}</div>
        </div>
        <div style={{ flex: 1.5, ...card(0.15 + showBox * 0.4), padding: "26px 30px", boxSizing: "border-box" }}>
          <Mono size={24} color={c.text} weight={700} spacing={3}>BOX WIDTH</Mono>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 80, color: c.text, marginTop: 34, lineHeight: 1 }}>{widthLabel(k)}</div>
          <Mono size={20} color={c.muted} weight={700} spacing={2} style={{ display: "block", marginTop: 26 }}>MEASURED AT THE EQUATOR</Mono>
        </div>
      </div>
    </>
  );
};

/* ------------------------------------------------------------------- 05 letters */
const B32 = "0123456789bcdefghjkmnpqrstuvwxyz";
export const Letters: React.FC = () => {
  const f = useCurrentFrame();
  const tLetter = r("letters", "letter");
  const t12 = r("letters", "12");
  const done = prog(f, t12 - 4, 10);
  return (
    <>
      <Headline kicker="05 / BITS TO LETTERS" title="5 bits =" accent="1 letter" p={prog(f, 0, 6)} />
      {Array.from({ length: 12 }, (_, i) => {
        const grp = BITS.slice(i * 5, i * 5 + 5);
        const ch = B32[parseInt(grp, 2)];
        const p = pop(f, 1 + i * 1.5, 200, 14);
        const lit = prog(f, tLetter - 6 + i * 2, 6);
        const col = i % 4;
        const row = Math.floor(i / 4);
        return (
          <div key={i} style={{ position: "absolute", left: 60 + col * 247, top: 430 + row * 182, width: 225, height: 164, ...card(lit * 0.35), padding: "16px 0", boxSizing: "border-box", display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "space-between", opacity: p, transform: `scale(${lerp(0.94, 1, Math.min(1, p))})` }}>
            <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, letterSpacing: 4, color: ink(lerp(0.85, 0.45, lit)) }}>{grp}</span>
            <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 72, lineHeight: 1, color: c.accent, opacity: lit, transform: `translateY(${(1 - lit) * 10}px)` }}>{ch}</span>
          </div>
        );
      })}
      <div style={{ position: "absolute", left: 60, right: 60, top: 990, height: 250, ...card(0.15 + done * 0.5), padding: "24px 30px", boxSizing: "border-box", opacity: prog(f, 0, 5) }}>
        <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 18 }}>
          <Mono size={24} color={c.text} weight={700} spacing={3}>60 BITS → 12 LETTERS</Mono>
          <Mono size={24} color={c.muted} weight={700} spacing={2}>32 SYMBOLS</Mono>
        </div>
        <LetterTiles code={CODE} f={f} lit={f >= t12 - 4 ? 12 : Math.floor(clamp((f - tLetter) / Math.max(1, t12 - 4 - tLetter)) * 12)} w={900} fs={58} />
      </div>
    </>
  );
};

/* -------------------------------------------------------------------- 06 prefix */
const CodeRow: React.FC<{ label: string; dist: string; code: string; shared: number; p: number; hl: number; top: number }> = ({ label, dist, code, shared, p, hl, top }) => (
  <div style={{ position: "absolute", left: 60, right: 60, top, height: 118, ...card(0.1), padding: "0 30px", boxSizing: "border-box", display: "flex", alignItems: "center", justifyContent: "space-between", opacity: p, transform: `translateX(${(1 - Math.min(1, p)) * -60}px)` }}>
    <div style={{ display: "flex", flexDirection: "column", gap: 6 }}>
      <Mono size={26} color={c.text} weight={700} spacing={3}>{label}</Mono>
      <Mono size={22} color={c.muted} weight={700} spacing={2}>{dist}</Mono>
    </div>
    <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 52, letterSpacing: 2 }}>
      <span style={{ color: c.accent, background: alpha(c.accent, 0.16 * hl), borderRadius: 8, padding: "0 4px", textShadow: hl > 0.5 ? `0 0 18px ${alpha(c.accent, 0.6)}` : "none" }}>{code.slice(0, shared)}</span>
      <span style={{ color: ink(0.5) }}>{code.slice(shared)}</span>
    </span>
  </div>
);
export const Prefix: React.FC = () => {
  const f = useCurrentFrame();
  const tStart = r("prefix", "start");
  const hl = prog(f, tStart - 4, 10);
  return (
    <>
      <div style={{ position: "absolute", left: 60, right: 60, top: 236, textAlign: "center", opacity: prog(f, 0, 6) }}>
        <Mono size={28} color={c.accent} weight={700} spacing={5}>06 / THE CLEVER PART</Mono>
      </div>
      <StatTiles
        headline="Same start = close"
        tiles={[
          { value: "1", label: "LETTER · 5,000 KM" },
          { value: "6", label: "LETTERS · 1 KM" },
          { value: "12", label: "LETTERS · 4 CM" },
        ]}
      />
      <Mono size={22} color={c.muted} weight={700} spacing={3} style={{ position: "absolute", left: 60, top: 800 }}>CODES FOR REAL PLACES · SHARED START IN COLOUR</Mono>
      <CodeRow label="YOU" dist="MINAR-E-PAKISTAN" code={CODE} shared={6} p={pop(f, 4, 200, 14)} hl={hl} top={850} />
      <CodeRow label="RIDER" dist="508 M AWAY" code="ttsgdzenpyzu" shared={6} p={pop(f, 8, 200, 14)} hl={hl} top={984} />
      <CodeRow label="KARACHI" dist="1,031 KM AWAY" code="tkrtt83tkwjf" shared={1} p={pop(f, 12, 200, 14)} hl={hl} top={1118} />
    </>
  );
};

/* -------------------------------------------------------------------- 07 search */
const INDEX_ROWS = ["ttsgdx34qeeg", "ttsgdy8sfd93", "ttsgdz0dppx1", "ttsgdz53pn2k", "ttsgdzdcjsex", "ttsgdzenpyzu", "ttsgdzh1cgku", "ttsgenqtedtw", "ttsgep1gcnub"];
export const Search: React.FC = () => {
  const f = useCurrentFrame();
  const tPrefix = r("search", "prefix");
  const tFast = r("search", "fast");
  const hl = prog(f, tPrefix - 4, 10);
  const fast = pop(f, tFast - 6, 210, 12);
  return (
    <>
      <Headline kicker="07 / THE SEARCH" title="Just a" accent="prefix search" p={prog(f, 0, 6)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 430, height: 130, ...card(0.2 + hl * 0.3), padding: "0 30px", boxSizing: "border-box", display: "flex", alignItems: "center", opacity: prog(f, 0, 5) }}>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 600, fontSize: 40 }}>
          <span style={{ color: c.alt }}>WHERE</span><span style={{ color: c.text }}> hash </span><span style={{ color: c.alt }}>LIKE</span>
          <span style={{ color: c.accent }}> 'ttsgdz%'</span>
        </span>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 590, height: 650, ...card(0.12), padding: "22px 30px", boxSizing: "border-box", opacity: prog(f, 0, 5) }}>
        <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 12 }}>
          <Mono size={24} color={c.text} weight={700} spacing={3}>SORTED INDEX</Mono>
          {fast > 0.05 ? <span style={{ opacity: fast, transform: `scale(${lerp(0.9, 1, Math.min(1, fast))})`, display: "inline-block" }}><Badge text="ONE RANGE · NO FULL SCAN" solid size={22} /></span> : <Mono size={24} color={c.muted} weight={700} spacing={2}>RIDERS</Mono>}
        </div>
        {INDEX_ROWS.map((code, i) => {
          const match = code.startsWith("ttsgdz");
          const on = match ? hl : 0;
          return (
            <div key={code} style={{ height: 60, display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 16px", borderRadius: 12, background: alpha(c.accent, 0.13 * on), border: `2px solid ${on > 0.5 ? alpha(c.accent, 0.6) : "transparent"}`, marginBottom: 2, opacity: pop(f, 2 + i, 220, 16) }}>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 38, letterSpacing: 2 }}>
                <span style={{ color: on > 0.5 ? c.accent : ink(0.75) }}>{code.slice(0, 6)}</span>
                <span style={{ color: ink(0.4) }}>{code.slice(6)}</span>
              </span>
              <Mono size={22} color={on > 0.5 ? c.accent : c.muted} weight={700} spacing={2}>{on > 0.5 ? "NEAR ✓" : `rider ${String(100 + i * 37)}`}</Mono>
            </div>
          );
        })}
      </div>
    </>
  );
};

/* --------------------------------------------------------------------- 08 twist */
export const Twist: React.FC = () => {
  const f = useCurrentFrame();
  const tGreen = r("twist", "greenwich");
  const t14 = r("twist", "14");
  const tCodes = r("twist", "codes");
  const tG = r("twist", "g");
  const tU = r("twist", "u");
  const tNothing = r("twist", "nothing");
  const people = pop(f, 4, 200, 14);
  const dist = prog(f, t14 - 4, 10);
  const codes = Math.max(prog(f, 6, 10) * 0.85, prog(f, tCodes - 4, 10));
  const g = prog(f, tG - 3, 6);
  const u = prog(f, tU - 3, 6);
  const meridian = prog(f, Math.min(tGreen - 6, 6), 10);
  const Person: React.FC<{ x: number; col: string }> = ({ x, col }) => (
    <div style={{ position: "absolute", left: x - 34, top: 150, width: 68, opacity: people, transform: `translateY(${(1 - Math.min(1, people)) * 20}px)` }}>
      <svg width="68" height="100" viewBox="0 0 24 34" fill="none" stroke={col} strokeWidth="2" strokeLinecap="round"><circle cx="12" cy="6" r="4.5" /><path d="M4 32v-9a8 8 0 0 1 16 0v9" /></svg>
    </div>
  );
  const CodeCard: React.FC<{ x: number; code: string; lit: number; side: string }> = ({ x, code, lit, side }) => (
    <div style={{ position: "absolute", left: x, top: 340, width: 400, height: 200, ...plate(lit > 0.5 ? c.red : ink(0.2)), boxSizing: "border-box", padding: "18px 22px", opacity: codes, transform: `translateY(${(1 - codes) * 16}px)` }}>
      <Mono size={22} color={c.muted} weight={700} spacing={3}>{side}</Mono>
      <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 46, marginTop: 22, letterSpacing: 1 }}>
        <span style={{ color: c.red, fontSize: lerp(46, 70, lit), textShadow: lit > 0.5 ? `0 0 20px ${alpha(c.red, 0.6)}` : "none" }}>{code[0]}</span>
        <span style={{ color: ink(0.7) }}>{code.slice(1)}</span>
      </div>
    </div>
  );
  return (
    <>
      <Headline kicker="08 / THE CATCH" title="Close, but" accent="no match" p={prog(f, 0, 6)} />
      <div style={{ position: "absolute", left: 60, top: 430, width: 960, height: 600, ...card(0.12), overflow: "hidden", opacity: prog(f, 0, 5) }}>
        <div style={{ position: "absolute", left: 479, top: 0, width: 3, height: 600 * meridian, background: c.amber, boxShadow: `0 0 16px ${alpha(c.amber, 0.7)}` }} />
        <div style={{ position: "absolute", left: 500, top: 24, opacity: meridian, ...plate(c.amber), padding: "4px 14px" }}><Mono size={22} color={c.amber} weight={700} spacing={3}>0° LONGITUDE · GREENWICH</Mono></div>
        <Person x={380} col={c.alt} />
        <Person x={580} col={c.alt} />
        <div style={{ position: "absolute", left: 380, top: 280, width: 200, height: 3, background: alpha(c.text, dist), transformOrigin: "left", transform: `scaleX(${dist})` }} />
        <div style={{ position: "absolute", left: 380, width: 200, top: 290, textAlign: "center", opacity: dist }}><Mono size={28} color={c.text} weight={700} spacing={2}>14 m</Mono></div>
        <CodeCard x={40} code="gcpuzgrbmdmr" lit={g} side="WEST SIDE" />
        <CodeCard x={520} code="u10hb520666x" lit={u} side="EAST SIDE" />
      </div>
      <StampSlam text="0 LETTERS SHARED" at={tNothing - 6} top={1080} rotate={-5} />
    </>
  );
};

/* ----------------------------------------------------------------------- 09 fix */
const NEIGH = [["ttsgf8", "ttsgfb", "ttsgg0"], ["ttsgdx", "ttsgdz", "ttsgep"], ["ttsgdw", "ttsgdy", "ttsgen"]];
export const Fix: React.FC = () => {
  const f = useCurrentFrame();
  const t8 = r("fix", "8");
  const order = [[0, 0], [0, 1], [0, 2], [1, 2], [2, 2], [2, 1], [2, 0], [1, 0]];
  const total = prog(f, t8 + 16, 10);
  return (
    <>
      <Headline kicker="09 / THE FIX" title="Your box" accent="+ 8 more" p={prog(f, 0, 6)} />
      {NEIGH.map((row, ri) =>
        row.map((code, ci) => {
          const center = ri === 1 && ci === 1;
          const oi = order.findIndex(([a, b]) => a === ri && b === ci);
          const lit = center ? 1 : prog(f, t8 - 6 + oi * 2, 6);
          return (
            <div key={code} style={{ position: "absolute", left: 60 + ci * 324, top: 430 + ri * 196, width: 300, height: 178, ...card(center ? 0.6 : lit * 0.35, center ? c.accent : c.alt), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 10, opacity: prog(f, 0, 5) }}>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 48, letterSpacing: 2, color: center ? c.accent : lit > 0.5 ? c.alt : ink(0.45) }}>{code}</span>
              <Mono size={22} color={center ? c.accent : lit > 0.5 ? c.alt : c.muted} weight={700} spacing={3}>{center ? "● YOU" : lit > 0.5 ? "CHECKED ✓" : "NEIGHBOUR"}</Mono>
            </div>
          );
        }),
      )}
      <div style={{ position: "absolute", left: 60, right: 60, top: 1040, height: 200, ...card(total * 0.5), display: "flex", alignItems: "center", justifyContent: "center", gap: 28, opacity: prog(f, 0, 5) }}>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 64, color: c.accent }}>1</span>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 64, color: c.muted }}>+</span>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 64, color: c.alt }}>8</span>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 64, color: c.muted }}>=</span>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 64, color: c.text }}>9 boxes</span>
      </div>
    </>
  );
};

/* ---------------------------------------------------------------------- 10 real */
export const Real: React.FC = () => {
  const f = useCurrentFrame();
  const tRedis = r("real", "redis");
  const t52 = r("real", "52-bit");
  const t9 = r("real", "9");
  const p1 = pop(f, Math.min(tRedis, 3), 190, 14);
  const p2 = pop(f, 8, 190, 14);
  const tag1 = prog(f, t52 - 4, 8);
  const tag2 = prog(f, t9 - 4, 8);
  const Code: React.FC<{ parts: [string, string][] }> = ({ parts }) => (
    <div style={{ background: brand.t.code, borderRadius: 16, padding: "16px 24px", border: `1px solid ${ink(0.08)}`, fontFamily: brand.font.mono, fontWeight: 500, fontSize: 32, lineHeight: 1.35, whiteSpace: "pre-wrap" }}>
      {parts.map(([t, col], k) => <span key={k} style={{ color: col }}>{t}</span>)}
    </div>
  );
  return (
    <>
      <Headline kicker="10 / IN THE REAL WORLD" title="Inside" accent="Redis" p={prog(f, 0, 6)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 430, height: 250, ...card(tag1 * 0.5), padding: "22px 30px", boxSizing: "border-box", display: "flex", flexDirection: "column", justifyContent: "space-between", opacity: p1, transform: `translateX(${(1 - Math.min(1, p1)) * 80}px)` }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={28} color={c.accent} weight={700} spacing={3}>ADD A RIDER</Mono>
          <Badge text="52-BIT GEOHASH" size={22} solid={tag1 > 0.5} />
        </div>
        <Code parts={[["GEOADD ", c.alt], ["riders ", c.text], ["74.3095 31.5925 ", c.accent], ["rider:7", c.text]]} />
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 710, height: 300, ...card(tag2 * 0.5), padding: "22px 30px", boxSizing: "border-box", display: "flex", flexDirection: "column", justifyContent: "space-between", opacity: p2, transform: `translateX(${(1 - Math.min(1, p2)) * 80}px)` }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={28} color={c.accent} weight={700} spacing={3}>WHO IS NEAR?</Mono>
          <Badge text="SEARCHES 9 BOXES" size={22} solid={tag2 > 0.5} />
        </div>
        <Code parts={[["GEOSEARCH ", c.alt], ["riders FROMLONLAT ", c.text], ["74.3095 31.5925", c.accent], ["\nBYRADIUS 2 km ASC", c.text]]} />
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1040, height: 200, ...card(0.12), padding: "0 30px", boxSizing: "border-box", display: "flex", alignItems: "center", gap: 30, opacity: pop(f, 12, 190, 14) }}>
        <div style={{ display: "grid", gridTemplateColumns: "repeat(3, 34px)", gap: 6 }}>
          {Array.from({ length: 9 }, (_, i) => <div key={i} style={{ width: 34, height: 34, borderRadius: 6, background: i === 4 ? c.accent : alpha(c.alt, 0.25 + 0.6 * prog(f, t9 - 4 + i, 4)) }} />)}
        </div>
        <div>
          <Mono size={26} color={c.text} weight={700} spacing={2}>A sorted set, scored by geohash</Mono>
          <Mono size={22} color={c.muted} weight={700} spacing={2} style={{ display: "block", marginTop: 8 }}>REDIS DOCS: "1 + 8 AREAS"</Mono>
        </div>
      </div>
    </>
  );
};

/* --------------------------------------------------------------------- 11 recap */
export const Recap: React.FC = () => (
  <RecapRows
    kicker="11 / RECAP"
    title="Four"
    accent="steps"
    rows={[
      { at: 2, n: "1", t: "CUT THE WORLD IN HALF", s: "east or west · north or south", col: c.accent },
      { at: 5, n: "2", t: "AGAIN AND AGAIN", s: "60 cuts · a 4 cm box", col: c.alt },
      { at: 8, n: "3", t: "BITS INTO LETTERS", s: "5 bits each · 12 letters", col: c.amber },
      { at: 11, n: "4", t: "SEARCH BY PREFIX", s: "+ the 8 boxes around you", col: c.accent },
    ]}
  />
);

export const Cta: React.FC = () => <CtaScene kicker="12 / YOUR TURN" line1="Where would" accent="you use it?" typedText="Find nearby riders" tComment={r("cta", "comment")} tFollow={r("cta", "follow")} />;
