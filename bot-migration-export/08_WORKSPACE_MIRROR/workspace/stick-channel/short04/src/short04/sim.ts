// Pure timeline logic for MindStick Short #04 "IT LOOKS TOO FAR."
import type { RigPose } from "./StickRig";
import timeline from "./timeline.json";

export const FPS = timeline.fps;
export const DURATION_S = timeline.duration;
export const DURATION_FRAMES = DURATION_S * FPS;
export const CTA_START = timeline.ctaStart;
export const LOOK_UP = { s: timeline.lookUpStart, e: timeline.lookUpEnd };
export const LANDING_T = timeline.landingT;
export const TIRED_START = timeline.tiredStart;
export const REVEAL_START = timeline.revealStart;
export const LAST_STEPS_START = timeline.lastStepsStart;
export const ARRIVE_T = timeline.arriveT;

export const RUN = 54;
export const RISE = 50;
export const START_X = 240;
export const START_Y = 2200;
export const N_LOWER = 16;
export const N_STEPS = 19;

const rawPlants = timeline.stepPlants as Record<string, number>;
export const STEP_PLANT: number[] = (() => {
  const out = new Array(N_STEPS + 1).fill(0);
  for (let n = 1; n <= N_STEPS; n++) out[n] = rawPlants[String(n)];
  return out;
})();

/** World position of the tread for step i (0 = ground at the foot of the stairs). */
export const STEP_POS: { x: number; y: number }[] = (() => {
  const pts: { x: number; y: number }[] = [];
  pts.push({ x: START_X, y: START_Y });
  for (let i = 1; i <= N_LOWER; i++) {
    pts.push({ x: START_X + i * RUN, y: START_Y - i * RISE });
  }
  // Landing walk target (step 16 already on the landing). Tired spot is further right.
  // Upper 3 steps go up-left from the left side of the landing.
  const landY = pts[N_LOWER].y;
  const upperOriginX = pts[N_LOWER].x - 104;
  const UR = 60;
  const UI = 52;
  pts.push({ x: upperOriginX - UR, y: landY - UI }); // 17
  pts.push({ x: upperOriginX - 2 * UR, y: landY - 2 * UI }); // 18
  pts.push({ x: upperOriginX - 3 * UR, y: landY - 3 * UI }); // 19
  return pts;
})();

export const LAND_Y = STEP_POS[N_LOWER].y;
export const TIRED_X = STEP_POS[N_LOWER].x + 256;
export const TURN_X = STEP_POS[N_LOWER].x - 100;
export const DOOR = { x: STEP_POS[19].x - 130, y: STEP_POS[19].y, w: 170, h: 320 };
export const WALL_X = TIRED_X + 120;

const clamp01 = (k: number) => Math.max(0, Math.min(1, k));
export const lerp = (a: number, b: number, k: number) => a + (b - a) * clamp01(k);
export const smooth = (k: number) => {
  const c = clamp01(k);
  return c * c * (3 - 2 * c);
};

/** Last planted step: 0 before the first plant, then 1..19. */
export const stepAt = (t: number): number => {
  let d = 0;
  for (let n = 1; n <= N_STEPS; n++) {
    if (t + 1e-9 >= STEP_PLANT[n]) d = n;
    else break;
  }
  return d;
};

/** 1-based step currently being climbed, or 0 if standing / not in a step window. */
export const climbingStep = (t: number): number => {
  if (t >= LOOK_UP.s && t < LOOK_UP.e) return 0;
  if (t >= LANDING_T && t < LAST_STEPS_START) return 0;
  if (t >= ARRIVE_T) return 0;
  for (let n = 1; n <= N_STEPS; n++) {
    const end = STEP_PLANT[n];
    const start = n === 1 ? 0 : n === 5 ? LOOK_UP.e : n === 17 ? LAST_STEPS_START : STEP_PLANT[n - 1];
    if (t >= start && t < end) return n;
  }
  return 0;
};

export interface Fig {
  x: number;
  y: number;
  pose: RigPose;
  phase: number;
  facing: 1 | -1;
}

const hop = (k: number, h = 10) => Math.sin(clamp01(k) * Math.PI) * h;

const climbToward = (from: number, to: number, t: number, start: number, end: number): Fig => {
  const k = smooth((t - start) / Math.max(0.01, end - start));
  const a = STEP_POS[from];
  const b = STEP_POS[to];
  return {
    x: lerp(a.x, b.x, k),
    y: lerp(a.y, b.y, k) - hop(k, to > N_LOWER ? 12 : 10),
    pose: "climb",
    phase: clamp01((t - start) / Math.max(0.01, end - start)),
    facing: to > N_LOWER ? -1 : 1,
  };
};

export const figureAt = (t: number): Fig => {
  const climbing = climbingStep(t);
  if (climbing > 0) {
    const from = climbing - 1;
    const start =
      climbing === 1 ? 0 : climbing === 5 ? LOOK_UP.e : climbing === 17 ? LAST_STEPS_START : STEP_PLANT[climbing - 1];
    return climbToward(from === 0 && climbing >= 17 ? 16 : from, climbing, t, start, STEP_PLANT[climbing]);
  }

  // Look-up on step 4
  if (t >= LOOK_UP.s && t < LOOK_UP.e) {
    return {
      x: STEP_POS[4].x + 3 * Math.sin(t * 1.4),
      y: STEP_POS[4].y,
      pose: "look_up",
      phase: t * 4.2,
      facing: 1,
    };
  }

  // On the landing: walk to the wall, tire, then turn and walk to the upper flight
  if (t >= LANDING_T && t < LAST_STEPS_START) {
    if (t < TIRED_START) {
      const k = smooth((t - LANDING_T) / (TIRED_START - LANDING_T));
      return {
        x: lerp(STEP_POS[16].x, TIRED_X, k),
        y: LAND_Y,
        pose: "walk",
        phase: (t - LANDING_T) * 6.2,
        facing: 1,
      };
    }
    if (t < REVEAL_START) {
      return {
        x: TIRED_X + 4.5 * Math.sin(t * 1.25),
        y: LAND_Y,
        pose: "tired",
        phase: t * 5.2,
        facing: 1,
        // k unused — weight-shift lives in the pose + x sway
      };
    }
    // Reveal: stand, turn, walk left toward the upper flight
    const turnE = REVEAL_START + 1.4;
    if (t < turnE) {
      const k = smooth((t - REVEAL_START) / 1.4);
      return {
        x: TIRED_X + 3 * Math.sin(t * 1.1),
        y: LAND_Y,
        pose: k < 0.45 ? "tired" : "look_up",
        phase: t * 5,
        facing: k < 0.55 ? 1 : -1,
      };
    }
    const walkE = 28.0;
    if (t < walkE) {
      const k = smooth((t - turnE) / (walkE - turnE));
      return {
        x: lerp(TIRED_X, TURN_X, k),
        y: LAND_Y,
        pose: "walk",
        phase: (t - turnE) * 6.0,
        facing: -1,
      };
    }
    // Hold at the foot of the last three steps — breathing and a slight sway, never a freeze
    return {
      x: TURN_X + 3.2 * Math.sin(t * 1.2),
      y: LAND_Y,
      pose: "awe",
      phase: t * 5.2,
      facing: -1,
    };
  }

  // After arriving at the door
  if (t >= ARRIVE_T) {
    return {
      x: STEP_POS[19].x + 4 * Math.sin(t * 1.15),
      y: STEP_POS[19].y,
      pose: "awe",
      phase: t * 5.4,
      facing: -1,
    };
  }

  // Standing on a planted lower step between climbs (shouldn't usually hit, but safe)
  const s = stepAt(t);
  const p = STEP_POS[s] ?? STEP_POS[0];
  return {
    x: p.x + 2.5 * Math.sin(t * 1.3),
    y: p.y,
    pose: "stand",
    phase: t * 4,
    facing: s >= 17 ? -1 : 1,
  };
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
  // Default: follow the figure, a little ahead and above, so the stairs rise through the frame.
  let cx = fig.x + (fig.facing === 1 ? 90 : -80);
  let cy = fig.y - 240;
  let s = 1.0;

  if (t < LOOK_UP.s) {
    const k = smooth(t / Math.max(0.2, LOOK_UP.s));
    cx = lerp(fig.x + 40, fig.x + 90, k);
    cy = lerp(fig.y - 300, fig.y - 340, k);
    s = 1.0;
  } else if (t < LOOK_UP.e) {
    // Zoom out so the figure stays in frame while the remaining stairs and dead-end wall tower above.
    const k = smooth((t - LOOK_UP.s) / (LOOK_UP.e - LOOK_UP.s));
    cx = lerp(fig.x + 90, 900, k);
    cy = lerp(fig.y - 340, 1620, k);
    s = lerp(1.0, 0.86, k);
  } else if (t < LOOK_UP.e + 1.35) {
    // Return to the figure quickly so mid-climb is not stuck in the lower gradient.
    const k = smooth((t - LOOK_UP.e) / 1.35);
    cx = lerp(900, fig.x + 110, k);
    cy = lerp(1620, fig.y - 340, k);
    s = lerp(0.86, 1.02, k);
  } else if (t < LANDING_T) {
    cx = fig.x + 110;
    cy = fig.y - 340;
    s = 1.02;
  } else if (t < TIRED_START) {
    const k = smooth((t - LANDING_T) / Math.max(0.2, TIRED_START - LANDING_T));
    cx = lerp(fig.x + 110, TIRED_X + 40, k);
    cy = lerp(fig.y - 340, LAND_Y - 280, k);
    s = lerp(1.02, 1.04, k);
  } else if (t < REVEAL_START) {
    // Slow crawl toward the corner already during the tired beat (anti-freeze + setup).
    const k = smooth((t - TIRED_START) / (REVEAL_START - TIRED_START));
    cx = lerp(TIRED_X + 40, TIRED_X - 40, k);
    cy = lerp(LAND_Y - 280, LAND_Y - 300, k);
    s = lerp(1.04, 1.07, k);
  } else if (t < LAST_STEPS_START) {
    // Pan around the corner: door and last three steps come into view.
    const k = smooth((t - REVEAL_START) / (LAST_STEPS_START - REVEAL_START));
    cx = lerp(TIRED_X - 40, DOOR.x + 80, k);
    cy = lerp(LAND_Y - 280, DOOR.y - 220, k);
    s = lerp(1.07, 1.12, k);
  } else if (t < ARRIVE_T) {
    const k = smooth((t - LAST_STEPS_START) / Math.max(0.2, ARRIVE_T - LAST_STEPS_START));
    cx = lerp(DOOR.x + 80, fig.x - 40, k);
    cy = lerp(DOOR.y - 220, fig.y - 260, k);
    s = lerp(1.12, 1.10, k);
  } else {
    const k = smooth((t - ARRIVE_T) / 5);
    cx = lerp(fig.x - 40, DOOR.x + 40, k);
    cy = lerp(fig.y - 260, DOOR.y - 200, k);
    s = lerp(1.10, 1.08, k);
  }

  // Ongoing micro-drift on the world layer so no beat settles into a still.
  // Stronger in long beats and the ending. Typography stays on the Overlay.
  const driftAmp = t >= ARRIVE_T ? 1 : t >= TIRED_START ? 0.85 : 0.55;
  const cxD = cx + 16 * driftAmp * Math.sin(t * 0.95);
  const cyD = cy + 12 * driftAmp * Math.cos(t * 0.72);
  const sD = s + 0.018 * driftAmp * Math.sin(t * 1.35);

  // Last 0.5s: ease toward the opening framing for a smoother loop.
  if (t >= DURATION_S - 0.5) {
    const k2 = smooth((t - (DURATION_S - 0.5)) / 0.5);
    cx = lerp(cxD, START_X + 80, k2 * 0.55);
    cy = lerp(cyD, START_Y - 200, k2 * 0.55);
    s = lerp(sD, 1.0, k2 * 0.55);
  } else {
    cx = cxD;
    cy = cyD;
    s = sD;
  }

  // Soft punch when the door really lands in frame (start of reveal).
  let shakeX = 0, shakeY = 0;
  if (t >= REVEAL_START && t < REVEAL_START + 0.55) {
    const fall = 1 - (t - REVEAL_START) / 0.55;
    s += 0.03 * fall;
    shakeX = Math.sin((t - REVEAL_START) * 58) * 5 * fall;
    shakeY = Math.cos((t - REVEAL_START) * 46) * 3 * fall;
  }
  return { cx, cy, s, shakeX, shakeY };
};

export interface Caption {
  s: number;
  e: number;
  text: string;
  gold?: string[];
  require_step?: number | null;
}

export const CAPTIONS: Caption[] = timeline.captions as Caption[];

export interface SfxEvent { t: number; type: string; n?: number }

export const sfxEvents = (): { duration: number; events: SfxEvent[] } => {
  const events: SfxEvent[] = [];
  events.push({ t: 0.0, type: "hook" });
  for (let n = 1; n <= N_STEPS; n++) {
    events.push({ t: STEP_PLANT[n], type: "step", n });
  }
  events.push({ t: LOOK_UP.s, type: "look_swell" });
  events.push({ t: TIRED_START, type: "exhale" });
  events.push({ t: REVEAL_START, type: "riser" });
  events.push({ t: REVEAL_START + 0.15, type: "reveal" });
  events.push({ t: ARRIVE_T, type: "arrive" });
  events.sort((a, b) => a.t - b.t);
  return { duration: DURATION_S, events };
};

export const hash01 = (n: number) => {
  const s = Math.sin(n * 127.1 + 311.7) * 43758.5453;
  return s - Math.floor(s);
};

/** Dev check: every caption is ≥1s, and any required step matches the counter for the whole window. */
export const validateCaptions = (): string[] => {
  const errs: string[] = [];
  for (const c of CAPTIONS) {
    if (c.e - c.s < 1.0 - 1e-6) errs.push(`caption "${c.text}" lasts ${(c.e - c.s).toFixed(2)}s`);
    if (c.require_step != null) {
      for (let t = c.s; t < c.e - 1e-9; t += 1 / FPS) {
        const d = stepAt(t);
        if (d !== c.require_step) {
          errs.push(`caption "${c.text}" at t=${t.toFixed(3)} has step ${d}, expected ${c.require_step}`);
          break;
        }
      }
    }
  }
  return errs;
};
