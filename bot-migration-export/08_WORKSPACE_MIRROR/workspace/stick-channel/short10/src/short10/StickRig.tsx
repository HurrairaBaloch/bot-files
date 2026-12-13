import React from "react";

// Joint-based stick-figure rig for MindStick Short #10 "THE DOOR WON'T OPEN.".
// Local coords: origin = point between feet on the ground, +x = facing direction, y negative = up.
export type RigPose = "walk" | "push" | "leanwalk" | "trudge" | "jerk" | "tired" | "inspect" | "lean" | "armsup" | "wave" | "stand" | "look" | "reach" | "pull";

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
    case "push":
      return walkJ(phase, 0.3, 12, 9, 0.3);
    case "leanwalk":
      return walkJ(phase, 0.3, 17, 13, 0.1);
    case "trudge":
      return walkJ(phase, 0.2, 14, 7, 0.5);
    case "jerk": {
      // phase 0..1: gust hits -> flung back, feet braced and skidding (no walking), catches balance hunched.
      const flung: J = {
        hip: [-8, -64], neck: [-28, -112], head: [-38, -126],
        kneeA: [14, -36], footA: [32, -18], kneeB: [-20, -34], footB: [-38, 0],
        elbowA: [8, -118], handA: [32, -142], elbowB: [-26, -108], handB: [-8, -136],
      };
      const braced: J = {
        hip: [-14, -50], neck: [-4, -96], head: [6, -110],
        kneeA: [12, -26], footA: [28, 0], kneeB: [-26, -26], footB: [-36, 0],
        elbowA: [20, -88], handA: [42, -92], elbowB: [-22, -86], handB: [-46, -80],
      };
      const settled: J = {
        hip: [-4, -56], neck: [14, -102], head: [26, -115],
        kneeA: [4, -28], footA: [14, 0], kneeB: [-10, -28], footB: [-18, 0],
        elbowA: [14, -76], handA: [30, -62], elbowB: [-2, -76], handB: [12, -58],
      };
      const wob = Math.sin(phase * 20) * 3 * (1 - phase);
      const j = phase < 0.45 ? lerpJ(flung, braced, sm(phase / 0.45)) : lerpJ(braced, settled, sm((phase - 0.45) / 0.55));
      return { ...j, head: [j.head[0] + wob, j.head[1]], neck: [j.neck[0] + wob * 0.6, j.neck[1]] };
    }
    case "tired": {
      // phase = seconds since the slump began: breathing + slow droop
      const breath = Math.sin(phase * 2.1) * 5;
      const sway = Math.sin(phase * 1.1) * 7;
      const d = sm(phase / 5.2) * 16;
      return {
        hip: [sway, -54 + d * 0.3 + breath * 0.3], neck: [16 + sway + d * 0.6, -94 + d - breath], head: [27 + sway + d * 1.1, -108 + d * 1.2 - breath],
        kneeA: [-12 + sway * 0.4, -26 + d * 0.2], footA: [-16, 0], kneeB: [18 + sway * 0.4, -26 + d * 0.2], footB: [20, 0],
        elbowA: [-10 + sway, -68 + d * 0.8 - breath * 0.5], handA: [0 + sway, -44 + d * 0.5], elbowB: [24 + sway, -68 + d * 0.8 - breath * 0.5], handB: [28 + sway, -44 + d * 0.5],
      };
    }
    case "inspect": {
      // phase = seconds since the kneel began. Kneel on one knee, lift the lantern to the face.
      const k = sm(phase / 0.9);
      const breath = Math.sin(phase * 1.6) * 2.5;
      const wig = Math.sin(phase * 3.1) * 6;
      const kneel: J = {
        hip: [-4, -44], neck: [12, -96 - breath], head: [26 + wig * 0.3, -110 - breath],
        kneeA: [26, -40], footA: [30, 0],
        kneeB: [-14, -6], footB: [-32, -2], // short, tucked back leg
        elbowA: [30, -60], handA: [42 + wig * 0.5, -84 + wig * 0.3], // bent elbow, holding the lantern up
        elbowB: [20, -70], handB: [30, -46],
      };
      const reach: J = { ...kneel, elbowA: [22, -50], handA: [44, -34], head: [24, -100 - breath], neck: [14, -88] };
      // reach down for the lantern first, then lift it to the face
      void k;
      return phase < 0.9 ? reach : lerpJ(reach, kneel, sm((phase - 0.9) / 0.8));
    }
    case "lean": {
      // phase = seconds since INSPECT_END. Rises from the kneel, holds the lantern out ahead (bent elbow), peering, small breath.
      const k = sm(phase / 1.1);
      const pump = Math.sin(phase * 4.2) * 3 * k;
      const breath = Math.sin(phase * 1.8) * 2.5;
      const peer = Math.sin(phase * 2.4) * 3 * k;
      const lo = (a: number, b: number) => a + (b - a) * k;
      return {
        hip: [lo(-4, 4), lo(-44, -64)], neck: [lo(12, 22), lo(-96, -114) - breath], head: [lo(26, 36) + peer, lo(-110, -130) - breath],
        kneeA: [lo(26, 16), lo(-40, -34)], footA: [lo(30, 24), 0],
        kneeB: [lo(-14, -6), lo(-6, -33)], footB: [lo(-32, -16), lo(-2, 0)],
        elbowA: [lo(30, 46), lo(-60, -96) + pump], handA: [lo(42, 74), lo(-84, -104) + pump],
        elbowB: [lo(20, 10), lo(-70, -88)], handB: [lo(30, 18), lo(-46, -66)],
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
    case "look": {
      // phase = seconds since start. Straightens up from the slump, head tilts toward the sign on the door, one hand rubs the head.
      const k = sm(phase / 0.8);
      const breath = Math.sin(phase * 1.9) * 3;
      const tilt = Math.sin(phase * 2.2) * 3;
      const scratch = Math.sin(phase * 9) * 5 * k;
      return {
        hip: [0, -54 - 12 * k], neck: [lerp(16, 8, k), lerp(-94, -118, k) - breath], head: [lerp(27, 22, k) + tilt, lerp(-108, -136, k) - breath],
        kneeA: [-10, lerp(-26, -33, k)], footA: [-16, 0], kneeB: [16, lerp(-26, -33, k)], footB: [20, 0],
        elbowA: [lerp(-10, 30, k), lerp(-68, -128, k)], handA: [lerp(0, 18 + scratch, k), lerp(-44, -150, k)],
        elbowB: [lerp(24, 18, k), lerp(-68, -92, k) - breath * 0.4], handB: [lerp(28, 24, k), lerp(-44, -66, k)],
      };
    }
    case "reach": {
      // phase 0..1: steps in and reaches for the handle with a bent elbow.
      const k = sm(phase);
      const st = Math.sin(phase * Math.PI) * 10;
      return {
        hip: [0, -68], neck: [lerp(8, 14, k), -118], head: [lerp(22, 30, k), -136],
        kneeA: [6 + st * 0.5, -34], footA: [12 + st, -Math.max(0, st) * 0.8], kneeB: [-8, -34], footB: [-14, 0],
        elbowA: [lerp(30, 34, k), lerp(-128, -96, k)], handA: [lerp(18, 60, k), lerp(-150, -100, k)],
        elbowB: [18, -92], handB: [24, -66],
      };
    }
    case "pull": {
      // phase 0..1: plants the front foot, leans back and yanks the handle with both hands (bent elbows).
      const k = sm(phase / 0.35);
      const rec = sm((phase - 0.45) / 0.55);
      const lean = -0.28 * k * (1 - rec * 0.7);
      const neck: P = [Math.sin(lean) * 52, -66 - Math.cos(lean) * 52];
      return {
        hip: [lerp(0, -6, k), lerp(-68, -60, k)], neck, head: [neck[0] + Math.sin(lean) * 18 + 4, neck[1] - 18],
        kneeA: [lerp(6, 18, k), -32], footA: [lerp(12, 30, k), 0], kneeB: [lerp(-8, -20, k), -30], footB: [lerp(-14, -34, k), 0],
        elbowA: [neck[0] + lerp(30, 22, k) , neck[1] + 26], handA: [neck[0] + lerp(56, 44, k), neck[1] + 22],
        elbowB: [neck[0] + 24, neck[1] + 32], handB: [neck[0] + 46, neck[1] + 28],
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
