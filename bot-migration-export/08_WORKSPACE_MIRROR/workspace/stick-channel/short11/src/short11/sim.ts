// Pure timeline logic for MindStick Short #11 "ALL EFFORT. NO PROGRESS." (sharpen the axe)
import { J, RigPose, axeTip, chopJ, lerpJ, poseJoints } from "./StickRig";
import timeline from "./timeline.json";

export const FPS = timeline.fps;
export const DURATION_S = timeline.duration;
export const DURATION_FRAMES = DURATION_S * FPS;
export const BEAT = timeline.beat;
export const CTA_START = timeline.ctaStart;
export const TRIES: number[] = timeline.tries;
export const FINAL = timeline.final;
export const ALL_CHOPS = [...TRIES, FINAL];
export const JERK = timeline.jerkDur;
export const SLUMP_END = timeline.slumpEnd;
export const INSPECT_END = timeline.inspectEnd;
export const SHARPEN_END = timeline.sharpenEnd;
export const FALL_END = timeline.fallEnd;
export const WALK_END = timeline.walkEnd;
export const HOP_END = timeline.hopEnd;
export const ARMS_END = timeline.armsUpEnd;
export const WAVE_END = timeline.waveEnd;
export const RUN_END = timeline.runEnd;
export const GLEAM = timeline.gleam;
export const BUBBLE = timeline.bubble;

export const GROUND_Y = 1680;
export const FIG_S = 2.6;          // ~510px tall on screen at cam 1.40
export const TREE_X = 930, TRUNK_W = 76;
export const TREE_L = TREE_X - TRUNK_W / 2;
export const LOOP_D = 1400;        // the next tree (loop)
const TIP = axeTip(chopJ(0));
export const CHOP_X = TREE_L - FIG_S * TIP[0] + 8;
export const NOTCH_Y = GROUND_Y + FIG_S * TIP[1];
export const BACK_X = CHOP_X - 36;
export const SHARP_X = BACK_X;
export const STONE_X = SHARP_X + FIG_S * 97;  // whetstone centre (under the blade while sharpening)
export const HOP_X0 = TREE_L - 157;
export const RUN_X1 = CHOP_X + LOOP_D - 30;
export const END_X = CHOP_X + LOOP_D;
export const LOOP_T = DURATION_S + TRIES[0]; // the next tree's first chop = frame 0 + 0.3s

const clamp01 = (k: number) => Math.max(0, Math.min(1, k));
export const lerp = (a: number, b: number, k: number) => a + (b - a) * clamp01(k);
export const smooth = (k: number) => { const c = clamp01(k); return c * c * (3 - 2 * c); };

interface Raw { x: number; y: number; pose: RigPose; phase: number; facing: 1 | -1 }

const raw = (t: number): Raw => {
  const G = GROUND_Y;
  if (t < TRIES[0]) return { x: CHOP_X, y: G, pose: "chop", phase: t - TRIES[0], facing: 1 };
  for (let i = 0; i < TRIES.length; i++) {
    const tr = TRIES[i];
    if (t >= tr && t < tr + JERK) {
      const k = (t - tr) / JERK;
      // the blunt axe bounces off: flung back, braced skidding feet (no walking while sliding)
      return { x: CHOP_X - (CHOP_X - BACK_X) * (1 - Math.pow(1 - k, 2.4)), y: G, pose: "jerk", phase: k, facing: 1 };
    }
    const next = TRIES[i + 1];
    if (next !== undefined && t >= tr + JERK && t < next) {
      const u = t - next;
      return { x: lerp(BACK_X, CHOP_X, smooth((u + 1.3) / 0.9)), y: G, pose: "chop", phase: u, facing: 1 };
    }
  }
  const slumpStart = TRIES[2] + JERK;
  if (t < SLUMP_END) return { x: BACK_X + 3 * Math.sin(t * 1.3), y: G, pose: "tired", phase: t - slumpStart, facing: 1 };
  if (t < INSPECT_END) return { x: BACK_X, y: G, pose: "inspect", phase: t - SLUMP_END, facing: 1 };
  if (t < SHARPEN_END) return { x: SHARP_X, y: G, pose: "sharpen", phase: t - INSPECT_END, facing: 1 };
  if (t < FINAL) { const u = t - FINAL; return { x: lerp(SHARP_X, CHOP_X, smooth((u + 0.93) / 0.5)), y: G, pose: "chop", phase: u, facing: 1 }; }
  if (t < FALL_END) return { x: CHOP_X, y: G, pose: "watch", phase: t - FINAL, facing: 1 };
  if (t < HOP_END) return { x: lerp(CHOP_X, HOP_X0, (t - FALL_END) / (HOP_END - FALL_END)), y: G, pose: "walk", phase: (t - FALL_END) * 2.4, facing: 1 };
  if (t < ARMS_END) return { x: HOP_X0 + 2 * Math.sin((t - HOP_END) * 1.3), y: G, pose: "armsup", phase: t - HOP_END, facing: 1 };
  if (t < WAVE_END) return { x: HOP_X0 + 4 * Math.sin((t - ARMS_END) * 1.1), y: G, pose: "wave", phase: t - ARMS_END, facing: 1 };
  if (t < RUN_END) {
    const k = (t - WAVE_END) / (RUN_END - WAVE_END);
    // jumps off the stump and runs for the next tree
    const ease = k < 0.85 ? k / 0.85 * 0.93 : 0.93 + 0.07 * smooth((k - 0.85) / 0.15);
    const drop = 0;
    return { x: lerp(HOP_X0, RUN_X1, ease), y: G - drop, pose: "run", phase: (t - WAVE_END) * 10.6, facing: 1 };
  }
  // wind-up at the next tree: the stride lands on frame 0's pose (loop)
  const u = t - LOOP_T;
  return { x: lerp(RUN_X1, END_X, smooth((t - RUN_END) / 0.6)), y: G, pose: "chop", phase: u, facing: 1 };
};

const BOUNDS: [number, number][] = [
  ...TRIES.map((t) => [t, 0.05] as [number, number]),
  [TRIES[0] + JERK, 0.3], [TRIES[1] + JERK, 0.3], [TRIES[2] + JERK, 0.5],
  [SLUMP_END, 0.4], [INSPECT_END, 0.4], [SHARPEN_END, 0.35], [FALL_END, 0.4], [HOP_END, 0.4],
  [ARMS_END, 0.4], [WAVE_END, 0.3], [RUN_END, 0.45],
];

export interface Fig { x: number; y: number; facing: 1 | -1; j: J; pose: RigPose }
export const figureAt = (t: number): Fig => {
  const r = raw(t);
  let j = poseJoints(r.pose, r.phase);
  for (const [b, d] of BOUNDS) {
    if (t >= b && t < b + d) {
      const p = raw(b - 1e-3);
      if (p.facing === r.facing) j = lerpJ(poseJoints(p.pose, p.phase), j, smooth((t - b) / d));
    }
  }
  return { x: r.x, y: r.y, facing: r.facing, j, pose: r.pose };
};

export const toWorld = (f: Fig, p: [number, number]) => ({ x: f.x + f.facing * FIG_S * p[0], y: f.y + FIG_S * p[1] });

/** Blade sharpness 0..1 (dull until the sharpening, gleams at GLEAM). */
export const sharpness = (t: number) => smooth((t - INSPECT_END - 0.6) / (GLEAM - INSPECT_END - 0.6));
/** Gleam flash on the blade 0..1. */
export const gleam = (t: number) => Math.max(0, 1 - Math.abs(t - GLEAM) / 0.3);
/** Notch depth (px) cut into the first tree. */
export const notch = (t: number) => {
  let d = 0;
  for (const tr of TRIES) if (t >= tr) d += 5;
  if (t >= FINAL) d += 30;
  return d;
};
/** Tree fall angle (radians, clockwise) of the first tree. */
export const fallAngle = (t: number) => {
  const a = t - FINAL;
  if (a <= 0) return 0;
  const D = FALL_END - FINAL, MAX = 1.78;
  if (a < D) return MAX * Math.pow(a / D, 2.2);
  return MAX - 0.06 * Math.abs(Math.sin((a - D) * 11)) * Math.exp(-(a - D) * 5);
};
/** Tree shiver (px) after each blunt chop. */
export const treeShake = (t: number) => {
  let r = 0;
  for (const tr of TRIES) { const a = t - tr; if (a >= 0 && a < 0.7) r += Math.sin(a * 55) * 5 * (1 - a / 0.7); }
  return r;
};
/** Sunrise behind the tree 0..1. */
export const goldLand = (t: number) => smooth((t - FINAL - 0.3) / 1.5) * (1 - 0.55 * smooth((t - WAVE_END - 0.4) / 2.6));

export const triesDone = (t: number): number => ALL_CHOPS.filter((x) => t + 1e-9 >= x).length;

export interface Cam { cx: number; cy: number; s: number; shakeX: number; shakeY: number }
const P = (t: number, k: number) => Math.sin((2 * Math.PI * k * t) / DURATION_S);

export const camera = (t: number): Cam => {
  const fig = figureAt(t);
  const push = smooth((t - 2) / 6) * (1 - smooth((t - WAVE_END) / 1.5));
  const A = { cx: 760, cy: GROUND_Y - 210, s: 1.40 + 0.06 * push };
  const Z = { cx: 700, cy: GROUND_Y - 175, s: 1.62 + 0.03 * (t - SLUMP_END) };
  const F = { cx: fig.x + 60, cy: GROUND_Y - 235, s: 1.38 };
  const L = { cx: 760 + LOOP_D, cy: GROUND_Y - 210, s: 1.40 };
  const wZ = smooth((t - SLUMP_END) / 0.45) * (1 - smooth((t - SHARPEN_END) / 0.45));
  const wF = smooth((t - FINAL - 0.1) / 0.9);
  const wL = smooth((t - WAVE_END) / 1.5);
  const mix = (k: "cx" | "cy" | "s") => lerp(lerp(lerp(A[k], F[k], wF), Z[k], wZ), L[k], wL);
  let cx = mix("cx"), cy = mix("cy"), s = mix("s");
  // drift is periodic over the full length so the last frame meets frame 0
  cx += 16 * P(t, 2) + 8 * P(t, 5);
  cy += 10 * P(t, 3);
  s += 0.015 * P(t, 4);
  let shakeX = 0, shakeY = 0;
  const hit = (t0: number, amp: number, dur: number) => {
    if (t >= t0 && t < t0 + dur) {
      const fall = 1 - (t - t0) / dur;
      shakeX += Math.sin((t - t0) * 62) * amp * fall;
      shakeY += Math.cos((t - t0) * 50) * amp * 0.8 * fall;
      s += 0.014 * fall;
    }
  };
  for (const tr of TRIES) hit(tr, 12, 0.45);
  hit(FINAL, 10, 0.4);
  hit(FALL_END, 22, 0.6);
  return { cx, cy, s, shakeX, shakeY };
};

export interface Caption { s: number; e: number; text: string; gold?: string[] }
export const CAPTIONS: Caption[] = timeline.captions as Caption[];

export const hash01 = (n: number) => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };

/** Dev check: every caption is ≥1s, and CHOP n captions match the counter. */
export const validateCaptions = (): string[] => {
  const errs: string[] = [];
  for (const c of CAPTIONS) {
    if (c.e - c.s < 1.0 - 1e-6) errs.push(`caption "${c.text}" lasts ${(c.e - c.s).toFixed(2)}s`);
    const m = c.text.match(/^CHOP (\d)/);
    if (m) for (const tt of [c.s + 0.02, (c.s + c.e) / 2, c.e - 0.02]) if (triesDone(tt) !== Number(m[1])) errs.push(`"${c.text}" at ${tt.toFixed(2)} counter ${triesDone(tt)}`);
  }
  return errs;
};
