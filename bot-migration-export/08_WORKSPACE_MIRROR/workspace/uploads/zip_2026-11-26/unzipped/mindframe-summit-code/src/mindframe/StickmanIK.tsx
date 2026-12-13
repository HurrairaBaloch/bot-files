import React from "react";

export type StickPose =
  | "pulling"
  | "pushing_bare"
  | "resting"
  | "standing_calm"
  | "collapsed"
  | "writing"
  | "quitting";

interface Props {
  x: number;
  groundY: number;
  pose: StickPose;
  phase: number; // walking/pushing cycle phase (radians)
  opacity?: number;
  bloodLevel?: number; // 0 to 1 (Obsession bleeding hands/knees/torso)
  steamPuff?: number;  // 0 to 1 (visible breath puff)
  facing?: 1 | -1;
}

export const StickmanIK: React.FC<Props> = ({
  x,
  groundY,
  pose,
  phase,
  opacity = 1,
  bloodLevel = 0,
  steamPuff = 0,
  facing = 1,
}) => {
  const strokeMain = "#FFFFFF";
  const bloodColor = "#DC2626";
  const sw = 6.2;

  // Collapsed face-down/exhausted pose at 100m (Obsession ending)
  if (pose === "collapsed") {
    const breath = Math.sin(phase * 0.35) * 2.2;
    return (
      <g transform={`translate(${x}, ${groundY}) scale(${facing}, 1)`} opacity={opacity}>
        {/* Crimson blood pool underneath */}
        {bloodLevel > 0.1 && (
          <g opacity={Math.min(0.95, bloodLevel)}>
            <ellipse cx={-6} cy={-2} rx={36} ry={5.5} fill="#991B1B" />
            <ellipse cx={16} cy={-1} rx={22} ry={4} fill={bloodColor} />
            <circle cx={-38} cy={-2} r={3.5} fill={bloodColor} />
          </g>
        )}
        <g filter="url(#stickGlow)" stroke={strokeMain} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round" fill="none">
          {/* Stretched legs flat on ground */}
          <path d="M -64 -5 L -34 -11 L -6 -10" />
          <path d="M -56 -2 L -28 -5 L -6 -10" />
          {/* Exhausted torso lying low */}
          <path d={`M -6 -10 L 32 ${-14 - breath}`} />
          {/* Arm reaching forward weakly */}
          <path d={`M 26 ${-13 - breath} L 48 -6 L 62 -4`} />
          <path d={`M 22 ${-12 - breath} L 14 -3 L 34 -2`} />
          {/* Head resting near ground */}
          <circle cx={44} cy={-21 - breath} r={11.5} fill="#FFFFFF" stroke="none" />
        </g>
        {/* Blood streaks on hands/back */}
        {bloodLevel > 0.2 && (
          <g stroke={bloodColor} strokeWidth={4.2} strokeLinecap="round" opacity={0.9}>
            <line x1={52} y1={-5} x2={62} y2={-4} />
            <line x1={8} y1={-12} x2={22} y2={-13} />
            <line x1={-36} y1={-10} x2={-26} y2={-10} />
          </g>
        )}
        {/* Faint exhausted breath puff */}
        {steamPuff > 0.05 && (
          <g opacity={steamPuff * 0.65}>
            <circle cx={58 + (1 - steamPuff) * 18} cy={-26 - (1 - steamPuff) * 14} r={5 + (1 - steamPuff) * 7} fill="#E5E7EB" filter="url(#softBlur)" />
          </g>
        )}
      </g>
    );
  }

  // Calm upright standing pose at 100m (Discipline ending)
  if (pose === "standing_calm") {
    const breath = Math.sin(phase * 0.25) * 1.5;
    return (
      <g transform={`translate(${x}, ${groundY}) scale(${facing}, 1)`} opacity={opacity}>
        <g filter="url(#stickGlow)" stroke={strokeMain} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round" fill="none">
          {/* Legs planted firmly */}
          <path d="M -11 0 L -8 -38 L 0 -72" />
          <path d="M 11 0 L 8 -38 L 0 -72" />
          {/* Straight upright spine */}
          <path d={`M 0 -72 L 0 ${-124 - breath}`} />
          {/* Relaxed arms */}
          <path d={`M 0 ${-116 - breath} L -16 -86 L -12 -64`} />
          <path d={`M 0 ${-116 - breath} L 18 -86 L 14 -64`} />
          {/* Head */}
          <circle cx={0} cy={-141 - breath} r={12.5} fill="#FFFFFF" stroke="none" />
        </g>
        {/* Calm visible steam exhale */}
        {steamPuff > 0.02 && (
          <g opacity={steamPuff * 0.72}>
            <ellipse
              cx={22 + (1 - steamPuff) * 28}
              cy={-139 - (1 - steamPuff) * 16}
              rx={7 + (1 - steamPuff) * 12}
              ry={4.5 + (1 - steamPuff) * 7}
              fill="#F3F4F6"
              filter="url(#softBlur)"
            />
          </g>
        )}
      </g>
    );
  }

  // Resting / catching breath (Discipline mid-way pause)
  if (pose === "resting") {
    const heave = Math.sin(phase * 0.45) * 3;
    return (
      <g transform={`translate(${x}, ${groundY}) scale(${facing}, 1)`} opacity={opacity}>
        <g filter="url(#stickGlow)" stroke={strokeMain} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round" fill="none">
          <path d="M -14 0 L -4 -36 L -8 -66" />
          <path d="M 14 0 L 18 -34 L -8 -66" />
          {/* Bent forward torso resting hands on knees */}
          <path d={`M -8 -66 L 26 ${-104 - heave}`} />
          <path d={`M 22 ${-100 - heave} L 14 -68 L 16 -36`} />
          <path d={`M 18 ${-96 - heave} L 0 -64 L -3 -36`} />
          <circle cx={38} cy={-114 - heave} r={12} fill="#FFFFFF" stroke="none" />
        </g>
        {steamPuff > 0.02 && (
          <g opacity={steamPuff * 0.8}>
            <ellipse
              cx={54 + (1 - steamPuff) * 24}
              cy={-112 - (1 - steamPuff) * 14}
              rx={6 + (1 - steamPuff) * 11}
              ry={4 + (1 - steamPuff) * 6}
              fill="#E5E7EB"
              filter="url(#softBlur)"
            />
          </g>
        )}
      </g>
    );
  }

  // Overthinking writing furiously on whiteboard
  if (pose === "writing") {
    const scribbleX = Math.sin(phase * 2.1) * 7;
    const scribbleY = Math.cos(phase * 1.7) * 5;
    return (
      <g transform={`translate(${x}, ${groundY}) scale(${facing}, 1)`} opacity={opacity}>
        <g filter="url(#stickGlow)" stroke={strokeMain} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round" fill="none">
          <path d="M -12 0 L -8 -36 L 0 -68" />
          <path d="M 12 0 L 10 -36 L 0 -68" />
          <path d="M 0 -68 L -4 -118" />
          {/* Left hand on chin thinking */}
          <path d="M -3 -110 L -22 -96 L -12 -124" />
          {/* Right hand scribbling on whiteboard */}
          <path d={`M -2 -110 L ${16 + scribbleX * 0.4} ${-116 + scribbleY * 0.4} L ${30 + scribbleX} ${-128 + scribbleY}`} />
          <circle cx={-4} cy={-135} r={12} fill="#FFFFFF" stroke="none" />
        </g>
      </g>
    );
  }

  // Quitting slumped pose (Motivation fading at 24m)
  if (pose === "quitting") {
    return (
      <g transform={`translate(${x}, ${groundY}) scale(${facing}, 1)`} opacity={opacity}>
        <g filter="url(#stickGlow)" stroke={strokeMain} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round" fill="none">
          <path d="M -10 0 L -8 -36 L 0 -68" />
          <path d="M 10 0 L 8 -36 L 0 -68" />
          <path d="M 0 -68 Q -4 -96 8 -114" />
          <path d="M 4 -108 L -8 -74 L -6 -52" />
          <path d="M 6 -108 L 16 -74 L 14 -52" />
          <circle cx={14} cy={-126} r={12} fill="#FFFFFF" stroke="none" />
        </g>
      </g>
    );
  }

  // Dynamic Biomechanical Stride: PULLING (rope) or PUSHING BARE-HANDED!
  const isBarePush = pose === "pushing_bare";
  const s1 = Math.sin(phase);
  const c1 = Math.cos(phase);
  const s2 = Math.sin(phase + Math.PI);
  const c2 = Math.cos(phase + Math.PI);

  const hipX = 0;
  const hipY = isBarePush ? -58 : -64;
  const leanDeg = isBarePush ? 44 : 28;
  const leanRad = (leanDeg * Math.PI) / 180;
  const torsoLen = 54;
  const shoulderX = hipX + Math.sin(leanRad) * torsoLen;
  const shoulderY = hipY - Math.cos(leanRad) * torsoLen;
  const headX = shoulderX + Math.sin(leanRad) * 17;
  const headY = shoulderY - Math.cos(leanRad) * 17;

  // Articulated knees & feet
  const strideW = isBarePush ? 26 : 30;
  const liftH = isBarePush ? 10 : 14;
  const f1x = hipX - 10 + s1 * strideW;
  const f1y = Math.min(0, -Math.max(0, c1) * liftH);
  const k1x = (hipX + f1x) * 0.5 + 11;
  const k1y = (hipY + f1y) * 0.5 - 4;

  const f2x = hipX - 10 + s2 * strideW;
  const f2y = Math.min(0, -Math.max(0, c2) * liftH);
  const k2x = (hipX + f2x) * 0.5 + 11;
  const k2y = (hipY + f2y) * 0.5 - 4;

  // Arms: pushing straight into boulder vs pulling rope behind shoulder
  const arm1 = isBarePush
    ? `M ${shoulderX} ${shoulderY} L ${shoulderX + 20} ${shoulderY + 8} L ${shoulderX + 42} ${shoulderY + 4}`
    : `M ${shoulderX} ${shoulderY} L ${shoulderX - 12} ${shoulderY + 18} L ${shoulderX + 18} ${shoulderY + 16}`;
  const arm2 = isBarePush
    ? `M ${shoulderX} ${shoulderY + 4} L ${shoulderX + 18} ${shoulderY + 18} L ${shoulderX + 42} ${shoulderY + 16}`
    : `M ${shoulderX} ${shoulderY + 4} L ${shoulderX - 18} ${shoulderY + 14} L ${shoulderX + 10} ${shoulderY + 12}`;

  return (
    <g transform={`translate(${x}, ${groundY}) scale(${facing}, 1)`} opacity={opacity}>
      <g filter="url(#stickGlow)" stroke={strokeMain} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round" fill="none">
        {/* Back Leg */}
        <path d={`M ${hipX} ${hipY} L ${k2x} ${k2y} L ${f2x} ${f2y}`} opacity={0.82} />
        {/* Front Leg */}
        <path d={`M ${hipX} ${hipY} L ${k1x} ${k1y} L ${f1x} ${f1y}`} />
        {/* Leaning Spine */}
        <path d={`M ${hipX} ${hipY} L ${shoulderX} ${shoulderY}`} />
        {/* Arms */}
        <path d={arm2} opacity={0.82} />
        <path d={arm1} />
        {/* Head */}
        <circle cx={headX} cy={headY} r={12} fill="#FFFFFF" stroke="none" />
      </g>

      {/* Crimson Blood Stains on Hands, Chest, and Knees when Obsession pushes bare-handed */}
      {bloodLevel > 0.05 && (
        <g stroke={bloodColor} strokeWidth={4.5} strokeLinecap="round" opacity={Math.min(1, bloodLevel)}>
          {/* Bleeding hands pressing against jagged stone */}
          <line x1={shoulderX + 34} y1={shoulderY + 4} x2={shoulderX + 44} y2={shoulderY + 4} />
          <line x1={shoulderX + 34} y1={shoulderY + 16} x2={shoulderX + 44} y2={shoulderY + 16} />
          {/* Blood on knees */}
          <circle cx={k1x} cy={k1y} r={3.5} fill={bloodColor} stroke="none" />
          {/* Blood streak on torso */}
          {bloodLevel > 0.4 && (
            <line x1={shoulderX - 10} y1={shoulderY + 12} x2={shoulderX - 18} y2={shoulderY + 24} strokeWidth={3.5} />
          )}
        </g>
      )}
    </g>
  );
};
