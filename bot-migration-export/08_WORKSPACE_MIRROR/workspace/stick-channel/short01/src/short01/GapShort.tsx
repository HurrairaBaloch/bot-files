import React from "react";
import { AbsoluteFill, Audio, Easing, interpolate, staticFile, useCurrentFrame } from "remotion";
import { GapLane, Callout } from "./GapLane";
import { CHANNEL_HANDLE, CTA_TEXT, HOOK_A, HOOK_B, SUBTITLE } from "./config";
import { useFonts } from "./useFonts";
import {
  CAPTIONS, CRACK_T, CTA, DISC_ARRIVE, DURATION_S, FPS, LANE_STEP, LOOK_ON, LOOP_XFADE, MOT_SIT, SC_FALL, SC_IMPACT, SC_CLIMB, VIEW_CY,
  camera, discDay, discPlanks, discipline, motPlanks, motivation, overthinking, shortcut,
} from "./sim";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

const callout = (t: number, s: number, e: number, text: string, color: string): Callout | null =>
  t >= s && t <= e ? { text, color, opacity: interpolate(t, [s, s + 0.15, e - 0.25, e], [0, 1, 1, 0], clamp) } : null;

const CAP_TOP = 1350; // caption band 1350-1510: clear of the bottom ~400 px Shorts overlay

const Caption: React.FC<{ t: number; compact?: boolean }> = ({ t, compact }) => {
  const c = CAPTIONS.find((x) => t >= x.s && t < x.e);
  if (!c) return null;
  const local = t - c.s;
  const pop = interpolate(local, [0, 0.12, 0.22], [0.82, 1.08, 1], clamp);
  const words = c.text.split(" ");
  return (
    <div style={{ position: "absolute", top: CAP_TOP, left: 80, right: 150, height: compact ? 96 : 160, display: "flex", alignItems: "center", justifyContent: "center" }}>
      <div style={{ fontFamily: "Anton", fontSize: c.text.length > 22 ? 64 : 84, lineHeight: 1.08, letterSpacing: 1.5, textAlign: "center", color: "#FFFFFF", transform: `scale(${pop})`, WebkitTextStroke: "3px #000", paintOrder: "stroke fill", textShadow: "0 6px 0 #000, 0 0 26px rgba(0,0,0,0.9)" }}>
        {words.map((w, i) => (
          <span key={i} style={{ color: c.gold?.includes(w) ? "#F5B841" : "#FFFFFF" }}>{w}{i < words.length - 1 ? " " : ""}</span>
        ))}
      </div>
    </div>
  );
};

// Fixed scoreboard under the headline (never under the right-side Shorts buttons: x <= 880)
const Hud: React.FC<{ t: number }> = ({ t }) => {
  const items = [
    { k: "M", c: "#94A3B8", v: `${motPlanks(t)}/10` },
    { k: "S", c: "#E03C3C", v: "0/10" },
    { k: "O", c: "#A1A1AA", v: "0/10" },
    { k: "D", c: "#F59E0B", v: `DAY ${discDay(t)} · ${discPlanks(t)}/10` },
  ];
  return (
    <div style={{ position: "absolute", top: 214, left: 60, width: 820, display: "flex", gap: 12, justifyContent: "center" }}>
      {items.map((it) => (
        <div key={it.k} style={{ display: "flex", alignItems: "center", gap: 8, padding: "5px 14px", borderRadius: 10, background: "rgba(20,20,24,0.9)", border: `2px solid ${it.k === "D" ? "rgba(245,158,11,0.6)" : "#2A2A30"}` }}>
          <div style={{ width: 12, height: 12, borderRadius: 6, background: it.c, boxShadow: `0 0 10px ${it.c}` }} />
          <div style={{ fontFamily: "BarlowC", fontSize: 30, color: it.k === "D" ? "#FCD34D" : "#E4E4E7", letterSpacing: 1.2, lineHeight: 1 }}>{it.k} {it.v}</div>
        </div>
      ))}
    </div>
  );
};

// Everything that changes over time (world + HUD + caption); rendered twice for the loop cross-fade.
const Layer: React.FC<{ t: number }> = ({ t }) => {
  const mot = motivation(t);
  const sc = shortcut(t);
  const ov = overthinking(t);
  const dis = discipline(t);
  const cam = camera(t);

  const lookOn = interpolate(t, [LOOK_ON - 0.6, LOOK_ON + 0.4], [0, 1], clamp);
  const motDim = interpolate(t, [MOT_SIT + 0.6, MOT_SIT + 1.8], [1, 0.5], clamp) + 0.3 * lookOn;
  const scDim = t >= SC_CLIMB[0] ? 0.5 + 0.3 * lookOn : interpolate(t, [SC_IMPACT + 0.3, SC_IMPACT + 1.5], [1, 0.45], clamp);
  const ovDim = interpolate(t, [15.9, 16.8], [1, 0.55], clamp) + 0.25 * lookOn;
  // local door glow, eased in over ~8 frames
  const doorLit = interpolate(t, [DISC_ARRIVE - 0.05, DISC_ARRIVE + 8 / FPS], [0, 1], { ...clamp, easing: Easing.out(Easing.quad) });

  const shake = (t0: number, amp: number) => (t >= t0 && t <= t0 + 0.45 ? Math.sin((t - t0) * 80) * amp * (1 - (t - t0) / 0.45) : 0);
  const sx = shake(SC_IMPACT, 10) + shake(CRACK_T, 6);
  const tx = 540 - cam.cx * cam.s + sx;
  const ty = VIEW_CY - cam.cy * cam.s;
  const titleX = Math.max(22, Math.min(700, (24 - tx) / cam.s + 22));

  return (
    <AbsoluteFill>
      <div style={{ position: "absolute", left: 0, top: 0, width: 1012, height: 4 * LANE_STEP, transformOrigin: "0 0", transform: `translate(${tx}px, ${ty}px) scale(${cam.s})`, display: "flex", flexDirection: "column", gap: 12 }}>
        <GapLane titleX={titleX} id="mot" title="MOTIVATION" accent="#94A3B8" b={mot} t={t} dim={Math.min(1, motDim)}
          callout={callout(t, 0.5, 2.6, "LET'S GOOO!", "#94A3B8") ?? callout(t, 5.4, 6.9, "TOO FAR...", "#94A3B8")} />
        <GapLane titleX={titleX} id="sc" title="SHORTCUT" accent="#E03C3C" b={sc} t={t} dim={Math.min(1, scDim)}
          callout={callout(t, 8.3, 9.9, "WHO NEEDS A BRIDGE?", "#E03C3C") ?? callout(t, 10.0, SC_FALL, "WATCH THIS!", "#E03C3C")} />
        <GapLane titleX={titleX} id="ov" title="OVERTHINKING" accent="#A1A1AA" b={ov} t={t} dim={Math.min(1, ovDim)} thoughts={t < 16 ? 1 : t < LOOK_ON ? 0.5 : 0}
          callout={callout(t, 13.75, 14.9, "WHAT IF IT BREAKS?", "#A1A1AA") ?? callout(t, 14.9, 15.9, "MAYBE TOMORROW.", "#A1A1AA")} />
        <GapLane titleX={titleX} id="dis" title="DISCIPLINE" accent="#F59E0B" b={dis} t={t} doorLit={doorLit} />
      </div>
      {/* headline + caption backdrops so the moving world never fights the text */}
      <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 290, background: "linear-gradient(#050507 78%, rgba(5,5,7,0))" }} />
      <div style={{ position: "absolute", left: 0, right: 0, top: CAP_TOP - 40, bottom: 0, background: "linear-gradient(rgba(5,5,7,0), rgba(5,5,7,0.92) 22%, #050507 60%)" }} />
      <Hud t={t} />
      <Caption t={t} compact={t >= CTA[0]} />
      {t >= CTA[0] && t < CTA[1] + 0.01 && (
        <div style={{ position: "absolute", top: CAP_TOP + 100, left: 0, right: 0, display: "flex", justifyContent: "center", opacity: interpolate(t, [CTA[0], CTA[0] + 0.2], [0, 1], clamp) }}>
          <div style={{ fontFamily: "BarlowC", fontSize: 40, letterSpacing: 2, color: "#0A0A0D", background: "#F5B841", padding: "6px 22px", borderRadius: 12, boxShadow: "0 0 24px rgba(245,184,65,0.5)", transform: `scale(${interpolate(t, [CTA[0], CTA[0] + 0.15, CTA[0] + 0.3], [0.8, 1.06, 1], clamp)})` }}>{CTA_TEXT}</div>
        </div>
      )}
    </AbsoluteFill>
  );
};

export const GapShort: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame();
  const t = frame / FPS;
  const lastT = DURATION_S - 1 / FPS;
  const xf = interpolate(t, [DURATION_S - LOOP_XFADE, lastT], [0, 1], { ...clamp, easing: Easing.inOut(Easing.quad) });

  return (
    <AbsoluteFill style={{ backgroundColor: "#050507" }}>
      <Audio src={staticFile("audio/short01_master.wav")} />
      <div style={{ position: "absolute", inset: 0, background: "radial-gradient(ellipse at 50% 4%, rgba(245,184,65,0.10) 0%, transparent 40%)" }} />
      <Layer t={t} />
      {xf > 0 && (
        <div style={{ position: "absolute", inset: 0, opacity: xf, backgroundColor: "#050507" }}>
          <Layer t={0} />
        </div>
      )}
      {/* constant headline: identical on every frame, so nothing pops at the loop point */}
      <div style={{ position: "absolute", top: 70, left: 0, right: 0, display: "flex", flexDirection: "column", alignItems: "center", gap: 6 }}>
        <div style={{ fontFamily: "Anton", fontSize: 88, letterSpacing: 2, lineHeight: 1, display: "flex", gap: 20 }}>
          <span style={{ color: "#FFFFFF" }}>{HOOK_A}</span>
          <span style={{ color: "#F5B841", textShadow: "0 0 30px rgba(245,184,65,0.6)" }}>{HOOK_B}</span>
        </div>
        <div style={{ fontFamily: "BarlowC", fontSize: 28, letterSpacing: 6, color: "#8A8A93" }}>{SUBTITLE}</div>
      </div>
      {CHANNEL_HANDLE && (
        <div style={{ position: "absolute", top: 1515, left: 0, right: 0, textAlign: "center", fontFamily: "BarlowC", fontSize: 22, letterSpacing: 3, color: "rgba(255,255,255,0.28)" }}>{CHANNEL_HANDLE}</div>
      )}
    </AbsoluteFill>
  );
};
