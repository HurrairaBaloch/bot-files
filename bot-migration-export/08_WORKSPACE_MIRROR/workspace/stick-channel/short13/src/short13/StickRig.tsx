import React from "react";

// Joint-based stick-figure rig for MindStick Short #13 "HIS FEAR KEEPS GROWING." (face it, it shrinks).
// Local coords: origin = point between feet (or the feet's reference when airborne), +x = facing direction, y negative = up.
export type P = [number, number];
export interface J {
  hip: P; neck: P; head: P;
  kneeA: P; footA: P; kneeB: P; footB: P;
  elbowA: P; handA: P; elbowB: P; handB: P;
}
const KEYS: (keyof J)[] = ["hip", "neck", "head", "kneeA", "footA", "kneeB", "footB", "elbowA", "handA", "elbowB", "handB"];

const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
const lerpP = (a: P, b: P, k: number): P => [lerp(a[0], b[0], k), lerp(a[1], b[1], k)];
export const sm = (k: number) => { const c = Math.max(0, Math.min(1, k)); return c * c * (3 - 2 * c); };

export const lerpJ = (a: J, b: J, k: number): J => {
  const o = {} as J;
  for (const key of KEYS) o[key] = lerpP(a[key], b[key], k);
  return o;
};
export const offJ = (a: J, dx: number, dy: number, keys: (keyof J)[] = KEYS): J => {
  const o = { ...a };
  for (const key of keys) o[key] = [a[key][0] + dx, a[key][1] + dy];
  return o;
};

// ---- keyframes ----
export const STAND: J = {
  hip: [0, -68], neck: [2, -120], head: [4, -138],
  kneeA: [10, -34], footA: [14, 0], kneeB: [-6, -34], footB: [-12, 0],
  elbowA: [12, -96], handA: [18, -72], elbowB: [-8, -96], handB: [-12, -72],
};
export const CROUCH: J = {
  hip: [-6, -44], neck: [14, -90], head: [22, -106],
  kneeA: [20, -28], footA: [12, 0], kneeB: [8, -26], footB: [-10, 0],
  elbowA: [-12, -70], handA: [-30, -58], elbowB: [-18, -72], handB: [-36, -62],
};
export const REACH: J = {
  hip: [0, -70], neck: [6, -122], head: [8, -140],
  kneeA: [10, -36], footA: [6, -2], kneeB: [-4, -32], footB: [-12, 4],
  elbowA: [16, -142], handA: [21, -170], elbowB: [10, -142], handB: [15, -168],
};
export const SLAP: J = {
  hip: [2, -70], neck: [8, -122], head: [6, -140],
  kneeA: [14, -36], footA: [16, -2], kneeB: [4, -34], footB: [2, 2],
  elbowA: [18, -146], handA: [22, -170], elbowB: [14, -146], handB: [21, -166],
};
export const SLIDE: J = {
  hip: [0, -66], neck: [8, -118], head: [5, -136],
  kneeA: [20, -34], footA: [20, -4], kneeB: [14, -30], footB: [8, 0],
  elbowA: [16, -128], handA: [22, -146], elbowB: [12, -126], handB: [21, -140],
};
export const LAND: J = {
  hip: [-4, -40], neck: [8, -86], head: [14, -102],
  kneeA: [18, -26], footA: [14, 0], kneeB: [-8, -20], footB: [-20, 0],
  elbowA: [22, -74], handA: [36, -62], elbowB: [-22, -76], handB: [-38, -66],
};
export const STUMBLE: J = {
  hip: [-10, -62], neck: [-18, -112], head: [-22, -129],
  kneeA: [12, -32], footA: [22, 0], kneeB: [-22, -30], footB: [-30, 0],
  elbowA: [4, -114], handA: [20, -130], elbowB: [-30, -104], handB: [-46, -118],
};
export const TIRED: J = {
  hip: [-6, -60], neck: [22, -100], head: [38, -108],
  kneeA: [12, -32], footA: [12, 0], kneeB: [-4, -32], footB: [-14, 0],
  elbowA: [22, -68], handA: [13, -38], elbowB: [10, -68], handB: [1, -38],
};
export const SET: J = {
  hip: [-4, -52], neck: [18, -92], head: [30, -104],
  kneeA: [16, -30], footA: [18, 0], kneeB: [-16, -26], footB: [-30, 0],
  elbowA: [-6, -72], handA: [0, -54], elbowB: [26, -74], handB: [34, -60],
};
export const LEAP: J = {
  hip: [0, -70], neck: [12, -118], head: [18, -135],
  kneeA: [22, -54], footA: [12, -30], kneeB: [-14, -42], footB: [-32, -16],
  elbowA: [22, -134], handA: [30, -162], elbowB: [16, -136], handB: [24, -164],
};
export const HANG: J = {
  hip: [4, -70], neck: [10, -122], head: [6, -140],
  kneeA: [16, -36], footA: [18, -4], kneeB: [8, -34], footB: [6, 2],
  elbowA: [14, -148], handA: [22, -172], elbowB: [12, -150], handB: [21, -172],
};
export const PULL: J = {
  hip: [6, -56], neck: [18, -104], head: [30, -118],
  kneeA: [22, -32], footA: [22, -6], kneeB: [2, -24], footB: [-2, 6],
  elbowA: [2, -112], handA: [26, -104], elbowB: [0, -110], handB: [22, -104],
};
export const KNEEL: J = {
  hip: [-4, -44], neck: [16, -94], head: [30, -106],
  kneeA: [22, -40], footA: [26, 0], kneeB: [-14, -6], footB: [-34, -2],
  elbowA: [30, -44], handA: [40, -4], elbowB: [22, -44], handB: [30, -4],
};
export const DROP: J = {
  hip: [0, -70], neck: [8, -120], head: [12, -138],
  kneeA: [16, -40], footA: [12, -6], kneeB: [-10, -38], footB: [-18, -4],
  elbowA: [30, -118], handA: [52, -130], elbowB: [-22, -116], handB: [-44, -126],
};

/** Running/jogging with free arms (bent elbows swinging opposite the legs). */
export const runJ = (phase: number, lean: number, stride: number, swing: number, lift = 12): J => {
  const bob = Math.abs(Math.sin(phase)) * 4;
  const hipY = -66 + bob;
  const neck: P = [Math.sin(lean) * 52, hipY - Math.cos(lean) * 52];
  const head: P = [neck[0] + Math.sin(lean) * 18, neck[1] - Math.cos(lean) * 18];
  const s1 = Math.sin(phase), c1 = Math.cos(phase);
  const s2 = Math.sin(phase + Math.PI), c2 = Math.cos(phase + Math.PI);
  const footA: P = [s1 * stride, -Math.max(0, c1) * lift];
  const footB: P = [s2 * stride, -Math.max(0, c2) * lift];
  const kneeA: P = [footA[0] / 2 + 10 + lean * 10, (hipY + footA[1]) / 2 - 2];
  const kneeB: P = [footB[0] / 2 + 10 + lean * 10, (hipY + footB[1]) / 2 - 2];
  const sw = Math.sin(phase) * swing;
  return {
    hip: [0, hipY], neck, head, footA, footB, kneeA, kneeB,
    elbowA: [neck[0] - sw * 0.5 - 2, neck[1] + 24], handA: [neck[0] - sw + 12, neck[1] + 36],
    elbowB: [neck[0] + sw * 0.5 - 2, neck[1] + 24], handB: [neck[0] + sw + 12, neck[1] + 36],
  };
};

const path = (...pts: P[]) => "M " + pts.map((p) => `${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join(" L ");

/** Plain white stick figure: dark backing outline + soft WHITE glow only. Never yellow/gold. */
export const StickRig: React.FC<{ x: number; y: number; j: J; facing?: 1 | -1; scale?: number }> = ({ x, y, j, facing = 1, scale = 2.6 }) => {
  const sw = 6.8;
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

// ---- Short #13 poses (face your fear) ----
export const FALL: J = {
  hip: [10, -50], neck: [50, -82], head: [66, -90],
  kneeA: [30, -28], footA: [12, 0], kneeB: [-10, -36], footB: [-40, -12],
  elbowA: [62, -58], handA: [76, -30], elbowB: [46, -58], handB: [60, -28],
};
export const DOWN: J = {
  hip: [-10, -46], neck: [40, -64], head: [58, -72],
  kneeA: [8, -8], footA: [-30, -2], kneeB: [0, -8], footB: [-38, 0],
  elbowA: [44, -34], handA: [50, 0], elbowB: [36, -34], handB: [42, 0],
};
export const COWER: J = {
  hip: [-6, -44], neck: [-16, -96], head: [-20, -113],
  kneeA: [22, -40], footA: [26, 0], kneeB: [-14, -8], footB: [-34, -2],
  elbowA: [10, -112], handA: [26, -134], elbowB: [-28, -72], handB: [-40, -48],
};
export const LIFT: J = {
  hip: [6, -70], neck: [14, -122], head: [18, -140],
  kneeA: [30, -58], footA: [28, -24], kneeB: [-4, -34], footB: [-10, 0],
  elbowA: [-6, -96], handA: [-12, -74], elbowB: [24, -98], handB: [32, -82],
};
export const STOMP: J = {
  hip: [4, -64], neck: [14, -116], head: [19, -134],
  kneeA: [26, -34], footA: [34, 0], kneeB: [-10, -34], footB: [-24, 0],
  elbowA: [22, -96], handA: [34, -110], elbowB: [-14, -94], handB: [-20, -72],
};
export const COCK: J = {
  hip: [-4, -52], neck: [24, -98], head: [36, -110],
  kneeA: [22, -30], footA: [24, 0], kneeB: [-12, -26], footB: [-26, 0],
  elbowA: [4, -116], handA: [-12, -138], elbowB: [32, -72], handB: [42, -52],
};
export const SWAT: J = {
  hip: [2, -50], neck: [30, -94], head: [42, -106],
  kneeA: [26, -30], footA: [26, 0], kneeB: [-12, -26], footB: [-26, 0],
  elbowA: [58, -66], handA: [84, -36], elbowB: [16, -72], handB: [4, -54],
};
export const VICTORY: J = {
  hip: [0, -68], neck: [2, -122], head: [4, -140],
  kneeA: [12, -34], footA: [18, 0], kneeB: [-8, -34], footB: [-16, 0],
  elbowA: [26, -150], handA: [36, -182], elbowB: [-22, -150], handB: [-32, -182],
};
export const FIST: J = {
  hip: [0, -68], neck: [3, -121], head: [5, -139],
  kneeA: [12, -34], footA: [18, 0], kneeB: [-8, -34], footB: [-16, 0],
  elbowA: [26, -132], handA: [30, -172], elbowB: [-14, -98], handB: [-6, -74],
};
export const POINT: J = {
  hip: [0, -68], neck: [3, -121], head: [6, -139],
  kneeA: [12, -34], footA: [18, 0], kneeB: [-8, -34], footB: [-16, 0],
  elbowA: [30, -112], handA: [62, -118], elbowB: [-12, -96], handB: [-16, -72],
};
