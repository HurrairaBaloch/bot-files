// Pure timeline logic for MindStick Short #12 "HE CAN'T CLEAR THE WALL." (the step back was the run-up)
import {
  CROUCH, DROP, HANG, J, KNEEL, LAND, LEAP, PULL, REACH, SET, SLAP, SLIDE, STAND, STUMBLE, TIRED, lerpJ, offJ, runJ, sm,
} from "./StickRig";
import timeline from "./timeline.json";

export const FPS = timeline.fps;
export const DURATION_S = timeline.duration;
export const DURATION_FRAMES = DURATION_S * FPS;
export const B = 60 / 155;                    // Volatile Reaction excerpt: 155 BPM, a beat lands on t = 0.3 s
const bt = (k: number) => 0.3 + k * B;
export const TRIES = [bt(0), bt(6), bt(12)];   // slap times of the three standing jumps
export const UP = 0.45;                        // airborne time before a slap
export const TIRED_END = bt(20);               // 8.042
export const TURN = TIRED_END + 0.21;
export const JOG_END = bt(26);                 // 10.365
export const SPRINT0 = bt(27);                 // 10.752
export const TAKEOFF = bt(30);                 // 11.913
export const GRAB = bt(31);                    // 12.300  (JUMP 4)
export const TOP = bt(34);                     // 13.461
export const ARMS_END = bt(44);                // 17.33
export const CTA_START = bt(54);               // 21.203
export const EDGE = bt(56);                    // 21.977
export const DROP_END = EDGE + 1.5 * B;        // 22.558
export const RECOVER = DROP_END + 0.34;
export const LOOP_T = DURATION_S + TRIES[0];   // next wall's first slap = frame 0 + 0.3 s
export const ARRIVE = LOOP_T - UP - 0.32;      // crouch starts
export const ALL_JUMPS = [...TRIES, GRAB];
export const BUBBLE = timeline.bubble;

export const GROUND_Y = 1680;
export const FIG_S = 2.6;                      // standing ~394 units → ~490px at cam 1.25
export const WALL_L = 900, WALL_W = 380, WALL_H = 560;
export const WALL_TOP = GROUND_Y - WALL_H;
export const JX = WALL_L - FIG_S * 22;         // hands flat on the wall face
export const PEAK = 70;                        // standing jump height: fingertips stop ~58 units under the ledge
export const RX = JX - 640;                    // how far he backs up
export const TX = WALL_L - 230;                // take-off mark of the run-up
export const HANG_Y = WALL_H - 172 * FIG_S;    // root height when hanging from the ledge
export const PULL_Y = WALL_H - 104 * FIG_S;
export const TOP_X = WALL_L + 75;
export const LOOP_D = 1400;
export const SUN_X = WALL_L + 365, SUN_Y = GROUND_Y - 585;

const clamp01 = (k: number) => Math.max(0, Math.min(1, k));
export const lerp = (a: number, b: number, k: number) => a + (b - a) * clamp01(k);
export const smooth = sm;

interface Raw { x: number; y: number; j: J; facing: 1 | -1 }
const G = GROUND_Y;
const breathe = (j: J, t: number, amp = 2.5): J => offJ(j, 0, Math.sin(t * 2.2) * amp, ["neck", "head", "elbowA", "elbowB", "handA", "handB"]);

/** One standing jump attempt relative to its slap time (u = t - Ti). xo = wall offset (loop). */
const attempt = (u: number, xo: number): Raw => {
  if (u < -UP) { // crouch (only reached from the step-in / loop arrival)
    const k = sm((u + UP + 0.32) / 0.3);
    return { x: JX + xo - 18, y: G, j: lerpJ(STAND, CROUCH, k), facing: 1 };
  }
  if (u < 0) { // springing up, arms swinging up to the ledge
    const s = (u + UP) / UP;
    const yoff = PEAK * (1 - (1 - s) * (1 - s));
    const j = lerpJ(CROUCH, REACH, sm(Math.min(1, s / 0.75)));
    return { x: JX + xo - 18 * (1 - s), y: G - yoff, j, facing: 1 };
  }
  if (u < 0.15) return { x: JX + xo, y: G - PEAK + 6 * (u / 0.15), j: lerpJ(REACH, SLAP, sm(u / 0.08)), facing: 1 };
  if (u < 0.55) { // slides down the wall face, fingers dragging
    const f = (u - 0.15) / 0.4;
    return { x: JX + xo, y: G - (PEAK - 6) * (1 - f * f), j: lerpJ(SLAP, SLIDE, sm(f * 1.6)), facing: 1 };
  }
  if (u < 1.15) { // hard landing: knees buckle, stumbles back with windmilling arms
    const k = (u - 0.55) / 0.6;
    const j = k < 0.3 ? lerpJ(SLIDE, LAND, sm(k / 0.3)) : lerpJ(LAND, STUMBLE, sm((k - 0.3) / 0.5));
    const wob = Math.sin(k * 20) * 4 * (1 - k);
    return { x: JX + xo - 62 * (1 - Math.pow(1 - k, 2.2)), y: G, j: offJ(j, wob, 0, ["handA", "handB", "head"]), facing: 1 };
  }
  // steps back in to the wall (short brisk steps, no hold)
  const k = (u - 1.15) / 0.4;
  const walk = runJ((u - 1.15) * 15, 0.08, 10, 10, 8);
  return { x: lerp(JX + xo - 62, JX + xo - 18, sm(k)), y: G, j: lerpJ(STUMBLE, walk, sm(k * 3)), facing: 1 };
};

const raw = (t: number): Raw => {
  if (t < TRIES[0] + 1.55) return attempt(t - TRIES[0], 0);
  for (let i = 0; i < 2; i++) {
    const a = TRIES[i] + 1.55, b = TRIES[i + 1] - UP;
    if (t >= a && t < b) return attempt(-UP - 0.32 + (t - a), 0); // crouch window (0.323 s)
    if (t >= b && t < TRIES[i + 1] + 1.55) return attempt(t - TRIES[i + 1], 0);
  }
  if (t < TRIES[2] + 1.15) return attempt(t - TRIES[2], 0);
  if (t < TIRED_END) { // hands on knees, heavy breathing, slow droop, glances up at the ledge
    const p = t - (TRIES[2] + 1.15);
    const br = Math.sin(p * 4.2) * 4;
    const d = sm(p / 1.6) * 8;
    const look = Math.max(0, Math.sin(Math.PI * clamp01((p - 0.7) / 0.9))) * 1;
    let j = lerpJ(STUMBLE, TIRED, sm(p / 0.35));
    j = offJ(j, Math.sin(p * 1.4) * 3, d + br, ["neck", "head"]);
    j = offJ(j, 0, d * 0.6 + br * 0.5, ["elbowA", "elbowB"]);
    j = { ...j, head: [j.head[0] - 14 * look, j.head[1] - 18 * look] };
    return { x: JX - 62 + 3 * Math.sin(p * 1.3), y: G, j, facing: 1 };
  }
  if (t < TURN) return { x: JX - 62, y: G, j: lerpJ(TIRED, STAND, sm((t - TIRED_END) / 0.21)), facing: 1 };
  if (t < JOG_END) { // turns his back on the wall and runs back the way he came
    const k = (t - TURN) / (JOG_END - TURN);
    const ease = k < 0.15 ? 0.5 * k * k / 0.15 : k < 0.88 ? 0.075 + (k - 0.15) : 0.805 + (k - 0.88) - 0.5 * (k - 0.88) * (k - 0.88) / 0.12;
    const x = lerp(JX - 62, RX, ease / 0.865);
    const j = lerpJ(STAND, runJ((t - TURN) * 11.5, 0.2, 22, 20, 16), sm((t - TURN) / 0.2));
    return { x, y: G, j, facing: -1 };
  }
  if (t < SPRINT0) { // turns back to face the wall, drops into a sprinter's set
    const k = (t - JOG_END) / (SPRINT0 - JOG_END);
    return { x: RX, y: G, j: breathe(lerpJ(STAND, SET, sm(k * 1.4)), t, 2), facing: 1 };
  }
  if (t < TAKEOFF) { // all-out sprint at the wall
    const k = (t - SPRINT0) / (TAKEOFF - SPRINT0);
    const x = RX + (TX - RX) * Math.pow(k, 1.45);
    const j = lerpJ(SET, runJ((t - SPRINT0) * 15 + 0.6, 0.4, 34, 30, 26), sm(k / 0.18));
    return { x, y: G, j, facing: 1 };
  }
  if (t < GRAB) { // the leap: flies up and catches the ledge
    const s = (t - TAKEOFF) / (GRAB - TAKEOFF);
    const yoff = HANG_Y * s + 70 * Math.sin(Math.PI * s);
    return { x: lerp(TX, JX, s), y: G - yoff, j: lerpJ(runJ(0.6 + 1.161 * 15, 0.4, 34, 30, 26), LEAP, sm(s / 0.4)), facing: 1 };
  }
  if (t < TOP) { // hang → pull → knee up → stand on top
    const c = (t - GRAB) / (TOP - GRAB);
    if (c < 0.15) return { x: JX + 4 * Math.sin(c * 30), y: G - HANG_Y + 10 * Math.sin(Math.PI * c / 0.15), j: lerpJ(LEAP, HANG, sm(c / 0.08)), facing: 1 };
    if (c < 0.5) { const k = sm((c - 0.15) / 0.35); return { x: JX + 6 * k, y: G - lerp(HANG_Y, PULL_Y, k), j: lerpJ(HANG, PULL, k), facing: 1 }; }
    if (c < 0.8) { const k = sm((c - 0.5) / 0.3); return { x: lerp(JX + 6, WALL_L + 40, k), y: G - lerp(PULL_Y, WALL_H, k), j: lerpJ(PULL, KNEEL, k), facing: 1 }; }
    const k = sm((c - 0.8) / 0.2);
    return { x: lerp(WALL_L + 40, WALL_L + 60, k), y: G - WALL_H, j: lerpJ(KNEEL, STAND, k), facing: 1 };
  }
  if (t < ARMS_END) { // on top: steps to the middle, arms up with sway, bounce and breath
    const p = t - TOP;
    const x = lerp(WALL_L + 60, TOP_X, sm(p / 0.7));
    const k = sm((p - 0.3) / 0.6);
    const sway = Math.sin(p * 1.7) * 6 * k, bounce = Math.abs(Math.sin(p * 2.6)) * 5 * k, br = Math.sin(p * 1.3) * 3;
    const up: J = {
      hip: [sway * 0.4, -70 - bounce], neck: [sway, -122 - bounce - br], head: [sway * 1.1 - 2, -141 - bounce - br],
      kneeA: [10, -35 - bounce * 0.5], footA: [14, 0], kneeB: [-8, -35 - bounce * 0.5], footB: [-14, 0],
      elbowA: [22 + sway, -140 - bounce], handA: [34 + sway * 1.4, -166 - bounce],
      elbowB: [-22 + sway, -138 - bounce], handB: [-40 + sway * 1.4, -160 - bounce],
    };
    const walk = runJ(p * 12, 0.06, 10, 8, 8);
    return { x, y: G - WALL_H, j: lerpJ(p < 0.7 ? lerpJ(STAND, walk, sm(p / 0.2) * (1 - sm((p - 0.4) / 0.3))) : STAND, up, k), facing: 1 };
  }
  if (t < CTA_START) { // looks back down at the run-up, points to it, waves
    const p = t - ARMS_END;
    const k = sm(p / 0.5);
    const sway = Math.sin(p * 1.6) * 8, w = Math.sin(p * 7) * 18 * k, br = Math.sin(p * 1.1) * 3;
    const wave: J = {
      hip: [sway * 0.5, -70], neck: [sway, -122 - br], head: [sway + 4, -140 - br],
      kneeA: [10 + sway * 0.2, -35], footA: [14, 0], kneeB: [-8 + sway * 0.2, -35], footB: [-14, 0],
      elbowB: [-32 + sway, -110], handB: [-58 + sway, -100 + 6 * Math.sin(p * 2)],
      elbowA: [24 + sway, -134], handA: [36 + w * 0.75 + sway, -166],
    };
    const fromUp = raw(ARMS_END - 1e-3).j;
    return { x: TOP_X + 4 * Math.sin(p * 1.1), y: G - WALL_H, j: lerpJ(fromUp, wave, k), facing: 1 };
  }
  if (t < EDGE) { // CTA: runs to the far edge of the wall top
    const k = (t - CTA_START) / (EDGE - CTA_START);
    return { x: lerp(TOP_X, WALL_L + WALL_W - 12, Math.pow(k, 1.3)), y: G - WALL_H, j: runJ((t - CTA_START) * 14, 0.3, 28, 24, 20), facing: 1 };
  }
  if (t < DROP_END) { // leaps off the far side
    const s = (t - EDGE) / (DROP_END - EDGE);
    const yoff = WALL_H * (1 - s * s) + 60 * Math.sin(Math.PI * s) * (1 - s);
    return { x: lerp(WALL_L + WALL_W - 12, WALL_L + WALL_W + 140, s), y: G - yoff, j: lerpJ(runJ(0.774 * 14, 0.3, 28, 24, 20), DROP, sm(s / 0.35)), facing: 1 };
  }
  const X0 = WALL_L + WALL_W + 140;
  if (t < RECOVER) { // lands in a crouch, already pushing off
    const k = (t - DROP_END) / (RECOVER - DROP_END);
    return { x: X0 + 30 * k, y: G, j: lerpJ(DROP, LAND, sm(k / 0.4)), facing: 1 };
  }
  if (t < ARRIVE) { // runs to the next wall
    const k = (t - RECOVER) / (ARRIVE - RECOVER);
    const ease = k < 0.85 ? k / 0.85 * 0.94 : 0.94 + 0.06 * sm((k - 0.85) / 0.15);
    const j = lerpJ(LAND, runJ((t - RECOVER) * 12.5, 0.28, 26, 22, 18), sm(k / 0.12));
    return { x: lerp(X0 + 30, JX + LOOP_D - 18, ease), y: G, j, facing: 1 };
  }
  return attempt(t - LOOP_T, LOOP_D); // crouch + spring at the next wall = frame 0 (loop)
};

const BOUNDS: [number, number][] = [
  [TRIES[0] + 1.55, 0.12], [TRIES[1] + 1.55, 0.12], [TIRED_END, 0.05], [SPRINT0, 0.15], [TAKEOFF, 0.1], [GRAB, 0.06],
  [TOP, 0.25], [ARRIVE, 0.2], [RECOVER, 0.1], [EDGE, 0.08],
];

export interface Fig { x: number; y: number; facing: 1 | -1; j: J }
export const figureAt = (t: number): Fig => {
  const r = raw(t);
  let j = r.j;
  for (const [b, d] of BOUNDS) {
    if (t >= b && t < b + d) {
      const p = raw(b - 1e-3);
      if (p.facing === r.facing) j = lerpJ(p.j, j, sm((t - b) / d));
    }
  }
  return { x: r.x, y: r.y, facing: r.facing, j };
};
export const toWorld = (f: Fig, p: [number, number]) => ({ x: f.x + f.facing * FIG_S * p[0], y: f.y + FIG_S * p[1] });

/** Sunrise over the wall 0..1 (floods out when he stands on top). */
export const goldLand = (t: number) => smooth((t - GRAB - 0.6) / 1.4) * (1 - smooth((t - CTA_START) / 0.55));
/** The first wall's sun sinks behind the wall during the CTA, so he never jumps through its light. */
export const sunSink = (t: number) => smooth((t - CTA_START) / 0.55);
export const triesDone = (t: number): number => ALL_JUMPS.filter((x) => t + 1e-9 >= x).length;

export interface Cam { cx: number; cy: number; s: number; shakeX: number; shakeY: number }
const Pd = (t: number, k: number) => Math.sin((2 * Math.PI * k * t) / DURATION_S);

export const camera = (t: number): Cam => {
  const fig = figureAt(t);
  const A = { cx: 891, cy: G - 235, s: 1.25 + 0.05 * smooth((t - 4.9) / 3) * (1 - smooth((t - TURN) / 0.6)) };
  const back = clamp01((JX - fig.x) / 640);
  const F = { cx: 891 - back * 331, cy: G - 235, s: 1.25 - 0.15 * back };
  const T = { cx: WALL_L + 180, cy: G - 590, s: 1.25 + 0.04 * smooth((t - TOP) / 6) };
  const L = { cx: Math.max(WALL_L + 180, Math.min(891 + LOOP_D, fig.x + 110)), cy: lerp(G - 590, G - 235, smooth((t - EDGE) / 1.0)), s: 1.25 };
  const wF = smooth((t - TIRED_END) / 0.6);
  const wT = smooth((t - GRAB + 0.2) / 1.2);
  const wL = smooth((t - CTA_START) / 0.8);
  const mix = (k: "cx" | "cy" | "s") => lerp(lerp(lerp(A[k], F[k], wF), T[k], wT), L[k], wL);
  let cx = mix("cx"), cy = mix("cy"), s = mix("s");
  // drift is periodic over the full length so the last frame meets frame 0
  cx += 14 * Pd(t, 2) + 7 * Pd(t, 5);
  cy += 9 * Pd(t, 3);
  s += 0.012 * Pd(t, 4);
  let shakeX = 0, shakeY = 0;
  const hit = (t0: number, amp: number, dur: number) => {
    if (t >= t0 && t < t0 + dur) {
      const f = 1 - (t - t0) / dur;
      shakeX += Math.sin((t - t0) * 62) * amp * f;
      shakeY += Math.cos((t - t0) * 50) * amp * 0.8 * f;
      s += 0.012 * f;
    }
  };
  for (const tr of TRIES) { hit(tr, 9, 0.35); hit(tr + 0.55, 11, 0.4); }
  hit(GRAB, 12, 0.4);
  hit(TOP, 16, 0.55);
  hit(DROP_END, 12, 0.4);
  return { cx, cy, s, shakeX, shakeY };
};

export interface Caption { s: number; e: number; text: string; gold?: string[] }
export const CAPTIONS: Caption[] = timeline.captions as Caption[];
export const hash01 = (n: number) => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };

/** Dev check: every caption is ≥1s, and JUMP n captions match the counter. */
export const validateCaptions = (): string[] => {
  const errs: string[] = [];
  for (const c of CAPTIONS) {
    if (c.e - c.s < 1.0 - 1e-6) errs.push(`caption "${c.text}" lasts ${(c.e - c.s).toFixed(2)}s`);
    const m = c.text.match(/^JUMP (\d)/);
    if (m) for (const tt of [c.s + 0.02, (c.s + c.e) / 2, c.e - 0.02]) if (triesDone(tt) !== Number(m[1])) errs.push(`"${c.text}" at ${tt.toFixed(2)} counter ${triesDone(tt)}`);
  }
  return errs;
};
