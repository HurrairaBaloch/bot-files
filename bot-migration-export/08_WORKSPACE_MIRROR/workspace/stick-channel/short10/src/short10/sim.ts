// Pure timeline logic for MindStick Short #10 "THE DOOR WON'T OPEN." (push vs pull)
import { J, RigPose, lerpJ, poseJoints } from "./StickRig";
import timeline from "./timeline.json";

export const FPS = timeline.fps;
export const DURATION_S = timeline.duration;
export const DURATION_FRAMES = DURATION_S * FPS;
export const CTA_START = timeline.ctaStart;
export const TRIES: number[] = timeline.tries;
export const JERK = timeline.jerkDur;
export const SLUMP_END = timeline.slumpEnd;
export const LOOK_END = timeline.lookEnd;
export const REACH_END = timeline.reachEnd;
export const SNAP = timeline.snap;
export const PULL_END = timeline.pullEnd;
export const WALK_FREE_END = timeline.walkFreeEnd;
export const ARMS_END = timeline.armsUpEnd;
export const WAVE_END = timeline.waveEnd;
export const SIGN_GLOW = timeline.signGlow;
export const BUBBLE = timeline.bubble;

export const GROUND_Y = 1680;
export const FIG_S = 2.3;          // ~470px on screen at cam 1.36+
export const WALL_L = 860, WALL_R = 1080;
export const DOOR_L = 878, DOOR_R = 1062, DOOR_H = 540;
export const LOOP_D = 1100;        // second (closed) door for the loop
export const START_X = 640;
export const FRONT_X = 818;        // shoulder meets the door
export const BACK_X = 690;         // where each shove bounces him
export const SLUMP_X = 706;
export const REACH_X = 772;
export const PULL_X = 716;
export const FREE_END_X = 1262;
export const END_X = START_X + LOOP_D;
const W0 = 2 * Math.PI;            // stride rate chosen so the last frame's stride phase matches frame 0

const clamp01 = (k: number) => Math.max(0, Math.min(1, k));
export const lerp = (a: number, b: number, k: number) => a + (b - a) * clamp01(k);
export const smooth = (k: number) => { const c = clamp01(k); return c * c * (3 - 2 * c); };

interface Raw { x: number; pose: RigPose; phase: number; facing: 1 | -1 }

const WALKS: [number, number, number, number, RigPose, number][] = [
  [0, TRIES[0], START_X, FRONT_X, "leanwalk", W0],
  [TRIES[0] + JERK, TRIES[1], BACK_X, FRONT_X, "push", 5.6],
  [TRIES[1] + JERK, TRIES[2], BACK_X, FRONT_X, "push", 5.6],
  [PULL_END, WALK_FREE_END, PULL_X, FREE_END_X, "walk", 6.6],
  [WAVE_END, DURATION_S + 1e-6, FREE_END_X, END_X, "leanwalk", W0],
];

const raw = (t: number): Raw => {
  for (const [t0, t1, x0, x1, pose, w] of WALKS) {
    if (t >= t0 && t < t1) {
      const k = (t - t0) / (t1 - t0);
      // the final stride ends on the same phase as frame 0 (loop)
      const ph = t0 === WAVE_END ? (t - DURATION_S) * w : (t - t0) * w;
      return { x: x0 + (x1 - x0) * k, pose, phase: ph, facing: 1 };
    }
  }
  for (const tr of TRIES) {
    if (t >= tr && t < tr + JERK) {
      const k = (t - tr) / JERK;
      // bounces off the door: flung back, braced skidding feet (no walking while sliding)
      return { x: FRONT_X - (FRONT_X - BACK_X) * (1 - Math.pow(1 - k, 2.4)), pose: "jerk", phase: k, facing: 1 };
    }
  }
  const slumpStart = TRIES[2] + JERK;
  if (t < SLUMP_END) return { x: lerp(BACK_X, SLUMP_X, (t - slumpStart) / 1.5) + 5 * Math.sin(t * 1.3), pose: "tired", phase: t - slumpStart, facing: 1 };
  if (t < LOOK_END) return { x: SLUMP_X + 5 * Math.sin(t * 1.3), pose: "look", phase: t - SLUMP_END, facing: 1 };
  if (t < REACH_END) return { x: lerp(SLUMP_X, REACH_X, smooth((t - LOOK_END) / (REACH_END - LOOK_END))), pose: "reach", phase: (t - LOOK_END) / (REACH_END - LOOK_END), facing: 1 };
  if (t < PULL_END) return { x: lerp(REACH_X, PULL_X, 1 - Math.pow(1 - (t - SNAP) / (PULL_END - SNAP), 2)), pose: "pull", phase: (t - SNAP) / (PULL_END - SNAP), facing: 1 };
  if (t < ARMS_END) return { x: FREE_END_X + 3 * Math.sin((t - WALK_FREE_END) * 1.3), pose: "armsup", phase: t - WALK_FREE_END, facing: 1 };
  return { x: FREE_END_X + 14 * Math.sin((t - ARMS_END) * 1.1), pose: "wave", phase: t - ARMS_END, facing: -1 };
};

const BOUNDS: [number, number][] = [
  ...TRIES.map((t) => [t, 0.08] as [number, number]),
  [TRIES[0] + JERK, 0.3], [TRIES[1] + JERK, 0.3], [TRIES[2] + JERK, 0.5],
  [SLUMP_END, 0.5], [LOOK_END, 0.4], [SNAP, 0.15], [PULL_END, 0.4], [WALK_FREE_END, 0.4], [ARMS_END, 0.4], [WAVE_END, 0.35],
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
  return { x: r.x, y: GROUND_Y, facing: r.facing, j, pose: r.pose };
};

export const toWorld = (f: Fig, p: [number, number]) => ({ x: f.x + f.facing * FIG_S * p[0], y: f.y + FIG_S * p[1] });

/** Door open angle 0..1 (0 closed, 1 fully open). */
export const doorOpen = (t: number) => {
  const a = t - SNAP;
  if (a <= 0) return 0;
  const k = smooth(a / 0.75);
  return Math.min(1.04, k + 0.06 * Math.sin(a * 9) * Math.exp(-a * 3) * (a > 0.6 ? 1 : 0));
};
/** Door rattle (px) right after each shove. */
export const doorRattle = (t: number) => {
  let r = 0;
  for (const tr of TRIES) { const a = t - tr; if (a >= 0 && a < 0.6) r += Math.sin(a * 70) * 6 * (1 - a / 0.6); }
  return r;
};
/** PULL sign glow 0..1. */
export const signGlow = (t: number) => smooth((t - SIGN_GLOW) / 0.4) * (0.85 + 0.15 * Math.sin(t * 7)) * (1 - 0.6 * smooth((t - PULL_END) / 1.5));
/** Gold land behind the door 0..1. */
export const goldLand = (t: number) => smooth((t - SNAP - 0.1) / 1.4);

export const triesDone = (t: number): number => TRIES.filter((x) => t + 1e-9 >= x).length;

export interface Cam { cx: number; cy: number; s: number; shakeX: number; shakeY: number }
const P = (t: number, k: number) => Math.sin((2 * Math.PI * k * t) / DURATION_S);
const Q = (t: number, k: number) => Math.cos((2 * Math.PI * k * t) / DURATION_S);

export const camera = (t: number): Cam => {
  const fig = figureAt(t);
  const baseA = (x: number) => 760 + 0.25 * (Math.min(x, FRONT_X + 30) - 705);
  const push = smooth((t - 4) / 6);
  const A = { cx: baseA(fig.x), cy: GROUND_Y - 190, s: lerp(1.36, 1.46, push) * (1 - smooth((t - 23) / 0.01) * 0) };
  const Z = { cx: 850, cy: GROUND_Y - 250, s: 1.66 + 0.05 * (t - SLUMP_END) };
  const F = { cx: fig.x + 40, cy: GROUND_Y - 195, s: 1.40 };
  const L = { cx: baseA(fig.x - LOOP_D) + LOOP_D, cy: GROUND_Y - 190, s: 1.36 };
  const wZ = smooth((t - 9.8) / 0.8) * (1 - smooth((t - SNAP - 0.2) / 0.9));
  const wF = smooth((t - SNAP) / 1.2);
  const wL = smooth((t - WAVE_END) / 1.6);
  const mix = (k: "cx" | "cy" | "s") => lerp(lerp(lerp(A[k], F[k], wF), Z[k], wZ), L[k], wL);
  let cx = mix("cx"), cy = mix("cy"), s = mix("s");
  // drift is periodic over the full length so the last frame meets frame 0
  cx += 18 * P(t, 2) + 10 * P(t, 5);
  cy += 12 * P(t, 3);
  s += 0.02 * P(t, 4);
  let shakeX = 0, shakeY = 0;
  const hit = (t0: number, amp: number, dur: number) => {
    if (t >= t0 && t < t0 + dur) {
      const fall = 1 - (t - t0) / dur;
      shakeX += Math.sin((t - t0) * 62) * amp * fall;
      shakeY += Math.cos((t - t0) * 50) * amp * 0.8 * fall;
      s += 0.014 * fall;
    }
  };
  for (const tr of TRIES) hit(tr, 12, 0.5);
  hit(SNAP + 0.3, 9, 0.45);
  void Q;
  return { cx, cy, s, shakeX, shakeY };
};

export interface Caption { s: number; e: number; text: string; gold?: string[] }
export const CAPTIONS: Caption[] = timeline.captions as Caption[];

export const hash01 = (n: number) => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };

/** Dev check: every caption is ≥1s, and SHOVE n captions match the counter. */
export const validateCaptions = (): string[] => {
  const errs: string[] = [];
  for (const c of CAPTIONS) {
    if (c.e - c.s < 1.0 - 1e-6) errs.push(`caption "${c.text}" lasts ${(c.e - c.s).toFixed(2)}s`);
    const m = c.text.match(/^SHOVE (\d)/);
    if (m) for (const tt of [c.s + 0.02, (c.s + c.e) / 2, c.e - 0.02]) if (triesDone(tt) !== Number(m[1])) errs.push(`"${c.text}" at ${tt.toFixed(2)} counter ${triesDone(tt)}`);
  }
  return errs;
};
