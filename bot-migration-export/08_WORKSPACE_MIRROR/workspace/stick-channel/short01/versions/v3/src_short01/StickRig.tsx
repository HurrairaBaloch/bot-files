import React from "react";

// Original joint-based stick-figure rig for MindStick Short #01.
// Local coords: origin = point between feet on the ground, y negative = up.
export type RigPose =
  | "walk"
  | "carry"
  | "run"
  | "kneel_hammer"
  | "think"
  | "sit"
  | "bounce"
  | "jump"
  | "fall"
  | "stand"
  | "look";

type P = [number, number];
interface J {
  hip: P; neck: P; head: P;
  kneeA: P; footA: P; kneeB: P; footB: P;
  elbowA: P; handA: P; elbowB: P; handB: P;
}

const legPair = (phase: number, stride: number, lift: number, hipY: number, hipX = 0) => {
  const s1 = Math.sin(phase), c1 = Math.cos(phase);
  const s2 = Math.sin(phase + Math.PI), c2 = Math.cos(phase + Math.PI);
  const footA: P = [hipX + s1 * stride, -Math.max(0, c1) * lift];
  const footB: P = [hipX + s2 * stride, -Math.max(0, c2) * lift];
  const kneeA: P = [(hipX + footA[0]) / 2 + 9, (hipY + footA[1]) / 2 - 2];
  const kneeB: P = [(hipX + footB[0]) / 2 + 9, (hipY + footB[1]) / 2 - 2];
  return { footA, footB, kneeA, kneeB };
};

const poseJoints = (pose: RigPose, phase: number): { j: J; rot?: number } => {
  switch (pose) {
    case "walk":
    case "carry":
    case "run": {
      const run = pose === "run";
      const bob = Math.abs(Math.sin(phase)) * (run ? 5 : 3);
      const hipY = -66 + bob;
      const lean = run ? 0.32 : 0.1;
      const neck: P = [Math.sin(lean) * 52, hipY - Math.cos(lean) * 52];
      const head: P = [neck[0] + Math.sin(lean) * 18, neck[1] - Math.cos(lean) * 18];
      const legs = legPair(phase, run ? 30 : 20, run ? 16 : 9, hipY);
      let elbowA: P, handA: P, elbowB: P, handB: P;
      if (pose === "carry") {
        // plank balanced on the shoulder
        elbowA = [neck[0] + 14, neck[1] + 14]; handA = [neck[0] + 22, neck[1] - 6];
        elbowB = [neck[0] - 12, neck[1] + 16]; handB = [neck[0] - 18, neck[1] - 4];
      } else {
        const sw = Math.sin(phase) * (run ? 26 : 16);
        elbowA = [neck[0] - sw * 0.6, neck[1] + 26]; handA = [neck[0] - sw, neck[1] + 48 - (run ? 12 : 0)];
        elbowB = [neck[0] + sw * 0.6, neck[1] + 26]; handB = [neck[0] + sw, neck[1] + 48 - (run ? 12 : 0)];
      }
      return { j: { hip: [0, hipY], neck, head, ...legs, elbowA, handA, elbowB, handB } };
    }
    case "kneel_hammer": {
      const hipY = -44;
      const neck: P = [18, -90];
      const head: P = [28, -106];
      const hit = (Math.sin(phase) + 1) / 2; // 0 = hammer down on plank, 1 = raised
      return {
        j: {
          hip: [0, hipY], neck, head,
          kneeA: [-20, -6], footA: [-44, 0],
          kneeB: [22, -36], footB: [26, 0],
          elbowA: [34, -52 - hit * 36], handA: [52 - hit * 8, -14 - hit * 74],
          elbowB: [30, -46], handB: [44, -10],
        },
      };
    }
    case "think": {
      const sway = Math.sin(phase * 0.5) * 2;
      const neck: P = [sway * 0.4, -120];
      const head: P = [3 + sway, -139];
      return {
        j: {
          hip: [0, -68], neck, head,
          kneeA: [-8, -34], footA: [-11, 0], kneeB: [9, -34], footB: [12, 0],
          // hand on chin
          elbowA: [22, -96], handA: [10, -128],
          // arm across stomach
          elbowB: [-14, -92], handB: [14, -94],
        },
      };
    }
    case "sit": {
      const breath = Math.sin(phase * 0.4) * 1.5;
      return {
        j: {
          hip: [0, -16], neck: [14, -62 - breath], head: [28, -72 - breath],
          kneeA: [30, -44], footA: [46, 0], kneeB: [26, -40], footB: [40, 0],
          elbowA: [30, -40], handA: [38, -48], elbowB: [24, -38], handB: [34, -46],
        },
      };
    }
    case "bounce": {
      const b = Math.abs(Math.sin(phase * 1.4)) * 8;
      const hipY = -66 - b;
      const neck: P = [3, hipY - 52];
      const pump = Math.sin(phase * 1.4) * 10;
      return {
        j: {
          hip: [0, hipY], neck, head: [5, neck[1] - 18],
          kneeA: [-4, hipY / 2 - 2], footA: [-14, -b * 0.6], kneeB: [12, hipY / 2 - 2], footB: [14, -b * 0.6],
          elbowA: [18, neck[1] + 22], handA: [26 + pump, neck[1] + 4],
          elbowB: [-12, neck[1] + 24], handB: [6 - pump, neck[1] + 8],
        },
      };
    }
    case "jump": {
      return {
        j: {
          hip: [0, -70], neck: [22, -116], head: [32, -132],
          kneeA: [26, -52], footA: [2, -30], kneeB: [-6, -48], footB: [-36, -40],
          elbowA: [44, -112], handA: [66, -120], elbowB: [-10, -100], handB: [-30, -108],
        },
      };
    }
    case "fall": {
      const f = Math.sin(phase * 3) * 14;
      return {
        rot: phase * 40,
        j: {
          hip: [0, -66], neck: [0, -118], head: [0, -136],
          kneeA: [-16, -38], footA: [-30, -10 + f * 0.4], kneeB: [16, -40], footB: [26, -16 - f * 0.4],
          elbowA: [-24, -136], handA: [-34 - f, -160], elbowB: [24, -138], handB: [34 + f, -162],
        },
      };
    }
    case "look": {
      // standing at the edge, head forward, arms down slightly back
      return {
        j: {
          hip: [0, -68], neck: [6, -120], head: [16, -136],
          kneeA: [-8, -34], footA: [-11, 0], kneeB: [9, -34], footB: [12, 0],
          elbowA: [-2, -94], handA: [-8, -68], elbowB: [12, -94], handB: [8, -68],
        },
      };
    }
    case "stand":
    default: {
      const breath = Math.sin(phase * 0.3) * 1.5;
      return {
        j: {
          hip: [0, -70], neck: [0, -122 - breath], head: [0, -140 - breath],
          kneeA: [-9, -35], footA: [-12, 0], kneeB: [9, -35], footB: [12, 0],
          elbowA: [-16, -94], handA: [-13, -68], elbowB: [17, -94], handB: [14, -68],
        },
      };
    }
  }
};

const path = (...pts: P[]) => "M " + pts.map((p) => `${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join(" L ");

export const StickRig: React.FC<{
  x: number;
  y: number;
  pose: RigPose;
  phase: number;
  facing?: 1 | -1;
  opacity?: number;
  color?: string;
  scale?: number;
  carryColor?: string;
  glowId?: string;
}> = ({ x, y, pose, phase, facing = 1, opacity = 1, color = "#FFFFFF", scale = 1, carryColor = "#C68B4E", glowId = "rigGlow" }) => {
  const { j, rot = 0 } = poseJoints(pose, phase);
  const sw = 6.4;
  return (
    <g transform={`translate(${x}, ${y}) scale(${facing * scale}, ${scale}) rotate(${rot}, 0, -70)`} opacity={opacity}>
      {pose === "carry" && (
        <g>
          <rect x={j.neck[0] - 46} y={j.neck[1] - 12} width={86} height={11} rx={2} fill={carryColor} stroke="#5B3A1E" strokeWidth={2} />
          <line x1={j.neck[0] - 40} y1={j.neck[1] - 7} x2={j.neck[0] + 34} y2={j.neck[1] - 7} stroke="#8A5A2E" strokeWidth={1.5} />
        </g>
      )}
      <g filter={`url(#${glowId})`} stroke={color} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round" fill="none">
        <path d={path(j.hip, j.kneeB, j.footB)} opacity={0.85} />
        <path d={path(j.hip, j.kneeA, j.footA)} />
        <path d={path(j.hip, j.neck)} />
        <path d={path([j.neck[0], j.neck[1] + 4], j.elbowB, j.handB)} opacity={0.85} />
        <path d={path([j.neck[0], j.neck[1] + 4], j.elbowA, j.handA)} />
        <circle cx={j.head[0]} cy={j.head[1]} r={13} fill={color} stroke="none" />
      </g>
      {pose === "kneel_hammer" && (
        <g transform={`translate(${j.handA[0]}, ${j.handA[1]})`}>
          <line x1={0} y1={0} x2={16} y2={-14} stroke="#E4E4E7" strokeWidth={5} strokeLinecap="round" />
          <rect x={8} y={-26} width={22} height={11} rx={2} fill="#D4D4D8" transform="rotate(-40, 19, -20)" />
        </g>
      )}
    </g>
  );
};
