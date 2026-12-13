// Pure timeline logic for MindStick Short #01 "WHO CROSSES THE GAP?"
// Shared by the video and by scripts/export_events.ts (audio sync).
import type { RigPose } from "./StickRig";

export const FPS = 30;
export const DURATION_S = 46;
export const DURATION_FRAMES = DURATION_S * FPS;

export const LANE_W = 1012;
export const LANE_H = 290;
export const GROUND_Y = 196;
export const GAP_L = 300;
export const GAP_R = 760;
export const PLANK_W = 46; // 10 planks span the gap
export const PILE_X = 104;
export const DOOR_X = 880;

const lerp = (a: number, b: number, k: number) => a + (b - a) * Math.max(0, Math.min(1, k));
const smooth = (k: number) => { const c = Math.max(0, Math.min(1, k)); return c * c * (3 - 2 * c); };

export interface Builder {
  x: number; y: number; pose: RigPose; facing: 1 | -1; phase: number; opacity: number;
  planks: number;           // planks permanently laid
  layingPlank: number;      // 0..1 slide-in progress of the plank being laid (index = planks)
  fallingPlank: number;     // -1 none, else 0..1 fall progress for the cracked plank (index = planks)
  crackedAt?: number;
}

export interface Cycle { start: number; dur: number; plankIndex: number; cracks?: boolean; final?: boolean }

const A_END = 0.42, B_END = 0.66;

const builderAt = (t: number, cycles: Cycle[], walkPhaseRate: number, run: boolean): Builder | null => {
  for (const c of cycles) {
    if (t < c.start || t >= c.start + c.dur) continue;
    const k = (t - c.start) / (c.cracks ? c.dur - 0.8 : c.dur); // the crack cycle has a 0.8s "look" pause
    const base = (c.plankIndex);
    const tip = GAP_L + base * PLANK_W;
    const workX = tip - 22;
    const ph = t * walkPhaseRate;
    if (k < A_END) {
      return { x: lerp(PILE_X + 20, workX, smooth(k / A_END)), y: GROUND_Y, pose: "carry", facing: 1, phase: ph, opacity: 1, planks: base, layingPlank: 0, fallingPlank: -1 };
    }
    if (k < B_END) {
      const kb = (k - A_END) / (B_END - A_END);
      return { x: workX, y: GROUND_Y, pose: "kneel_hammer", facing: 1, phase: Math.PI / 2 + kb * Math.PI * 4, opacity: 1, planks: base, layingPlank: Math.min(1, kb / 0.3), fallingPlank: -1 };
    }
    if (c.cracks) {
      const crackStart = c.start + B_END * (c.dur - 0.8);
      const tl = t - crackStart; // 0 .. (dur-0.8)*(1-B_END)+0.8
      if (tl < 1.1) {
        return { x: workX, y: GROUND_Y, pose: "look", facing: 1, phase: ph, opacity: 1, planks: base, layingPlank: 0, fallingPlank: Math.min(1, tl / 1.0) };
      }
      const rest = c.start + c.dur - (crackStart + 1.1);
      const kc = (t - crackStart - 1.1) / rest;
      return { x: lerp(workX, PILE_X + 20, smooth(kc)), y: GROUND_Y, pose: run ? "run" : "walk", facing: -1, phase: ph, opacity: 1, planks: base, layingPlank: 0, fallingPlank: -1 };
    }
    if (c.final) {
      return null; // handled by caller
    }
    const kc = (k - B_END) / (1 - B_END);
    return { x: lerp(workX, PILE_X + 20, smooth(kc)), y: GROUND_Y, pose: run ? "run" : "walk", facing: -1, phase: ph, opacity: 1, planks: base + 1, layingPlank: 0, fallingPlank: -1 };
  }
  return null;
};

// ---------------- DISCIPLINE ----------------
export const DISC_C = 3.4;
export const DISC_CYCLES: Cycle[] = (() => {
  const out: Cycle[] = [];
  let s = -0.6;
  const plan: { idx: number; cracks?: boolean }[] = [
    { idx: 0 }, { idx: 1 }, { idx: 2 }, { idx: 3 }, { idx: 4 }, { idx: 5 },
    { idx: 6, cracks: true }, { idx: 6 }, { idx: 7 }, { idx: 8 }, { idx: 9 },
  ];
  plan.forEach((p, i) => {
    const dur = p.cracks ? DISC_C + 0.8 : DISC_C;
    out.push({ start: s, dur, plankIndex: p.idx, cracks: p.cracks, final: i === plan.length - 1 });
    s += dur;
  });
  return out;
})();
const LAST = DISC_CYCLES[DISC_CYCLES.length - 1];
export const DISC_LAST_LAID = LAST.start + B_END * LAST.dur;
export const DISC_ARRIVE = DISC_LAST_LAID + 1.8;
export const CRACK_T = (() => { const c = DISC_CYCLES.find((x) => x.cracks)!; return c.start + B_END * (c.dur - 0.8); })();

export const DISC_ENTER: [number, number] = [39.0, 40.5]; // walks through the door
export const discipline = (t: number): Builder => {
  if (t >= DISC_LAST_LAID) {
    const k = (t - DISC_LAST_LAID) / 1.8;
    const startX = GAP_L + 9 * PLANK_W - 22;
    if (k < 1) return { x: lerp(startX, DOOR_X - 40, smooth(k)), y: GROUND_Y, pose: "walk", facing: 1, phase: t * 7, opacity: 1, planks: 10, layingPlank: 0, fallingPlank: -1 };
    if (t < DISC_ENTER[0]) return { x: DOOR_X - 40, y: GROUND_Y, pose: "stand", facing: 1, phase: t * 3, opacity: 1, planks: 10, layingPlank: 0, fallingPlank: -1 };
    const ke = (t - DISC_ENTER[0]) / (DISC_ENTER[1] - DISC_ENTER[0]);
    return { x: lerp(DOOR_X - 40, DOOR_X + 4, ke), y: GROUND_Y, pose: "walk", facing: 1, phase: t * 6, opacity: 1 - smooth((ke - 0.35) / 0.65), planks: 10, layingPlank: 0, fallingPlank: -1 };
  }
  const b = builderAt(t, DISC_CYCLES, 7, false);
  if (b) return b;
  return { x: PILE_X + 20, y: GROUND_Y, pose: "carry", facing: 1, phase: t * 7, opacity: 1, planks: 0, layingPlank: 0, fallingPlank: -1 };
};
// One plank per day: the day counter is the plank being worked on (the cracked plank is re-laid the same day).
export const discDay = (t: number) => {
  if (t >= DISC_LAST_LAID) return 10;
  const c = DISC_CYCLES.find((x) => t >= x.start && t < x.start + x.dur);
  return c ? c.plankIndex + 1 : 1;
};
export const discPlanks = (t: number) => { const b = discipline(t); return b.planks + (b.layingPlank >= 1 ? 1 : 0); };

// ---------------- MOTIVATION ----------------
export const MOT_C = 1.5;
export const MOT_CYCLES: Cycle[] = [0, 1, 2, 3].map((i) => ({ start: -0.3 + i * MOT_C, dur: MOT_C, plankIndex: i }));
export const MOT_STOP = MOT_CYCLES[3].start + B_END * MOT_C; // 4th plank laid
export const MOT_SIT = 6.7;
export const LOOK_ON = 40.2; // the others stand / turn to watch the door

export const motivation = (t: number): Builder => {
  if (t >= MOT_STOP) {
    const x = GAP_L + 3 * PLANK_W - 22;
    const pose: RigPose = t < MOT_SIT ? "look" : t < LOOK_ON ? "sit" : "look";
    if (t >= 42.2) {
      const k = smooth((t - 42.2) / 3.8);
      return { x: lerp(x, PILE_X + 30, k), y: GROUND_Y, pose: "walk", facing: -1, phase: t * 7, opacity: 1, planks: 4, layingPlank: 0, fallingPlank: -1 };
    }
    return { x, y: GROUND_Y, pose, facing: 1, phase: t * 3, opacity: 1, planks: 4, layingPlank: 0, fallingPlank: -1 };
  }
  const b = builderAt(t, MOT_CYCLES, 12, true);
  if (b) return b;
  return { x: PILE_X + 20, y: GROUND_Y, pose: "carry", facing: 1, phase: t * 12, opacity: 1, planks: 0, layingPlank: 0, fallingPlank: -1 };
};
export const motPlanks = (t: number) => { const b = motivation(t); return b.planks + (b.layingPlank >= 1 ? 1 : 0); };

// ---------------- SHORTCUT ----------------
export const SC_RUN = 10.0;
export const SC_JUMP = 11.0;
export const SC_FALL = 11.9;
export const SC_IMPACT = 12.7;
export const SC_CLIMB: [number, number] = [39.4, 40.8];
export const shortcut = (t: number): Builder => {
  const base = { planks: 0, layingPlank: 0, fallingPlank: -1, opacity: 1 } as const;
  if (t >= SC_CLIMB[0]) {
    const k = smooth((t - SC_CLIMB[0]) / (SC_CLIMB[1] - SC_CLIMB[0]));
    return { ...base, x: GAP_L - 30, y: GROUND_Y + (1 - k) * 110, pose: k < 1 ? "jump" : "look", facing: 1, phase: t * 3 };
  }
  if (t < SC_RUN) return { ...base, x: 170, y: GROUND_Y, pose: "bounce", facing: 1, phase: t * 5 };
  if (t < SC_JUMP) {
    const k = (t - SC_RUN) / (SC_JUMP - SC_RUN);
    return { ...base, x: lerp(110, GAP_L - 6, k * k), y: GROUND_Y, pose: "run", facing: 1, phase: t * 16 };
  }
  if (t < SC_FALL) {
    const k = (t - SC_JUMP) / (SC_FALL - SC_JUMP);
    return { ...base, x: lerp(GAP_L - 6, GAP_L + 175, k), y: GROUND_Y - Math.sin(k * Math.PI * 0.8) * 34 + k * 30, pose: "jump", facing: 1, phase: t };
  }
  const k = (t - SC_FALL) / 0.9;
  return { ...base, x: GAP_L + 175 + k * 30, y: GROUND_Y + 30 + k * k * 300, pose: "fall", facing: 1, phase: (t - SC_FALL) * 4, opacity: k < 1 ? 1 : 0 };
};

// ---------------- OVERTHINKING ----------------
// Ending: after watching Discipline cross, Overthinking finally walks to the pile and picks up a plank.
export const OV_START: [number, number, number] = [41.6, 43.0, 46.0]; // walk to pile, pick up, carry toward edge
export const overthinking = (t: number): Builder => {
  const base = { opacity: 1, planks: 0, layingPlank: 0, fallingPlank: -1 } as const;
  if (t < LOOK_ON) return { ...base, x: GAP_L - 40, y: GROUND_Y, pose: "think", facing: 1, phase: t * 3 };
  if (t < OV_START[0]) return { ...base, x: GAP_L - 40, y: GROUND_Y, pose: "look", facing: 1, phase: t * 3 };
  if (t < OV_START[1]) return { ...base, x: lerp(GAP_L - 40, PILE_X + 20, smooth((t - OV_START[0]) / (OV_START[1] - OV_START[0]))), y: GROUND_Y, pose: "walk", facing: -1, phase: t * 7 };
  return { ...base, x: lerp(PILE_X + 20, GAP_L - 30, smooth((t - OV_START[1]) / (OV_START[2] - OV_START[1]))), y: GROUND_Y, pose: "carry", facing: 1, phase: t * 7 };
};

// ---------------- CAMERA ----------------
// World = the 4 stacked lanes (lane i at y = i*LANE_STEP). Camera maps world (cx, cy) to screen (540, VIEW_CY) at scale s.
export const LANE_STEP = LANE_H + 12;
export const VIEW_CY = 840;
export interface Cam { cx: number; cy: number; s: number }
export const WIDE: Cam = { cx: 506, cy: 631, s: 0.88 };
const WORLD_H = 4 * LANE_STEP - 12;
const VIEW_TOP = 282, VIEW_BOT = 1340;
const clampCy = (c: Cam): Cam => { const lo = (VIEW_CY - VIEW_TOP) / c.s, hi = WORLD_H - (VIEW_BOT - VIEW_CY) / c.s; return lo > hi ? c : { ...c, cy: Math.max(lo, Math.min(hi, c.cy)) }; };
const laneCy = (i: number) => i * LANE_STEP + LANE_H / 2;
const clampCx = (cx: number, s: number) => { const half = 540 / s; return Math.max(half - 10, Math.min(LANE_W + 10 - half, cx)); };
const easeIO = (k: number) => { const c = Math.max(0, Math.min(1, k)); return c < 0.5 ? 4 * c * c * c : 1 - Math.pow(-2 * c + 2, 3) / 2; };
const mix = (a: Cam, b: Cam, k: number): Cam => ({ cx: lerp(a.cx, b.cx, k), cy: lerp(a.cy, b.cy, k), s: lerp(a.s, b.s, k) });

type Shot = { s: number; e: number; f: (t: number) => Cam; blend?: number };
const SHOTS: Shot[] = [
  // frame-0 push-in (already moving on frame 0)
  { s: 0, e: 1.3, f: (t) => { const k = 1 - Math.pow(1 - Math.min(1, t / 1.3), 2); return { cx: 506, cy: WIDE.cy - 40 * k, s: 0.88 + 0.22 * k }; } },
  { s: 1.3, e: 8.0, blend: 0.9, f: (t) => { const s = 1.75 + 0.05 * (t - 1.3) / 6.7; return { cx: clampCx(motivation(t).x + 170, s), cy: laneCy(0) + 10, s }; } },
  { s: 8.0, e: 13.2, blend: 0.8, f: (t) => { const sc = shortcut(Math.min(t, SC_FALL + 0.4)); const s = 1.75; return { cx: clampCx(sc.x + 150, s), cy: laneCy(1) + 10 + Math.max(0, Math.min(1, (t - SC_FALL) / 0.8)) * 40, s }; } },
  { s: 13.2, e: 15.8, blend: 0.7, f: (t) => ({ cx: clampCx(470, 1.9), cy: laneCy(2) + 10, s: 1.9 + 0.08 * (t - 13.2) / 2.6 }) },
  { s: 15.8, e: 38.3, blend: 0.9, f: (t) => {
      const tip = GAP_L + discPlanks(t) * PLANK_W;
      const punch = t >= CRACK_T && t < CRACK_T + 1.2 ? 0.14 * Math.sin(Math.min(1, (t - CRACK_T) / 1.2) * Math.PI) : 0;
      const s = 1.8 + 0.05 * Math.sin((t - 15.8) * 0.35) + punch;
      const follow = 0.5 * ((PILE_X + tip) / 2 + 60) + 0.5 * (discipline(t).x + 40);
      return { cx: clampCx(follow, s), cy: laneCy(3) - 6, s };
    } },
  { s: 38.3, e: 40.9, blend: 0.9, f: (t) => ({ cx: clampCx(DOOR_X, 1.8), cy: laneCy(3) - 6, s: 1.8 + 0.04 * (t - 38.3) }) },
  // pull back to the exact frame-0 framing for the loop
  { s: 40.9, e: 99, blend: 4.5, f: () => WIDE },
];
export const camera = (t: number): Cam => {
  const i = SHOTS.findIndex((x) => t >= x.s && t < x.e);
  const sh = SHOTS[Math.max(0, i)];
  const cur = sh.f(t);
  const fix = (c: Cam) => (c.s > 1.0 ? clampCy(c) : c);
  if (i > 0 && sh.blend && t < sh.s + sh.blend) {
    const prev = fix(SHOTS[i - 1].f(t));
    return mix(prev, fix(cur), easeIO((t - sh.s) / sh.blend));
  }
  return fix(cur);
};

// ---------------- CAPTIONS ----------------
export interface Cap { s: number; e: number; text: string; gold?: string[] }
export const LOOP_XFADE = 0.6; // last 0.6 s cross-fades into the exact frame-0 picture
export const CAPTIONS: Cap[] = [
  { s: 0.0, e: 2.2, text: "ONE GAP.", gold: ["GAP."] },
  { s: 2.2, e: 4.4, text: "FOUR MINDS." },
  { s: 4.4, e: 6.6, text: "MOTIVATION RUSHES IN…" },
  { s: 6.6, e: 8.4, text: "…AND RUNS OUT." },
  { s: 8.4, e: SC_FALL, text: "SHORTCUT SKIPS THE WORK…" },
  { s: SC_FALL, e: 13.4, text: "…AND FALLS." },
  { s: 13.4, e: 15.8, text: "OVERTHINKING NEVER STARTS." },
  { s: 15.8, e: 18.4, text: "DISCIPLINE JUST BUILDS.", gold: ["DISCIPLINE"] },
  { s: 18.4, e: CRACK_T, text: "ONE PLANK. EVERY DAY.", gold: ["EVERY", "DAY."] },
  { s: CRACK_T, e: 24.4, text: "BAD DAY?" },
  { s: 24.4, e: 27.0, text: "SAME DAY. AGAIN.", gold: ["AGAIN."] },
  { s: 27.0, e: 29.4, text: "NO HYPE." },
  { s: 29.4, e: 31.8, text: "NO SHORTCUTS." },
  { s: 31.8, e: 34.2, text: "JUST SHOW UP.", gold: ["SHOW", "UP."] },
  { s: 34.2, e: 36.4, text: "SMALL STEPS…" },
  { s: 36.4, e: 38.3, text: "…BUILD BRIDGES.", gold: ["BRIDGES."] },
  { s: 38.3, e: 40.9, text: "DAY 10. HE'S ACROSS.", gold: ["ACROSS."] },
  { s: 40.9, e: 43.3, text: "HYPE STARTS IT. HABITS FINISH IT.", gold: ["HABITS", "FINISH", "IT."] },
  { s: 43.3, e: DURATION_S - LOOP_XFADE + 0.01, text: "WHICH LANE ARE YOU IN?", gold: ["LANE"] },
];
export const CTA: [number, number] = [43.3, DURATION_S - LOOP_XFADE];

// ---------------- SFX EVENTS (for the audio script) ----------------
export const sfxEvents = () => {
  const ev: { t: number; type: string }[] = [];
  const hammerHits = (cycles: Cycle[], tag: string) => cycles.forEach((c) => {
    const d = c.cracks ? c.dur - 0.8 : c.dur;
    const bStart = c.start + A_END * d, bLen = (B_END - A_END) * d;
    [0.25, 0.75].forEach((kb) => { const tt = bStart + kb * bLen; if (tt >= 0) ev.push({ t: tt, type: tag }); });
  });
  hammerHits(DISC_CYCLES, "knock_disc");
  hammerHits(MOT_CYCLES, "knock_mot");
  ev.push({ t: CRACK_T + 0.05, type: "crack" });
  ev.push({ t: MOT_SIT, type: "sigh_down" });
  ev.push({ t: SC_JUMP, type: "leap" });           // slide-whistle starts exactly on the leap frame
  ev.push({ t: SC_IMPACT, type: "boom" });
  ev.push({ t: DISC_ARRIVE, type: "door" });
  ev.push({ t: DISC_ENTER[0] + 0.5, type: "door_through" });
  ev.push({ t: CTA[0], type: "hit" });
  return { duration: DURATION_S, crack: CRACK_T, arrive: DISC_ARRIVE, lastLaid: DISC_LAST_LAID, scJump: SC_JUMP, scFall: SC_FALL, scImpact: SC_IMPACT, loopXfade: LOOP_XFADE, events: ev.sort((a, b) => a.t - b.t) };
};
