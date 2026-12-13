import React from "react";
import { AbsoluteFill, Audio, Easing, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { LaneCard } from "./LaneCard";
import { StickPose } from "./StickmanIK";

export const MINDFRAME_FPS = 30;
export const MINDFRAME_DURATION_FRAMES = 42 * MINDFRAME_FPS; // 1260 frames (42s)

export const MindFrameSummit: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps; // 0..42.0s

  // =========================================================================
  // LANE 1: OBSESSION (Red)
  // Fast relentless climb -> ROPE SNAPS at 13.5s (38m) -> switches to bare-handed
  // grinding push with sparks & blood -> hits 100m at 31.0s -> lantern ignites ->
  // collapses bleeding on track!
  // =========================================================================
  let obsDist = 0;
  let obsPose: StickPose = "pulling";
  let obsRope: "intact" | "snapping" | "snapped" = "intact";
  let obsSnapProg = 0;
  let obsBlood = 0;
  let obsSparks = 0;
  let obsPhase = frame * 0.26;
  let obsSteam = 0;

  if (t < 13.5) {
    obsDist = interpolate(t, [0, 13.5], [0, 38], { easing: Easing.out(Easing.quad) });
    obsPose = "pulling";
    obsRope = "intact";
  } else if (t < 14.4) {
    // Rope snaps! Sudden recoil stall
    obsDist = 38;
    obsPose = "pulling";
    obsRope = "snapping";
    obsSnapProg = (t - 13.5) / 0.9;
    obsPhase = 13.5 * fps * 0.26;
  } else if (t < 31.0) {
    // Bare-handed push uphill — sparks flying, bleeding hands & knees!
    obsDist = interpolate(t, [14.4, 31.0], [38, 100], { easing: Easing.inOut(Easing.sin) });
    obsPose = "pushing_bare";
    obsRope = "snapped";
    obsBlood = interpolate(t, [14.4, 24.0], [0.25, 1.0], { extrapolateRight: "clamp" });
    obsSparks = 0.95;
    obsPhase = frame * 0.21;
  } else {
    // Arrived at 100m -> lantern ignites -> collapses bleeding!
    obsDist = 100;
    obsRope = "snapped";
    obsBlood = 1.0;
    obsSparks = 0;
    obsPose = t < 32.0 ? "pushing_bare" : "collapsed";
    obsPhase = frame * 0.14;
    obsSteam = t > 32.4 ? (Math.sin(t * 2.2) * 0.5 + 0.5) : 0;
  }
  const obsLantern = interpolate(t, [31.0, 32.2], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const obsCallout =
    t >= 13.5 && t <= 15.8
      ? {
          text: "THE ROPE SNAPPED.",
          color: "#EF4444",
          opacity: interpolate(t, [13.5, 13.8, 15.2, 15.8], [0, 1, 1, 0]),
        }
      : t >= 22.0 && t <= 24.4
      ? {
          text: "STILL PUSHING.",
          color: "#F87171",
          opacity: interpolate(t, [22.0, 22.4, 23.8, 24.4], [0, 1, 1, 0]),
        }
      : null;

  // =========================================================================
  // LANE 2: DISCIPLINE (Warm Amber-Orange)
  // Calm unbreakable pace -> brief 1.8s breath pause at 50m (18.5s-20.3s) ->
  // steady climb -> arrives calmly at 100m at 36.0s -> stands upright & exhales steam!
  // =========================================================================
  let disDist = 0;
  let disPose: StickPose = "pulling";
  let disPhase = frame * 0.19;
  let disSteam = 0;

  if (t < 18.5) {
    disDist = interpolate(t, [0, 18.5], [0, 50]);
    disPose = "pulling";
  } else if (t < 20.4) {
    disDist = 50;
    disPose = "resting";
    disPhase = frame * 0.16;
    disSteam = interpolate(t, [18.7, 19.5, 20.3], [0, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  } else if (t < 36.0) {
    disDist = interpolate(t, [20.4, 36.0], [50, 100]);
    disPose = "pulling";
  } else {
    disDist = 100;
    disPose = "standing_calm";
    disPhase = frame * 0.12;
    disSteam = t > 36.6 ? Math.max(0, Math.sin((t - 36.6) * 1.4)) : 0;
  }
  const disLantern = interpolate(t, [36.0, 37.2], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const disCallout =
    t >= 18.6 && t <= 20.4
      ? {
          text: "BREATHE. KEEP GOING.",
          color: "#F5B841",
          opacity: interpolate(t, [18.6, 19.0, 20.0, 20.4], [0, 0.9, 0.9, 0]),
        }
      : null;

  // =========================================================================
  // LANE 3: OVERTHINKING (Cool Silver-Gray)
  // Scribbles physics formulas at 0.0m -> nudges to 0.2m -> at 34.5s writes
  // "START MONDAY." in crimson red!
  // =========================================================================
  const ovDist = interpolate(t, [0, 16, 26, 42], [0.0, 0.1, 0.2, 0.2], { extrapolateRight: "clamp" });
  const ovBoard: "formulas" | "monday" = t < 34.5 ? "formulas" : "monday";
  const ovPose: StickPose = t < 34.5 ? "writing" : "standing_calm";

  // =========================================================================
  // LANE 4: MOTIVATION (Muted Slate)
  // Fastest explosive start (0 -> 24m in 7.2s, leading everyone!) -> slows,
  // quits at 9.5s -> fades into darkness while lane dims!
  // =========================================================================
  let motDist = 0;
  let motPose: StickPose = "pulling";
  let motOpacity = 1;
  let motDim = 1;
  let motPhase = frame * 0.36;

  if (t < 7.2) {
    motDist = interpolate(t, [0, 7.2], [0, 24], { easing: Easing.out(Easing.cubic) });
    motPose = "pulling";
  } else if (t < 9.8) {
    motDist = 24;
    motPose = "quitting";
    motOpacity = interpolate(t, [8.2, 9.8], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
    motDim = interpolate(t, [8.2, 10.6], [1, 0.36], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  } else {
    motDist = 24;
    motPose = "quitting";
    motOpacity = 0;
    motDim = 0.36;
  }

  // Subtle screen impact shake right when the rope snaps (13.5s)
  const snapShake =
    t >= 13.5 && t <= 14.0
      ? Math.sin(t * 75) * 7 * (1 - (t - 13.5) / 0.5)
      : 0;

  // Final moral callout below the 4th card in the last 4.5s
  const outroOpacity = interpolate(t, [37.2, 38.4], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill
      style={{
        backgroundColor: "#050507",
        transform: `translateX(${snapShake}px)`,
      }}
    >
      {/* Mastered Dark Slowed-Phonk + Frame-Synced Foley SFX */}
      <Audio src={staticFile("audio/mindframe_phonk_master.m4a")} />

      {/* Subtle Ambient Top Radial Glow */}
      <div
        style={{
          position: "absolute",
          inset: 0,
          background:
            "radial-gradient(ellipse at 50% 6%, rgba(245, 184, 65, 0.08) 0%, transparent 42%)",
          pointerEvents: "none",
        }}
      />

      {/* Persistent Bold Condensed Header (Exact MindFrame Typography) */}
      <div
        style={{
          position: "absolute",
          top: 118,
          left: 0,
          right: 0,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          gap: 10,
        }}
      >
        <div
          style={{
            fontFamily: "Impact, 'Arial Narrow', 'Segoe UI', sans-serif",
            fontSize: 66,
            fontWeight: 900,
            letterSpacing: 3,
            textTransform: "uppercase",
            lineHeight: 1,
            display: "flex",
            gap: 16,
          }}
        >
          <span style={{ color: "#FFFFFF" }}>WHO REACHES THE</span>
          <span
            style={{
              color: "#F5B841",
              textShadow: "0 0 26px rgba(245, 184, 65, 0.58)",
            }}
          >
            TOP?
          </span>
        </div>
        <div
          style={{
            fontFamily: "'Segoe UI', Arial, sans-serif",
            fontSize: 19,
            fontWeight: 600,
            letterSpacing: 5.5,
            color: "#52525B",
            textTransform: "uppercase",
          }}
        >
          SAME STONE • SAME 100 METERS
        </div>
      </div>

      {/* 4 Stacked Simulation Lanes */}
      <div
        style={{
          position: "absolute",
          top: 248,
          left: 34,
          right: 34,
          display: "flex",
          flexDirection: "column",
          gap: 16,
        }}
      >
        <LaneCard
          title="OBSESSION"
          accentColor="#E03C3C"
          distance={obsDist}
          frame={frame}
          stickPose={obsPose}
          stickPhase={obsPhase}
          ropeState={obsRope}
          snapProgress={obsSnapProg}
          bloodLevel={obsBlood}
          sparksIntensity={obsSparks}
          steamPuff={obsSteam}
          lanternLit={obsLantern}
          flashCallout={obsCallout}
        />

        <LaneCard
          title="DISCIPLINE"
          accentColor="#F59E0B"
          distance={disDist}
          frame={frame}
          stickPose={disPose}
          stickPhase={disPhase}
          ropeState={disPose === "pulling" ? "intact" : "none"}
          steamPuff={disSteam}
          lanternLit={disLantern}
          flashCallout={disCallout}
        />

        <LaneCard
          title="OVERTHINKING"
          accentColor="#9CA3AF"
          distance={ovDist}
          showDecimal
          frame={frame}
          stickPose={ovPose}
          stickPhase={frame * 0.25}
          ropeState="none"
          whiteboardMode={ovBoard}
          laneDim={t > 35.5 ? 0.78 : 0.92}
        />

        <LaneCard
          title="MOTIVATION"
          accentColor="#71717A"
          distance={motDist}
          frame={frame}
          stickPose={motPose}
          stickPhase={motPhase}
          stickOpacity={motOpacity}
          ropeState={motPose === "pulling" ? "intact" : "none"}
          laneDim={motDim}
        />
      </div>

      {/* Final Emotional Punchline (Instagram/Shorts Safe Zone) */}
      {outroOpacity > 0.01 && (
        <div
          style={{
            position: "absolute",
            bottom: 192,
            left: 50,
            right: 50,
            textAlign: "center",
            opacity: outroOpacity,
          }}
        >
          <div
            style={{
              fontFamily: "Impact, 'Arial Narrow', 'Segoe UI', sans-serif",
              fontSize: 38,
              fontWeight: 900,
              letterSpacing: 2.4,
              textTransform: "uppercase",
              color: "#E4E4E7",
              textShadow: "0 4px 16px rgba(0,0,0,0.85)",
            }}
          >
            THE LIGHT ONLY TURNS ON FOR{" "}
            <span
              style={{
                color: "#F5B841",
                textShadow: "0 0 22px rgba(245, 184, 65, 0.7)",
              }}
            >
              THOSE WHO ARRIVE.
            </span>
          </div>
        </div>
      )}
    </AbsoluteFill>
  );
};
