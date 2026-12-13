// Pure timeline logic for MindStick Short #09 "YOU CAN'T SEE THE WAY." (lantern in the fog)
import { J, RigPose, lerpJ, poseJoints } from "./StickRig";
import timeline from "./timeline.json";

export const FPS = timeline.fps;
export const DURATION_S = timeline.duration;
export const DURATION_FRAMES = DURATION_S * FPS;
export const CTA_START = timeline.ctaStart;
export const TRIES: number[] = timeline.tries;
export const N_TRIES = TRIES.length;
export const JERK = timeline.jerkDur;
export const SLUMP_END = timeline.slumpEnd;
export const PICKUP = timeline.pickup;
export const IGNITE = timeline.ignite;
export const INSPECT_END = timeline.inspectEnd;
export const SNAP = timeline.snap;
export const WALK_FREE_END = timeline.walkFreeEnd;
export const ARMS_END = timeline.armsUpEnd;
export const BUBBLE = timeline.bubble;

export const GROUND_Y = 1680;
export const FIG_S = 2.0;       // bigger figure (short08 review)
export const FRONT_X = 770;     // where his front foot meets the hidden rock
export const START_X = 520;
export const BACK_X = 585;      // where each stumble leaves him
export const SLUMP_X = 620;
export const ROCK_L = 822, ROCK_R = 962, ROCK_H = 66;
export const FREE_V = 112; // px/s after the breakthrough
export const WALK_W = 6.6;
export const PUSH_W = 5.6;

const clamp01 = (k: number) => Math.max(0, Math.min(1, k));
export const lerp = (a: number, b: number, k: number) => a + (b - a) * clamp01(k);
export const smooth = (k: number) => { const c = clamp01(k); return c * c * (3 - 2 * c); };

/** Rock top profile (world y offset above ground) at x. */
export const rockTop = (x: number) => (x <= ROCK_L || x >= ROCK_R ? 0 : ROCK_H * Math.pow(Math.sin(Math.PI * (x - ROCK_L) / (ROCK_R - ROCK_L)), 0.7));
/** Body lift while stepping up and over the rock after the breakthrough. */
const stepLift = (x: number) => {
  const a = ROCK_L - 40, b = ROCK_R + 40;
  if (x <= a || x >= b) return 0;
  return (ROCK_H + 6) * Math.sin(Math.PI * (x - a) / (b - a));
};

interface Raw { x: number; pose: RigPose; phase: number; facing: 1 | -1 }

const WALKS: [number, number, number, number, RigPose, number][] = [
  [0, TRIES[0], START_X, FRONT_X, "walk", WALK_W],
  [TRIES[0] + JERK, TRIES[1], BACK_X, FRONT_X, "push", PUSH_W],
  [TRIES[1] + JERK, TRIES[2], BACK_X, FRONT_X, "push", PUSH_W],
];
export const LEANWALK_END = SNAP + 6.3;
const LEAN_X = SLUMP_X + 24;
const freeX = (t: number) => {
  const d = Math.max(0, t - SNAP);
  return LEAN_X + FREE_V * d + 40 * (1 - Math.exp(-d * 4));
};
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
      // toe hits the hidden rock: recoils back, braced skidding feet (no walking while sliding)
      return { x: FRONT_X - (FRONT_X - BACK_X) * (1 - Math.pow(1 - k, 2.4)), pose: "jerk", phase: k, facing: 1 };
    }
  }
  const slumpStart = TRIES[2] + JERK;
  if (t < SLUMP_END) return { x: lerp(BACK_X, SLUMP_X, (t - slumpStart) / 1.5) + 5 * Math.sin(t * 1.3), pose: "tired", phase: t - slumpStart, facing: 1 };
  if (t < INSPECT_END) return { x: SLUMP_X, pose: "inspect", phase: t - SLUMP_END, facing: 1 };
  if (t < SNAP) return { x: SLUMP_X + lerp(0, 24, (t - INSPECT_END) / 1.0), pose: "lean", phase: t - INSPECT_END, facing: 1 };
  if (t < WALK_FREE_END) return { x: freeX(t), pose: t < LEANWALK_END ? "leanwalk" : "walk", phase: (t - SNAP) * WALK_W, facing: 1 };
  if (t < ARMS_END) return { x: FREE_END_X + 3 * Math.sin((t - WALK_FREE_END) * 1.3), pose: "armsup", phase: t - WALK_FREE_END, facing: 1 };
  return { x: FREE_END_X + 14 * Math.sin((t - ARMS_END) * 1.1), pose: "wave", phase: t - ARMS_END, facing: -1 };
};

const BOUNDS: [number, number][] = [
  ...TRIES.map((t) => [t, 0.08] as [number, number]),
  [TRIES[0] + JERK, 0.3], [TRIES[1] + JERK, 0.3], [TRIES[2] + JERK, 0.5],
  [SLUMP_END, 0.8], [INSPECT_END, 0.7], [SNAP, 0.35], [LEANWALK_END, 0.8], [WALK_FREE_END, 0.4], [ARMS_END, 0.4],
];

export interface Fig { x: number; y: number; facing: 1 | -1; j: J; pose: RigPose }
const jointsAt = (t: number, r: Raw): J => {
  let j = poseJoints(r.pose, r.phase);
  // after the breakthrough he walks holding the lantern out in front (bent elbow, gentle bob)
  if (r.pose === "walk" || r.pose === "leanwalk") {
    const bob = Math.sin(r.phase * 2) * 2.5;
    j = { ...j, elbowA: [j.neck[0] + 22, j.neck[1] + 30 + bob], handA: [j.neck[0] + 46, j.neck[1] + 20 + bob] };
  }
  return j;
};
export const figureAt = (t: number): Fig => {
  const r = raw(t);
  let j = jointsAt(t, r);
  for (const [b, d] of BOUNDS) {
    if (t >= b && t < b + d) {
      const p = raw(b - 1e-3);
      if (p.facing === r.facing) j = lerpJ(jointsAt(b - 1e-3, p), j, smooth((t - b) / d));
    }
  }
  const lift = t >= SNAP ? stepLift(r.x) : 0;
  return { x: r.x, y: GROUND_Y - lift, facing: r.facing, j, pose: r.pose };
};

export const toWorld = (f: Fig, p: [number, number]) => ({ x: f.x + f.facing * FIG_S * p[0], y: f.y + FIG_S * p[1] });

/** Where the lantern handle is: on the ground until he picks it up, then in hand A. */
const GROUND_LANTERN = (() => { const f = figureAt(PICKUP); return toWorld(f, f.j.handA); })();
export const lanternAt = (t: number) => {
  if (t < PICKUP) return { x: GROUND_LANTERN.x, y: GROUND_LANTERN.y, held: false };
  const f = figureAt(t);
  const h = toWorld(f, f.j.handA);
  return { x: h.x, y: h.y, held: true };
};
/** Lantern brightness 0..1 (ignites, flares at the snap). */
export const lanternGlow = (t: number) => smooth((t - IGNITE) / 0.6) * (1 + 0.35 * Math.exp(-Math.max(0, t - SNAP) * 2) * (t >= SNAP ? 1 : 0)) * (0.93 + 0.07 * Math.sin(t * 13) * Math.sin(t * 5.3));

/** Counter increments the instant he stumbles on the rock. */
export const triesDone = (t: number): number => TRIES.filter((x) => t + 1e-9 >= x).length;

/** Breeze 0..1 (scarf + fog drift). */
export const windAt = (t: number): number => {
  let w = 0.35;
  for (const g of TRIES) { const a = t - g; if (a > -0.1 && a < 1.0) w += 0.5 * Math.exp(-Math.pow((a - 0.15) / 0.3, 2)); }
  return w + 0.08 * Math.sin(t * 2.3);
};

export interface Cam { cx: number; cy: number; s: number; shakeX: number; shakeY: number }

export const camera = (t: number): Cam => {
  const fig = figureAt(t);
  const pushA = smooth((t - 11) / 6);
  const A = { cx: 735 + 0.25 * (Math.min(fig.x, FRONT_X + 40) - 705), cy: GROUND_Y - 185, s: lerp(1.36, 1.46, pushA) };
  const Z = { cx: SLUMP_X + 60 + 22 * Math.sin(t * 1.7), cy: GROUND_Y - 160 + 12 * Math.cos(t * 1.3), s: 1.78 + 0.04 * (t - 19) };
  const F = { cx: fig.x + 140 * (1 - smooth((t - WALK_FREE_END) / 2)) + 20, cy: GROUND_Y - 195, s: 1.38 + 0.03 * Math.max(0, t - ARMS_END) };
  const wZ = smooth((t - 18.4) / 1.4) * (1 - smooth((t - INSPECT_END) / 1.0));
  const wF = smooth((t - SNAP + 0.3) / 2.0);
  const mix = (k: "cx" | "cy" | "s") => lerp(lerp(A[k], F[k], wF), Z[k], wZ);
  let cx = mix("cx"), cy = mix("cy"), s = mix("s");
  const endK = smooth((t - WALK_FREE_END) / 2);
  cx += 24 * Math.sin(t * 0.82) + 14 * Math.sin(t * 0.33) + endK * 22 * Math.sin(t * 1.05);
  cy += endK * 12 * Math.sin(t * 0.9);
  cy += 18 * Math.cos(t * 0.58) + 8 * Math.cos(t * 0.21);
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
  for (const tr of TRIES) hit(tr, 10, 0.5);
  hit(SNAP, 9, 0.45);
  return { cx, cy, s, shakeX, shakeY };
};

export interface Caption { s: number; e: number; text: string; gold?: string[] }
export const CAPTIONS: Caption[] = timeline.captions as Caption[];

export const hash01 = (n: number) => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };

/** Dev check: every caption is ≥1s, and STUMBLE n captions match the counter. */
export const validateCaptions = (): string[] => {
  const errs: string[] = [];
  for (const c of CAPTIONS) {
    if (c.e - c.s < 1.0 - 1e-6) errs.push(`caption "${c.text}" lasts ${(c.e - c.s).toFixed(2)}s`);
    const m = c.text.match(/^STUMBLE (\d)/);
    if (m) for (const tt of [c.s + 0.02, (c.s + c.e) / 2, c.e - 0.02]) if (triesDone(tt) !== Number(m[1])) errs.push(`"${c.text}" at ${tt.toFixed(2)} counter ${triesDone(tt)}`);
  }
  return errs;
};
