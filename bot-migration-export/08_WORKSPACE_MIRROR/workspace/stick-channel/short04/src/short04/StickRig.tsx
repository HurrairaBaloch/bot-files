import React from "react";

// Joint-based stick-figure rig for MindStick Short #02.
// Local coords: origin = point between feet on the ground, y negative = up.
export type RigPose =
  | "walk"
  | "walk_can"
  | "walk_hammer"
  | "swing"
  | "recover"
  | "stand_hammer"
  | "stand_can"
  | "pour"
  | "kneel_plant"
  | "look"
  | "look_up"
  | "climb"
  | "tired"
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
  can?: { x: number; y: number; angle: number };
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
      const breath = Math.sin(phase * 0.5) * 4;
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
    case "walk_can": {
      const bob = Math.abs(Math.sin(phase)) * 3;
      const hipY = -66 + bob;
      const lean = 0.1;
      const neck: P = [Math.sin(lean) * 52, hipY - Math.cos(lean) * 52];
      const head: P = [neck[0] + Math.sin(lean) * 18, neck[1] - Math.cos(lean) * 18];
      const legs = legPair(phase, 20, 9, hipY);
      const sw = Math.sin(phase) * 12;
      const elbowA: P = [neck[0] - sw * 0.45, neck[1] + 26];
      const handA: P = [neck[0] - sw * 0.7, neck[1] + 48];
      const elbowB: P = [neck[0] + 18, neck[1] + 24];
      const handB: P = [neck[0] + 22, neck[1] + 44];
      return {
        j: { hip: [0, hipY], neck, head, ...legs, elbowA, handA, elbowB, handB },
        can: { x: handB[0] + 6, y: handB[1] + 4, angle: -18 + Math.sin(phase) * 4 },
      };
    }
    case "stand_can": {
      const breath = Math.sin(phase * 0.5) * 4;
      const neck: P = [2, -122 - breath];
      const head: P = [4, -140 - breath];
      const handB: P = [22, -58];
      return {
        j: {
          hip: [0, -68], neck, head,
          kneeA: [-10, -34], footA: [-14, 0],
          kneeB: [10, -34], footB: [14, 0],
          elbowA: [-16, -94], handA: [-14, -68],
          elbowB: [18, -88], handB,
        },
        can: { x: handB[0] + 8, y: handB[1] + 2, angle: -16 },
      };
    }
    case "pour": {
      // phase 0 = can upright, 1 = can tipped, water flowing
      const k = Math.max(0, Math.min(1, phase));
      const e = k * k * (3 - 2 * k);
      const hip = lerpP([0, -68], [10, -62], e);
      const neck = lerpP([4, -122], [16, -114], e);
      const head = lerpP([6, -140], [20, -130], e);
      const handA = lerpP([18, -86], [44, -96], e);
      const elbowA = lerpP([14, -100], [28, -100], e);
      const handB = lerpP([28, -70], [52, -82], e);
      const elbowB = lerpP([20, -92], [34, -92], e);
      return {
        j: {
          hip, neck, head,
          kneeA: [-12, -34], footA: [-18, 0],
          kneeB: [16, -32], footB: [22, 0],
          elbowA, handA, elbowB, handB,
        },
        can: { x: handB[0] + 10, y: handB[1] - 2, angle: lerp(-16, 62, e) },
      };
    }
    case "kneel_plant": {
      const k = Math.max(0, Math.min(1, phase));
      // 0 = reaching to soil, 1 = patting the seed in
      const pat = Math.sin(k * Math.PI);
      return {
        j: {
          hip: [0, -42],
          neck: [16, -86],
          head: [24, -104],
          kneeA: [-22, -4], footA: [-46, 0],
          kneeB: [24, -34], footB: [28, 0],
          elbowA: [28, -50 - pat * 8], handA: [40, -12 - pat * 10],
          elbowB: [22, -48], handB: [36, -10],
        },
        can: { x: -36, y: -8, angle: -8 }, // can rests on the ground to the left
      };
    }
    case "look": {
      const breath = Math.sin(phase * 0.5) * 3.5;
      const handA: P = [-22, -58];
      return {
        j: {
          hip: [0, -68], neck: [8, -120 - breath], head: [18, -136 - breath],
          kneeA: [-8, -34], footA: [-12, 0],
          kneeB: [10, -34], footB: [14, 0],
          elbowA: [-18, -88], handA,
          elbowB: [16, -94], handB: [12, -68],
        },
        can: { x: 22, y: -56, angle: -16 },
      };
    }
    case "awe": {
      const breath = Math.sin(phase * 0.55) * 5.5;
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
    case "climb": {
      // phase 0..1 = one stair: lead foot rises and plants, body leans in.
      const k = Math.max(0, Math.min(1, phase));
      const bob = Math.sin(k * Math.PI) * -14;
      const hipY = -62 + bob;
      const lean = 0.28;
      const neck: P = [Math.sin(lean) * 48, hipY - Math.cos(lean) * 50];
      const head: P = [neck[0] + Math.sin(lean) * 16, neck[1] - Math.cos(lean) * 18];
      const lead = Math.sin(k * Math.PI);
      const footA: P = [lerp(10, -16, k), lerp(0, 6, lead * 0.4)];
      const footB: P = [lerp(-8, 18, k), -lead * 20];
      const kneeA: P = [(footA[0]) * 0.5 + 6, (hipY + footA[1]) / 2 - 2];
      const kneeB: P = [(footB[0]) * 0.5 + 8, (hipY + footB[1]) / 2 - 8];
      const reach = lead;
      const elbowA: P = [neck[0] - 10 + reach * 6, neck[1] + 22];
      const handA: P = [neck[0] - 6 + reach * 10, neck[1] + 46 - reach * 8];
      const elbowB: P = [neck[0] + 14 + reach * 16, neck[1] + 8 - reach * 18];
      const handB: P = [neck[0] + 18 + reach * 22, neck[1] - 6 - reach * 26];
      return { j: { hip: [2, hipY], neck, head, kneeA, footA, kneeB, footB, elbowA, handA, elbowB, handB } };
    }
    case "tired": {
      const breath = Math.sin(phase * 0.7) * 6.5;
      const sway = Math.sin(phase * 0.38) * 5;
      const hip: P = [sway, -50 + breath * 0.35];
      const neck: P = [16 + sway, -90 - breath];
      const head: P = [26 + sway, -106 - breath];
      return {
        j: {
          hip, neck, head,
          kneeA: [-16, -20], footA: [-18, 0],
          kneeB: [18, -20], footB: [20, 0],
          elbowA: [-14 + sway, -56], handA: [-4 + sway, -32],
          elbowB: [22 + sway, -56], handB: [24 + sway, -32],
        },
      };
    }
    case "look_up": {
      const breath = Math.sin(phase * 0.55) * 4.2;
      const sway = Math.sin(phase * 0.32) * 2.4;
      return {
        j: {
          hip: [sway, -66],
          neck: [6 + sway, -120 - breath],
          head: [2 + sway, -146 - breath],
          kneeA: [-10, -34], footA: [-14, 0],
          kneeB: [12, -34], footB: [16, 0],
          elbowA: [-22, -92], handA: [-18, -64],
          elbowB: [20, -88], handB: [16, -58],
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

export const WateringCan: React.FC<{
  x: number;
  y: number;
  angle: number;
  opacity?: number;
  scale?: number;
}> = ({ x, y, angle, opacity = 1, scale = 1 }) => (
  <g transform={`translate(${x}, ${y}) scale(${scale}) rotate(${angle})`} opacity={opacity}>
    {/* body */}
    <rect x={-22} y={-18} width={32} height={22} rx={5} fill="#C68B4E" stroke="#8A5A2E" strokeWidth={2} />
    <rect x={-18} y={-14} width={24} height={6} rx={1} fill="#E2B06A" opacity={0.45} />
    {/* handle */}
    <path d="M -8 -18 C -8 -34 16 -34 16 -18" fill="none" stroke="#C68B4E" strokeWidth={4} strokeLinecap="round" />
    {/* spout */}
    <path d="M 10 -6 L 36 -16" stroke="#C68B4E" strokeWidth={5} strokeLinecap="round" />
    <circle cx={36} cy={-16} r={3.2} fill="#D4D4D8" stroke="#8A5A2E" strokeWidth={1} />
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
  showCan?: boolean;
}> = ({ x, y, pose, phase, facing = 1, opacity = 1, color = "#FFFFFF", scale = 1.15, glowId = "rigGlow", showHammer = true, showCan = true }) => {
  const { j, rot = 0, hammer, can } = poseJoints(pose, phase);
  const sw = 6.8;
  return (
    <g transform={`translate(${x}, ${y}) scale(${facing * scale}, ${scale}) rotate(${rot}, 0, -70)`} opacity={opacity}>
      {showHammer && hammer && <Hammer x={hammer.x} y={hammer.y} angle={hammer.angle} />}
      {showCan && can && <WateringCan x={can.x} y={can.y} angle={can.angle} />}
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
