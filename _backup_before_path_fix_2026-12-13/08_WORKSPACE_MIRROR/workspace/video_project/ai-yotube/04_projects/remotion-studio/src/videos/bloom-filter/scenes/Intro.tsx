import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { clamp, eIn, eOut, fmt, lerp, pop, prog } from "../../../lib";
import { sceneOf, wf } from "../timeline";
import { card, Mono, SceneTitle } from "../../../ui";

const c = brand.color;

/* ---------------------------------------------------------------------- hook */
const NAMES = ["maya", "sam", "zoe", "alex", "omar", "lina", "kai", "noah", "aria", "leo", "ivy", "raj", "mia", "dev", "ana", "tom", "eli", "nia", "max", "sara", "ali", "jin", "ben", "eva"];

export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("hook").startFrame;
  const tTaken = wf("hook", "taken") - s0;
  const tDb = wf("hook", "database") - s0;
  const tHow = wf("hook", "how") - s0;

  const count = Math.round(1_000_000_000 * prog(f, 0, 30, eOut));
  const numIn = pop(f, 0, 160, 14);
  const field = pop(f, 18, 170, 13);
  const typed = "maya".slice(0, Math.max(0, Math.floor((f - 26) / 3)));
  const taken = pop(f, tTaken - 2, 200, 11);
  const db = prog(f, tDb - 4, 12);
  const cross = prog(f, tDb + 6, 12);
  const how = pop(f, tHow, 180, 12);

  return (
    <>
      <div style={{ position: "absolute", left: 0, right: 0, top: 290, textAlign: "center", opacity: numIn, transform: `scale(${lerp(0.8, 1, numIn)})` }}>
        <Mono size={32} spacing={10} color={c.muted}>USERNAMES</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 124, letterSpacing: -5, color: c.text, lineHeight: 1.05, marginTop: 6 }}>{fmt(count)}</div>
      </div>

      {/* name cloud */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 520, height: 260, display: "flex", flexWrap: "wrap", gap: 12, justifyContent: "center", alignContent: "center" }}>
        {NAMES.map((n, i) => {
          const p = prog(f, 4 + i * 1.2, 10);
          return <Mono key={n} size={26} color={ink(0.35)} style={{ opacity: p * lerp(1, 0.45, prog(f, 18, 10)), padding: "6px 14px", border: `1px solid ${ink(0.1)}`, borderRadius: 10 }}>{n}</Mono>;
        })}
      </div>

      {/* username field */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 820, height: 150, ...card(taken * 0.6, c.red), opacity: field, transform: `scale(${lerp(0.92, 1, field)})`, display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 40px" }}>
        <div>
          <Mono size={24} spacing={4}>CHOOSE A USERNAME</Mono>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 68, color: c.text, marginTop: 4 }}>{typed}<span style={{ display: "inline-block", width: 4, height: 58, marginLeft: 4, verticalAlign: "middle", background: Math.floor(f / 8) % 2 ? "transparent" : c.accent }} /></div>
        </div>
        {taken > 0 && (
          <span style={{ opacity: taken, transform: `scale(${lerp(0.5, 1, taken)})`, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: c.red, border: `2px solid ${c.red}`, background: alpha(c.red, 0.14), padding: "10px 24px", borderRadius: 14 }}>TAKEN</span>
        )}
      </div>

      {/* database not asked */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 1020, display: "flex", alignItems: "center", justifyContent: "center", gap: 30, opacity: db }}>
        <div style={{ position: "relative", ...card(0), padding: "18px 30px" }}>
          <Mono size={34} color={c.muted} weight={700} spacing={3}>DATABASE</Mono>
          <div style={{ position: "absolute", left: -10, right: -10, top: "50%", height: 5, background: c.accent, transform: `scaleX(${cross}) rotate(-8deg)`, transformOrigin: "0 50%", borderRadius: 3 }} />
        </div>
        <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 60, color: c.accent, opacity: how, transform: `scale(${lerp(0.7, 1, how)})`, display: "inline-block" }}>not asked. how?</span>
      </div>
    </>
  );
};

/* ---------------------------------------------------------------------- slow */
export const Slow: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("slow").startFrame;
  const tKey = wf("slow", "keystroke") - s0;
  const tSlow = wf("slow", "slow") - s0;
  const tExp = wf("slow", "expensive") - s0;
  const keys = ["m", "ma", "may", "maya"];
  const per = 9;
  const k = clamp(Math.floor((f - (tKey - 18)) / per), -1, keys.length - 1);
  const queries = f < tKey - 18 ? 0 : Math.round(4 + 999_996 * eIn(clamp((f - tKey) / (tExp + 20 - tKey))));
  const slow = pop(f, tSlow, 180, 12);
  const exp = pop(f, tExp, 190, 11);
  const flash = f >= tExp ? Math.max(0, 1 - (f - tExp) / 12) : 0;

  return (
    <>
      <SceneTitle kicker="01 / THE PROBLEM" title="Ask the DB" accent="every time?" />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 130, ...card(0), display: "flex", alignItems: "center", padding: "0 36px", gap: 22, opacity: prog(f, 0, 12) }}>
        <Mono size={24} spacing={4}>USERNAME</Mono>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 60, color: c.text }}>{k >= 0 ? keys[k] : ""}</span>
      </div>
      {/* request packets */}
      <svg style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 1920, overflow: "visible" }}>
        <line x1={540} y1={580} x2={540} y2={880} stroke={ink(0.2)} strokeWidth={4} strokeDasharray="10 12" />
        {Array.from({ length: 14 }).map((_, i) => {
          const start = tKey - 18 + i * 6;
          const t = clamp((f - start) / 18);
          if (f < start || t >= 1) return null;
          return <rect key={i} x={512} y={lerp(590, 860, eIn(t))} width={56} height={26} rx={8} fill={f >= tExp ? c.red : c.amber} opacity={0.9} />;
        })}
      </svg>
      <div style={{ position: "absolute", left: 340, top: 890, width: 400, height: 220, ...card(flash, c.red), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 8, background: flash > 0 ? alpha(c.red, 0.15 * flash) : undefined }}>
        <Mono size={30} color={c.text} weight={700} spacing={4}>DATABASE</Mono>
        <Mono size={22} color={c.muted} spacing={3}>1,000,000,000 ROWS</Mono>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1140, display: "flex", justifyContent: "space-between", alignItems: "flex-end" }}>
        <div style={{ opacity: prog(f, tKey - 18, 10) }}>
          <Mono size={26} spacing={6}>QUERIES</Mono>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 80, color: f >= tExp ? c.red : c.amber, letterSpacing: -3, lineHeight: 1 }}>{fmt(queries)}</div>
        </div>
        <div style={{ display: "flex", flexDirection: "column", gap: 12, alignItems: "flex-end" }}>
          <span style={{ opacity: slow, transform: `scale(${lerp(0.6, 1, slow)})`, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, color: c.amber, border: `2px solid ${c.amber}`, padding: "8px 20px", borderRadius: 12 }}>SLOW</span>
          <span style={{ opacity: exp, transform: `scale(${lerp(0.6, 1, exp) + flash * 0.1})`, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, color: c.red, border: `2px solid ${c.red}`, background: alpha(c.red, 0.14), padding: "8px 20px", borderRadius: 12 }}>EXPENSIVE</span>
        </div>
      </div>
    </>
  );
};
