import React from "react";

// Joint-based stick-figure rig for MindStick Short #06.
// Local coords: origin = point between feet on the ground, y negative = up.
export type RigPose =
  | "walk"
  | "walk_bag"
  | "tired_bag"
  | "look_bag"
  | "lift_stone"
  | "drop_stone"
  | "set_bag"
  | "look"
  | "look_up"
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
  bag?: { x: number; y: number; angle: number };
  stone?: { x: number; y: number; angle: number };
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
    case "walk": {
      const bob = Math.abs(Math.sin(phase)) * 3;
      const hipY = -66 + bob;
      const lean = 0.1;
      const neck: P = [Math.sin(lean) * 52, hipY - Math.cos(lean) * 52];
      const head: P = [neck[0] + Math.sin(lean) * 18, neck[1] - Math.cos(lean) * 18];
      const legs = legPair(phase, 20, 9, hipY);
      const sw = Math.sin(phase) * 16;
      const elbowA: P = [neck[0] - sw * 0.6, neck[1] + 26];
      const handA: P = [neck[0] - sw, neck[1] + 48];
      const elbowB: P = [neck[0] + sw * 0.6, neck[1] + 26];
      const handB: P = [neck[0] + sw, neck[1] + 48];
      return { j: { hip: [0, hipY], neck, head, ...legs, elbowA, handA, elbowB, handB } };
    }
    case "walk_bag": {
      const bob = Math.abs(Math.sin(phase)) * 8;
      const hipY = -54 + bob;
      const lean = 0.38;
      const neck: P = [Math.sin(lean) * 50, hipY - Math.cos(lean) * 48];
      const head: P = [neck[0] + Math.sin(lean) * 16, neck[1] - Math.cos(lean) * 16];
      const legs = legPair(phase, 13, 6, hipY);
      const sw = Math.sin(phase) * 8;
      // trailing arm hangs heavy; lead hand holds the strap at the chest
      const elbowA: P = [neck[0] - 18 - sw * 0.3, neck[1] + 28];
      const handA: P = [neck[0] - 16 - sw * 0.4, neck[1] + 50];
      const elbowB: P = [neck[0] + 8, neck[1] + 18];
      const handB: P = [neck[0] + 4, neck[1] + 34];
      const bagAngle = -22 + Math.sin(phase) * 12;
      return {
        j: { hip: [2, hipY], neck, head, ...legs, elbowA, handA, elbowB, handB },
        bag: { x: neck[0] - 52, y: neck[1] + 10, angle: bagAngle },
      };
    }
    case "tired_bag": {
      const breath = Math.sin(phase * 0.7) * 7;
      const sway = Math.sin(phase * 0.38) * 6;
      const hip: P = [sway, -44 + breath * 0.4];
      const neck: P = [20 + sway, -82 - breath];
      const head: P = [32 + sway, -96 - breath];
      return {
        j: {
          hip, neck, head,
          kneeA: [-18, -16], footA: [-20, 0],
          kneeB: [20, -16], footB: [22, 0],
          elbowA: [-8 + sway, -48], handA: [6 + sway, -26],
          elbowB: [28 + sway, -50], handB: [26 + sway, -28],
        },
        bag: { x: neck[0] - 54, y: neck[1] + 8, angle: -30 + Math.sin(phase * 0.5) * 4 },
      };
    }
    case "look_bag": {
      // Kneel and pull the bag around to look inside. Phase drives a small rummage.
      const k = Math.max(0, Math.min(1, phase > 1 ? 1 : phase));
      const rummage = Math.sin(phase * 2.2) * 6;
      const breath = Math.sin(phase * 0.6) * 3;
      const hip: P = [0, -38];
      const neck: P = [14, -76 - breath];
      const head: P = [24, -92 - breath];
      const handA: P = [36 + rummage, -16];
      const handB: P = [52 - rummage * 0.4, -12];
      return {
        j: {
          hip, neck, head,
          kneeA: [-26, -6], footA: [-48, 0],
          kneeB: [16, -10], footB: [20, 0],
          elbowA: [22, -42], handA,
          elbowB: [36, -40], handB,
        },
        bag: { x: 76, y: 0, angle: 6 + rummage * 0.3 },
      };
    }
    case "lift_stone": {
      // phase 0 = hand in the bag, 1 = stone held at eye level
      const k = Math.max(0, Math.min(1, phase));
      const e = k * k * (3 - 2 * k);
      const hip = lerpP([4, -40], [2, -48], e);
      const neck = lerpP([16, -78], [8, -100], e);
      const head = lerpP([24, -94], [10, -120], e);
      const handA = lerpP([22, -16], [36, -108], e);
      const elbowA = lerpP([20, -44], [28, -74], e);
      const handB = lerpP([40, -12], [44, -28], e);
      const elbowB = lerpP([36, -40], [34, -64], e);
      return {
        j: {
          hip, neck, head,
          kneeA: [-26, -6], footA: [-48, 0],
          kneeB: [16, -10], footB: [20, 0],
          elbowA, handA, elbowB, handB,
        },
        bag: { x: 76, y: 0, angle: 6 },
        stone: { x: handA[0] + 6, y: handA[1] - 10, angle: lerp(20, -8, e) },
      };
    }
    case "drop_stone": {
      // phase 0 = stone at eye, 1 = arm extended down (stone may already have left the hand)
      const k = Math.max(0, Math.min(1, phase));
      const e = k * k * (3 - 2 * k);
      const hip = lerpP([2, -48], [4, -42], e);
      const neck = lerpP([8, -100], [14, -80], e);
      const head = lerpP([10, -120], [20, -96], e);
      const handA = lerpP([36, -108], [40, -18], e);
      const elbowA = lerpP([28, -74], [30, -46], e);
      const handB = lerpP([44, -28], [40, -16], e);
      const elbowB = lerpP([34, -64], [32, -42], e);
      return {
        j: {
          hip, neck, head,
          kneeA: [-26, -6], footA: [-48, 0],
          kneeB: [16, -10], footB: [20, 0],
          elbowA, handA, elbowB, handB,
        },
        bag: { x: 76, y: 0, angle: 8 },
        stone: { x: handA[0] + 6, y: handA[1] - 8, angle: lerp(-8, 40, e) },
      };
    }
    case "set_bag": {
      // phase 0 = holding empty bag, 1 = bag set on the ground
      const k = Math.max(0, Math.min(1, phase));
      const e = k * k * (3 - 2 * k);
      const hip = lerpP([0, -58], [4, -48], e);
      const neck = lerpP([4, -114], [12, -96], e);
      const head = lerpP([6, -132], [16, -114], e);
      const handA = lerpP([-20, -50], [-8, -12], e);
      const elbowA = lerpP([-16, -86], [-6, -50], e);
      const handB = lerpP([-6, -46], [6, -14], e);
      const elbowB = lerpP([4, -84], [8, -48], e);
      return {
        j: {
          hip, neck, head,
          kneeA: [-14, -28], footA: [-18, 0],
          kneeB: [16, -28], footB: [20, 0],
          elbowA, handA, elbowB, handB,
        },
        bag: { x: lerp(-24, -36, e), y: lerp(-40, -4, e), angle: lerp(-10, 8, e) },
      };
    }
    case "look": {
      const breath = Math.sin(phase * 0.5) * 3.5;
      return {
        j: {
          hip: [0, -68], neck: [8, -120 - breath], head: [18, -136 - breath],
          kneeA: [-8, -34], footA: [-12, 0],
          kneeB: [10, -34], footB: [14, 0],
          elbowA: [-18, -88], handA: [-22, -58],
          elbowB: [16, -94], handB: [12, -68],
        },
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
      const breath = Math.sin(phase * 0.55) * 4.2;
      const sway = Math.sin(phase * 0.32) * 2.2;
      return {
        j: {
          hip: [sway, -70],
          neck: [sway, -122 - breath],
          head: [sway, -140 - breath],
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

export const Sack: React.FC<{
  x: number;
  y: number;
  angle: number;
  sag?: number;
  opacity?: number;
  scale?: number;
  hangBack?: boolean;
}> = ({ x, y, angle, sag = 1, opacity = 1, scale = 1, hangBack = true }) => {
  const h = 50 + sag * 38;
  const w = 30 + sag * 18;
  const neckW = 12;
  // Backpack hangs behind the figure; a bag on the ground hangs straight down.
  const ox = hangBack ? -w * 0.45 : 0;
  return (
    <g transform={`translate(${x}, ${y}) scale(${scale}) rotate(${angle})`} opacity={opacity}>
      {/* strap up to the shoulder */}
      <path d={`M 0 -2 C 8 -28 28 -40 30 -16`} fill="none" stroke="#8A5A2E" strokeWidth={4.2} strokeLinecap="round" />
      {/* neck of the sack */}
      <path
        d={`M ${ox - neckW} 0 C ${ox - neckW - 2} -10 ${ox + neckW + 2} -10 ${ox + neckW} 0`}
        fill="#A56B38"
        stroke="#8A5A2E"
        strokeWidth={2}
      />
      {/* body hangs down and back */}
      <path
        d={`M ${ox - neckW} 0
            C ${ox - w} ${h * 0.25} ${ox - w} ${h * 0.7} ${ox} ${h}
            C ${ox + w} ${h * 0.7} ${ox + w} ${h * 0.25} ${ox + neckW} 0 Z`}
        fill="#C68B4E"
        stroke="#8A5A2E"
        strokeWidth={2.4}
      />
      <path
        d={`M ${ox - neckW * 0.5} 8 C ${ox - w * 0.45} ${h * 0.35} ${ox - w * 0.3} ${h * 0.65} ${ox} ${h - 8}`}
        fill="none"
        stroke="#E2B06A"
        strokeWidth={3}
        opacity={0.4}
      />
      {/* tie */}
      <line x1={ox - 12} y1={2} x2={ox + 12} y2={2} stroke="#6B4420" strokeWidth={3} strokeLinecap="round" />
    </g>
  );
};

export const Stone: React.FC<{
  x: number;
  y: number;
  angle?: number;
  scale?: number;
  opacity?: number;
  glow?: number;
}> = ({ x, y, angle = 0, scale = 1, opacity = 1, glow = 0 }) => (
  <g transform={`translate(${x}, ${y}) scale(${scale}) rotate(${angle})`} opacity={opacity}>
    <ellipse cx={0} cy={10} rx={22} ry={6} fill="#000" opacity={0.28} />
    <path
      d="M -20 6 L -16 -10 L 2 -18 L 20 -8 L 18 10 L -6 14 Z"
      fill="#3A3A44"
      stroke="#2A2A32"
      strokeWidth={2}
    />
    <path d="M -12 -2 L 2 -10 L 10 -2" fill="none" stroke="#5A5A64" strokeWidth={1.6} />
    {glow > 0.05 && (
      <path
        d="M -16 -6 L 0 -14 L 14 -4"
        fill="none"
        stroke="#F5B700"
        strokeWidth={1.5}
        opacity={0.35 * glow}
      />
    )}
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
  showBag?: boolean;
  bagSag?: number;
  showHeldStone?: boolean;
  heldRender?: (s: { x: number; y: number; angle: number }) => React.ReactNode;
}> = ({
  x, y, pose, phase,
  facing = 1, opacity = 1, color = "#FFFFFF", scale = 1.15,
  glowId = "rigGlow", showBag = false, bagSag = 1, showHeldStone = false, heldRender,
}) => {
  const { j, rot = 0, bag, stone } = poseJoints(pose, phase);
  const sw = 6.8;
  return (
    <g transform={`translate(${x}, ${y}) scale(${facing * scale}, ${scale}) rotate(${rot}, 0, -70)`} opacity={opacity}>
      {showBag && bag && (
        <Sack
          x={bag.x}
          y={bag.y}
          angle={bag.angle}
          sag={bagSag}
          hangBack={pose === "walk_bag" || pose === "tired_bag" || pose === "set_bag"}
        />
      )}
      {showHeldStone && stone && (heldRender ? heldRender(stone) : <Stone x={stone.x} y={stone.y} angle={stone.angle} scale={1.4} />)}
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
