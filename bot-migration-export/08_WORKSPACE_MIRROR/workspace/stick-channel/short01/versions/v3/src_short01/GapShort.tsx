import React from "react";
import { AbsoluteFill, Audio, interpolate, staticFile, useCurrentFrame } from "remotion";
import { GapLane, Callout } from "./GapLane";
import { CHANNEL_HANDLE, HOOK_A, HOOK_B } from "./config";
import { useFonts } from "./useFonts";
import {
  CAPTIONS, CRACK_T, DISC_ARRIVE, FINAL_Q, FPS, MOT_FADE, SC_FALL, SC_IMPACT,
  discDay, discipline, motivation, overthinking, shortcut,
} from "./sim";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

const callout = (t: number, s: number, e: number, text: string, color: string): Callout | null =>
  t >= s && t <= e ? { text, color, opacity: interpolate(t, [s, s + 0.2, e - 0.3, e], [0, 1, 1, 0], clamp) } : null;

const Caption: React.FC<{ t: number }> = ({ t }) => {
  const c = CAPTIONS.find((x) => t >= x.s && t < x.e);
  if (!c) return null;
  const local = t - c.s;
  const pop = interpolate(local, [0, 0.12, 0.22], [0.82, 1.08, 1], clamp);
  const words = c.text.split(" ");
  return (
    <div style={{ position: "absolute", top: 1428, left: 90, right: 150, height: 148, display: "flex", alignItems: "center", justifyContent: "center" }}>
      <div
        style={{
          fontFamily: "Anton",
          fontSize: c.text.length > 20 ? 66 : 88,
          lineHeight: 1.08,
          letterSpacing: 1.5,
          textAlign: "center",
          color: "#FFFFFF",
          transform: `scale(${pop})`,
          WebkitTextStroke: "3px #000",
          paintOrder: "stroke fill",
          textShadow: "0 6px 0 #000, 0 0 26px rgba(0,0,0,0.9)",
        }}
      >
        {words.map((w, i) => (
          <span key={i} style={{ color: c.gold?.includes(w) ? "#F5B841" : "#FFFFFF" }}>
            {w}
            {i < words.length - 1 ? " " : ""}
          </span>
        ))}
      </div>
    </div>
  );
};

export const GapShort: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame();
  const t = frame / FPS;

  const mot = motivation(t);
  const sc = shortcut(t);
  const ov = overthinking(t);
  const dis = discipline(t);

  const motDim = interpolate(t, [MOT_FADE[0], MOT_FADE[1] + 0.4], [1, 0.36], clamp);
  const scDim = interpolate(t, [SC_IMPACT + 0.3, SC_IMPACT + 1.8], [1, 0.36], clamp);
  const ovDim = interpolate(t, [36.4, 37.6], [1, 0.4], clamp);
  const doorLit = interpolate(t, [DISC_ARRIVE - 0.1, DISC_ARRIVE + 0.9], [0, 1], clamp);

  // impact shakes: shortcut hits the bottom, discipline's plank cracks
  const shake = (t0: number, amp: number) => (t >= t0 && t <= t0 + 0.45 ? Math.sin((t - t0) * 80) * amp * (1 - (t - t0) / 0.45) : 0);
  const sx = shake(SC_IMPACT, 9) + shake(CRACK_T, 5) + shake(FINAL_Q[0], 4);

  const showQ = t >= FINAL_Q[0] && t < FINAL_Q[1];
  const hookPulse = 1 + 0.025 * Math.max(0, Math.sin(t * Math.PI * 2 * (100 / 60) / 2)) * (t < 2 ? 1 : 0.4);

  const flash = interpolate(t, [DISC_ARRIVE, DISC_ARRIVE + 0.12, DISC_ARRIVE + 0.6], [0, 0.2, 0], clamp);

  return (
    <AbsoluteFill style={{ backgroundColor: "#050507", transform: `translateX(${sx}px)` }}>
      <Audio src={staticFile("audio/short01_master.wav")} />
      <div style={{ position: "absolute", inset: 0, background: "radial-gradient(ellipse at 50% 4%, rgba(245,184,65,0.10) 0%, transparent 40%)" }} />

      {/* HOOK HEADER — fully visible on frame 0 */}
      <div style={{ position: "absolute", top: 78, left: 0, right: 0, display: "flex", flexDirection: "column", alignItems: "center", gap: 6 }}>
        <div style={{ fontFamily: "Anton", fontSize: 96, letterSpacing: 2, lineHeight: 1, display: "flex", gap: 22, transform: `scale(${hookPulse})` }}>
          {showQ ? (
            <>
              <span style={{ color: "#FFFFFF" }}>WHICH ONE ARE</span>
              <span style={{ color: "#F5B841", textShadow: "0 0 30px rgba(245,184,65,0.6)" }}>YOU?</span>
            </>
          ) : (
            <>
              <span style={{ color: "#FFFFFF" }}>{HOOK_A}</span>
              <span style={{ color: "#F5B841", textShadow: "0 0 30px rgba(245,184,65,0.6)" }}>{HOOK_B}</span>
            </>
          )}
        </div>
        <div style={{ fontFamily: "BarlowC", fontSize: 26, letterSpacing: 6, color: "#71717A" }}>SAME GAP • SAME PLANKS • 30 DAYS</div>
      </div>

      <div style={{ position: "absolute", top: 228, left: 34, display: "flex", flexDirection: "column", gap: 12 }}>
        <GapLane id="mot" title="MOTIVATION" accent="#94A3B8" b={mot} t={t} dim={motDim}
          rightLabel={`${mot.planks + (mot.layingPlank >= 1 ? 1 : 0)}/10`} progress={(mot.planks + (mot.layingPlank >= 1 ? 1 : 0)) / 10}
          callout={callout(t, 5.9, 8.2, "TOO FAR...", "#CBD5E1") ?? callout(t, 0.4, 2.6, "LET'S GOOO!", "#CBD5E1")} />
        <GapLane id="sc" title="SHORTCUT" accent="#E03C3C" b={sc} t={t} dim={scDim} showPile={false}
          rightLabel="0/10" progress={0}
          callout={callout(t, 3.0, 5.6, "WHO NEEDS A BRIDGE?", "#F87171") ?? callout(t, 12.0, SC_FALL, "WATCH THIS!", "#F87171")} />
        <GapLane id="ov" title="OVERTHINKING" accent="#A1A1AA" b={ov} t={t} dim={ovDim} thoughts={t < 36.4 ? 1 : 0.3}
          rightLabel="0/10" progress={0}
          callout={callout(t, 9.8, 12.3, "WHAT IF IT BREAKS?", "#E4E4E7") ?? callout(t, 18.4, 21.0, "WHAT IF I FALL?", "#E4E4E7") ?? callout(t, 33.4, 36.6, "MAYBE TOMORROW.", "#E4E4E7")} />
        <GapLane id="dis" title="DISCIPLINE" accent="#F59E0B" b={dis} t={t} doorLit={doorLit}
          rightLabel={`DAY ${discDay(t)}`} progress={(dis.planks + (dis.layingPlank >= 1 ? 1 : 0)) / 10} />
      </div>

      <Caption t={t} />

      {CHANNEL_HANDLE && (
        <div style={{ position: "absolute", top: 1590, left: 0, right: 0, textAlign: "center", fontFamily: "BarlowC", fontSize: 22, letterSpacing: 3, color: "rgba(255,255,255,0.28)" }}>{CHANNEL_HANDLE}</div>
      )}
      <div style={{ position: "absolute", inset: 0, background: "#FFE9A8", opacity: flash, pointerEvents: "none" }} />
    </AbsoluteFill>
  );
};
