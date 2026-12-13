import React from "react";
import { interpolate } from "remotion";
import { StickmanIK, StickPose } from "./StickmanIK";

export interface LaneProps {
  title: string;
  accentColor: string;
  distance: number; // 0 to 100 meters
  showDecimal?: boolean;
  frame: number;
  stickPose: StickPose;
  stickPhase: number;
  stickOpacity?: number;
  laneDim?: number;        // 1 = full brightness, 0.35 = dimmed after quitting
  ropeState: "intact" | "snapping" | "snapped" | "none";
  snapProgress?: number;   // 0..1 right after snap
  bloodLevel?: number;     // 0..1
  sparksIntensity?: number;// 0..1
  steamPuff?: number;      // 0..1
  lanternLit?: number;     // 0..1 smooth golden bloom ignition on reaching 100m
  whiteboardMode?: "off" | "formulas" | "erasing" | "monday";
  flashCallout?: { text: string; color: string; opacity: number } | null;
}

const CARD_W = 1012;
const CARD_H = 330;
const GROUND_Y = 278;

export const LaneCard: React.FC<LaneProps> = ({
  title,
  accentColor,
  distance,
  showDecimal = false,
  frame,
  stickPose,
  stickPhase,
  stickOpacity = 1,
  laneDim = 1,
  ropeState,
  snapProgress = 0,
  bloodLevel = 0,
  sparksIntensity = 0,
  steamPuff = 0,
  lanternLit = 0,
  whiteboardMode = "off",
  flashCallout = null,
}) => {
  // Camera follows the runner smoothly along 0..100m, stopping cleanly so the monolith AND 100m hanging lantern frame beautifully inside the card!
  const pxPerMeter = 28;
  const worldX = distance * pxPerMeter;
  const maxCamX = 100 * pxPerMeter - 610; // At 100m: monolith at ~700, hanging lantern post prominently at ~905!
  const camX = Math.max(0, Math.min(maxCamX, worldX - 360));

  // Screen positions
  const runnerBaseX = 220 + (worldX - camX);
  const isPulling = ropeState === "intact" || ropeState === "snapping";
  // When pulling with rope, monolith trails behind the stickman; when bare-pushing, stickman pushes from behind!
  const blockX =
    whiteboardMode !== "off"
      ? 610
      : isPulling
      ? runnerBaseX - 118
      : stickPose === "collapsed"
      ? Math.min(725, runnerBaseX + 95)
      : stickPose === "standing_calm"
      ? Math.min(725, runnerBaseX + 86)
      : Math.min(725, runnerBaseX + 78);

  const stickX =
    whiteboardMode !== "off"
      ? 268
      : stickPose === "collapsed"
      ? blockX - 132
      : stickPose === "standing_calm"
      ? blockX - 114
      : isPulling
      ? runnerBaseX
      : blockX - 94;

  const lanternScreenX = 220 + (100 * pxPerMeter - camX) + 88;
  const distText = showDecimal ? distance.toFixed(1) : Math.round(distance).toString();
  const progressPct = Math.max(0, Math.min(100, distance));

  // Deterministic spark particles spraying from under grinding monolith
  const sparks =
    sparksIntensity > 0.05
      ? Array.from({ length: 18 }, (_, i) => {
          const life = ((frame * 0.16 + i * 0.19) % 1);
          const vx = -28 - (i % 6) * 30;
          const vy = -22 - ((i * 7) % 5) * 18;
          const sx = blockX - 42 + vx * life;
          const sy = GROUND_Y - 4 + vy * life + 48 * life * life;
          const op = (1 - life) * sparksIntensity;
          return { sx, sy, op, r: 2.6 + (i % 3) * 1.4, isRed: i % 4 === 0 };
        })
      : [];

  // Deterministic crimson blood stains left behind on the track for Obsession
  const bloodMarks =
    bloodLevel > 0.1
      ? Array.from({ length: 12 }, (_, i) => {
          const markMeter = 39 + i * 5.2;
          if (markMeter > distance) return null;
          const mx = 220 + (markMeter * pxPerMeter - camX);
          if (mx < -20 || mx > CARD_W + 20) return null;
          return { mx, w: 10 + (i % 4) * 6 };
        }).filter(Boolean) as { mx: number; w: number }[]
      : [];

  return (
    <div
      style={{
        width: CARD_W,
        height: CARD_H,
        borderRadius: 14,
        border: `1.5px solid ${lanternLit > 0.2 ? "rgba(245, 184, 65, 0.55)" : "#2A2A30"}`,
        background: "#0A0A0D",
        overflow: "hidden",
        position: "relative",
        boxShadow:
          lanternLit > 0.2
            ? `0 0 ${26 * lanternLit}px rgba(245, 184, 65, ${0.22 * lanternLit})`
            : "0 6px 22px rgba(0,0,0,0.65)",
      }}
    >
      <svg
        viewBox={`0 0 ${CARD_W} ${CARD_H}`}
        width={CARD_W}
        height={CARD_H}
        style={{ display: "block", opacity: laneDim }}
      >
        <defs>
          <linearGradient id={`bg_${title}`} x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#09090C" />
            <stop offset="68%" stopColor="#121216" />
            <stop offset="100%" stopColor="#070709" />
          </linearGradient>
          <radialGradient id={`lanternBloom_${title}`} cx="50%" cy="50%" r="50%">
            <stop offset="0%" stopColor="#FFF7CC" stopOpacity="0.95" />
            <stop offset="28%" stopColor="#F5B841" stopOpacity="0.58" />
            <stop offset="65%" stopColor="#D97706" stopOpacity="0.18" />
            <stop offset="100%" stopColor="#D97706" stopOpacity="0" />
          </radialGradient>
          <radialGradient id={`oreGlow_${title}`} cx="50%" cy="45%" r="55%">
            <stop offset="0%" stopColor="#FFE082" stopOpacity="0.7" />
            <stop offset="55%" stopColor="#F59E0B" stopOpacity="0.22" />
            <stop offset="100%" stopColor="#F59E0B" stopOpacity="0" />
          </radialGradient>
          <filter id="stickGlow" x="-40%" y="-40%" width="180%" height="180%">
            <feGaussianBlur stdDeviation="3.2" result="blur" />
            <feMerge>
              <feMergeNode in="blur" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>
          <filter id="softBlur" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur stdDeviation="5" />
          </filter>
        </defs>

        {/* Charcoal Cave / Mountain Backdrop */}
        <rect width={CARD_W} height={CARD_H} fill={`url(#bg_${title})`} />

        {/* Parallax Dark Mountain / Cave Ridges */}
        <path
          d={`M ${-(camX * 0.18) % 520} 278 Q ${140 - (camX * 0.18) % 520} 150 ${310 - (camX * 0.18) % 520} 225 T ${690 - (camX * 0.18) % 520} 180 T ${1150 - (camX * 0.18) % 520} 230 T ${1560 - (camX * 0.18) % 520} 195 L 1600 330 L -100 330 Z`}
          fill="#14141A"
          opacity={0.75}
        />

        {/* Subtle Dark Cave Ceiling Stalactite Vignette */}
        <rect x={0} y={0} width={CARD_W} height={74} fill="rgba(0,0,0,0.45)" />

        {/* Ground Track & Double Steel Rail */}
        <rect x={0} y={GROUND_Y} width={CARD_W} height={CARD_H - GROUND_Y} fill="#08080A" />
        <line x1={0} y1={GROUND_Y} x2={CARD_W} y2={GROUND_Y} stroke="#52525B" strokeWidth={2.5} />
        <line x1={0} y1={GROUND_Y + 8} x2={CARD_W} y2={GROUND_Y + 8} stroke="#27272A" strokeWidth={2} />

        {/* Scrolling Railroad Ties & Mileposts (10m..100m) */}
        {Array.from({ length: 11 }, (_, idx) => {
          const m = idx * 10;
          const mx = 220 + (m * pxPerMeter - camX);
          if (mx < -50 || mx > CARD_W + 50) return null;
          return (
            <g key={m} transform={`translate(${mx}, ${GROUND_Y})`}>
              <line x1={0} y1={0} x2={0} y2={-18} stroke="#3F3F46" strokeWidth={2} />
              <rect x={-18} y={-34} width={36} height={16} rx={3} fill="#18181B" stroke="#3F3F46" strokeWidth={1.2} />
              <text
                x={0}
                y={-22}
                textAnchor="middle"
                fontFamily="Segoe UI, Arial, sans-serif"
                fontSize={10}
                fontWeight={700}
                fill="#71717A"
              >
                {m}m
              </text>
            </g>
          );
        })}

        {/* Crimson Blood Trail Left on the Track */}
        {bloodMarks.map((bm, i) => (
          <ellipse key={i} cx={bm.mx} cy={GROUND_Y + 1} rx={bm.w} ry={2.8} fill="#B91C1C" opacity={0.85} />
        ))}

        {/* Golden Summit Lantern Post at 100m! */}
        {lanternScreenX < CARD_W + 160 && (
          <g transform={`translate(${lanternScreenX}, ${GROUND_Y})`}>
            {/* Huge Radial Golden Floodlight when Lit! */}
            {lanternLit > 0.02 && (
              <ellipse
                cx={-22}
                cy={-95}
                rx={290 * (0.65 + 0.35 * lanternLit)}
                ry={220 * (0.65 + 0.35 * lanternLit)}
                fill={`url(#lanternBloom_${title})`}
                opacity={lanternLit}
              />
            )}
            {/* Lamp Post */}
            <line x1={12} y1={0} x2={12} y2={-196} stroke={lanternLit > 0.2 ? "#FDE68A" : "#52525B"} strokeWidth={4} />
            <line x1={12} y1={-194} x2={-38} y2={-194} stroke={lanternLit > 0.2 ? "#FDE68A" : "#52525B"} strokeWidth={3.5} />
            {/* 100m Finish Sign */}
            <rect
              x={-16}
              y={-96}
              width={56}
              height={22}
              rx={4}
              fill={lanternLit > 0.2 ? "#292014" : "#18181B"}
              stroke={lanternLit > 0.2 ? "#F5B841" : "#3F3F46"}
              strokeWidth={1.5}
            />
            <text
              x={12}
              y={-81}
              textAnchor="middle"
              fontFamily="Segoe UI, Arial, sans-serif"
              fontSize={12}
              fontWeight={800}
              fill={lanternLit > 0.2 ? "#FDE68A" : "#71717A"}
            >
              100 m
            </text>
            {/* Hanging Lantern Housing */}
            <line x1={-26} y1={-194} x2={-26} y2={-174} stroke="#71717A" strokeWidth={2.5} />
            <rect
              x={-44}
              y={-174}
              width={36}
              height={54}
              rx={6}
              fill={lanternLit > 0.15 ? "#FEF08A" : "#18181B"}
              stroke={lanternLit > 0.15 ? "#F5B841" : "#52525B"}
              strokeWidth={3}
              filter={lanternLit > 0.15 ? "url(#stickGlow)" : undefined}
            />
          </g>
        )}

        {/* Overthinking's Floating Whiteboard */}
        {whiteboardMode !== "off" && (
          <g transform="translate(302, 118)">
            {/* Stand legs */}
            <line x1={38} y1={108} x2={28} y2={160} stroke="#52525B" strokeWidth={4} />
            <line x1={154} y1={108} x2={164} y2={160} stroke="#52525B" strokeWidth={4} />
            {/* Board surface */}
            <rect
              x={0}
              y={0}
              width={194}
              height={112}
              rx={6}
              fill="#D4D4D8"
              stroke="#71717A"
              strokeWidth={3.5}
              filter={whiteboardMode === "formulas" ? "url(#stickGlow)" : undefined}
            />
            {whiteboardMode === "formulas" && (
              <g fontFamily="Consolas, monospace" fontWeight={700} fill="#18181B">
                <text x={14} y={28} fontSize={16}>F = m·g·sin(θ)</text>
                <text x={14} y={54} fontSize={15} fill="#3F3F46">μ = 0.42 ???</text>
                <text x={14} y={80} fontSize={14} fill="#B91C1C">IF ROPE BREAKS?</text>
                <path
                  d={`M 14 96 Q 48 86 82 96 T 156 ${94 + Math.sin(frame * 0.4) * 3}`}
                  fill="none"
                  stroke="#27272A"
                  strokeWidth={2.5}
                />
                {/* Floating "?" marks above whiteboard */}
                <text x={208} y={16 - (frame % 26) * 0.6} fontSize={26} fill="#9CA3AF" opacity={0.8}>?</text>
                <text x={232} y={44 - ((frame + 12) % 26) * 0.6} fontSize={20} fill="#71717A" opacity={0.65}>?</text>
              </g>
            )}
            {whiteboardMode === "monday" && (
              <g fontFamily="Impact, 'Arial Narrow', 'Segoe UI', sans-serif" textAnchor="middle">
                <text x={97} y={48} fontSize={32} fontWeight={900} fill="#18181B" letterSpacing={1.5}>
                  START
                </text>
                <text x={97} y={88} fontSize={34} fontWeight={900} fill="#DC2626" letterSpacing={1.5}>
                  MONDAY.
                </text>
              </g>
            )}
          </g>
        )}

        {/* Heavy Gold-Veined Stone Monolith / Cart */}
        <g transform={`translate(${blockX}, ${GROUND_Y})`}>
          {/* Warm ambient gold aura around the glowing ore veins */}
          <ellipse cx={0} cy={-56} rx={96} ry={66} fill={`url(#oreGlow_${title})`} opacity={0.85} />
          {/* Chiseled Dark Stone Block */}
          <polygon
            points="-58,0 -50,-92 -12,-106 38,-96 58,-42 54,0"
            fill="#1C1C22"
            stroke="#52525B"
            strokeWidth={3.2}
            strokeLinejoin="round"
          />
          {/* Inner facet shadow */}
          <polygon points="-12,-106 38,-96 58,-42 18,-36" fill="#272730" opacity={0.8} />
          {/* Glowing Golden Ore Veins / Crown Crystals Embedded in Top */}
          <g filter="url(#stickGlow)">
            <polygon points="-28,-88 -8,-112 12,-94" fill="#F5B841" stroke="#FEF08A" strokeWidth={1.8} />
            <polygon points="4,-96 24,-116 36,-88" fill="#FBBF24" stroke="#FEF9C3" strokeWidth={1.8} />
            <path d="M -24 -68 L -4 -52 L 16 -64 L 30 -36" fill="none" stroke="#F5B841" strokeWidth={3.8} strokeLinecap="round" />
            <path d="M -34 -34 L -12 -24 L 8 -34" fill="none" stroke="#D97706" strokeWidth={3} strokeLinecap="round" />
          </g>
        </g>

        {/* Rope between Stickman and Monolith */}
        {ropeState === "intact" && (
          <line
            x1={blockX + 42}
            y1={GROUND_Y - 56}
            x2={stickX + 8}
            y2={GROUND_Y - 96}
            stroke="#D4D4D8"
            strokeWidth={3.5}
            strokeLinecap="round"
          />
        )}
        {ropeState === "snapping" && (
          <g>
            {/* Snapping Whipped Rope Halves + Red Impact Spark! */}
            <path
              d={`M ${blockX + 42} ${GROUND_Y - 56} Q ${blockX + 68} ${GROUND_Y - 72 - snapProgress * 22} ${blockX + 82} ${GROUND_Y - 40 + snapProgress * 28}`}
              fill="none"
              stroke="#EF4444"
              strokeWidth={3.8}
              strokeLinecap="round"
            />
            <path
              d={`M ${stickX + 6} ${GROUND_Y - 96} Q ${stickX - 18} ${GROUND_Y - 110} ${stickX - 30} ${GROUND_Y - 80 + snapProgress * 24}`}
              fill="none"
              stroke="#F87171"
              strokeWidth={3.5}
              strokeLinecap="round"
            />
            {snapProgress < 0.7 && (
              <g transform={`translate(${(blockX + stickX) * 0.5 + 18}, ${GROUND_Y - 78})`} opacity={1 - snapProgress}>
                <circle cx={0} cy={0} r={14 + snapProgress * 18} fill="#EF4444" opacity={0.55} filter="url(#softBlur)" />
                <line x1={-22} y1={-12} x2={22} y2={12} stroke="#FEF08A" strokeWidth={3} />
                <line x1={-16} y1={18} x2={18} y2={-18} stroke="#F87171" strokeWidth={3} />
              </g>
            )}
          </g>
        )}

        {/* Articulated Glowing White Stickman */}
        <StickmanIK
          x={stickX}
          groundY={GROUND_Y}
          pose={stickPose}
          phase={stickPhase}
          opacity={stickOpacity}
          bloodLevel={bloodLevel}
          steamPuff={steamPuff}
        />

        {/* Grinding Sparks & Crimson Blood Droplets */}
        {sparks.map((sp, i) => (
          <circle
            key={i}
            cx={sp.sx}
            cy={sp.sy}
            r={sp.r}
            fill={sp.isRed ? "#EF4444" : "#FDE047"}
            opacity={sp.op}
            filter="url(#stickGlow)"
          />
        ))}

        {/* Micro Diegetic Callout Text inside Lane (e.g., "ROPE SNAPPED.", "NOT DONE.") */}
        {flashCallout && flashCallout.opacity > 0.02 && (
          <text
            x={CARD_W * 0.5}
            y={82}
            textAnchor="middle"
            fontFamily="Impact, 'Arial Narrow', 'Segoe UI', sans-serif"
            fontSize={34}
            fontWeight={900}
            letterSpacing={3}
            fill={flashCallout.color}
            opacity={flashCallout.opacity}
            filter="url(#stickGlow)"
          >
            {flashCallout.text}
          </text>
        )}
      </svg>

      {/* Crisp Top-Left Lane Status Badge */}
      <div
        style={{
          position: "absolute",
          top: 16,
          left: 22,
          display: "flex",
          alignItems: "center",
          gap: 10,
          opacity: Math.max(0.55, laneDim),
        }}
      >
        <div
          style={{
            width: 11,
            height: 11,
            borderRadius: "50%",
            backgroundColor: accentColor,
            boxShadow: `0 0 10px ${accentColor}`,
          }}
        />
        <span
          style={{
            fontFamily: "'Segoe UI', 'Arial Narrow', sans-serif",
            fontSize: 22,
            fontWeight: 800,
            letterSpacing: 2.5,
            color: accentColor,
            textTransform: "uppercase",
          }}
        >
          {title}
        </span>
      </div>

      {/* Crisp Top-Right Live Distance Counter & Mini Progress Bar */}
      <div
        style={{
          position: "absolute",
          top: 12,
          right: 22,
          display: "flex",
          flexDirection: "column",
          alignItems: "flex-end",
          gap: 6,
          opacity: Math.max(0.55, laneDim),
        }}
      >
        <div style={{ display: "flex", alignItems: "baseline", gap: 6 }}>
          <span
            style={{
              fontFamily: "'Segoe UI', Arial, sans-serif",
              fontSize: 34,
              fontWeight: 800,
              fontVariantNumeric: "tabular-nums",
              color: lanternLit > 0.2 ? "#F5B841" : "#F4F4F5",
              textShadow: lanternLit > 0.2 ? "0 0 16px rgba(245,184,65,0.65)" : "none",
              lineHeight: 1,
            }}
          >
            {distText}
          </span>
          <span
            style={{
              fontFamily: "'Segoe UI', Arial, sans-serif",
              fontSize: 17,
              fontWeight: 700,
              color: "#71717A",
            }}
          >
            m
          </span>
        </div>
        <div
          style={{
            width: 158,
            height: 3.5,
            borderRadius: 99,
            backgroundColor: "#27272A",
            overflow: "hidden",
          }}
        >
          <div
            style={{
              width: `${progressPct}%`,
              height: "100%",
              backgroundColor: lanternLit > 0.2 ? "#F5B841" : accentColor,
              boxShadow: `0 0 8px ${lanternLit > 0.2 ? "#F5B841" : accentColor}`,
            }}
          />
        </div>
      </div>
    </div>
  );
};
