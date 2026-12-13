// Pure timeline logic for MindStick Short #02 "ONE STRIKE DOES NOTHING."
import type { RigPose } from "./StickRig";
import timeline from "./timeline.json";

export const FPS = timeline.fps;
export const DURATION_S = timeline.duration;
export const DURATION_FRAMES = DURATION_S * FPS;
export const STRIKES: number[] = timeline.strikes;
export const FINAL_T = timeline.finalT;
export const HAIRLINE_T = timeline.hairlineT;
export const SPREAD_T = timeline.spreadT;
export const CTA_START = timeline.ctaStart;
export const WALK_END = timeline.walkEnd;
export const LOOK_END = timeline.lookEnd;

export const GROUND_Y = 1180;
export const START_X = 150;
export const STAND_X = 418;
export const THRESHOLD_X = 640;
export const FIG_SCALE = 1.15;

const clamp01 = (k: number) => Math.max(0, Math.min(1, k));
const lerp = (a: number, b: number, k: number) => a + (b - a) * clamp01(k);
const smooth = (k: number) => {
  const c = clamp01(k);
  return c * c * (3 - 2 * c);
};
const easeIn = (k: number) => clamp01(k) * clamp01(k);

export const strikeCount = (t: number): number => {
  let n = 0;
  for (let i = 0; i < STRIKES.length; i++) {
    if (t + 1e-9 >= STRIKES[i]) n = i + 1;
    else break;
  }
  return n;
};

export const lastStrike = (t: number): { n: number; t: number } | null => {
  const n = strikeCount(t);
  if (n <= 0) return null;
  return { n, t: STRIKES[n - 1] };
};

const windupDur = (i: number): number => {
  const t = STRIKES[i];
  const prev = i === 0 ? LOOK_END : STRIKES[i - 1];
  const gap = t - prev;
  if (i === 99) return 1.55;
  if (i < 3) return Math.min(1.15, Math.max(0.7, gap - 0.45));
  return Math.max(0.08, Math.min(0.72, gap * 0.72));
};

const recoverDur = (i: number): number => {
  if (i === 99) return 0.55;
  if (i < 3) return 0.85;
  const t = STRIKES[i];
  const next = i < 99 ? STRIKES[i + 1] : t + 1;
  return Math.max(0.04, Math.min(0.5, (next - t) * 0.4));
};

export interface Fig {
  x: number;
  y: number;
  pose: RigPose;
  phase: number;
  facing: 1 | -1;
  hammer: "held" | "falling" | "ground";
  hammerX: number;
  hammerY: number;
  hammerAngle: number;
}

export const figureAt = (t: number): Fig => {
  // After the break: drop the hammer, stand in awe, walk to the threshold.
  if (t >= FINAL_T) {
    const dt = t - FINAL_T;
    const dropT = 0.28;
    let hammer: Fig["hammer"] = "held";
    let hammerX = 0, hammerY = 0, hammerAngle = 42;
    if (dt >= dropT) {
      const hd = dt - dropT;
      if (hd < 0.55) {
        hammer = "falling";
        const k = hd / 0.55;
        hammerX = STAND_X - 10 - k * 70;
        hammerY = GROUND_Y - 90 + 220 * k * k;
        hammerAngle = 42 + hd * 380;
        if (hammerY > GROUND_Y - 8) {
          hammerY = GROUND_Y - 8;
          hammer = "ground";
          hammerAngle = 110;
        }
      } else {
        hammer = "ground";
        hammerX = STAND_X - 80;
        hammerY = GROUND_Y - 8;
        hammerAngle = 110;
      }
    }

    // Recoil 0.25s in recover, then awe, then walk from 37.4 to 42.2
    if (dt < 0.28) {
      return { x: STAND_X + dt * 18, y: GROUND_Y, pose: "recover", phase: Math.min(1, dt / 0.28), facing: 1, hammer: dt >= dropT ? hammer : "held", hammerX, hammerY, hammerAngle };
    }
    const walkS = 37.4;
    const walkE = 42.2;
    if (t < walkS) {
      return { x: STAND_X + 8, y: GROUND_Y, pose: "awe", phase: t * 2, facing: 1, hammer, hammerX, hammerY, hammerAngle };
    }
    if (t < walkE) {
      const k = smooth((t - walkS) / (walkE - walkS));
      return { x: lerp(STAND_X + 8, THRESHOLD_X, k), y: GROUND_Y, pose: "walk", phase: (t - walkS) * 6.2, facing: 1, hammer, hammerX, hammerY, hammerAngle };
    }
    return { x: THRESHOLD_X, y: GROUND_Y, pose: "awe", phase: t * 2, facing: 1, hammer, hammerX, hammerY, hammerAngle };
  }

  // Walk in, already mid-stride at frame 0.
  if (t < WALK_END) {
    const k = smooth(t / WALK_END);
    return {
      x: lerp(START_X, STAND_X, k),
      y: GROUND_Y,
      pose: "walk_hammer",
      phase: 1.2 + t * 7.2,
      facing: 1,
      hammer: "held",
      hammerX: 0, hammerY: 0, hammerAngle: 0,
    };
  }
  if (t < LOOK_END) {
    return { x: STAND_X, y: GROUND_Y, pose: "look", phase: t * 3, facing: 1, hammer: "held", hammerX: 0, hammerY: 0, hammerAngle: 0 };
  }

  // Find the current or upcoming strike and drive swing/recover around it.
  let i = 0;
  for (let k = 0; k < STRIKES.length; k++) {
    if (t < STRIKES[k] + recoverDur(k)) { i = k; break; }
    i = k;
  }
  const T = STRIKES[i];
  const wu = windupDur(i);
  const rec = recoverDur(i);
  const start = T - wu;

  if (t < start) {
    // idle between recover of previous and next windup
    return { x: STAND_X, y: GROUND_Y, pose: "stand_hammer", phase: t * 3, facing: 1, hammer: "held", hammerX: 0, hammerY: 0, hammerAngle: 0 };
  }
  if (t < T) {
    const tDown = wu > 0.3 ? 0.16 : Math.min(0.12, wu * 0.55);
    const hold = Math.max(0, wu - tDown);
    const into = t - start;
    let phase: number;
    if (into < hold) {
      phase = 0.02 + 0.05 * Math.sin(into * (i === 99 ? 5 : 10));
    } else {
      phase = easeIn((into - hold) / Math.max(0.04, tDown));
    }
    return { x: STAND_X, y: GROUND_Y, pose: "swing", phase, facing: 1, hammer: "held", hammerX: 0, hammerY: 0, hammerAngle: 0 };
  }
  // recover after impact
  const pr = clamp01((t - T) / Math.max(0.04, rec));
  return { x: STAND_X, y: GROUND_Y, pose: "recover", phase: pr, facing: 1, hammer: "held", hammerX: 0, hammerY: 0, hammerAngle: 0 };
};

export interface Damage {
  scratches: number;
  chips: number;
  hairline: number;
  branches: number;
  split: number;
  n: number;
}

export const damageAt = (t: number): Damage => {
  const n = strikeCount(t);
  const split = t >= FINAL_T ? smooth((t - FINAL_T) / 1.45) : 0;
  return {
    scratches: clamp01(n / 8),
    chips: clamp01((n - 3) / 40),
    hairline: n >= 70 ? clamp01((n - 69) / 10) : 0,
    branches: n >= 86 ? clamp01((n - 85) / 14) : 0,
    split,
    n,
  };
};

export interface Cam { cx: number; cy: number; s: number; shakeX: number; shakeY: number }

export const camera = (t: number): Cam => {
  // Base framing: figure + rock, slightly below geometric center.
  let cx = 560;
  let cy = 980;
  let s = 1.05;

  if (t < 3.2) {
    // Start a touch wider so the walk-in reads, then settle.
    const k = smooth(t / 3.2);
    s = lerp(1.0, 1.08, k);
    cx = lerp(500, 560, k);
    cy = lerp(1040, 980, k);
  } else if (t < 23) {
    s = 1.08;
    cx = 560;
    cy = 980;
  } else if (t < HAIRLINE_T) {
    const k = smooth((t - 23) / Math.max(0.2, HAIRLINE_T - 23));
    s = lerp(1.08, 1.12, k);
    cx = lerp(560, 620, k);
    cy = lerp(980, 940, k);
  } else if (t < FINAL_T - 1.6) {
    const k = smooth((t - HAIRLINE_T) / Math.max(0.2, FINAL_T - 1.6 - HAIRLINE_T));
    s = lerp(1.12, 1.22, k);
    cx = lerp(620, 700, k);
    cy = lerp(940, 900, k);
  } else if (t < FINAL_T) {
    // Pull back so the split can read.
    const k = smooth((t - (FINAL_T - 1.6)) / 1.6);
    s = lerp(1.22, 1.02, k);
    cx = lerp(700, 580, k);
    cy = lerp(900, 980, k);
  } else if (t < 40) {
    const k = smooth((t - FINAL_T) / 2.4);
    s = lerp(1.02, 1.08, k);
    cx = lerp(580, 640, k);
    cy = lerp(980, 960, k);
  } else {
    const k = smooth((t - 40) / 5);
    s = lerp(1.08, 1.0, k);
    cx = lerp(640, 620, k);
    cy = lerp(960, 980, k);
  }

  // Impact punches + shakes from recent strikes.
  let punch = 0;
  let shakeX = 0;
  let shakeY = 0;
  const last = lastStrike(t);
  if (last) {
    const dt = t - last.t;
    if (dt >= 0 && dt < 0.42) {
      const fall = 1 - dt / 0.42;
      const amp = last.n === 100 ? 18 : last.n >= 86 ? 8 : last.n <= 3 ? 10 : 5;
      punch = (last.n === 100 ? 0.08 : 0.035) * fall;
      shakeX = Math.sin(dt * 86) * amp * fall;
      shakeY = Math.cos(dt * 70) * amp * 0.45 * fall;
    }
  }
  return { cx, cy, s: s + punch, shakeX, shakeY };
};

export interface Caption {
  s: number;
  e: number;
  text: string;
  gold?: string[];
}

export const CAPTIONS: Caption[] = [
  { s: 4.05, e: 6.50, text: "NOTHING.", gold: ["NOTHING."] },
  { s: 7.30, e: 9.70, text: "STILL NOTHING.", gold: ["NOTHING."] },
  { s: 11.70, e: 16.20, text: "STRIKE AFTER STRIKE." },
  { s: 17.30, e: 21.00, text: "KEEP GOING." },
  { s: 23.48, e: 25.30, text: "FIFTY STRIKES.", gold: ["FIFTY"] },
  { s: 25.40, e: 25.85, text: "STILL NO CRACK.", gold: ["CRACK."] },
  { s: 25.95, e: 29.10, text: "A CRACK.", gold: ["CRACK."] },
  { s: 29.40, e: 33.70, text: "DON'T STOP." },
  { s: 35.35, e: 39.90, text: "THE LAST STRIKE BROKE IT.", gold: ["LAST", "BROKE"] },
  { s: 40.20, e: 45.00, text: "THE OTHER 99 MADE IT POSSIBLE.", gold: ["99"] },
];

export interface SfxEvent { t: number; type: string; n?: number }

export const sfxEvents = (): { duration: number; events: SfxEvent[]; strikes: number[]; finalT: number; hairlineT: number } => {
  const events: SfxEvent[] = [];
  // Frame-0 hook energy
  events.push({ t: 0.0, type: "hook" });
  // Walk-in footsteps (already mid-stride at 0)
  for (const ft of [0.12, 0.42, 0.72, 1.02, 1.32, 1.62, 1.92]) {
    events.push({ t: ft, type: "step" });
  }
  STRIKES.forEach((t, i) => {
    const n = i + 1;
    const wu = windupDur(i);
    const tDown = wu > 0.3 ? 0.16 : Math.min(0.12, wu * 0.55);
    if (n <= 3 || n >= 86) {
      events.push({ t: t - tDown, type: "whoosh", n });
    }
    events.push({ t, type: "hit", n });
    if (n === 70) events.push({ t, type: "hairline" });
    if (n === 86 || n === 90 || n === 94 || n === 99) events.push({ t: t + 0.02, type: "crack_grow" });
    if (n === 100) events.push({ t, type: "break" });
  });
  events.push({ t: FINAL_T + 0.28, type: "hammer_drop" });
  events.sort((a, b) => a.t - b.t);
  return { duration: DURATION_S, events, strikes: STRIKES, finalT: FINAL_T, hairlineT: HAIRLINE_T };
};

// Deterministic 0..1 hash for stable particles across frames.
export const hash01 = (n: number) => {
  const s = Math.sin(n * 127.1 + 311.7) * 43758.5453;
  return s - Math.floor(s);
};
