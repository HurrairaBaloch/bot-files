// Pure timeline logic for MindStick Short #13 "HIS FEAR KEEPS GROWING." (face it and it shrinks)
import {
  COCK, COWER, CROUCH, DOWN, FALL, FIST, J, LIFT, POINT, STAND, STOMP, SWAT, VICTORY, lerpJ, offJ, runJ, sm,
} from "./StickRig";
import timeline from "./timeline.json";

export const FPS = timeline.fps;
export const DURATION_S = timeline.duration;
export const DURATION_FRAMES = DURATION_S * FPS;
export const B = 60 / 103;                     // The Descent excerpt: 103 BPM, a beat lands on t = 0.3 s
export const bt = (k: number) => 0.3 + k * B;
export const TRIP = bt(8);                     // 4.960 body hits the wet ground
export const RISE = bt(13);                    // 7.873 gets up
export const STEPS = [bt(15), bt(17), bt(19), bt(21)]; // stomps toward the fear (STEP 1–4)
export const POOF = bt(23);                    // 13.698 swats the tiny fear away
export const ARMS = bt(26);                    // 15.445 arms up
export const PUMP = bt(30);                    // 17.775
export const TURNR = bt(33);                   // 19.52 turns to face ahead
export const PT = bt(34);                      // 20.10 points ahead
export const CTA_START = bt(36);               // 21.27
export const REGROW = 23.2;
export const BUBBLE = timeline.bubble;

export const GROUND_Y = 1180;
export const FIG_S = 3.1;                      // standing ~152 units → ~471px ×1.04 cam ≈ 490px
export const RUN_X = 620;
export const STEP_D = 70;
export const KNEEL_X = 720;
export const END_X = KNEEL_X - 4 * STEP_D;     // 440
export const TINY_X = END_X - 84 * FIG_S;      // where his swat lands
export const V = 1000;                         // run speed (world scroll px/s)
const W = 14;                                  // run phase rate
const PH0 = 0.4;

const clamp01 = (k: number) => Math.max(0, Math.min(1, k));
export const lerp = (a: number, b: number, k: number) => a + (b - a) * clamp01(k);
export const smooth = sm;
/** periodic over the full length (m cycles per 26 s) so the last frame meets frame 0 */
export const Pd = (t: number, m: number, ph = 0) => Math.sin((2 * Math.PI * m * t) / DURATION_S + ph);

/** world scroll distance (the ground runs under him while he runs) */
export const scroll = (t: number) => {
  const D1 = 4.7, DEC = 0.5;
  if (t < D1) return V * t;
  const S1 = V * (D1 + DEC / 2);
  if (t < D1 + DEC) { const u = t - D1; return V * D1 + V * (u - (u * u) / (2 * DEC)); }
  if (t < CTA_START) return S1;
  const u = t - CTA_START, R = 0.7;
  if (u < R) return S1 + V * (u * u) / (2 * R);
  return S1 + V * (R / 2) + V * (u - R);
};
export const SCROLL_TOTAL = scroll(DURATION_S);
/** a period close to p0 that tiles the total scroll exactly (layer moves at factor f) */
export const loopPeriod = (p0: number, f: number) => { const d = SCROLL_TOTAL * f; return d / Math.max(1, Math.round(d / p0)); };

export const stepsDone = (t: number) => STEPS.filter((s) => t >= s).length;

export interface Fig { x: number; y: number; j: J; facing: 1 | -1 }
const G = GROUND_Y;
const breathe = (j: J, t: number, amp = 2.5, rate = 2.4): J => offJ(j, 0, Math.sin(t * rate) * amp, ["neck", "head", "elbowA", "elbowB", "handA", "handB"]);
const runPose = (t: number, ph: number) => runJ(ph, 0.34, 30, 28, 22);

export const figureAt = (t: number): Fig => {
  if (t < TRIP - 0.26) return { x: RUN_X, y: G, j: runPose(t, PH0 + W * t), facing: 1 };
  if (t < TRIP) { // toe catches, lurches forward and goes down on the beat
    const k = (t - (TRIP - 0.26)) / 0.26;
    return { x: lerp(RUN_X, 680, k), y: G, j: lerpJ(runPose(t, PH0 + W * (TRIP - 0.26)), FALL, sm(k)), facing: 1 };
  }
  if (t < TRIP + 0.34) { const k = (t - TRIP) / 0.34; return { x: lerp(680, 705, k), y: G, j: lerpJ(FALL, DOWN, sm(k)), facing: 1 }; }
  if (t < TRIP + 0.6) { const k = (t - TRIP - 0.34) / 0.26; return { x: 705, y: G, j: lerpJ(DOWN, CROUCH, sm(k)), facing: 1 }; }
  if (t < TRIP + 0.95) { const k = (t - TRIP - 0.6) / 0.35; return { x: lerp(705, KNEEL_X, k), y: G, j: lerpJ(CROUCH, COWER, sm(k)), facing: -1 }; }
  if (t < RISE) { // cowering on his knees, trembling, shielding his face
    const p = t - (TRIP + 0.95);
    let j = offJ(COWER, Math.sin(t * 38) * 1.6, Math.sin(t * 4.4) * 3, ["neck", "head", "elbowA", "handA", "elbowB", "handB"]);
    j = offJ(j, -sm(p / 1.5) * 6, sm(p / 1.5) * 4, ["neck", "head"]);
    return { x: KNEEL_X, y: G, j, facing: -1 };
  }
  if (t < STEPS[0] - 0.6) { const k = (t - RISE) / (STEPS[0] - 0.6 - RISE); return { x: KNEEL_X, y: G, j: lerpJ(COWER, STAND, sm(k)), facing: -1 }; }
  for (let i = 0; i < 4; i++) {
    const s = STEPS[i], x0 = KNEEL_X - i * STEP_D;
    if (t >= s - 0.6 && t < s) { // knee up, then stomps down on the beat
      const k = (t - (s - 0.6)) / 0.6;
      const from = i === 0 ? STAND : lerpJ(STOMP, STAND, 0.6);
      const j = k < 0.55 ? lerpJ(from, LIFT, sm(k / 0.55)) : lerpJ(LIFT, STOMP, sm((k - 0.55) / 0.45));
      return { x: lerp(x0, x0 - STEP_D, sm(k)), y: G, j, facing: -1 };
    }
    const nextStart = i < 3 ? STEPS[i + 1] - 0.6 : POOF - 0.8;
    if (t >= s && t < nextStart) { // settle with a forward lean and breath (no hold)
      const k = (t - s) / (nextStart - s);
      return { x: x0 - STEP_D, y: G, j: breathe(lerpJ(STOMP, lerpJ(STOMP, STAND, 0.6), sm(k)), t, 3, 5), facing: -1 };
    }
  }
  const X = END_X;
  if (t < POOF - 0.25) { const k = (t - (POOF - 0.8)) / 0.55; return { x: X, y: G, j: lerpJ(lerpJ(STOMP, STAND, 0.6), COCK, sm(k)), facing: -1 }; }
  if (t < POOF) { const k = (t - (POOF - 0.25)) / 0.25; return { x: X, y: G, j: lerpJ(COCK, SWAT, k * k), facing: -1 }; }
  if (t < POOF + 0.3) return { x: X, y: G, j: offJ(SWAT, 6 * Math.sin((t - POOF) * 10), 0, ["elbowA", "handA"]), facing: -1 };
  if (t < POOF + 0.85) { const k = (t - POOF - 0.3) / 0.55; return { x: X, y: G, j: lerpJ(SWAT, STAND, sm(k)), facing: -1 }; }
  if (t < ARMS - 0.55) return { x: X, y: G, j: breathe(STAND, t, 3, 4), facing: -1 };
  if (t < ARMS) { const k = (t - (ARMS - 0.55)) / 0.55; return { x: X, y: G, j: lerpJ(STAND, VICTORY, sm(k)), facing: -1 }; }
  if (t < PUMP - 0.5) { // arms up: sway, bounce, breath
    const p = t - ARMS;
    let j = offJ(VICTORY, Math.sin(p * 3.4) * 7, -Math.abs(Math.sin(p * 5.4)) * 6, ["elbowA", "handA", "elbowB", "handB"]);
    j = breathe(offJ(j, Math.sin(p * 1.7) * 4, 0, ["neck", "head"]), t, 3, 3.6);
    return { x: X + Math.sin(p * 1.7) * 4, y: G - Math.abs(Math.sin(p * 2.7)) * 6, j, facing: -1 };
  }
  if (t < PUMP) { const k = (t - (PUMP - 0.5)) / 0.5; return { x: X, y: G, j: lerpJ(VICTORY, FIST, sm(k)), facing: -1 }; }
  if (t < TURNR - 0.4) { // fist pumps on the beat
    const p = t - PUMP;
    const pump = Math.abs(Math.sin((Math.PI * p) / B)) * 18;
    return { x: X, y: G - pump * 0.3, j: breathe(offJ(FIST, 0, pump, ["elbowA", "handA"]), t, 2.5, 3), facing: -1 };
  }
  if (t < TURNR) { const k = (t - (TURNR - 0.4)) / 0.4; return { x: X, y: G, j: lerpJ(FIST, STAND, sm(k)), facing: k < 0.5 ? -1 : 1 }; }
  if (t < PT) { const k = (t - TURNR) / (PT - TURNR); return { x: X, y: G, j: lerpJ(STAND, POINT, sm(k)), facing: 1 }; }
  if (t < CTA_START) { const p = t - PT; return { x: X, y: G, j: breathe(offJ(POINT, 0, Math.sin(p * 6) * 4, ["elbowA", "handA"]), t, 3, 3.2), facing: 1 }; }
  // CTA: runs on into the rain; ends exactly in frame 0's stride
  const u = t - CTA_START;
  const ph = PH0 + W * (t - DURATION_S);
  const j = lerpJ(POINT, runPose(t, ph), sm(u / 0.45));
  return { x: lerp(X, RUN_X, smooth(u / 1.8)), y: G, j, facing: 1 };
};

/** The fear: a smoky shadow beast. k = size (1 = frame 0), x = ground anchor. */
export interface Fear { x: number; k: number; lean: number; on: number; flinch: number }
const LEVELS = [2.45, 1.8, 1.2, 0.7, 0.32];
const XS = [230, 212, 198, 188, TINY_X];
export const fearAt = (t: number): Fear => {
  if (t < TRIP) { const k = 1.4 + 0.2 * t; return { x: 330 - 100 * (k - 1.4), k, lean: 0.1 + 0.03 * t, on: 1, flinch: 0 }; }
  if (t < STEPS[0]) {
    const k0 = 1.4 + 0.2 * TRIP, a = sm((t - TRIP) / 1.2);
    return { x: lerp(330 - 100 * (k0 - 1.4), XS[0], a), k: lerp(k0, LEVELS[0], a), lean: 0.25 + 0.1 * a + 0.03 * Math.sin(t * 2), on: 1, flinch: 0 };
  }
  if (t < POOF) {
    const n = stepsDone(t), s = STEPS[n - 1];
    const a = sm((t - s) / 0.32);
    const fl = Math.max(0, 1 - (t - s) / 0.35);
    return { x: lerp(XS[n - 1], XS[n], a), k: lerp(LEVELS[n - 1], LEVELS[n], a), lean: lerp(0.35, -0.1, n / 4), on: 1, flinch: fl };
  }
  if (t < POOF + 0.25) return { x: TINY_X - 200 * (t - POOF), k: LEVELS[4] * (1 + 2 * (t - POOF)), lean: -0.3, on: 1 - (t - POOF) / 0.25, flinch: 1 };
  if (t < REGROW) return { x: 330, k: 0, lean: 0, on: 0, flinch: 0 };
  const u = (t - REGROW) / (DURATION_S - REGROW);
  const k = 1.4 * Math.pow(u, 0.8);
  return { x: 330, k, lean: 0.1, on: Math.min(1, u * 3), flinch: 0 };
};

export const dawn = (t: number) => 0.3 + 0.7 * sm((t - POOF) / 0.9) * (1 - sm((t - CTA_START) / 2.6));
export const rain = (t: number) => 1 - 0.65 * sm((t - POOF) / 1.0) * (1 - sm((t - CTA_START) / 2.6));

export interface Cam { cx: number; cy: number; s: number; shakeX: number; shakeY: number }
export const camera = (t: number): Cam => {
  const fig = figureAt(t);
  let s = 1.04;
  s += 0.015 * STEPS.filter((x) => t >= x).length * (1 - sm((t - POOF) / 1.5) * 0.6) * (1 - sm((t - CTA_START) / 2.0));
  s += 0.02 * sm((t - TRIP) / 2.5) * (1 - sm((t - RISE) / 1.0)); // slow push on the cower
  let cx = 540 + 0.45 * (fig.x - RUN_X) + 10 * Pd(t, 2);
  let cy = 960 + 8 * Pd(t, 3);
  s += 0.008 * Pd(t, 4);
  let shakeX = 0, shakeY = 0;
  const hit = (t0: number, amp: number, dur: number) => {
    if (t >= t0 && t < t0 + dur) {
      const f = 1 - (t - t0) / dur;
      shakeX += Math.sin((t - t0) * 62) * amp * f;
      shakeY += Math.cos((t - t0) * 50) * amp * 0.8 * f;
      s += 0.012 * f;
    }
  };
  hit(TRIP, 14, 0.45);
  for (const x of STEPS) hit(x, 10, 0.35);
  hit(POOF, 16, 0.55);
  return { cx, cy, s, shakeX, shakeY };
};

export interface Caption { s: number; e: number; text: string; gold?: string[] }
export const CAPTIONS: Caption[] = timeline.captions as Caption[];
export const hash01 = (n: number) => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };

/** Dev check: every caption is ≥1s, and STEP n captions match the counter. */
export const validateCaptions = (): string[] => {
  const errs: string[] = [];
  for (const c of CAPTIONS) {
    if (c.e - c.s < 1.0 - 1e-6) errs.push(`caption "${c.text}" lasts ${(c.e - c.s).toFixed(2)}s`);
    const m = c.text.match(/^STEP (\d)/);
    if (m) for (const tt of [c.s + 0.02, (c.s + c.e) / 2, c.e - 0.02]) if (stepsDone(tt) !== Number(m[1])) errs.push(`"${c.text}" at ${tt.toFixed(2)} counter ${stepsDone(tt)}`);
  }
  return errs;
};
