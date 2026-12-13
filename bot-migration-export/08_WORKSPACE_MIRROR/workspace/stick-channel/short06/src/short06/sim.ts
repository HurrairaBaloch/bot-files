// Pure timeline logic for MindStick Short #06 "YOU'RE NOT BROKEN."
import type { RigPose } from "./StickRig";
import timeline from "./timeline.json";

export const FPS = timeline.fps;
export const DURATION_S = timeline.duration;
export const DURATION_FRAMES = DURATION_S * FPS;
export const CTA_START = timeline.ctaStart;
export const WALK_END = timeline.walkEnd;
export const KNEEL_START = timeline.kneelStart;
export const DROPS_START = timeline.dropsStart;
export const CYCLE = timeline.cycle;
export const STAND_UP = timeline.standUp;
export const WALK2_START = timeline.walk2Start;
export const WALK2_END = timeline.walk2End;
export const FLICKS: number[] = timeline.flicks;
export const SEAM_LAG = timeline.seamLag;
export const SEAM_DUR = timeline.seamDur;
export const SEAM_LABELS: string[] = timeline.seamLabels;
export const N_SEAMS = FLICKS.length;
export const WALK_W = 6.0; // walk-phase angular speed (rad/s)

export const START_X = 420;
export const GROUND_Y = 1680;
export const KNEEL_X = 800;
export const POT_X = KNEEL_X + 360;
export const POT_S = 1.25;
export const AFTER_X = POT_X - 150;
export const FIG_S = 1.48;

const clamp01 = (k: number) => Math.max(0, Math.min(1, k));
export const lerp = (a: number, b: number, k: number) => a + (b - a) * clamp01(k);
export const smooth = (k: number) => {
  const c = clamp01(k);
  return c * c * (3 - 2 * c);
};

/** Seams filled so far (counter): increments the instant a seam starts to glow. */
export const seamsDone = (t: number): number => {
  let n = 0;
  for (const f of FLICKS) if (t + 1e-9 >= f + SEAM_LAG) n += 1;
  return n;
};

/** 0..1 sweep progress of seam i. */
export const seamProgress = (t: number, i: number): number =>
  clamp01((t - (FLICKS[i] + SEAM_LAG)) / SEAM_DUR);

export const activeCycle = (t: number): number => {
  if (t < DROPS_START || t >= STAND_UP) return -1;
  return Math.min(N_SEAMS - 1, Math.floor((t - DROPS_START) / CYCLE));
};

export interface Fig {
  x: number;
  y: number;
  pose: RigPose;
  phase: number;
  facing: 1 | -1;
  showGlob: boolean;
}

const walkX1 = (t: number) => {
  const k = clamp01(t / WALK_END);
  return START_X + (KNEEL_X - START_X) * (1 - Math.pow(1 - k, 1.6));
};

export const figureAt = (t: number): Fig => {
  const y = GROUND_Y;
  const facing: 1 | -1 = 1;
  if (t < WALK_END) {
    return { x: walkX1(t), y, pose: "walk", phase: t * WALK_W, facing, showGlob: false };
  }
  if (t < KNEEL_START) {
    return { x: KNEEL_X + 4 * Math.sin(t * 1.25), y, pose: "tired", phase: t * 5.2, facing, showGlob: false };
  }
  if (t < DROPS_START) {
    return { x: KNEEL_X + 2 * Math.sin(t * 1.4), y, pose: "look_bag", phase: (t - KNEEL_START) * 3.4, facing, showGlob: false };
  }
  if (t < STAND_UP) {
    const i = Math.max(0, activeCycle(t));
    const start = DROPS_START + i * CYCLE;
    const local = t - start;
    const f = FLICKS[i];
    const liftEnd = f - start;
    if (local < liftEnd) {
      return { x: KNEEL_X + 2 * Math.sin(t * 1.1), y, pose: "lift_stone", phase: clamp01(local / liftEnd), facing, showGlob: true };
    }
    return { x: KNEEL_X + 2 * Math.sin(t * 1.1), y, pose: "drop_stone", phase: clamp01((t - f) / 0.55), facing, showGlob: false };
  }
  if (t < WALK2_START) {
    return { x: KNEEL_X + 2.4 * Math.sin(t * 1.15), y, pose: "look_up", phase: t * 5, facing, showGlob: false };
  }
  if (t < WALK2_END) {
    const k = smooth((t - WALK2_START) / (WALK2_END - WALK2_START));
    return { x: lerp(KNEEL_X, AFTER_X, k), y, pose: "walk", phase: (t - WALK2_START) * WALK_W, facing, showGlob: false };
  }
  // Recap / CTA: idle breath, weight-shift, a little sway — never a freeze
  return { x: AFTER_X + 5 * Math.sin(t * 1.15), y, pose: "awe", phase: t * 5.4, facing, showGlob: false };
};

/** Foot touchdown times (for audio) — walk pose touches down at phase = pi/2 + k*pi. */
export const footfalls = (): number[] => {
  const out: number[] = [];
  const add = (t0: number, t1: number) => {
    for (let k = 0; ; k++) {
      const t = t0 + (Math.PI / 2 + k * Math.PI) / WALK_W;
      if (t >= t1) break;
      out.push(+t.toFixed(3));
    }
  };
  add(0, WALK_END);
  add(WALK2_START, WALK2_END);
  return out;
};

/** Gold glob flying from the hand to the crack (flick → +0.35s). */
export const handWorld = (t: number) => {
  const fig = figureAt(Math.min(t, STAND_UP - 0.01));
  return { x: fig.x + 36 * FIG_S + 9, y: fig.y - 108 * FIG_S - 12 };
};

// Pot-local crack paths (origin = base centre, y up negative), before POT_S scale.
export const CRACKS: [number, number][][] = [
  [[-20, -176], [-10, -146], [-26, -118], [-12, -92]],
  [[30, -170], [22, -140], [38, -116], [26, -84]],
  [[-66, -110], [-38, -96], [-44, -66], [-18, -52]],
  [[70, -100], [40, -80], [48, -52], [22, -38]],
  [[-8, -60], [6, -34], [-8, -14], [0, 0]],
];
// Order the seams are filled in (matches the counter 1..5).
export const SEAM_ORDER = [0, 1, 2, 3, 4];

export const potLift = (t: number) => {
  const k = smooth((t - 29.5) / 4.5);
  return k * 46 + (k > 0 ? Math.sin(t * 1.3) * 5 * k : 0);
};

export const potGlow = (t: number) => {
  // 0..1 overall gold brightness of the mended pot
  const done = seamsDone(t);
  let g = 0;
  for (let i = 0; i < N_SEAMS; i++) g += seamProgress(t, i) / N_SEAMS;
  const lantern = smooth((t - STAND_UP) / 4);
  return Math.min(1, g * 0.55 + lantern * 0.45 + (done === 0 ? 0 : 0));
};

export const globAt = (t: number): { x: number; y: number; k: number; i: number } | null => {
  for (let i = 0; i < N_SEAMS; i++) {
    const f = FLICKS[i];
    if (t >= f && t < f + SEAM_LAG) {
      const k = (t - f) / SEAM_LAG;
      const a = handWorld(f);
      const c = CRACKS[SEAM_ORDER[i]][0];
      const bx = POT_X + c[0] * POT_S;
      const by = GROUND_Y + c[1] * POT_S;
      const e = smooth(k);
      return { x: lerp(a.x, bx, e), y: lerp(a.y, by, e) - Math.sin(k * Math.PI) * 70, k, i };
    }
  }
  return null;
};

export interface Cam {
  cx: number;
  cy: number;
  s: number;
  shakeX: number;
  shakeY: number;
}

export const camera = (t: number): Cam => {
  const fig = figureAt(t);
  let cx: number, cy: number, s: number;
  if (t < WALK_END) {
    const k = smooth(t / WALK_END);
    cx = fig.x + lerp(330, 190, k);
    cy = fig.y - lerp(200, 190, k);
    s = lerp(1.1, 1.2, k);
  } else if (t < STAND_UP) {
    const k = smooth((t - WALK_END) / (STAND_UP - WALK_END));
    cx = fig.x + 190;
    cy = fig.y - lerp(190, 205, k);
    s = lerp(1.2, 1.3, k);
  } else {
    const k = smooth((t - STAND_UP) / 4.5);
    const mid = (fig.x + POT_X) / 2 + 20;
    cx = lerp(fig.x + 190, mid, k);
    cy = fig.y - lerp(205, 255, k);
    s = lerp(1.3, 1.2, k);
  }
  const driftAmp = 1.15;
  const cxD = cx + 36 * driftAmp * Math.sin(t * 0.82) + 22 * Math.sin(t * 0.33);
  const cyD = cy + 24 * driftAmp * Math.cos(t * 0.58) + 12 * Math.cos(t * 0.21);
  let sD = s + 0.03 * driftAmp * Math.sin(t * 1.12);

  // soft punch as each gold dab lands
  let shakeX = 0, shakeY = 0;
  for (const f of FLICKS) {
    const d = f + SEAM_LAG;
    if (t >= d && t < d + 0.28) {
      const fall = 1 - (t - d) / 0.28;
      shakeX += Math.sin((t - d) * 62) * 3 * fall;
      shakeY += Math.cos((t - d) * 50) * 2.5 * fall;
      sD += 0.01 * fall;
    }
  }
  return { cx: cxD, cy: cyD, s: sD, shakeX, shakeY };
};

export interface Caption {
  s: number;
  e: number;
  text: string;
  gold?: string[];
}
export const CAPTIONS: Caption[] = timeline.captions as Caption[];

export const hash01 = (n: number) => {
  const s = Math.sin(n * 127.1 + 311.7) * 43758.5453;
  return s - Math.floor(s);
};

/** Dev check: every caption is ≥1s, and SEAM n captions match the counter. */
export const validateCaptions = (): string[] => {
  const errs: string[] = [];
  for (const c of CAPTIONS) {
    if (c.e - c.s < 1.0 - 1e-6) errs.push(`caption "${c.text}" lasts ${(c.e - c.s).toFixed(2)}s`);
    const m = c.text.match(/^SEAM (\d)/);
    if (m) {
      const n = Number(m[1]);
      for (const tt of [c.s + 0.02, (c.s + c.e) / 2, c.e - 0.02]) {
        if (seamsDone(tt) !== n) errs.push(`caption "${c.text}" at ${tt.toFixed(2)}s but counter is ${seamsDone(tt)}`);
      }
    }
  }
  return errs;
};
