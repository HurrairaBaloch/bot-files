// Pure timeline logic for MindStick Short #03 "NOTHING IS GROWING."
import type { RigPose } from "./StickRig";
import timeline from "./timeline.json";

export const FPS = timeline.fps;
export const DURATION_S = timeline.duration;
export const DURATION_FRAMES = DURATION_S * FPS;
export const SPROUT_T = timeline.sproutT;
export const CTA_START = timeline.ctaStart;
export const WALK_END = timeline.walkEnd;
export const PLANT_END = timeline.plantEnd;
export const LOOK_UNDER = { s: timeline.lookUnderStart, e: timeline.lookUnderEnd };

export const SURFACE_Y = 980;
export const START_X = 70;
export const STAND_X = 360;
export const SEED_X = 540;
export const SEED_Y = 1012;

const DAY_STARTS: number[] = (() => {
  const out: number[] = new Array(31).fill(0);
  const raw = timeline.dayStarts as Record<string, number>;
  for (let n = 1; n <= 30; n++) out[n] = raw[String(n)];
  return out;
})();

const clamp01 = (k: number) => Math.max(0, Math.min(1, k));
const lerp = (a: number, b: number, k: number) => a + (b - a) * clamp01(k);
const smooth = (k: number) => {
  const c = clamp01(k);
  return c * c * (3 - 2 * c);
};

/** Current day on the counter: 0 before day 1 starts, then 1..30. */
export const dayAt = (t: number): number => {
  let d = 0;
  for (let n = 1; n <= 30; n++) {
    if (t + 1e-9 >= DAY_STARTS[n]) d = n;
    else break;
  }
  return d;
};

export const dayStart = (n: number) => DAY_STARTS[n] ?? 0;
export const dayEnd = (n: number) => (n >= 30 ? DURATION_S : DAY_STARTS[n + 1]);

export const rootGrowth = (t: number): number => {
  const d = dayAt(t);
  if (d <= 0) return 0;
  // Roots start as soon as the seed is watered (day 1) and fill out by day 29.
  const base = dayStart(d);
  const end = dayEnd(d);
  const frac = d === 30 ? 1 : (d - 1 + clamp01((t - base) / Math.max(0.01, end - base))) / 29;
  return smooth(frac);
};

export const sproutGrow = (t: number): number => {
  if (t < SPROUT_T) return 0;
  const dt = t - SPROUT_T;
  // Fast rise to ~0.72 by t≈40, then a slow climb through the ending so a second leaf can grow.
  return Math.min(1, smooth(dt / 4.8) * 0.72 + smooth(dt / 14.8) * 0.28);
};

export interface Fig {
  x: number;
  y: number;
  pose: RigPose;
  phase: number;
  facing: 1 | -1;
  can: "held" | "ground";
  canX: number;
  canY: number;
  canAngle: number;
  pour: number; // 0..1 how far the can is tipped, for the water stream
}

const pourEnvelope = (t: number): number => {
  const d = dayAt(t);
  if (d <= 0 || t >= SPROUT_T) return 0;
  const s = dayStart(d);
  const e = dayEnd(d);
  const dur = e - s;
  const pourDur = d === 1 ? 1.35 : d === 15 || d === 29 ? 0.9 : Math.min(0.55, dur * 0.45);
  const pourS = s + (d <= 3 ? 0.2 : 0.04);
  const pourE = pourS + pourDur;
  if (t < pourS || t > pourE) return 0;
  const k = (t - pourS) / pourDur;
  // tip up, hold, tip back
  if (k < 0.22) return smooth(k / 0.22);
  if (k < 0.72) return 1;
  return 1 - smooth((k - 0.72) / 0.28);
};

export const figureAt = (t: number): Fig => {
  const groundCan = { can: "ground" as const, canX: STAND_X - 70, canY: SURFACE_Y - 6, canAngle: -12 };

  if (t >= SPROUT_T) {
    const dt = t - SPROUT_T;
    // recoil / step back, set the can down, then awe and a small step toward the sprout
    if (dt < 0.45) {
      return {
        x: STAND_X, y: SURFACE_Y, pose: "stand_can", phase: t * 3, facing: 1,
        can: "held", canX: 0, canY: 0, canAngle: 0, pour: 0,
      };
    }
    const walkS = 37.6;
    const walkE = 41.2;
    const canRock = { ...groundCan, canAngle: -12 + 11 * Math.sin(t * 1.35) };
    if (t < walkS) {
      return { x: STAND_X, y: SURFACE_Y, pose: "awe", phase: t * 5, facing: 1, pour: 0, ...canRock };
    }
    if (t < walkE) {
      const k = smooth((t - walkS) / (walkE - walkS));
      return {
        x: lerp(STAND_X, 400, k), y: SURFACE_Y, pose: "walk", phase: (t - walkS) * 6.0, facing: 1,
        pour: 0, ...canRock,
      };
    }
    // Hold at the plant, but keep breathing and a slight weight-shift so the ending never freezes.
    return {
      x: 400 + 3.5 * Math.sin(t * 1.15),
      y: SURFACE_Y,
      pose: "awe",
      phase: t * 5,
      facing: 1,
      pour: 0,
      ...canRock,
    };
  }

  if (t < WALK_END) {
    const k = smooth(t / WALK_END);
    return {
      x: lerp(START_X, 500, k),
      y: SURFACE_Y,
      pose: "walk_can",
      phase: 1.1 + t * 7.0,
      facing: 1,
      can: "held", canX: 0, canY: 0, canAngle: 0, pour: 0,
    };
  }
  if (t < PLANT_END) {
    const k = clamp01((t - WALK_END) / (PLANT_END - WALK_END));
    return {
      x: 500, y: SURFACE_Y, pose: "kneel_plant", phase: k, facing: 1,
      can: "held", canX: 0, canY: 0, canAngle: 0, pour: 0,
    };
  }

  const back = smooth((t - PLANT_END) / 0.4);
  const x = lerp(500, STAND_X, back);
  const pour = pourEnvelope(t);
  if (pour > 0.02) {
    return {
      x, y: SURFACE_Y, pose: "pour", phase: pour, facing: 1,
      can: "held", canX: 0, canY: 0, canAngle: 0, pour,
    };
  }
  // between pours: stand and look at the bare soil
  const d = dayAt(t);
  const pose: RigPose = (d === 15 || d === 29) ? "look" : "stand_can";
  return {
    x, y: SURFACE_Y, pose, phase: t * 3, facing: 1,
    can: "held", canX: 0, canY: 0, canAngle: 0, pour: 0,
  };
};

export interface Cam { cx: number; cy: number; s: number; shakeX: number; shakeY: number }

export const camera = (t: number): Cam => {
  let cx = 520;
  let cy = 1020;
  let s = 1.0;

  if (t < 3.5) {
    const k = smooth(t / 3.5);
    cx = lerp(400, 520, k);
    cy = lerp(1080, 1020, k);
    s = 1.0;
  } else if (t < LOOK_UNDER.s) {
    const k = smooth((t - 3.5) / Math.max(0.2, LOOK_UNDER.s - 3.5));
    cx = lerp(520, 580, k);
    cy = lerp(1020, 1080, k);
    s = lerp(1.0, 1.04, k);
  } else if (t < LOOK_UNDER.e) {
    const k = smooth((t - LOOK_UNDER.s) / (LOOK_UNDER.e - LOOK_UNDER.s));
    cx = lerp(580, 620, k);
    cy = lerp(1080, 1320, k);
    s = lerp(1.04, 1.16, k);
  } else if (t < dayStart(29)) {
    const k = smooth((t - LOOK_UNDER.e) / Math.max(0.2, dayStart(29) - LOOK_UNDER.e));
    cx = lerp(620, 540, k);
    cy = lerp(1320, 1020, k);
    s = lerp(1.16, 1.03, k);
  } else if (t < SPROUT_T) {
    const k = smooth((t - dayStart(29)) / Math.max(0.2, SPROUT_T - dayStart(29)));
    cx = lerp(540, 600, k);
    cy = lerp(1020, 980, k);
    s = lerp(1.03, 1.08, k);
  } else if (t < 41) {
    const k = smooth((t - SPROUT_T) / 3.2);
    cx = lerp(600, 620, k);
    cy = lerp(980, 1000, k);
    s = lerp(1.08, 1.10, k);
  } else {
    const k = smooth((t - 41) / 5);
    cx = lerp(620, 560, k);
    cy = lerp(1000, 1080, k);
    s = lerp(1.10, 1.02, k);
  }

  // Slow 2–3% camera drift on the scene from 0:38, so the ending never settles into a still.
  // Drift phase is frozen at 49.5, then we ease toward the opening framing for a smoother loop.
  if (t >= 38) {
    const u = Math.min(t - 38, 11.5);
    const cxD = cx + 10 * Math.sin(u * 0.45);
    const cyD = cy + 7 * Math.cos(u * 0.38);
    const sD = s + 0.025 * Math.sin(u * 0.7);
    if (t < 49.5) {
      cx = cxD; cy = cyD; s = sD;
    } else {
      const k2 = smooth((t - 49.5) / 0.5);
      cx = lerp(cxD, 400, k2 * 0.55);
      cy = lerp(cyD, 1080, k2 * 0.55);
      s = lerp(sD, 1.0, k2 * 0.55);
    }
  }

  // tiny punch when the sprout breaks
  let shakeX = 0, shakeY = 0;
  if (t >= SPROUT_T && t < SPROUT_T + 0.45) {
    const fall = 1 - (t - SPROUT_T) / 0.45;
    s += 0.04 * fall;
    shakeX = Math.sin((t - SPROUT_T) * 70) * 8 * fall;
    shakeY = Math.cos((t - SPROUT_T) * 58) * 4 * fall;
  }
  return { cx, cy, s, shakeX, shakeY };
};

export interface Caption {
  s: number;
  e: number;
  text: string;
  gold?: string[];
  require_day?: number | null;
}

export const CAPTIONS: Caption[] = timeline.captions as Caption[];

export interface SfxEvent { t: number; type: string; n?: number }

export const sfxEvents = (): { duration: number; events: SfxEvent[]; sproutT: number } => {
  const events: SfxEvent[] = [];
  events.push({ t: 0.0, type: "hook" });
  for (const ft of [0.12, 0.42, 0.72, 1.02, 1.32, 1.62, 1.92]) {
    events.push({ t: ft, type: "step" });
  }
  events.push({ t: 2.35, type: "kneel" });
  events.push({ t: 2.9, type: "pat_soil" });
  for (let n = 1; n <= 29; n++) {
    const s = dayStart(n);
    const e = dayEnd(n);
    const dur = e - s;
    const pourDur = n === 1 ? 1.35 : n === 15 || n === 29 ? 0.9 : Math.min(0.55, dur * 0.45);
    const pourS = s + (n <= 3 ? 0.2 : 0.04);
    events.push({ t: pourS + 0.08, type: n <= 3 || n === 15 || n === 29 ? "pour_long" : "pour", n });
    if (n <= 3 || n === 15 || n === 29) events.push({ t: pourS + pourDur * 0.4, type: "water_loop", n });
  }
  events.push({ t: LOOK_UNDER.s, type: "under_swell" });
  events.push({ t: SPROUT_T - 1.4, type: "riser" });
  events.push({ t: SPROUT_T, type: "sprout" });
  events.push({ t: SPROUT_T + 0.5, type: "can_set" });
  events.sort((a, b) => a.t - b.t);
  return { duration: DURATION_S, events, sproutT: SPROUT_T };
};

export const hash01 = (n: number) => {
  const s = Math.sin(n * 127.1 + 311.7) * 43758.5453;
  return s - Math.floor(s);
};

/** Dev check: every caption is ≥1s, and any required day matches the counter for the whole window. */
export const validateCaptions = (): string[] => {
  const errs: string[] = [];
  for (const c of CAPTIONS) {
    if (c.e - c.s < 1.0 - 1e-6) errs.push(`caption "${c.text}" lasts ${(c.e - c.s).toFixed(2)}s`);
    if (c.require_day != null) {
      for (let t = c.s; t < c.e - 1e-9; t += 1 / FPS) {
        const d = dayAt(t);
        if (d !== c.require_day) {
          errs.push(`caption "${c.text}" at t=${t.toFixed(3)} has day ${d}, expected ${c.require_day}`);
          break;
        }
      }
    }
  }
  return errs;
};
