// Pure timeline logic for MindStick Short #08 "WHAT'S HOLDING YOU BACK?"
import { J, RigPose, lerpJ, poseJoints } from "./StickRig";
import timeline from "./timeline.json";

export const FPS = timeline.fps;
export const DURATION_S = timeline.duration;
export const DURATION_FRAMES = DURATION_S * FPS;
export const CTA_START = timeline.ctaStart;
export const TRIES: number[] = timeline.tries;
export const N_TRIES = TRIES.length;
export const JERK = timeline.jerkDur;
export const BACK_ENDS: number[] = timeline.backEnds;
export const SLUMP_END = timeline.slumpEnd;
export const INSPECT_END = timeline.inspectEnd;
export const SNAP = timeline.snap;
export const WALK_FREE_END = timeline.walkFreeEnd;
export const ARMS_END = timeline.armsUpEnd;
export const BUBBLE = timeline.bubble;

export const GROUND_Y = 1680;
export const FIG_S = 1.48;
export const FRONT_X = 770;     // how far he gets before each gust
export const START_X = 500;
export const BACK_X = 545;      // where each gust leaves him
export const SLUMP_X = 620;
export const REED_X = 706;
export const FREE_V = 112; // px/s after the breakthrough
export const WALK_W = 6.6;
export const PUSH_W = 5.2;

const clamp01 = (k: number) => Math.max(0, Math.min(1, k));
export const lerp = (a: number, b: number, k: number) => a + (b - a) * clamp01(k);
export const smooth = (k: number) => { const c = clamp01(k); return c * c * (3 - 2 * c); };

interface Raw { x: number; pose: RigPose; phase: number; facing: 1 | -1 }

// Walk segments: [t0, t1, x0, x1, pose, phaseRate]
const WALKS: [number, number, number, number, RigPose, number][] = [
  [0, TRIES[0], START_X, FRONT_X, "walk", WALK_W],
  [TRIES[0] + JERK, TRIES[1], BACK_X, FRONT_X, "push", PUSH_W],
  [TRIES[1] + JERK, TRIES[2], BACK_X, FRONT_X, "push", PUSH_W],
];
export const LEANWALK_END = SNAP + 6.3;

const freeX = (t: number) => {
  const d = Math.max(0, t - SNAP);
  return LEAN_X + FREE_V * d + 40 * (1 - Math.exp(-d * 4));
};
const LEAN_X = SLUMP_X + 24;
export const FREE_END_X = freeX(WALK_FREE_END);

const raw = (t: number): Raw => {
  for (const [t0, t1, x0, x1, pose, w] of WALKS) {
    if (t >= t0 && t < t1) {
      const k = (t - t0) / (t1 - t0);
      return { x: x0 + (x1 - x0) * k, pose, phase: (t - t0) * w, facing: 1 };
    }
  }
  for (const tr of TRIES) {
    if (t >= tr && t < tr + JERK) {
      const k = (t - tr) / JERK;
      // body skids back with a decelerating slide; legs are braced (no walking while sliding)
      return { x: FRONT_X - (FRONT_X - BACK_X) * (1 - Math.pow(1 - k, 2.4)), pose: "jerk", phase: k, facing: 1 };
    }
  }
  const slumpStart = TRIES[2] + JERK;
  if (t < SLUMP_END) {
    return { x: lerp(BACK_X, SLUMP_X, (t - slumpStart) / 1.5) + 5 * Math.sin(t * 1.3), pose: "tired", phase: t - slumpStart, facing: 1 };
  }
  if (t < INSPECT_END) return { x: SLUMP_X, pose: "inspect", phase: t - SLUMP_END, facing: 1 };
  if (t < SNAP) return { x: SLUMP_X + lerp(0, 24, (t - INSPECT_END) / 1.0), pose: "lean", phase: t - INSPECT_END, facing: 1 };
  if (t < WALK_FREE_END) return { x: freeX(t), pose: t < LEANWALK_END ? "leanwalk" : "walk", phase: (t - SNAP) * WALK_W, facing: 1 };
  if (t < ARMS_END) return { x: FREE_END_X + 3 * Math.sin((t - WALK_FREE_END) * 1.3), pose: "armsup", phase: t - WALK_FREE_END, facing: 1 };
  return { x: FREE_END_X + 14 * Math.sin((t - ARMS_END) * 1.1), pose: "wave", phase: t - ARMS_END, facing: -1 };
};

// Pose transition blends (sec). Facing flips are instant turns.
const BOUNDS: [number, number][] = [
  ...TRIES.map((t) => [t, 0.08] as [number, number]),
  [TRIES[0] + JERK, 0.3], [TRIES[1] + JERK, 0.3], [TRIES[2] + JERK, 0.5],
  [SLUMP_END, 0.8], [INSPECT_END, 0.7], [SNAP, 0.35], [LEANWALK_END, 0.8], [WALK_FREE_END, 0.4], [ARMS_END, 0.4],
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

/** Foot touchdown times (for audio). */
export const footfalls = (): number[] => {
  const out: number[] = [];
  for (const [t0, t1, , , , w] of WALKS) {
    for (let k = 0; ; k++) { const t = t0 + (Math.PI / 2 + k * Math.PI) / w; if (t >= t1) break; out.push(t); }
  }
  for (let k = 0; ; k++) { const t = SNAP + (Math.PI / 2 + k * Math.PI) / WALK_W; if (t >= WALK_FREE_END) break; out.push(t); }
  return out;
};

/** Counter increments the instant a gust blows him back. */
export const triesDone = (t: number): number => TRIES.filter((x) => t + 1e-9 >= x).length;

/** Wind strength 0..1.4 (drives streaks, scarf, reeds). */
export const windAt = (t: number): number => {
  let w = 0.5;
  for (const g of TRIES) { const a = t - g; if (a > -0.4 && a < 1.2) w += 0.9 * Math.exp(-Math.pow((a - 0.1) / 0.45, 2)); }
  if (t >= INSPECT_END && t < SNAP) w += 0.5 * smooth((t - INSPECT_END) / 1.5);
  if (t >= SNAP) w = 0.5 + 0.9 * Math.exp(-(t - SNAP) / 0.8) * 0.5 + 0.0;
  if (t > WALK_FREE_END) w = 0.5 - 0.2 * smooth((t - WALK_FREE_END) / 2);
  return w + 0.08 * Math.sin(t * 2.3);
};

export interface Cam { cx: number; cy: number; s: number; shakeX: number; shakeY: number }

export const camera = (t: number): Cam => {
  const fig = figureAt(t);
  // A: the tether zone (peg + limit always in frame)
  const pushA = smooth((t - 11) / 6);
  const A = { cx: 705 + 0.25 * (Math.min(fig.x, FRONT_X + 40) - 705), cy: GROUND_Y - 215, s: lerp(1.18, 1.28, pushA) };
  // Z: close-up on the thread in the hand
  const Z = { cx: SLUMP_X + 20 + 22 * Math.sin(t * 1.7), cy: GROUND_Y - 130 + 12 * Math.cos(t * 1.3), s: 1.62 + 0.04 * (t - 19) };
  // F: follow the free walk / ending
  const F = { cx: fig.x + 150 * (1 - smooth((t - WALK_FREE_END) / 2)) + 20, cy: GROUND_Y - 225, s: 1.2 + 0.034 * Math.max(0, t - ARMS_END) };
  const wZ = smooth((t - 18.4) / 1.4) * (1 - smooth((t - INSPECT_END) / 1.0));
  const wF = smooth((t - SNAP + 0.3) / 2.0);
  const mix = (k: "cx" | "cy" | "s") => lerp(lerp(A[k], F[k], wF), Z[k], wZ);
  let cx = mix("cx"), cy = mix("cy"), s = mix("s");
  const endK = smooth((t - WALK_FREE_END) / 2);
  cx += 30 * Math.sin(t * 0.82) + 18 * Math.sin(t * 0.33) + endK * 26 * Math.sin(t * 1.05);
  cy += endK * 14 * Math.sin(t * 0.9);
  cy += 22 * Math.cos(t * 0.58) + 10 * Math.cos(t * 0.21);
  s += 0.03 * Math.sin(t * 1.12);
  let shakeX = 0, shakeY = 0;
  const hit = (t0: number, amp: number, dur: number) => {
    if (t >= t0 && t < t0 + dur) {
      const fall = 1 - (t - t0) / dur;
      shakeX += Math.sin((t - t0) * 62) * amp * fall;
      shakeY += Math.cos((t - t0) * 50) * amp * 0.8 * fall;
      s += 0.012 * fall;
    }
  };
  for (const tr of TRIES) hit(tr, 9, 0.5);
  hit(SNAP, 10, 0.45);
  return { cx, cy, s, shakeX, shakeY };
};

export interface Caption { s: number; e: number; text: string; gold?: string[] }
export const CAPTIONS: Caption[] = timeline.captions as Caption[];

export const hash01 = (n: number) => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };

/** Dev check: every caption is ≥1s, and TRY n captions match the counter. */
export const validateCaptions = (): string[] => {
  const errs: string[] = [];
  for (const c of CAPTIONS) {
    if (c.e - c.s < 1.0 - 1e-6) errs.push(`caption "${c.text}" lasts ${(c.e - c.s).toFixed(2)}s`);
    const m = c.text.match(/^TRY (\d)/);
    if (m) for (const tt of [c.s + 0.02, (c.s + c.e) / 2, c.e - 0.02]) if (triesDone(tt) !== Number(m[1])) errs.push(`"${c.text}" at ${tt.toFixed(2)} counter ${triesDone(tt)}`);
  }
  return errs;
};
