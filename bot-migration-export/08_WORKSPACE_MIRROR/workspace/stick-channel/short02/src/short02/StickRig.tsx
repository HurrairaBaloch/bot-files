import React from "react";

// Joint-based stick-figure rig for MindStick Short #02.
// Local coords: origin = point between feet on the ground, y negative = up.
export type RigPose =
  | "walk"
  | "walk_hammer"
  | "swing"
  | "recover"
  | "stand_hammer"
  | "look"
  | "awe"
  | "stand";

type P = [number, number];
export interface J {
  hip: P; neck: P; head: P;
  kneeA: P; footA: P; kneeB: P; footB: P;
  elbowA: P; handA: P; elbowB: P; handB: P;
}
export interface PoseOut {
  j: J;
  rot?: number;
  hammer?: { x: number; y: number; angle: number };
}

const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
const lerpP = (a: P, b: P, k: number): P => [lerp(a[0], b[0], k), lerp(a[1], b[1], k)];

const legPair = (phase: number, stride: number, lift: number, hipY: number, hipX = 0) => {
  const s1 = Math.sin(phase), c1 = Math.cos(phase);
  const s2 = Math.sin(phase + Math.PI), c2 = Math.cos(phase + Math.PI);
  const footA: P = [hipX + s1 * stride, -Math.max(0, c1) * lift];
  const footB: P = [hipX + s2 * stride, -Math.max(0, c2) * lift];
  const kneeA: P = [(hipX + footA[0]) / 2 + 9, (hipY + footA[1]) / 2 - 2];
  const kneeB: P = [(hipX + footB[0]) / 2 + 9, (hipY + footB[1]) / 2 - 2];
  return { footA, footB, kneeA, kneeB };
};

export const poseJoints = (pose: RigPose, phase: number): PoseOut => {
  switch (pose) {
    case "walk":
    case "walk_hammer": {
      const bob = Math.abs(Math.sin(phase)) * 3;
      const hipY = -66 + bob;
      const lean = 0.1;
      const neck: P = [Math.sin(lean) * 52, hipY - Math.cos(lean) * 52];
      const head: P = [neck[0] + Math.sin(lean) * 18, neck[1] - Math.cos(lean) * 18];
      const legs = legPair(phase, 20, 9, hipY);
      const sw = Math.sin(phase) * 16;
      let elbowA: P, handA: P, elbowB: P, handB: P;
      if (pose === "walk_hammer") {
        // trailing arm swings a little; lead arm holds the hammer down at the side
        elbowA = [neck[0] - sw * 0.45, neck[1] + 26];
        handA = [neck[0] - sw * 0.7, neck[1] + 48];
        elbowB = [neck[0] + 16, neck[1] + 28];
        handB = [neck[0] + 18, neck[1] + 54];
        return {
          j: { hip: [0, hipY], neck, head, ...legs, elbowA, handA, elbowB, handB },
          hammer: { x: handB[0], y: handB[1], angle: 78 + Math.sin(phase) * 6 },
        };
      }
      elbowA = [neck[0] - sw * 0.6, neck[1] + 26];
      handA = [neck[0] - sw, neck[1] + 48];
      elbowB = [neck[0] + sw * 0.6, neck[1] + 26];
      handB = [neck[0] + sw, neck[1] + 48];
      return { j: { hip: [0, hipY], neck, head, ...legs, elbowA, handA, elbowB, handB } };
    }
    case "swing": {
      const k = Math.max(0, Math.min(1, phase));
      const e = k * k; // accelerate into the hit
      const hip = lerpP([-6, -72], [12, -58], e);
      const neck = lerpP([-14, -124], [22, -108], e);
      const head = lerpP([-20, -142], [30, -124], e);
      const kneeA = lerpP([-16, -36], [-8, -28], e);
      const footA: P = [-22, 0];
      const kneeB = lerpP([14, -38], [22, -30], e);
      const footB: P = [20, 0];
      const handA = lerpP([-28, -174], [58, -90], e);
      const elbowA = lerpP([-10, -142], [36, -98], e);
      const handB = lerpP([-8, -164], [46, -82], e);
      const elbowB = lerpP([8, -132], [26, -92], e);
      const hammerAngle = lerp(-108, 42, e);
      return {
        j: { hip, neck, head, kneeA, footA, kneeB, footB, elbowA, handA, elbowB, handB },
        hammer: { x: handA[0], y: handA[1], angle: hammerAngle },
      };
    }
    case "recover": {
      // follow-through just after impact, phase 0 = impact pose, 1 = hammer lowering to rest
      const k = Math.max(0, Math.min(1, phase));
      const hip = lerpP([12, -58], [2, -68], k);
      const neck = lerpP([22, -108], [6, -122], k);
      const head = lerpP([30, -124], [8, -140], k);
      const handA = lerpP([58, -90], [28, -70], k);
      const elbowA = lerpP([36, -98], [22, -92], k);
      const handB = lerpP([46, -82], [18, -64], k);
      const elbowB = lerpP([26, -92], [14, -90], k);
      return {
        j: {
          hip, neck, head,
          kneeA: [-10, -34], footA: [-18, 0],
          kneeB: [12, -34], footB: [16, 0],
          elbowA, handA, elbowB, handB,
        },
        hammer: { x: handA[0], y: handA[1], angle: lerp(42, 70, k) },
      };
    }
    case "stand_hammer": {
      const breath = Math.sin(phase * 0.35) * 1.5;
      const neck: P = [2, -122 - breath];
      const head: P = [4, -140 - breath];
      const handA: P = [-22, -58];
      return {
        j: {
          hip: [0, -68], neck, head,
          kneeA: [-10, -34], footA: [-14, 0],
          kneeB: [10, -34], footB: [14, 0],
          elbowA: [-20, -90], handA,
          elbowB: [16, -94], handB: [14, -68],
        },
        // nearly vertical, head up, held at the back hip — clear of the rock
        hammer: { x: handA[0], y: handA[1], angle: -8 },
      };
    }
    case "look": {
      const breath = Math.sin(phase * 0.3) * 1.2;
      const handA: P = [-22, -58];
      return {
        j: {
          hip: [0, -68], neck: [8, -120 - breath], head: [18, -136 - breath],
          kneeA: [-8, -34], footA: [-12, 0],
          kneeB: [10, -34], footB: [14, 0],
          elbowA: [-18, -88], handA,
          elbowB: [16, -94], handB: [12, -68],
        },
        hammer: { x: handA[0], y: handA[1], angle: -8 },
      };
    }
    case "awe": {
      const breath = Math.sin(phase * 0.4) * 2;
      const neck: P = [6, -124 - breath];
      const head: P = [10, -144 - breath];
      return {
        j: {
          hip: [0, -70], neck, head,
          kneeA: [-10, -36], footA: [-14, 0],
          kneeB: [12, -36], footB: [16, 0],
          elbowA: [-28, -100], handA: [-36, -78],
          elbowB: [30, -100], handB: [38, -78],
        },
      };
    }
    case "stand":
    default: {
      const breath = Math.sin(phase * 0.3) * 1.5;
      return {
        j: {
          hip: [0, -70], neck: [0, -122 - breath], head: [0, -140 - breath],
          kneeA: [-9, -35], footA: [-12, 0],
          kneeB: [9, -35], footB: [12, 0],
          elbowA: [-16, -94], handA: [-13, -68],
          elbowB: [17, -94], handB: [14, -68],
        },
      };
    }
  }
};

const path = (...pts: P[]) => "M " + pts.map((p) => `${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join(" L ");

export const Hammer: React.FC<{
  x: number;
  y: number;
  angle: number;
  opacity?: number;
  scale?: number;
}> = ({ x, y, angle, opacity = 1, scale = 1 }) => (
  <g transform={`translate(${x}, ${y}) scale(${scale}) rotate(${angle})`} opacity={opacity}>
    <line x1={0} y1={0} x2={0} y2={-70} stroke="#C68B4E" strokeWidth={7} strokeLinecap="round" />
    <line x1={0} y1={-8} x2={0} y2={-62} stroke="#8A5A2E" strokeWidth={2} />
    <rect x={-16} y={-88} width={32} height={20} rx={3} fill="#D4D4D8" stroke="#9A9AA3" strokeWidth={1.5} />
    <rect x={-12} y={-84} width={24} height={6} rx={1} fill="#F4F4F5" opacity={0.5} />
  </g>
);

export const StickRig: React.FC<{
  x: number;
  y: number;
  pose: RigPose;
  phase: number;
  facing?: 1 | -1;
  opacity?: number;
  color?: string;
  scale?: number;
  glowId?: string;
  showHammer?: boolean;
}> = ({ x, y, pose, phase, facing = 1, opacity = 1, color = "#FFFFFF", scale = 1.15, glowId = "rigGlow", showHammer = true }) => {
  const { j, rot = 0, hammer } = poseJoints(pose, phase);
  const sw = 6.8;
  return (
    <g transform={`translate(${x}, ${y}) scale(${facing * scale}, ${scale}) rotate(${rot}, 0, -70)`} opacity={opacity}>
      {showHammer && hammer && <Hammer x={hammer.x} y={hammer.y} angle={hammer.angle} />}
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
