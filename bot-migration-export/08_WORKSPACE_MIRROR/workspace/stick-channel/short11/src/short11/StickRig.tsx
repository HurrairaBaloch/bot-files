import React from "react";

// Joint-based stick-figure rig for MindStick Short #11 "ALL EFFORT. NO PROGRESS." (sharpen the axe).
// Local coords: origin = point between feet on the ground, +x = facing direction, y negative = up.
// `ax` is the axe handle direction (unit-ish vector, renormalized when drawn).
export type RigPose = "chop" | "jerk" | "tired" | "inspect" | "sharpen" | "watch" | "walk" | "hop" | "armsup" | "wave" | "run";

type P = [number, number];
export interface J {
  hip: P; neck: P; head: P;
  kneeA: P; footA: P; kneeB: P; footB: P;
  elbowA: P; handA: P; elbowB: P; handB: P;
  ax: P;
}
const KEYS: (keyof J)[] = ["hip", "neck", "head", "kneeA", "footA", "kneeB", "footB", "elbowA", "handA", "elbowB", "handB", "ax"];

const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
const lerpP = (a: P, b: P, k: number): P => [lerp(a[0], b[0], k), lerp(a[1], b[1], k)];
const sm = (k: number) => { const c = Math.max(0, Math.min(1, k)); return c * c * (3 - 2 * c); };
const cl = (k: number) => Math.max(0, Math.min(1, k));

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

// Walking with the axe in the front hand (axe hangs forward-down), back arm swings.
const walkJ = (phase: number, lean: number, stride: number, swing: number, lift = 9): J => {
  const bob = Math.abs(Math.sin(phase)) * 3;
  const hipY = -66 + bob;
  const neck: P = [Math.sin(lean) * 52, hipY - Math.cos(lean) * 52];
  const head: P = [neck[0] + Math.sin(lean) * 18, neck[1] - Math.cos(lean) * 18];
  const legs = legPair(phase, stride, lift, hipY);
  const sw = Math.sin(phase) * swing;
  return {
    hip: [0, hipY], neck, head, ...legs,
    elbowA: [neck[0] + 8 - sw * 0.3, neck[1] + 26], handA: [neck[0] + 20 - sw * 0.4, neck[1] + 44],
    elbowB: [neck[0] + sw * 0.6 + 3, neck[1] + 25], handB: [neck[0] + sw + 7, neck[1] + 46],
    ax: [0.55, -0.83],
  };
};

// Chop keyframes
const CARRY: J = {
  hip: [0, -68], neck: [4, -120], head: [8, -138],
  kneeA: [14, -34], footA: [22, 0], kneeB: [-8, -34], footB: [-20, 0],
  elbowA: [20, -98], handA: [30, -84], elbowB: [12, -100], handB: [24, -88],
  ax: [0.35, -0.94],
};
const TOP: J = {
  hip: [-4, -66], neck: [-12, -116], head: [-16, -134],
  kneeA: [16, -33], footA: [26, 0], kneeB: [-12, -32], footB: [-24, 0],
  elbowA: [-34, -132], handA: [-46, -152], elbowB: [-28, -128], handB: [-40, -146],
  ax: [-0.25, -0.97],
};
const IMPACT: J = {
  hip: [2, -62], neck: [22, -110], head: [34, -124],
  kneeA: [18, -32], footA: [28, 0], kneeB: [-14, -30], footB: [-26, 0],
  elbowA: [40, -100], handA: [58, -92], elbowB: [34, -96], handB: [48, -90],
  ax: [0.97, 0.22],
};
const BOUNCE: J = {
  hip: [-10, -60], neck: [-14, -108], head: [-20, -124],
  kneeA: [16, -30], footA: [28, 0], kneeB: [-22, -28], footB: [-34, 0],
  elbowA: [18, -112], handA: [30, -126], elbowB: [12, -108], handB: [24, -120],
  ax: [0.55, -0.83],
};
const STING: J = {
  hip: [-4, -56], neck: [12, -102], head: [24, -114],
  kneeA: [8, -28], footA: [18, 0], kneeB: [-12, -28], footB: [-22, 0],
  elbowA: [20, -76], handA: [34, -66], elbowB: [6, -74], handB: [20, -62],
  ax: [0.8, 0.6],
};

/** Axe swing. u = seconds relative to impact (negative = windup). */
export const chopJ = (u: number): J => {
  if (u <= -1.3) return CARRY;
  if (u < -0.4) return lerpJ(CARRY, TOP, sm((u + 1.3) / 0.9));
  return lerpJ(TOP, IMPACT, Math.pow(cl((u + 0.4) / 0.4), 1.6));
};

export const poseJoints = (pose: RigPose, phase: number): J => {
  switch (pose) {
    case "chop":
      return chopJ(phase);
    case "jerk": {
      // phase 0..1 after a blunt hit: the axe bounces off, arms jolt back, braced skidding feet, then stinging hands.
      const wob = Math.sin(phase * 22) * 3 * (1 - phase);
      const j = phase < 0.3 ? lerpJ(IMPACT, BOUNCE, sm(phase / 0.3)) : lerpJ(BOUNCE, STING, sm((phase - 0.3) / 0.7));
      return { ...j, handA: [j.handA[0] + wob, j.handA[1] + wob], handB: [j.handB[0] + wob, j.handB[1]], head: [j.head[0] + wob * 0.5, j.head[1]] };
    }
    case "tired": {
      // phase = seconds since the slump began: heavy breathing + slow droop, axe head resting on the ground.
      const breath = Math.sin(phase * 2.4) * 5;
      const sway = Math.sin(phase * 1.1) * 6;
      const d = sm(phase / 3.2) * 14;
      return {
        hip: [sway * 0.5, -56 + d * 0.3 + breath * 0.3], neck: [16 + sway + d * 0.6, -98 + d - breath], head: [27 + sway + d * 1.1, -112 + d * 1.2 - breath],
        kneeA: [10 + sway * 0.3, -28 + d * 0.2], footA: [16, 0], kneeB: [-8 + sway * 0.3, -28 + d * 0.2], footB: [-16, 0],
        elbowA: [24 + sway, -70 + d * 0.8 - breath * 0.5], handA: [32 + sway, -46 + d * 0.5],
        elbowB: [6 + sway, -70 + d * 0.8 - breath * 0.5], handB: [12 + sway, -48 + d * 0.5],
        ax: [0.72, 0.69],
      };
    }
    case "inspect": {
      // phase = seconds since start. Straightens up and lifts the axe to his eyes, head tilting at the blade.
      const k = sm(phase / 0.7);
      const breath = Math.sin(phase * 1.9) * 3;
      const tilt = Math.sin(phase * 2.6) * 3 * k;
      const turn = Math.sin(phase * 3.4) * 0.12 * k;
      return {
        hip: [0, lerp(-56, -68, k)], neck: [lerp(16, 6, k), lerp(-98, -120, k) - breath], head: [lerp(27, 14, k) + tilt, lerp(-112, -139, k) - breath],
        kneeA: [10, lerp(-28, -34, k)], footA: [16, 0], kneeB: [-8, lerp(-28, -34, k)], footB: [-16, 0],
        elbowA: [lerp(24, 34, k), lerp(-70, -104, k)], handA: [lerp(32, 40, k), lerp(-46, -128, k) - breath * 0.5],
        elbowB: [lerp(6, -10, k), lerp(-70, -96, k)], handB: [lerp(12, -6, k), lerp(-48, -72, k)],
        ax: [lerp(0.72, 0.5 + turn, k), lerp(0.69, -0.86, k)],
      };
    }
    case "sharpen": {
      // phase = seconds since start. Kneels and draws the blade across the whetstone, bent elbows, steady rhythm.
      const k = sm(phase / 0.5);
      const osc = Math.sin(phase * 12) * 13 * k;
      const breath = Math.sin(phase * 1.6) * 2;
      const kneel: J = {
        hip: [-4, -44], neck: [16, -94 - breath], head: [30, -104 - breath],
        kneeA: [22, -40], footA: [26, 0], kneeB: [-14, -6], footB: [-34, -2],
        elbowA: [26 + osc * 0.5, -60], handA: [40 + osc, -32], elbowB: [36 + osc * 0.4, -58], handB: [52 + osc, -28],
        ax: [0.98, 0.18],
      };
      return lerpJ(poseJoints("inspect", 1.4), kneel, k);
    }
    case "watch": {
      // phase = seconds after the last chop. Follows through, then straightens and watches the tree go.
      const k = sm(phase / 0.6);
      const breath = Math.sin(phase * 2) * 2;
      const up: J = {
        hip: [0, -68], neck: [0, -120 - breath], head: [6, -139 - breath],
        kneeA: [12, -34], footA: [22, 0], kneeB: [-8, -34], footB: [-18, 0],
        elbowA: [18, -96], handA: [30, -76], elbowB: [-12, -96], handB: [-6, -72],
        ax: [0.6, 0.8],
      };
      return lerpJ(IMPACT, up, k);
    }
    case "walk":
      return walkJ(phase, 0.12, 12, 11);
    case "run": {
      const j = walkJ(phase, 0.32, 30, 26, 20);
      return { ...j, ax: [0.75, -0.66] };
    }
    case "hop": {
      // phase 0..1: crouch and spring up onto the stump.
      const crouch = Math.sin(Math.PI * cl(phase)) ;
      return {
        hip: [0, -68 + crouch * 14], neck: [6, -120 + crouch * 12], head: [10, -138 + crouch * 12],
        kneeA: [16, -38 + crouch * 6], footA: [14, -crouch * 8], kneeB: [6, -36 + crouch * 6], footB: [-8, -crouch * 12],
        elbowA: [22, -100 + crouch * 6], handA: [34, -118], elbowB: [-14, -100 + crouch * 6], handB: [-26, -112],
        ax: [0.4, -0.92],
      };
    }
    case "armsup": {
      // phase = seconds since start. Axe and arm raised overhead (bent elbows), sway + bounce + breath.
      const k = sm(phase / 0.8);
      const sway = Math.sin(phase * 1.7) * 6 * k;
      const bounce = Math.abs(Math.sin(phase * 2.6)) * 5 * k;
      const breath = Math.sin(phase * 1.3) * 3;
      const up: J = {
        hip: [sway * 0.4, -70 - bounce], neck: [sway, -122 - bounce - breath], head: [sway * 1.1 - 2, -141 - bounce - breath],
        kneeA: [10, -35 - bounce * 0.5], footA: [14, 0], kneeB: [-8, -35 - bounce * 0.5], footB: [-14, 0],
        elbowA: [22 + sway, -140 - bounce], handA: [34 + sway * 1.4, -164 - bounce],
        elbowB: [-22 + sway, -138 - bounce], handB: [-40 + sway * 1.4, -158 - bounce],
        ax: [0.2 + 0.1 * Math.sin(phase * 2.2), -0.98],
      };
      return lerpJ(poseJoints("hop", 1), up, k);
    }
    case "wave":
    default: {
      // phase = seconds since start. Free hand waves, weight shifts, axe rests on the shoulder.
      const k = sm(phase / 0.5);
      const sway = Math.sin(phase * 1.6) * 9;
      const w = Math.sin(phase * 7.0) * 18 * k;
      const breath = Math.sin(phase * 1.1) * 3;
      return {
        hip: [sway * 0.5, -70], neck: [sway, -122 - breath], head: [sway + 4, -140 - breath],
        kneeA: [10 + sway * 0.2, -35], footA: [14, 0], kneeB: [-8 + sway * 0.2, -35], footB: [-14, 0],
        elbowB: [lerp(-12, -32, k) + sway, lerp(-96, -134, k)], handB: [lerp(-6, -42, k) + w * 0.75 + sway, lerp(-72, -166, k)],
        elbowA: [18 + sway, -98], handA: [12 + sway, -120 - breath],
        ax: [-0.75, -0.66],
      };
    }
  }
};

const path = (...pts: P[]) => "M " + pts.map((p) => `${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join(" L ");

/** Axe tip (blade end of the handle) in local rig coords. */
export const axeTip = (j: J): P => {
  const n = Math.hypot(j.ax[0], j.ax[1]) || 1;
  return [j.handA[0] + (j.ax[0] / n) * 58, j.handA[1] + (j.ax[1] / n) * 58];
};

export const StickRig: React.FC<{
  x: number; y: number; j: J; facing?: 1 | -1; scale?: number; sharp?: number;
}> = ({ x, y, j, facing = 1, scale = 1.15, sharp = 0 }) => {
  const sw = 6.8;
  const n = Math.hypot(j.ax[0], j.ax[1]) || 1;
  const d: P = [j.ax[0] / n, j.ax[1] / n];
  const nrm: P = [d[1], -d[0]]; // blade side
  const tip = axeTip(j);
  const butt: P = [j.handA[0] - d[0] * 14, j.handA[1] - d[1] * 14];
  const at = (b: P, a: number, c: number): P => [b[0] + d[0] * a + nrm[0] * c, b[1] + d[1] * a + nrm[1] * c];
  const head = [at(tip, -18, -3), at(tip, 2, -3), at(tip, 6, 22), at(tip, -24, 22)];
  const edgeA = at(tip, 6, 22), edgeB = at(tip, -24, 22);
  const nick = (k: number, depth: number): P => { const p = lerpP(edgeA, edgeB, k); return [p[0] - nrm[0] * depth, p[1] - nrm[1] * depth]; };
  const dullEdge = [edgeA, nick(0.25, 3), lerpP(edgeA, edgeB, 0.4), nick(0.6, 4), lerpP(edgeA, edgeB, 0.75), nick(0.88, 2.5), edgeB];
  const limbs = (
    <>
      <path d={path(j.hip, j.kneeB, j.footB)} />
      <path d={path(j.hip, j.kneeA, j.footA)} />
      <path d={path(j.hip, j.neck)} />
      <path d={path([j.neck[0], j.neck[1] + 4], j.elbowB, j.handB)} />
      <path d={path([j.neck[0], j.neck[1] + 4], j.elbowA, j.handA)} />
    </>
  );
  return (
    <g transform={`translate(${x}, ${y}) scale(${facing * scale}, ${scale})`}>
      {/* axe: neutral grey steel + dark grey-brown handle (never yellow) */}
      <path d={path(butt, tip)} stroke="#000" strokeWidth={8.5} strokeLinecap="round" fill="none" />
      <path d={path(butt, tip)} stroke="#5E5248" strokeWidth={5} strokeLinecap="round" fill="none" />
      <path d={path(...(head as P[])) + " Z"} fill={sharp > 0.5 ? "#B9C0CC" : "#7D838F"} stroke="#000" strokeWidth={2.5} strokeLinejoin="round" />
      {sharp > 0.02
        ? <path d={path(edgeA, edgeB)} stroke="#F4F8FF" strokeWidth={3.2 * Math.min(1, sharp)} strokeLinecap="round" opacity={Math.min(1, sharp)} />
        : <path d={path(...(dullEdge as P[]))} stroke="#4A4F59" strokeWidth={2.2} fill="none" />}
      {/* dark backing keeps the white figure separate from any warm background */}
      <g stroke="#06070B" strokeWidth={sw + 4} strokeLinecap="round" strokeLinejoin="round" fill="none" opacity={0.85}>
        {limbs}
        <circle cx={j.head[0]} cy={j.head[1]} r={15.5} fill="#06070B" stroke="none" />
      </g>
      <g filter="url(#rigGlow)" stroke="#FFFFFF" strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round" fill="none">
        {limbs}
        <circle cx={j.head[0]} cy={j.head[1]} r={13.5} fill="#FFFFFF" stroke="none" />
      </g>
    </g>
  );
};
