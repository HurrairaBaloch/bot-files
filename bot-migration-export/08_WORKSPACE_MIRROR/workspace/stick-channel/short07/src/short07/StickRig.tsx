import React from "react";

// Joint-based stick-figure rig for MindStick Short #07 "WHAT'S HOLDING YOU BACK?".
// Local coords: origin = point between feet on the ground, +x = facing direction, y negative = up.
export type RigPose = "walk" | "trudge" | "jerk" | "tired" | "inspect" | "strain" | "armsup" | "wave" | "stand";

type P = [number, number];
export interface J {
  hip: P; neck: P; head: P;
  kneeA: P; footA: P; kneeB: P; footB: P;
  elbowA: P; handA: P; elbowB: P; handB: P;
}
const KEYS: (keyof J)[] = ["hip", "neck", "head", "kneeA", "footA", "kneeB", "footB", "elbowA", "handA", "elbowB", "handB"];

const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
const lerpP = (a: P, b: P, k: number): P => [lerp(a[0], b[0], k), lerp(a[1], b[1], k)];
const sm = (k: number) => { const c = Math.max(0, Math.min(1, k)); return c * c * (3 - 2 * c); };

export const lerpJ = (a: J, b: J, k: number): J => {
  const o = {} as J;
  for (const key of KEYS) o[key] = lerpP(a[key], b[key], k);
  return o;
};

const legPair = (phase: number, stride: number, lift: number, hipY: number) => {
  const s1 = Math.sin(phase), c1 = Math.cos(phase);
  const s2 = Math.sin(phase + Math.PI), c2 = Math.cos(phase + Math.PI);
  const footA: P = [s1 * stride, -Math.max(0, c1) * lift];
  const footB: P = [s2 * stride, -Math.max(0, c2) * lift];
  const kneeA: P = [footA[0] / 2 + 9, (hipY + footA[1]) / 2 - 2];
  const kneeB: P = [footB[0] / 2 + 9, (hipY + footB[1]) / 2 - 2];
  return { footA, footB, kneeA, kneeB };
};

const walkJ = (phase: number, lean: number, stride: number, swing: number, headDrop = 0): J => {
  const bob = Math.abs(Math.sin(phase)) * 3;
  const hipY = -66 + bob;
  const neck: P = [Math.sin(lean) * 52, hipY - Math.cos(lean) * 52];
  const head: P = [neck[0] + Math.sin(lean + headDrop) * 18, neck[1] - Math.cos(lean + headDrop) * 18];
  const legs = legPair(phase, stride, 9, hipY);
  const sw = Math.sin(phase) * swing;
  // elbows bend slightly forward so arms never read as stiff sticks
  return {
    hip: [0, hipY], neck, head, ...legs,
    elbowA: [neck[0] - sw * 0.6 + 3, neck[1] + 25], handA: [neck[0] - sw + 7, neck[1] + 46],
    elbowB: [neck[0] + sw * 0.6 + 3, neck[1] + 25], handB: [neck[0] + sw + 7, neck[1] + 46],
  };
};

const STAND: J = {
  hip: [0, -70], neck: [2, -122], head: [4, -140],
  kneeA: [-7, -35], footA: [-12, 0], kneeB: [9, -35], footB: [12, 0],
  elbowA: [-14, -96], handA: [-8, -72], elbowB: [16, -96], handB: [20, -72],
};

export const poseJoints = (pose: RigPose, phase: number): J => {
  switch (pose) {
    case "walk":
      return walkJ(phase, 0.12, 20, 16);
    case "trudge":
      return walkJ(phase, 0.2, 14, 7, 0.5);
    case "jerk": {
      // phase 0 = yanked back hard by the rope on the rear ankle, 1 = recovered, slumped
      const k = sm(phase);
      const wob = Math.sin(phase * 14) * 4 * (1 - k);
      const yank: J = {
        hip: [-6, -64], neck: [-22 + wob, -114], head: [-30 + wob, -130],
        kneeA: [14, -36], footA: [26, 0],
        kneeB: [-24, -34], footB: [-46, -12],
        elbowA: [6, -128], handA: [26, -140],
        elbowB: [-30, -122], handB: [-12, -144],
      };
      const settled: J = {
        hip: [0, -58], neck: [12, -104], head: [22, -118],
        kneeA: [-10, -28], footA: [-16, 0], kneeB: [14, -28], footB: [18, 0],
        elbowA: [-6, -78], handA: [4, -56], elbowB: [22, -78], handB: [26, -56],
      };
      return lerpJ(yank, settled, k);
    }
    case "tired": {
      const breath = Math.sin(phase * 0.7) * 6.5;
      const sway = Math.sin(phase * 0.38) * 9;
      return {
        hip: [sway, -52 + breath * 0.35], neck: [16 + sway, -92 - breath], head: [27 + sway, -106 - breath],
        kneeA: [-14 + sway * 0.4, -24], footA: [-18, 0], kneeB: [18 + sway * 0.4, -24], footB: [20, 0],
        elbowA: [-10 + sway, -66 - breath * 0.5], handA: [0 + sway, -42], elbowB: [24 + sway, -66 - breath * 0.5], handB: [28 + sway, -42],
      };
    }
    case "inspect": {
      // phase = seconds since the kneel began. Kneel on one knee, lift the rope to the eye.
      const k = sm(phase / 0.9);
      const breath = Math.sin(phase * 1.6) * 2.5;
      const wig = Math.sin(phase * 3.1) * 6;
      const kneel: J = {
        hip: [-4, -44], neck: [12, -96 - breath], head: [26 + wig * 0.3, -110 - breath],
        kneeA: [26, -40], footA: [30, 0],
        kneeB: [-14, -6], footB: [-32, -2], // short, tucked back leg
        elbowA: [28, -64], handA: [38 + wig, -94 + wig * 0.5], // bent elbow, thread at eye height
        elbowB: [20, -70], handB: [30, -46],
      };
      const reach: J = { ...kneel, elbowA: [16, -54], handA: [6, -14], head: [24, -100 - breath], neck: [14, -88] };
      // reach down for the rope first, then lift it
      void k;
      return phase < 0.9 ? reach : lerpJ(reach, kneel, sm((phase - 0.9) / 0.8));
    }
    case "strain": {
      // phase = seconds into the big pull (0..2.4). Lunge forward, arms pump, tremble grows.
      const k = sm(phase / 1.6);
      const tr = Math.sin(phase * 42) * 1.8 * k;
      const pump = Math.sin(phase * 5.5) * 6 * k;
      return {
        hip: [4 + 6 * k, -60 + 2 * k], neck: [24 + 10 * k + tr, -110 + 4 * k], head: [36 + 12 * k + tr, -124 + 4 * k],
        kneeA: [32 + 4 * k, -38], footA: [40 + 6 * k, 0],
        kneeB: [-14, -30], footB: [-36 - 4 * k, 0],
        elbowA: [44 + 6 * k, -84 + pump], handA: [60 + 6 * k, -104 + pump],
        elbowB: [8, -82 - pump], handB: [-4, -62 - pump],
      };
    }
    case "armsup": {
      // phase = seconds since start. Arms rise over the head (bent elbows), then a slow sway + bounce.
      const k = sm(phase / 1.1);
      const sway = Math.sin(phase * 1.7) * 6 * k;
      const bounce = Math.abs(Math.sin(phase * 2.6)) * 4 * k;
      const breath = Math.sin(phase * 1.3) * 3;
      const up: J = {
        hip: [sway * 0.4, -70 - bounce], neck: [sway, -122 - bounce - breath], head: [sway * 1.1 - 2, -141 - bounce - breath],
        kneeA: [-8, -35 - bounce * 0.5], footA: [-14, 0], kneeB: [10, -35 - bounce * 0.5], footB: [14, 0],
        elbowA: [-22 + sway, -138 - bounce], handA: [-40 + sway * 1.4, -158 - bounce],
        elbowB: [24 + sway, -138 - bounce], handB: [42 + sway * 1.4, -158 - bounce],
      };
      return lerpJ(STAND, up, k);
    }
    case "wave": {
      // phase = seconds since start. One hand waves, weight shifts side to side.
      const k = sm(phase / 0.6);
      const sway = Math.sin(phase * 1.6) * 9;
      const w = Math.sin(phase * 7.0) * 18 * k;
      const breath = Math.sin(phase * 1.1) * 3;
      return {
        hip: [sway * 0.5, -70], neck: [sway, -122 - breath], head: [sway + 4, -140 - breath],
        kneeA: [-8 + sway * 0.2, -35], footA: [-14, 0], kneeB: [10 + sway * 0.2, -35], footB: [14, 0],
        elbowA: [lerp(16, 32, k) + sway, lerp(-96, -134, k)], handA: [lerp(20, 42, k) + w * 0.75 + sway, lerp(-72, -166, k)],
        elbowB: [-12 + sway, -96], handB: [-6 + sway, -72],
      };
    }
    case "stand":
    default: {
      const breath = Math.sin(phase * 0.55) * 4.2;
      return { ...STAND, neck: [2, -122 - breath], head: [4, -140 - breath] };
    }
  }
};

const path = (...pts: P[]) => "M " + pts.map((p) => `${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join(" L ");

export const StickRig: React.FC<{
  x: number; y: number; j: J; facing?: 1 | -1; scale?: number; color?: string; glowId?: string;
}> = ({ x, y, j, facing = 1, scale = 1.15, color = "#FFFFFF", glowId = "rigGlow" }) => {
  const sw = 6.8;
  return (
    <g transform={`translate(${x}, ${y}) scale(${facing * scale}, ${scale})`}>
      <g filter={`url(#${glowId})`} stroke={color} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round" fill="none">
        <path d={path(j.hip, j.kneeB, j.footB)} opacity={0.85} />
        <path d={path(j.hip, j.kneeA, j.footA)} />
        <path d={path(j.hip, j.neck)} />
        <path d={path([j.neck[0], j.neck[1] + 4], j.elbowB, j.handB)} opacity={0.85} />
        <path d={path([j.neck[0], j.neck[1] + 4], j.elbowA, j.handA)} />
        <circle cx={j.head[0]} cy={j.head[1]} r={13.5} fill={color} stroke="none" />
      </g>
    </g>
  );
};
