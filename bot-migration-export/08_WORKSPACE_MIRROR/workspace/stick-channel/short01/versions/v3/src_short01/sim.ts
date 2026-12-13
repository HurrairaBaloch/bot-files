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

export const discipline = (t: number): Builder => {
  if (t >= DISC_LAST_LAID) {
    const k = (t - DISC_LAST_LAID) / 1.8;
    const startX = GAP_L + 9 * PLANK_W - 22;
    if (k < 1) return { x: lerp(startX, DOOR_X - 40, smooth(k)), y: GROUND_Y, pose: "walk", facing: 1, phase: t * 7, opacity: 1, planks: 10, layingPlank: 0, fallingPlank: -1 };
    return { x: DOOR_X - 40, y: GROUND_Y, pose: "stand", facing: 1, phase: t * 3, opacity: 1, planks: 10, layingPlank: 0, fallingPlank: -1 };
  }
  const b = builderAt(t, DISC_CYCLES, 7, false);
  if (b) return b;
  return { x: PILE_X + 20, y: GROUND_Y, pose: "carry", facing: 1, phase: t * 7, opacity: 1, planks: 0, layingPlank: 0, fallingPlank: -1 };
};
export const discDay = (t: number) => {
  return Math.max(1, Math.min(30, Math.round((Math.min(t, DISC_ARRIVE) / DISC_ARRIVE) * 30)));
};

// ---------------- MOTIVATION ----------------
export const MOT_C = 1.5;
export const MOT_CYCLES: Cycle[] = [0, 1, 2, 3].map((i) => ({ start: -0.3 + i * MOT_C, dur: MOT_C, plankIndex: i }));
export const MOT_STOP = MOT_CYCLES[3].start + B_END * MOT_C; // 4th plank laid
export const MOT_SIT = 7.6;
export const MOT_FADE: [number, number] = [9.0, 10.5];

export const motivation = (t: number): Builder => {
  if (t >= MOT_STOP) {
    const x = GAP_L + 3 * PLANK_W - 22;
    const op = 1 - smooth((t - MOT_FADE[0]) / (MOT_FADE[1] - MOT_FADE[0]));
    return { x, y: GROUND_Y, pose: t < MOT_SIT ? "look" : "sit", facing: 1, phase: t * 3, opacity: op, planks: 4, layingPlank: 0, fallingPlank: -1 };
  }
  const b = builderAt(t, MOT_CYCLES, 12, true);
  if (b) return b;
  return { x: PILE_X + 20, y: GROUND_Y, pose: "carry", facing: 1, phase: t * 12, opacity: 1, planks: 0, layingPlank: 0, fallingPlank: -1 };
};

// ---------------- SHORTCUT ----------------
export const SC_RUN = 11.8;
export const SC_JUMP = 13.0;
export const SC_FALL = 13.9;
export const SC_IMPACT = 14.7;
export const shortcut = (t: number): Builder => {
  const base = { planks: 0, layingPlank: 0, fallingPlank: -1, opacity: 1 } as const;
  if (t < SC_RUN) return { ...base, x: 150, y: GROUND_Y, pose: "bounce", facing: 1, phase: t * 5 };
  if (t < SC_JUMP) {
    const k = (t - SC_RUN) / (SC_JUMP - SC_RUN);
    return { ...base, x: lerp(90, GAP_L - 6, k * k), y: GROUND_Y, pose: "run", facing: 1, phase: t * 16 };
  }
  if (t < SC_FALL) {
    const k = (t - SC_JUMP) / (SC_FALL - SC_JUMP);
    return { ...base, x: lerp(GAP_L - 6, GAP_L + 175, k), y: GROUND_Y - Math.sin(k * Math.PI * 0.8) * 34 + k * 30, pose: "jump", facing: 1, phase: t };
  }
  const k = (t - SC_FALL) / 0.9;
  return { ...base, x: GAP_L + 175 + k * 30, y: GROUND_Y + 30 + k * k * 300, pose: "fall", facing: 1, phase: (t - SC_FALL) * 4, opacity: k < 1 ? 1 : 0 };
};

// ---------------- OVERTHINKING ----------------
export const overthinking = (t: number): Builder => ({ x: GAP_L - 40, y: GROUND_Y, pose: "think", facing: 1, phase: t * 3, opacity: 1, planks: 0, layingPlank: 0, fallingPlank: -1 });

// ---------------- CAPTIONS ----------------
export interface Cap { s: number; e: number; text: string; gold?: string[] }
export const CAPTIONS: Cap[] = [
  { s: 0.0, e: 2.3, text: "SAME GAP.", gold: ["GAP."] },
  { s: 2.3, e: 4.6, text: "SAME PLANKS.", gold: ["PLANKS."] },
  { s: 4.6, e: 7.0, text: "MOTIVATION STARTS FAST…" },
  { s: 7.0, e: 9.6, text: "…THEN IT FADES." },
  { s: 9.6, e: 12.4, text: "OVERTHINKING NEVER STARTS." },
  { s: 12.4, e: SC_FALL, text: "SHORTCUT WANTS IT NOW…" },
  { s: SC_FALL, e: 16.6, text: "…AND FALLS." },
  { s: 16.6, e: 19.0, text: "DISCIPLINE?", gold: ["DISCIPLINE?"] },
  { s: 19.0, e: CRACK_T, text: "ONE PLANK. EVERY DAY.", gold: ["EVERY", "DAY."] },
  { s: CRACK_T, e: 24.6, text: "BAD DAY?" },
  { s: 24.6, e: 27.0, text: "DO IT AGAIN.", gold: ["AGAIN."] },
  { s: 27.0, e: 29.4, text: "NO HYPE." },
  { s: 29.4, e: 31.8, text: "NO SHORTCUTS." },
  { s: 31.8, e: 34.2, text: "JUST SHOW UP.", gold: ["SHOW", "UP."] },
  { s: 34.2, e: 36.6, text: "SMALL STEPS…" },
  { s: 36.6, e: 38.4, text: "…BUILD BRIDGES.", gold: ["BRIDGES."] },
  { s: 38.4, e: 41.0, text: "DAY 30. HE CROSSED.", gold: ["CROSSED."] },
  { s: 41.0, e: 43.4, text: "MOTIVATION GETS YOU STARTED." },
  { s: 43.4, e: 46.01, text: "DISCIPLINE GETS YOU ACROSS.", gold: ["DISCIPLINE", "ACROSS."] },
];
export const FINAL_Q: [number, number] = [43.4, 45.5];

// ---------------- SFX EVENTS (for the audio script) ----------------
export const sfxEvents = () => {
  const ev: { t: number; type: string }[] = [];
  const hammerHits = (cycles: Cycle[], tag: string) => cycles.forEach((c) => {
    const d = c.cracks ? c.dur - 0.8 : c.dur;
    const bStart = c.start + A_END * d, bLen = (B_END - A_END) * d;
    // hammer "down" when sin(phase)=-1 : phase = pi/2 + kb*4pi  => kb = 0.25, 0.75
    [0.25, 0.75].forEach((kb) => { const tt = bStart + kb * bLen; if (tt >= 0) ev.push({ t: tt, type: tag }); });
  });
  hammerHits(DISC_CYCLES, "knock_disc");
  hammerHits(MOT_CYCLES, "knock_mot");
  ev.push({ t: CRACK_T + 0.05, type: "crack" });
  ev.push({ t: MOT_SIT, type: "sigh_down" });
  ev.push({ t: SC_JUMP, type: "whoosh" });
  ev.push({ t: SC_FALL, type: "fall" });
  ev.push({ t: SC_IMPACT, type: "boom" });
  ev.push({ t: DISC_ARRIVE, type: "door" });
  ev.push({ t: FINAL_Q[0], type: "hit" });
  return { duration: DURATION_S, crack: CRACK_T, arrive: DISC_ARRIVE, lastLaid: DISC_LAST_LAID, events: ev.sort((a, b) => a.t - b.t), captions: CAPTIONS };
};
