// Pure timeline logic for MindStick Short #05 "YOU'RE CARRYING TOO MUCH."
import type { RigPose } from "./StickRig";
import timeline from "./timeline.json";

export const FPS = timeline.fps;
export const DURATION_S = timeline.duration;
export const DURATION_FRAMES = DURATION_S * FPS;
export const CTA_START = timeline.ctaStart;
export const COLLAPSE_START = timeline.collapseStart;
export const TIRED_START = timeline.tiredStart;
export const LOOK_START = timeline.lookStart;
export const DROPS_START = timeline.dropsStart;
export const STAND_UP = timeline.standUpStart;
export const FREE_WALK = timeline.freeWalkStart;
export const ARRIVE_T = timeline.arriveT;
export const BAG_DOWN_T = timeline.bagDownT;

export const START_X = 280;
export const GROUND_Y = 1680;
export const COLLAPSE_X = 980;
export const ARRIVE_X = 1620;
export const N_STONES = 5;

export const FOOTFALLS: number[] = timeline.footfalls as number[];
export const STONE_DROPS: number[] = timeline.stoneDrops as number[];
export const STONE_LABELS: string[] = timeline.stoneLabels as string[];

const CYCLE = 2.4; // seconds per stone (reach, lift, drop, recover)

const clamp01 = (k: number) => Math.max(0, Math.min(1, k));
export const lerp = (a: number, b: number, k: number) => a + (b - a) * clamp01(k);
export const smooth = (k: number) => {
  const c = clamp01(k);
  return c * c * (3 - 2 * c);
};

/** Stones still in the bag: 5 before the first drop, then 4..0. */
export const stonesLeft = (t: number): number => {
  let n = N_STONES;
  for (const d of STONE_DROPS) {
    if (t + 1e-9 >= d) n -= 1;
    else break;
  }
  return n;
};

/** Index of the stone currently being handled (0..4), or -1. */
export const activeStone = (t: number): number => {
  if (t < DROPS_START || t >= STAND_UP) return -1;
  for (let i = 0; i < N_STONES; i++) {
    const start = DROPS_START + i * CYCLE;
    const end = i === N_STONES - 1 ? STAND_UP : DROPS_START + (i + 1) * CYCLE;
    if (t >= start && t < end) return i;
  }
  return -1;
};

export const bagSagAt = (t: number): number => {
  const left = stonesLeft(t);
  // Full bag at 5, nearly empty at 0 (limp), gone after it is set down.
  if (t >= BAG_DOWN_T + 0.35) return 0;
  return 0.18 + (left / N_STONES) * 0.82;
};

export interface Fig {
  x: number;
  y: number;
  pose: RigPose;
  phase: number;
  facing: 1 | -1;
  showBag: boolean;
  bagSag: number;
  showHeldStone: boolean;
}

export const figureAt = (t: number): Fig => {
  const sag = bagSagAt(t);
  const y = GROUND_Y;
  const facing: 1 | -1 = 1;

  // Heavy walk up to the collapse
  if (t < COLLAPSE_START) {
    const k = smooth(t / COLLAPSE_START);
    return {
      x: lerp(START_X, COLLAPSE_X - 40, k),
      y,
      pose: "walk_bag",
      phase: t * 5.4,
      facing,
      showBag: true,
      bagSag: sag,
      showHeldStone: false,
    };
  }

  // Last heavy steps into a slump
  if (t < TIRED_START) {
    const k = smooth((t - COLLAPSE_START) / (TIRED_START - COLLAPSE_START));
    return {
      x: lerp(COLLAPSE_X - 40, COLLAPSE_X, k),
      y,
      pose: k < 0.55 ? "walk_bag" : "tired_bag",
      phase: k < 0.55 ? t * 4.2 : t * 5.2,
      facing,
      showBag: true,
      bagSag: sag,
      showHeldStone: false,
    };
  }

  // Tired hold — breath and weight-shift, never a freeze
  if (t < LOOK_START) {
    return {
      x: COLLAPSE_X + 4.5 * Math.sin(t * 1.25),
      y,
      pose: "tired_bag",
      phase: t * 5.2,
      facing,
      showBag: true,
      bagSag: sag,
      showHeldStone: false,
    };
  }

  // Open the bag and rummage
  if (t < DROPS_START) {
    return {
      x: COLLAPSE_X + 2.2 * Math.sin(t * 1.4),
      y,
      pose: "look_bag",
      phase: (t - LOOK_START) * 3.4,
      facing,
      showBag: true,
      bagSag: sag,
      showHeldStone: false,
    };
  }

  // Five lift-and-drop cycles
  if (t < STAND_UP) {
    const i = Math.max(0, activeStone(t));
    const start = DROPS_START + i * CYCLE;
    const local = t - start;
    const dropT = STONE_DROPS[i];
    const liftEnd = dropT - start; // time in the cycle when the stone leaves the hand
    if (local < liftEnd) {
      const k = clamp01(local / Math.max(0.15, liftEnd));
      return {
        x: COLLAPSE_X + 2 * Math.sin(t * 1.1),
        y,
        pose: "lift_stone",
        phase: k,
        facing,
        showBag: true,
        bagSag: sag,
        showHeldStone: true,
      };
    }
    const dropDur = 0.55;
    const dk = clamp01((t - dropT) / dropDur);
    return {
      x: COLLAPSE_X + 2 * Math.sin(t * 1.1),
      y,
      pose: "drop_stone",
      phase: dk,
      facing,
      showBag: true,
      bagSag: sag,
      showHeldStone: t < dropT + 0.12,
    };
  }

  // Stand up and set the empty bag down
  if (t < FREE_WALK) {
    const k = smooth((t - STAND_UP) / Math.max(0.05, BAG_DOWN_T - STAND_UP));
    const setting = t >= BAG_DOWN_T - 0.85;
    return {
      x: COLLAPSE_X + 2.4 * Math.sin(t * 1.15),
      y,
      pose: setting ? "set_bag" : "look_up",
      phase: setting ? clamp01((t - (BAG_DOWN_T - 0.85)) / 0.85) : t * 5,
      facing,
      showBag: t < BAG_DOWN_T,
      bagSag: 0.18,
      showHeldStone: false,
    };
  }

  // Light walk toward the clearing
  if (t < ARRIVE_T) {
    const k = smooth((t - FREE_WALK) / (ARRIVE_T - FREE_WALK));
    return {
      x: lerp(COLLAPSE_X, ARRIVE_X, k),
      y,
      pose: "walk",
      phase: (t - FREE_WALK) * 6.4,
      facing,
      showBag: false,
      bagSag: 0,
      showHeldStone: false,
    };
  }

  // Recap / CTA: idle breath, weight-shift, a little sway — never a freeze
  return {
    x: ARRIVE_X + 5 * Math.sin(t * 1.15),
    y,
    pose: "awe",
    phase: t * 5.4,
    facing,
    showBag: false,
    bagSag: 0,
    showHeldStone: false,
  };
};

export interface DroppedStone {
  x: number;
  y: number;
  angle: number;
  label: string;
  age: number;
}

/** Stones that have already been dropped, sitting on the path. */
export const droppedStones = (t: number): DroppedStone[] => {
  const out: DroppedStone[] = [];
  const fig = figureAt(Math.min(t, STAND_UP));
  for (let i = 0; i < N_STONES; i++) {
    const dropT = STONE_DROPS[i];
    if (t + 1e-9 < dropT) continue;
    const age = t - dropT;
    const fall = 0.22;
    const k = smooth(age / fall);
    const side = i % 2 === 0 ? -1 : 1;
    // Leave the stones behind the figure so the free walk does not step on them.
    const x = COLLAPSE_X - (78 + i * 30) + side * 26;
    const airY = GROUND_Y - lerp(120, 0, k) + Math.sin(clamp01(age / fall) * Math.PI) * -8;
    const y = age < fall ? airY : GROUND_Y;
    const angle = lerp(side * -18, side * (12 + i * 7), k);
    out.push({ x, y, angle, label: STONE_LABELS[i], age });
  }
  // fig unused except to keep the helper honest if we later parent to the hand
  void fig;
  return out;
};

/** Empty bag resting on the path after it is set down. */
export const bagOnGround = (t: number): { x: number; y: number; angle: number; sag: number } | null => {
  if (t < BAG_DOWN_T) return null;
  return { x: COLLAPSE_X - 70, y: GROUND_Y, angle: 14, sag: 0.12 };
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
  let cx = fig.x + 90;
  let cy = fig.y - 280;
  let s = 1.0;

  if (t < COLLAPSE_START) {
    const k = smooth(t / COLLAPSE_START);
    cx = lerp(fig.x + 50, fig.x + 90, k);
    cy = lerp(fig.y - 200, fig.y - 180, k);
    s = 1.18;
  } else if (t < LOOK_START) {
    const k = smooth((t - COLLAPSE_START) / (LOOK_START - COLLAPSE_START));
    cx = lerp(fig.x + 90, fig.x + 20, k);
    cy = lerp(fig.y - 180, fig.y - 170, k);
    s = lerp(1.18, 1.24, k);
  } else if (t < STAND_UP) {
    const k = smooth((t - LOOK_START) / (STAND_UP - LOOK_START));
    cx = lerp(fig.x + 20, fig.x + 8, k);
    cy = lerp(fig.y - 170, fig.y - 175, k);
    s = lerp(1.24, 1.28, k);
  } else if (t < ARRIVE_T) {
    const k = smooth((t - STAND_UP) / (ARRIVE_T - STAND_UP));
    cx = lerp(fig.x + 8, fig.x + 70, k);
    cy = lerp(fig.y - 175, fig.y - 190, k);
    s = lerp(1.28, 1.16, k);
  } else {
    const k = smooth((t - ARRIVE_T) / 5);
    cx = lerp(fig.x + 70, fig.x + 20, k);
    cy = lerp(fig.y - 190, fig.y - 200, k);
    s = lerp(1.16, 1.20, k);
  }

  // World-layer drift so a camera-follow on a dark path still changes pixels.
  // Figure also wanders in frame (not locked dead-center). Typography stays on the Overlay.
  const driftAmp = t >= ARRIVE_T ? 1.3 : t >= TIRED_START && t < FREE_WALK ? 1.15 : 1.15;
  const cxD = cx + 36 * driftAmp * Math.sin(t * 0.82) + 22 * Math.sin(t * 0.33);
  const cyD = cy + 24 * driftAmp * Math.cos(t * 0.58) + 12 * Math.cos(t * 0.21);
  const sD = s + 0.032 * driftAmp * Math.sin(t * 1.12);

  // Last 0.5s: settle slightly, but stay on the figure — do not pan back to the start
  // (the path is long; a loop-ease would leave the figure and look like a plot slip).
  if (t >= DURATION_S - 0.5) {
    const k2 = smooth((t - (DURATION_S - 0.5)) / 0.5);
    cx = lerp(cxD, fig.x + 16, k2 * 0.25);
    cy = lerp(cyD, fig.y - 200, k2 * 0.25);
    s = lerp(sD, 1.18, k2 * 0.25);
  } else {
    cx = cxD;
    cy = cyD;
    s = sD;
  }

  // Soft punch on each stone hitting the ground.
  let shakeX = 0, shakeY = 0;
  for (const d of STONE_DROPS) {
    if (t >= d && t < d + 0.28) {
      const fall = 1 - (t - d) / 0.28;
      shakeX += Math.sin((t - d) * 62) * 4 * fall;
      shakeY += Math.cos((t - d) * 50) * 3 * fall;
      s += 0.012 * fall;
    }
  }
  return { cx, cy, s, shakeX, shakeY };
};

export interface Caption {
  s: number;
  e: number;
  text: string;
  gold?: string[];
}

export const CAPTIONS: Caption[] = timeline.captions as Caption[];

export interface SfxEvent { t: number; type: string; n?: number }

export const sfxEvents = (): { duration: number; events: SfxEvent[] } => {
  const events: SfxEvent[] = [];
  events.push({ t: 0.0, type: "hook" });
  for (const t of FOOTFALLS) events.push({ t, type: t >= FREE_WALK ? "light_step" : "heavy_step" });
  events.push({ t: TIRED_START, type: "exhale" });
  events.push({ t: LOOK_START, type: "open" });
  STONE_DROPS.forEach((t, n) => events.push({ t, type: "stone", n: n + 1 }));
  events.push({ t: BAG_DOWN_T, type: "bag_down" });
  events.push({ t: FREE_WALK, type: "lift" });
  events.push({ t: ARRIVE_T, type: "arrive" });
  events.sort((a, b) => a.t - b.t);
  return { duration: DURATION_S, events };
};

export const hash01 = (n: number) => {
  const s = Math.sin(n * 127.1 + 311.7) * 43758.5453;
  return s - Math.floor(s);
};

/** Dev check: every caption is ≥1s. */
export const validateCaptions = (): string[] => {
  const errs: string[] = [];
  for (const c of CAPTIONS) {
    if (c.e - c.s < 1.0 - 1e-6) errs.push(`caption "${c.text}" lasts ${(c.e - c.s).toFixed(2)}s`);
  }
  return errs;
};
