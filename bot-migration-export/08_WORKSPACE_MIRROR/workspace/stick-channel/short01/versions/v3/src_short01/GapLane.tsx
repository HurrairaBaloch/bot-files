import React from "react";
import { StickRig } from "./StickRig";
import { Builder, DOOR_X, GAP_L, GAP_R, GROUND_Y, LANE_H, LANE_W, PILE_X, PLANK_W } from "./sim";

const HEAD_H = 46;

export interface Callout { text: string; color: string; opacity: number }

const Plank: React.FC<{ x: number; y: number; rot?: number; op?: number; cracked?: boolean }> = ({ x, y, rot = 0, op = 1, cracked }) => (
  <g transform={`translate(${x}, ${y}) rotate(${rot}, ${PLANK_W / 2}, 6)`} opacity={op}>
    <rect x={0.5} y={0} width={PLANK_W - 1} height={12} rx={1.5} fill="#B98149" stroke="#5B3A1E" strokeWidth={2} />
    <line x1={5} y1={4} x2={PLANK_W - 7} y2={4} stroke="#D9A36A" strokeWidth={1.6} opacity={0.7} />
    <line x1={8} y1={8.5} x2={PLANK_W - 12} y2={8.5} stroke="#7A4E27" strokeWidth={1.2} />
    {cracked && <path d={`M ${PLANK_W / 2 - 4} 0 L ${PLANK_W / 2 + 3} 5 L ${PLANK_W / 2 - 2} 8 L ${PLANK_W / 2 + 4} 12`} stroke="#1A0F06" strokeWidth={2.4} fill="none" />}
  </g>
);

export const GapLane: React.FC<{
  id: string;
  title: string;
  accent: string;
  b: Builder;
  t: number;
  dim?: number;
  doorLit?: number;
  showPile?: boolean;
  callout?: Callout | null;
  rightLabel: string;
  progress: number; // 0..1
  thoughts?: number; // 0..1 intensity of floating question marks
}> = ({ id, title, accent, b, t, dim = 1, doorLit = 0, showPile = true, callout, rightLabel, progress, thoughts = 0 }) => {
  const planks = Array.from({ length: b.planks }, (_, i) => i);
  const tipX = GAP_L + b.planks * PLANK_W;
  const ropeEndX = Math.max(GAP_L, tipX);
  return (
    <div
      style={{
        width: LANE_W,
        height: LANE_H,
        borderRadius: 16,
        border: `2px solid ${doorLit > 0.15 ? `rgba(245,184,65,${0.35 + 0.5 * doorLit})` : "#26262C"}`,
        background: "#0A0A0D",
        overflow: "hidden",
        position: "relative",
        boxShadow: doorLit > 0.15 ? `0 0 ${40 * doorLit}px rgba(245,184,65,${0.35 * doorLit})` : "0 8px 24px rgba(0,0,0,0.7)",
      }}
    >
      <div style={{ opacity: dim, position: "absolute", inset: 0 }}>
        {/* Lane header */}
        <div style={{ position: "absolute", zIndex: 2, left: 22, top: 9, display: "flex", alignItems: "center", gap: 10 }}>
          <div style={{ width: 13, height: 13, borderRadius: 7, background: accent, boxShadow: `0 0 12px ${accent}` }} />
          <div style={{ fontFamily: "BarlowC", fontSize: 30, letterSpacing: 2.5, color: accent, lineHeight: 1 }}>{title}</div>
        </div>
        <div style={{ position: "absolute", zIndex: 2, right: 22, top: 6, display: "flex", flexDirection: "column", alignItems: "flex-end", gap: 4 }}>
          <div style={{ fontFamily: "BarlowC", fontSize: 28, color: "#F4F4F5", lineHeight: 1, letterSpacing: 1.5 }}>{rightLabel}</div>
          <div style={{ width: 120, height: 5, borderRadius: 3, background: "#27272A", overflow: "hidden" }}>
            <div style={{ width: `${Math.round(progress * 100)}%`, height: "100%", background: accent }} />
          </div>
        </div>

        <svg viewBox={`0 0 ${LANE_W} ${LANE_H}`} width={LANE_W} height={LANE_H} style={{ position: "absolute", left: 0, top: 0, display: "block" }}>
          <defs>
            <linearGradient id={`sky_${id}`} x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="#0B0B10" />
              <stop offset="100%" stopColor="#15151B" />
            </linearGradient>
            <linearGradient id={`abyss_${id}`} x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="#0E0E13" />
              <stop offset="100%" stopColor="#000000" />
            </linearGradient>
            <radialGradient id={`doorGlow_${id}`} cx="50%" cy="50%" r="50%">
              <stop offset="0%" stopColor="#FFF4C2" stopOpacity="0.95" />
              <stop offset="35%" stopColor="#F5B841" stopOpacity="0.55" />
              <stop offset="100%" stopColor="#F5B841" stopOpacity="0" />
            </radialGradient>
            <filter id="rigGlow" x="-50%" y="-50%" width="200%" height="200%">
              <feGaussianBlur stdDeviation="3" result="b" />
              <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
            </filter>
            <filter id={`blur_${id}`}><feGaussianBlur stdDeviation="6" /></filter>
            <clipPath id={`clip_${id}`}><rect width={LANE_W} height={LANE_H} /></clipPath>
          </defs>
          <g clipPath={`url(#clip_${id})`}>
            <rect y={0} width={LANE_W} height={LANE_H} fill={`url(#sky_${id})`} />
            {/* distant ridges */}
            <path d={`M 0 170 Q 140 120 260 150 T 520 140 T 780 128 T 1012 150 L 1012 ${LANE_H} L 0 ${LANE_H} Z`} fill="#111116" />
            <path d={`M 0 188 Q 180 160 340 178 T 700 170 T 1012 176 L 1012 ${LANE_H} L 0 ${LANE_H} Z`} fill="#0D0D11" />
            {/* abyss */}
            <rect x={GAP_L} y={GROUND_Y} width={GAP_R - GAP_L} height={LANE_H - GROUND_Y} fill={`url(#abyss_${id})`} />
            {/* drifting dust in the gap */}
            {Array.from({ length: 10 }, (_, i) => {
              const px = GAP_L + 20 + ((i * 47 + t * 9 * (1 + (i % 3))) % (GAP_R - GAP_L - 40));
              const py = GROUND_Y + 14 + ((i * 13 + t * 6) % 52);
              return <circle key={i} cx={px} cy={py} r={1.4 + (i % 2)} fill="#52525B" opacity={0.5} />;
            })}
            {/* cliffs */}
            <path d={`M 0 ${GROUND_Y} L ${GAP_L} ${GROUND_Y} L ${GAP_L - 8} ${GROUND_Y + 22} L ${GAP_L - 2} ${GROUND_Y + 40} L ${GAP_L - 16} ${LANE_H} L 0 ${LANE_H} Z`} fill="#24242B" stroke="#52525B" strokeWidth={2} />
            <path d={`M ${GAP_R} ${GROUND_Y} L ${LANE_W} ${GROUND_Y} L ${LANE_W} ${LANE_H} L ${GAP_R + 14} ${LANE_H} L ${GAP_R + 4} ${GROUND_Y + 36} L ${GAP_R + 10} ${GROUND_Y + 18} Z`} fill="#24242B" stroke="#52525B" strokeWidth={2} />
            <line x1={0} y1={GROUND_Y} x2={GAP_L} y2={GROUND_Y} stroke="#A1A1AA" strokeWidth={3} />
            <line x1={GAP_R} y1={GROUND_Y} x2={LANE_W} y2={GROUND_Y} stroke="#A1A1AA" strokeWidth={3} />

            {/* bridge posts + rope guide */}
            <line x1={GAP_L - 6} y1={GROUND_Y} x2={GAP_L - 6} y2={GROUND_Y - 34} stroke="#8A5A2E" strokeWidth={5} strokeLinecap="round" />
            <line x1={GAP_R + 6} y1={GROUND_Y} x2={GAP_R + 6} y2={GROUND_Y - 34} stroke="#8A5A2E" strokeWidth={5} strokeLinecap="round" />
            {b.planks > 0 && (
              <path d={`M ${GAP_L - 6} ${GROUND_Y - 30} Q ${(GAP_L + ropeEndX) / 2} ${GROUND_Y - 14} ${ropeEndX} ${GROUND_Y - 24}`} stroke="#A1A1AA" strokeWidth={2} fill="none" opacity={0.7} />
            )}

            {/* plank pile */}
            {showPile && (
              <g>
                {[0, 1, 2, 3].map((i) => (
                  <Plank key={i} x={PILE_X - 46 + (i % 2) * 6} y={GROUND_Y - 12 - i * 11} />
                ))}
              </g>
            )}

            {/* laid planks */}
            {planks.map((i) => <Plank key={i} x={GAP_L + i * PLANK_W} y={GROUND_Y} />)}
            {b.layingPlank > 0 && b.layingPlank < 1 && (
              <Plank x={tipX - (1 - b.layingPlank) * 30} y={GROUND_Y - (1 - b.layingPlank) * 40} rot={(1 - b.layingPlank) * -20} />
            )}
            {b.layingPlank >= 1 && <Plank x={tipX} y={GROUND_Y} />}
            {b.fallingPlank >= 0 && (
              <Plank x={tipX + b.fallingPlank * 18} y={GROUND_Y + b.fallingPlank * b.fallingPlank * 120} rot={b.fallingPlank * 70} op={1 - Math.max(0, b.fallingPlank - 0.7) / 0.3} cracked />
            )}

            {/* golden door on the far side */}
            <g transform={`translate(${DOOR_X}, ${GROUND_Y})`}>
              {doorLit > 0.01 && <circle cx={0} cy={-52} r={90 + 20 * doorLit} fill={`url(#doorGlow_${id})`} opacity={doorLit} />}
              <rect x={-24} y={-100} width={48} height={100} rx={3} fill={doorLit > 0.01 ? `rgba(255,236,170,${0.85 * doorLit})` : "#0A0A0D"} stroke={doorLit > 0.01 ? "#F5B841" : "#52525B"} strokeWidth={4} />
              {doorLit > 0.01 && Array.from({ length: 7 }, (_, i) => {
                const a = -Math.PI / 2 + (i - 3) * 0.32;
                return <line key={i} x1={Math.cos(a) * 60} y1={-52 + Math.sin(a) * 60} x2={Math.cos(a) * (110 + 30 * doorLit)} y2={-52 + Math.sin(a) * (110 + 30 * doorLit)} stroke="#F5B841" strokeWidth={3} opacity={0.5 * doorLit} strokeLinecap="round" />;
              })}
            </g>

            {/* thought marks */}
            {thoughts > 0 && [0, 1, 2].map((i) => {
              const k = ((t * 0.6 + i / 3) % 1);
              return (
                <text key={i} x={b.x + 30 + i * 24} y={b.y - 126 - k * 24} fontFamily="Anton" fontSize={32 + i * 6} fill="#E4E4E7" opacity={thoughts * Math.min(1, (1 - k) * 1.6)}>?</text>
              );
            })}

            {/* the stick figure */}
            <StickRig x={b.x} y={b.y} pose={b.pose} phase={b.phase} facing={b.facing} opacity={b.opacity} />
          </g>
        </svg>

        {callout && callout.opacity > 0.01 && (
          <div
            style={{
              position: "absolute",
              zIndex: 3,
              left: 330,
              right: 110,
              top: HEAD_H + 16,
              textAlign: "center",
              fontFamily: "Anton",
              fontSize: 34,
              letterSpacing: 1.5,
              color: callout.color,
              opacity: callout.opacity,
              textShadow: "0 2px 10px rgba(0,0,0,0.9)",
              transform: `scale(${0.92 + 0.08 * callout.opacity})`,
            }}
          >
            {callout.text}
          </div>
        )}
      </div>
    </div>
  );
};
