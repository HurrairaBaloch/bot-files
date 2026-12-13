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
   - JPEG typically achieves 10:1 compression (Wikipedia: JPEG).
   - 12 MP x 3 bytes (8-bit R,G,B) = 36,000,000 bytes = 36 MB raw; 36 / 10 = 3.6 MB.
   - Colour is split into brightness (Y') + colour (Cb, Cr); eyes see more detail in brightness;
     colour is most commonly stored at half width and half height (4:2:0) = 1 colour per 4 pixels (Wikipedia: JPEG, Chroma subsampling).
     4:2:0 data = 12 MB Y + 3 MB Cb + 3 MB Cr = 18 MB (computed).
   - 8x8 blocks; the DCT turns each block into a mix of 64 patterns (basis functions) (Wikipedia: JPEG, DCT).
   - Quantization: high-frequency (busy) parts are divided and rounded; many become zero (Wikipedia: JPEG).
   - Entropy coding: zigzag + run-length for zeros + Huffman (lossless) (Wikipedia: JPEG, Huffman coding). */

/* ------------------------------------------------------------------ icons */
export const Svg: React.FC<{ d: string; col: string; size?: number; sw?: number }> = ({ d, col, size = 64, sw = 1.8 }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={col} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>
);
export const I = {
  image: "M4 4h16v16H4zM4 16l5-5 4 4 3-3 4 4M15.5 8.5a1 1 0 1 0 0 .01",
  file: "M6 2h8l4 4v16H6zM14 2v4h4",
  eye: "M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12zM12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6z",
  grid: "M4 4h16v16H4zM4 12h16M12 4v16",
  wave: "M2 12c2-6 4-6 6 0s4 6 6 0 4-6 6 0",
  zero: "M12 4c3.5 0 5 3.6 5 8s-1.5 8-5 8-5-3.6-5-8 1.5-8 5-8z",
  pack: "M4 7l8-4 8 4v10l-8 4-8-4zM4 7l8 4 8-4M12 11v10",
  check: "M5 12l5 5L20 7",
  arrow: "M5 12h14M13 6l6 6-6 6",
  down: "M12 4v14M6 12l6 6 6-6",
};

/** Dark plate so red type always has contrast. */
const plate = (col: string): React.CSSProperties => ({ background: alpha("#000000", 0.75), border: `2px solid ${col}`, borderRadius: 14, padding: "8px 18px" });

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

/* ------------------------------------------------------- the pixel "photo" */
const COLS = 32;
const ROWS = 20;
type RGB = [number, number, number];
const clamp255 = (v: number) => Math.max(0, Math.min(255, Math.round(v)));
/** A tiny landscape (sky, sun, hills, grass), one RGB value per pixel. */
const pix = (x: number, y: number): RGB => {
  const sx = x - 24, sy = y - 5;
  if (sx * sx + sy * sy <= 8) return [255, 205, 90];
  const hill = 10.5 + 2.4 * Math.sin(x * 0.42) + 1.4 * Math.sin(x * 1.1 + 1);
  if (y >= 15) { const n = ((x * 7 + y * 13) % 5) * 6; return [70 + n, 150 + n, 60]; }
  if (y >= hill) { const n = (y - hill) * 6; return [96 - n, 112 - n, 132 - n]; }
  const t = y / 12;
  return [lerp(38, 140, t), lerp(66, 182, t), lerp(128, 226, t)];
};
const luma = ([r, g, b]: RGB) => 0.299 * r + 0.587 * g + 0.114 * b;
const toHex = ([r, g, b]: RGB) => `rgb(${clamp255(r)},${clamp255(g)},${clamp255(b)})`;
/** Colour only (brightness held at a middle grey). */
const chromaOnly = (p: RGB): RGB => { const y = luma(p); return [p[0] - y + 128, p[1] - y + 128, p[2] - y + 128]; };
const avg2 = (x: number, y: number): RGB => {
  const x0 = x - (x % 2), y0 = y - (y % 2);
  const ps = [pix(x0, y0), pix(x0 + 1, y0), pix(x0, y0 + 1), pix(x0 + 1, y0 + 1)];
  return [0, 1, 2].map((k) => ps.reduce((a, p) => a + p[k], 0) / 4) as RGB;
};

export const Photo: React.FC<{ w: number; mode?: "rgb" | "luma" | "chroma"; grid8?: number; hiBlock?: number; reveal?: number }> = ({ w, mode = "rgb", grid8 = 0, hiBlock = 0, reveal = 1 }) => {
  const cell = w / COLS;
  const h = cell * ROWS;
  const rects: React.ReactNode[] = [];
  for (let y = 0; y < ROWS; y++) {
    for (let x = 0; x < COLS; x++) {
      let col: string;
      if (mode === "luma") { const l = luma(pix(x, y)); col = toHex([l, l, l]); }
      else if (mode === "chroma") col = toHex(chromaOnly(avg2(x, y)));
      else col = toHex(pix(x, y));
      rects.push(<rect key={`${x}-${y}`} x={x * cell} y={y * cell} width={cell + 0.6} height={cell + 0.6} fill={col} opacity={reveal} />);
    }
  }
  return (
    <svg width={w} height={h} viewBox={`0 0 ${w} ${h}`} style={{ display: "block", borderRadius: 10 }}>
      {rects}
      {grid8 > 0 && [8, 16, 24].map((x) => <line key={`v${x}`} x1={x * cell} y1={0} x2={x * cell} y2={h * grid8} stroke={c.accent} strokeWidth={2.5} />)}
      {grid8 > 0 && [8, 16].map((y) => <line key={`h${y}`} x1={0} y1={y * cell} x2={w * grid8} y2={y * cell} stroke={c.accent} strokeWidth={2.5} />)}
      {hiBlock > 0 && <rect x={16 * cell} y={8 * cell} width={8 * cell} height={8 * cell} fill="none" stroke={c.text} strokeWidth={4} opacity={hiBlock} />}
    </svg>
  );
};
/** The highlighted 8x8 block (x 16-23, y 8-15), as brightness. */
const Block8: React.FC<{ cell: number; p?: number }> = ({ cell, p = 1 }) => (
  <svg width={cell * 8} height={cell * 8} viewBox={`0 0 ${cell * 8} ${cell * 8}`} style={{ display: "block", borderRadius: 8, outline: `3px solid ${c.text}` }}>
    {Array.from({ length: 64 }, (_, i) => {
      const x = i % 8, y = Math.floor(i / 8);
      const l = luma(pix(16 + x, 8 + y));
      return <rect key={i} x={x * cell} y={y * cell} width={cell - 1} height={cell - 1} fill={toHex([l, l, l])} opacity={p} />;
    })}
  </svg>
);
/** One DCT basis pattern (u, v) drawn as an 8x8 grey tile. */
const Pattern: React.FC<{ u: number; v: number; size: number; on: number; col?: string }> = ({ u, v, size, on, col }) => {
  const cell = size / 8;
  return (
    <svg width={size} height={size} viewBox={`0 0 ${size} ${size}`} style={{ display: "block", borderRadius: 8, outline: `2px solid ${on > 0.5 ? col ?? c.accent : ink(0.15)}` }}>
      {Array.from({ length: 64 }, (_, i) => {
        const x = i % 8, y = Math.floor(i / 8);
        const val = Math.cos(((2 * x + 1) * u * Math.PI) / 16) * Math.cos(((2 * y + 1) * v * Math.PI) / 16);
        const g = 128 + 120 * val;
        return <rect key={i} x={x * cell} y={y * cell} width={cell + 0.5} height={cell + 0.5} fill={toHex([g, g, g])} opacity={lerp(0.35, 1, on)} />;
      })}
    </svg>
  );
};

/* ---------------------------------------------------------------- 01 hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const t10 = wf("hook", "10");
  const tSmaller = wf("hook", "smaller");
  const big = 1 + 0.07 * Math.max(0, 1 - Math.abs(f - t10 - 3) / 10);
  const shrink = prog(f, t10 - 4, 14);
  const ok = prog(f, tSmaller - 2, 6);
  const size = (36 - 32.4 * shrink).toFixed(1).replace(".0", "");
  return (
    <>
      <div style={{ position: "absolute", left: 60, right: 60, top: 262 }}>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28, letterSpacing: 5, color: c.accent, marginBottom: 12 }}>01 / YOUR PHOTOS</div>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 76, letterSpacing: -2, color: c.text, lineHeight: 1.02 }}>
          How JPEG<span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 88, marginLeft: 18, letterSpacing: -1 }}>works</span>
        </div>
      </div>
      {/* the big number, on screen from frame 0 */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 420, height: 190, ...card(0.55), display: "flex", alignItems: "center", gap: 30, padding: "0 34px", boxSizing: "border-box" }}>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 130, letterSpacing: -6, color: c.accent, lineHeight: 1, transform: `scale(${big})`, transformOrigin: "left center", whiteSpace: "nowrap" }}>10×</div>
        <div>
          <Mono size={22} color={c.muted} weight={700} spacing={3}>SMALLER PHOTO</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 56, color: c.text, letterSpacing: -2, lineHeight: 1.1, whiteSpace: "nowrap" }}>36 MB → 3.6 MB</div>
        </div>
      </div>
      {/* raw vs jpeg: same picture, one tenth of the size */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 640, height: 440, ...card(0.15 + 0.4 * ok), padding: "68px 30px 0", boxSizing: "border-box", display: "flex", gap: 30 }}>
        <div style={{ position: "absolute", left: 28, top: 20 }}><Chip text="WIKIPEDIA: JPEG ≈ 10:1" col={c.accent} p={1} size={22} /></div>
        {[
          { k: "RAW PHOTO", s: "36 MB", w: 1, on: false },
          { k: "JPEG", s: `${size} MB`, w: 1 - 0.9 * shrink, on: true },
        ].map((r) => (
          <div key={r.k} style={{ flex: 1 }}>
            <Photo w={435} />
            <div style={{ display: "flex", justifyContent: "space-between", marginTop: 14 }}>
              <Mono size={22} color={r.on ? c.accent : c.muted} weight={700} spacing={3}>{r.k}</Mono>
              <Mono size={22} color={c.text} weight={700} spacing={1}>{r.s}</Mono>
            </div>
            <div style={{ height: 16, borderRadius: 8, background: ink(0.1), marginTop: 10 }}>
              <div style={{ width: `${r.w * 100}%`, height: 16, borderRadius: 8, background: r.on ? c.accent : ink(0.45) }} />
            </div>
          </div>
        ))}
      </div>
      <StampSlam text="LOOKS THE SAME ✓" at={tSmaller - 2} rotate={-6} top={1140} />
    </>
  );
};

/* ------------------------------------------------------------- 02 problem */
export const Problem: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("problem").startFrame;
  const tMp = wf("problem", "megapixel") - s0;
  const tPix = wf("problem", "pixels") - s0;
  const t3 = wf("problem", "3") - s0;
  const t36 = wf("problem", "36") - s0;
  const box = pop(f, -4, 200, 14);
  const zoom = prog(f, tPix - 6, 12);
  const by = prog(f, t3 - 3, 8);
  const mp = prog(f, tMp - 3, 8);
  const r36 = pop(f, t36 - 3, 220, 12);
  const zp = pix(6, 9);
  return (
    <>
      <Headline kicker="02 / THE SIZE" title="Each pixel costs" accent="3 bytes" p={prog(f, -4, 10)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 430, height: 400, ...card(0.1 + 0.4 * by), padding: "26px 28px", boxSizing: "border-box", opacity: Math.min(1, box), transform: `scale(${lerp(0.95, 1, Math.min(1, box))})`, display: "flex", gap: 28, alignItems: "center" }}>
        <div style={{ position: "relative" }}>
          <Photo w={420} />
          {/* zoom box on one pixel area */}
          <div style={{ position: "absolute", left: 4 * 420 / COLS, top: 7 * 420 / COLS, width: 4 * 420 / COLS, height: 4 * 420 / COLS, border: `3px solid ${c.text}`, borderRadius: 4, opacity: zoom }} />
          <div style={{ marginTop: 16 }}><Mono size={22} color={mp > 0.5 ? c.accent : c.muted} weight={700} spacing={3}>12 MILLION PIXELS</Mono></div>
        </div>
        <div style={{ flex: 1, display: "flex", flexDirection: "column", alignItems: "center", gap: 16, opacity: lerp(0.35, 1, zoom) }}>
          <svg width={200} height={200} viewBox="0 0 200 200" style={{ display: "block", borderRadius: 12 }}>
            {Array.from({ length: 16 }, (_, i) => {
              const x = i % 4, y = Math.floor(i / 4);
              return <rect key={i} x={x * 50} y={y * 50} width={48} height={48} fill={toHex(pix(4 + x, 7 + y))} stroke={x === 2 && y === 2 ? c.text : "none"} strokeWidth={5} />;
            })}
          </svg>
          <div style={{ display: "flex", gap: 8 }}>
            {[["R", zp[0], "#FF6B6B"], ["G", zp[1], "#6BDB6B"], ["B", zp[2], "#6BA8FF"]].map(([k, v, col], i) => (
              <div key={String(k)} style={{ width: 92, height: 70, borderRadius: 14, background: brand.t.code, border: `2px solid ${prog(f, t3 - 3 + i * 3, 6) > 0.5 ? String(col) : ink(0.12)}`, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center" }}>
                <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 18, color: String(col) }}>{k}</span>
                <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, color: c.text }}>{Math.round(Number(v))}</span>
              </div>
            ))}
          </div>
          <div style={{ opacity: Math.min(1, by) }}><Chip text="1 PIXEL = 3 BYTES" col={c.accent} p={by} solid size={20} /></div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 140, top: 860, height: 300, ...card(Math.min(1, r36) * 0.6), padding: "26px 30px", boxSizing: "border-box", opacity: Math.min(1, box) }}>
        <Mono size={22} color={c.accent} weight={700} spacing={4}>RAW SIZE</Mono>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 36, color: c.text, marginTop: 16, whiteSpace: "nowrap" }}>
          <span style={{ opacity: lerp(0.35, 1, mp) }}>12,000,000</span>
          <span style={{ color: c.muted }}> × </span>
          <span style={{ opacity: lerp(0.35, 1, by) }}>3 bytes</span>
        </div>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 104, color: r36 > 0.5 ? c.accent : ink(0.3), letterSpacing: -4, lineHeight: 1, marginTop: 18, whiteSpace: "nowrap", transform: `scale(${lerp(0.9, 1, Math.min(1, r36))})`, transformOrigin: "left center" }}>= 36 MB</div>
      </div>
    </>
  );
};

/* ------------------------------------------------------------ 03 question */
export const Question: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("question").startFrame;
  const t36 = wf("question", "3.6") - s0;
  const tFine = wf("question", "fine") - s0;
  const tLets = wf("question", "lets") - s0;
  const box = pop(f, -4, 200, 14);
  const q1 = prog(f, t36 - 3, 8);
  const q2 = prog(f, tFine - 3, 8);
  const go = prog(f, tLets - 3, 10);
  return (
    <>
      <Headline kicker="03 / THE QUESTION" title="10× smaller, still" accent="fine?" p={prog(f, -4, 10)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 450, height: 300, ...card(0.15), display: "flex", alignItems: "center", gap: 30, padding: "0 34px", boxSizing: "border-box", opacity: Math.min(1, box) }}>
        <div style={{ width: 190, height: 190, borderRadius: 40, background: brand.t.code, border: `3px solid ${c.accent}`, display: "flex", alignItems: "center", justifyContent: "center" }}>
          <Svg d={I.image} col={c.accent} size={116} sw={1.5} />
        </div>
        <div style={{ flex: 1, display: "flex", flexDirection: "column", gap: 26 }}>
          {[
            { t: "36 MB → 3.6 MB…", p: q1 },
            { t: "…still looks fine?", p: q2 },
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
          {["COLOR", "8×8", "PATTERNS", "ZERO"].map((s, i) => {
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
  const s0 = sceneOf("color").startFrame;
  const bS = sceneOf("blocks").startFrame - s0;
  const pS = sceneOf("patterns").startFrame - s0;
  const w = (sc: string, word: string, n = 0) => wf(sc, word, n) - s0;
  const tBright = w("color", "brightness");
  const tColor = w("color", "color");
  const tBetter = w("color", "better");
  const tFour = w("color", "4");
  const tCut = w("blocks", "cut");
  const t8 = w("blocks", "8");
  const t64 = w("blocks", "64");
  const tRecipe = w("patterns", "recipe");
  const tStripe = w("patterns", "stripe");
  const tSmooth = w("patterns", "smooth");
  const tBusy = w("patterns", "busy");
  const tDct = w("patterns", "dct");
  const h1 = Math.min(prog(f, -4, 10), 1 - prog(f, bS - 5, 4));
  const h2 = Math.min(prog(f, bS - 1, 6), 1 - prog(f, pS - 5, 4));
  const h3 = prog(f, pS - 1, 6);
  const ghost = (i: number) => pop(f, -4 + i * 2, 200, 15);
  const act = [prog(f, -2, 8), prog(f, bS - 2, 8), prog(f, pS - 2, 8)];
  const dim = [1 - 0.35 * prog(f, bS, 10), 1 - 0.35 * prog(f, pS, 10), 1];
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
  const arrow = (on: number) => <div style={{ opacity: lerp(0.3, 1, on) }}><Svg d={I.arrow} col={on > 0.5 ? c.accent : c.muted} size={34} sw={2.4} /></div>;
  // row 1: photo -> brightness (full detail) + colour (1 per 4 pixels)
  const brP = prog(f, tBright - 4, 10);
  const coP = prog(f, tColor - 4, 10);
  const beP = pop(f, tBetter - 3, 220, 12);
  const fourP = pop(f, tFour - 3, 220, 12);
  // row 2: 8x8 grid drawn over the photo, one block zoomed
  const gridP = prog(f, tCut - 2, 14);
  const blkP = prog(f, t8 - 3, 10);
  const p64 = pop(f, t64 - 3, 220, 12);
  // row 3: block -> recipe of patterns
  const reP = prog(f, tRecipe - 3, 8);
  const stP = (k: number) => prog(f, tStripe - 3 + k * 3, 8);
  const smP = prog(f, tSmooth - 3, 8);
  const buP = prog(f, tBusy - 3, 8);
  const dcP = pop(f, tDct - 3, 220, 12);
  const pats = [
    { u: 0, v: 0, wgt: "×52" }, { u: 1, v: 0, wgt: "×9" }, { u: 0, v: 1, wgt: "×6" },
    { u: 2, v: 1, wgt: "×0.4" }, { u: 5, v: 4, wgt: "×0.2" }, { u: 7, v: 7, wgt: "×0.1" },
  ];
  return (
    <>
      <Headline kicker="04 / STEP 1" title="Split off the" accent="color" p={h1} />
      <Headline kicker="05 / STEP 2" title="Cut 8×8" accent="blocks" p={h2} />
      <Headline kicker="06 / STEP 3" title="Mix stripe" accent="patterns" p={h3} />

      {/* STEP 1 */}
      <div style={rowStyle(0)}>
        {label(0, "BRIGHTNESS + COLOR", I.eye)}
        <div style={{ display: "flex", alignItems: "center", gap: 12 }}>
          <Photo w={150} />
          {arrow(brP)}
          <div style={{ opacity: lerp(0.3, 1, brP) }}><Photo w={150} mode="luma" /></div>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: coP > 0.5 ? c.accent : ink(0.3) }}>+</span>
          <div style={{ opacity: lerp(0.3, 1, coP) }}><Photo w={150} mode="chroma" /></div>
          <div style={{ display: "flex", flexDirection: "column", gap: 10, marginLeft: 8 }}>
            <span style={{ opacity: Math.max(0.3, Math.min(1, beP)) }}><Chip text="EYES: BRIGHTNESS ✓" col={c.accent} p={Math.max(0.3, beP)} size={18} /></span>
            <span style={{ opacity: Math.max(0.3, Math.min(1, fourP)) }}><Chip text="1 COLOR / 4 PIXELS" col={c.accent} p={Math.max(0.3, fourP)} solid size={18} /></span>
          </div>
        </div>
        <div style={{ display: "flex", gap: 12, marginTop: 8 }}>
          <span style={{ width: 150 }}><Mono size={16} color={c.muted} weight={700} spacing={2}>PHOTO</Mono></span>
          <span style={{ width: 34 }} />
          <span style={{ width: 150 }}><Mono size={16} color={brP > 0.5 ? c.text : c.muted} weight={700} spacing={2}>BRIGHTNESS</Mono></span>
          <span style={{ width: 24 }} />
          <span style={{ width: 150 }}><Mono size={16} color={coP > 0.5 ? c.text : c.muted} weight={700} spacing={2}>COLOR</Mono></span>
        </div>
      </div>

      {/* STEP 2 */}
      <div style={rowStyle(1)}>
        {label(1, "8 × 8 BLOCKS", I.grid)}
        <div style={{ display: "flex", alignItems: "center", gap: 18 }}>
          <Photo w={224} grid8={gridP} hiBlock={blkP} />
          {arrow(blkP)}
          <div style={{ opacity: lerp(0.3, 1, blkP), transform: `scale(${lerp(0.85, 1, blkP)})` }}><Block8 cell={16} /></div>
          <div style={{ display: "flex", flexDirection: "column", gap: 8, marginLeft: 6 }}>
            <Mono size={18} color={c.muted} weight={700} spacing={2}>ONE BLOCK</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 48, color: p64 > 0.5 ? c.accent : ink(0.35), letterSpacing: -2, lineHeight: 1, whiteSpace: "nowrap" }}>64 pixels</div>
            <Mono size={18} color={c.muted} weight={700} spacing={2}>8 × 8 = 64</Mono>
          </div>
        </div>
      </div>

      {/* STEP 3 */}
      <div style={rowStyle(2)}>
        {label(2, "BLOCK = RECIPE OF PATTERNS", I.wave)}
        <div style={{ display: "flex", alignItems: "flex-start", gap: 12 }}>
          {pats.map((pt, k) => {
            const busy = k >= 3;
            const on = Math.min(stP(k), 1) * (busy ? lerp(0.6, 1, buP) : lerp(0.75, 1, smP));
            const hi = busy ? buP : smP;
            return (
              <div key={k} style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 6, opacity: Math.max(0.3, reP) }}>
                <Pattern u={pt.u} v={pt.v} size={76} on={on} col={busy && buP > 0.5 ? c.amber : c.accent} />
                <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 20, color: hi > 0.5 ? (busy ? c.amber : c.accent) : ink(0.5) }}>{pt.wgt}</span>
              </div>
            );
          })}
          <div style={{ marginLeft: 8, display: "flex", flexDirection: "column", gap: 6, opacity: Math.max(0.3, Math.min(1, dcP)) }}>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 46, color: dcP > 0.5 ? c.accent : ink(0.35), letterSpacing: -1, lineHeight: 1 }}>DCT</div>
            <Mono size={15} color={c.muted} weight={700} spacing={1}>discrete cosine</Mono>
            <Mono size={15} color={c.muted} weight={700} spacing={1}>transform</Mono>
          </div>
        </div>
        <div style={{ display: "flex", gap: 10, marginTop: 6 }}>
          <span style={{ opacity: Math.max(0.3, smP) }}><Mono size={16} color={smP > 0.5 ? c.accent : c.muted} weight={700} spacing={2}>← SMOOTH</Mono></span>
          <span style={{ width: 196 }} />
          <span style={{ opacity: Math.max(0.3, buP) }}><Mono size={16} color={buP > 0.5 ? c.amber : c.muted} weight={700} spacing={2}>BUSY →</Mono></span>
        </div>
      </div>
    </>
  );
};

/* -------------------------------------------------------------- 07 twist */
export const Twist: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("twist").startFrame;
  const tBlocks = wf("twist", "blocks") - s0;
  const tNothing = wf("twist", "nothing") - s0;
  const tBig = wf("twist", "big") - s0;
  const box = pop(f, -4, 200, 14);
  const bl = prog(f, tBlocks - 3, 8);
  const no = pop(f, tNothing - 3, 220, 12);
  const bg = pop(f, tBig - 3, 220, 12);
  const rows = [
    { k: "RAW PHOTO", v: "36 MB", w: 1, p: 1, bad: false },
    { k: "AFTER STEP 1", v: "18 MB", w: 0.5, p: 1, bad: false },
    { k: "AFTER STEPS 2-3", v: "18 MB", w: 0.5, p: bl, bad: true },
  ];
  return (
    <>
      <Headline kicker="07 / BUT WAIT" title="Still" accent="big?" p={prog(f, -4, 10)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 430, height: 460, ...card(0.1 + 0.35 * Math.min(1, no), c.amber), padding: "26px 30px", boxSizing: "border-box", opacity: Math.min(1, box) }}>
        <Mono size={22} color={c.accent} weight={700} spacing={4}>FILE SIZE SO FAR</Mono>
        <div style={{ display: "flex", flexDirection: "column", gap: 26, marginTop: 26 }}>
          {rows.map((r) => (
            <div key={r.k} style={{ opacity: lerp(0.35, 1, r.p) }}>
              <div style={{ display: "flex", justifyContent: "space-between" }}>
                <Mono size={22} color={r.bad && r.p > 0.5 ? c.amber : c.muted} weight={700} spacing={3}>{r.k}</Mono>
                <Mono size={26} color={c.text} weight={700} spacing={1}>{r.v}</Mono>
              </div>
              <div style={{ height: 26, borderRadius: 13, background: ink(0.08), marginTop: 10 }}>
                <div style={{ width: `${r.w * 100}%`, height: 26, borderRadius: 13, background: r.bad && r.p > 0.5 ? c.amber : alpha(c.accent, 0.8) }} />
              </div>
            </div>
          ))}
        </div>
        <div style={{ position: "absolute", left: 30, bottom: 22 }}><RedTag text="BLOCKS + PATTERNS SAVED: 0 ✗" p={no} /></div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 140, top: 920, height: 260, ...card(Math.min(1, bg) * 0.5, c.amber), padding: "26px 30px", boxSizing: "border-box", opacity: Math.min(1, box) * lerp(0.5, 1, Math.max(no, bg)), display: "flex", alignItems: "center", gap: 28 }}>
        <div style={{ width: 170, height: 170, borderRadius: 40, background: brand.t.code, border: `3px solid ${bg > 0.5 ? c.amber : ink(0.15)}`, display: "flex", alignItems: "center", justifyContent: "center" }}>
          <Svg d={I.file} col={bg > 0.5 ? c.amber : c.muted} size={100} sw={1.5} />
        </div>
        <div>
          <Mono size={22} color={bg > 0.5 ? c.amber : c.muted} weight={700} spacing={4}>GOAL: 3.6 MB</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 84, color: bg > 0.5 ? c.text : ink(0.35), letterSpacing: -3, lineHeight: 1, marginTop: 8, whiteSpace: "nowrap" }}>still big</div>
          <Mono size={20} color={c.muted} weight={700} spacing={2}>all 64 numbers still there</Mono>
        </div>
      </div>
    </>
  );
};

/* ------------------------------------------------------ 08 step 4: zero */
const AFTER = [
  [-26, -3, -6, 2, 2, -1, 0, 0],
  [0, -2, -4, 1, 1, 0, 0, 0],
  [-3, 1, 5, -1, -1, 0, 0, 0],
  [-3, 1, 2, -1, 0, 0, 0, 0],
  [1, 0, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0],
];
const frac = (x: number, y: number) => (((x * 37 + y * 61 + 11) % 9) - 4) / 10; // -0.4 .. 0.4
export const Zero: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("zero").startFrame;
  const tBusy = wf("zero", "busy") - s0;
  const tZero = wf("zero", "zero") - s0;
  const tPacks = wf("zero", "packs") - s0;
  const tZeros = wf("zero", "zeros") - s0;
  const t10 = wf("zero", "10") - s0;
  const tSmaller = wf("zero", "smaller") - s0;
  const box = pop(f, -4, 200, 14);
  const bu = prog(f, tBusy - 3, 8);
  const pk = prog(f, tPacks - 3, 10);
  const zs = prog(f, tZeros - 3, 10);
  const sm = pop(f, tSmaller - 3, 220, 12);
  // cells flip to their rounded value along the diagonals, busiest (bottom-right) first
  const flipAt = (x: number, y: number) => tZero - 8 + (14 - (x + y)) * 1.2;
  let zeros = 0;
  const cells = AFTER.map((row, y) => row.map((a, x) => {
    const flipped = f >= flipAt(x, y);
    if (flipped && a === 0) zeros++;
    const before = a === 0 ? frac(x, y) : a + (frac(x, y) * 0.8);
    return { x, y, a, flipped, before, busy: x + y >= 5 };
  }));
  // size counter starts on the real current size (18 MB) and lands on 3.6 MB at "10"
  const cStart = tZero - 3;
  const cEnd = t10 + 4;
  const mb = f < cStart ? 18 : f >= cEnd ? 3.6 : 18 - 14.4 * Math.pow((f - cStart) / (cEnd - cStart), 0.8);
  const seq = ["-26", "-3", "0", "-3", "-2", "-6", "2", "-4", "1", "-3", "1", "1", "5", "1", "2"];
  return (
    <>
      <Headline kicker="08 / STEP 4" title="Busy ones →" accent="zero" p={prog(f, -4, 10)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 430, height: 380, ...card(0.1 + 0.35 * prog(f, tZero - 3, 8)), padding: "22px 26px", boxSizing: "border-box", opacity: Math.min(1, box), display: "flex", gap: 24 }}>
        <div style={{ display: "grid", gridTemplateColumns: "repeat(8, 54px)", gridAutoRows: "38px", gap: 4 }}>
          {cells.flat().map((k) => {
            const z = k.flipped && k.a === 0;
            const hiBusy = k.busy && bu > 0.5 && !k.flipped;
            return (
              <div key={`${k.x}-${k.y}`} style={{ borderRadius: 7, background: z ? brand.t.code : k.flipped ? alpha(c.accent, 0.16) : hiBusy ? alpha(c.amber, 0.14) : ink(0.05), border: `1.5px solid ${z ? ink(0.08) : k.flipped ? alpha(c.accent, 0.7) : hiBusy ? alpha(c.amber, 0.6) : ink(0.1)}`, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 17, color: z ? ink(0.35) : k.flipped ? c.text : hiBusy ? c.amber : ink(0.75) }}>
                {k.flipped ? String(k.a) : k.before.toFixed(1)}
              </div>
            );
          })}
        </div>
        <div style={{ flex: 1, display: "flex", flexDirection: "column", gap: 16, paddingTop: 4 }}>
          <Mono size={20} color={c.accent} weight={700} spacing={3}>ONE BLOCK'S RECIPE</Mono>
          <div style={{ display: "flex", alignItems: "center", gap: 10 }}>
            <div style={{ width: 22, height: 22, borderRadius: 6, background: alpha(c.accent, 0.3), border: `2px solid ${c.accent}` }} />
            <Mono size={18} color={c.text} weight={700} spacing={1}>smooth: kept</Mono>
          </div>
          <div style={{ display: "flex", alignItems: "center", gap: 10, opacity: lerp(0.4, 1, bu) }}>
            <div style={{ width: 22, height: 22, borderRadius: 6, background: alpha(c.amber, 0.2), border: `2px solid ${c.amber}` }} />
            <Mono size={18} color={c.text} weight={700} spacing={1}>busy: rounded</Mono>
          </div>
          <div style={{ marginTop: 8, opacity: zeros > 0 ? 1 : 0.3 }}>
            <Mono size={18} color={c.muted} weight={700} spacing={3}>ZEROS</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 76, color: zeros > 0 ? c.accent : ink(0.3), letterSpacing: -3, lineHeight: 1 }}>{zeros > 0 ? `${zeros}/64` : "–"}</div>
          </div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 836, height: 170, ...card(pk * 0.4), padding: "20px 26px", boxSizing: "border-box", opacity: Math.min(1, box) * lerp(0.5, 1, pk) }}>
        <div style={{ display: "flex", alignItems: "center", gap: 12 }}>
          <Svg d={I.pack} col={pk > 0.5 ? c.accent : c.muted} size={30} />
          <Mono size={20} color={pk > 0.5 ? c.accent : c.muted} weight={700} spacing={3}>PACKED TIGHT</Mono>
        </div>
        <div style={{ display: "flex", gap: 6, marginTop: 16, alignItems: "center" }}>
          {seq.map((s, i) => (
            <span key={i} style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 20, color: c.text, background: ink(0.07), borderRadius: 6, padding: "6px 6px", opacity: lerp(0.3, 1, prog(f, tPacks - 3 + i, 6)) }}>{s}</span>
          ))}
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 20, color: c.muted }}>…</span>
          <span style={{ opacity: Math.min(1, zs) }}><Chip text="ZEROS → 1 CODE" col={c.accent} p={zs} solid size={18} /></span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 140, top: 1032, height: 210, ...card(Math.min(1, sm) * 0.6), padding: "20px 30px", boxSizing: "border-box", opacity: Math.min(1, box) * lerp(0.55, 1, prog(f, tZero - 3, 8)), display: "flex", alignItems: "center", gap: 26 }}>
        <div>
          <Mono size={20} color={c.muted} weight={700} spacing={4}>FILE SIZE</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 92, color: mb <= 3.6 ? c.accent : c.text, letterSpacing: -4, lineHeight: 1, marginTop: 6, whiteSpace: "nowrap" }}>{mb.toFixed(1)} MB</div>
        </div>
        <div style={{ opacity: Math.min(1, sm), transform: `scale(${lerp(0.8, 1, Math.min(1, sm))})` }}><Chip text="10× SMALLER" col={c.accent} p={sm} solid size={24} /></div>
      </div>
    </>
  );
};

/* -------------------------------------------------------------- 09 recap */
export const Recap: React.FC = () => {
  const f = useCurrentFrame();
  // rendered 14 frames ahead (Video.tsx) so the say-this card + first row are already in on the first recap frame;
  // the other rows follow fast (every 12 frames) so the list is never near-empty, then stay at full brightness to the end
  const s0 = sceneOf("recap").startFrame - 14;
  const tColor = wf("recap", "color") - s0;
  const tBlocks = wf("recap", "blocks") - s0;
  const tPatterns = wf("recap", "patterns") - s0;
  const tZero = wf("recap", "zero") - s0;
  const tTen = wf("recap", "ten") - s0;
  const bar = pop(f, 4, 180, 14);
  const ok = pop(f, tTen - 4, 220, 11);
  return (
    <>
      <InterviewSayThis
        items={[
          { title: "1. Split off the color", sub: "eyes see brightness best", at: Math.min(tColor - 6, 8) },
          { title: "2. Cut 8×8 blocks", sub: "64 pixels each", at: Math.min(tBlocks - 6, 20) },
          { title: "3. Turn them into patterns", sub: "the DCT: smooth to busy", at: Math.min(tPatterns - 6, 32) },
          { title: "4. Round busy ones to zero", sub: "then pack the zeros tight", at: Math.min(tZero - 6, 44) },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1010, height: 190, ...card(0.1 + Math.min(1, ok) * 0.5), padding: "20px 32px", boxSizing: "border-box", opacity: Math.min(1, bar), transform: `scale(${lerp(0.94, 1, Math.min(1, bar))})`, display: "flex", alignItems: "center", gap: 26 }}>
        <div style={{ width: 130, height: 130, borderRadius: 30, background: brand.t.code, border: `3px solid ${c.accent}`, display: "flex", alignItems: "center", justifyContent: "center", overflow: "hidden" }}>
          <Photo w={110} />
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 14, opacity: lerp(0.45, 1, Math.min(1, ok)) }}>
          <Svg d={I.check} col={c.accent} size={44} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: c.text, lineHeight: 1.1 }}>Four steps,<br /><span style={{ color: c.accent }}>ten times smaller</span></span>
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
      <CtaScene kicker="10 / YOUR TURN" line1="Could you explain" accent="JPEG?" typedText="color, 8×8, zero" tComment={tC} tFollow={tF} />
    </>
  );
};
