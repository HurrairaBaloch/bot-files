import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { clamp, eOut, fmt, lerp, pop, prog } from "../../../lib";
import { sceneOf, wf } from "../timeline";
import { card, Mono, SceneTitle } from "../../../ui";

const c = brand.color;

const REQ = [
  "GET /feed", "POST /pay", "GET /me", "PUT /cart", "GET /img", "POST /like",
  "GET /feed", "GET /search", "POST /pay", "GET /me", "PUT /settings", "GET /img",
  "POST /comment", "GET /feed", "GET /story", "POST /like", "GET /me", "PUT /cart",
  "GET /feed", "POST /pay", "GET /img", "GET /search", "POST /like", "GET /me",
];

/* ---------------------------------------------------------------------- hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("hook").startFrame;
  const tDown = wf("hook", "down") - s0;
  const tThem = wf("hook", "them") - s0;
  const tAll = wf("hook", "everyone") - s0;

  const count = Math.round(1000 * prog(f, 0, 32, eOut));
  const numIn = pop(f, 0, 160, 14);
  const serverIn = pop(f, 16, 170, 13);
  const down = pop(f, tDown - 2, 200, 11);
  const flash = f >= tDown ? Math.max(0, 1 - (f - tDown) / 14) : 0;
  const shake = flash * Math.sin(f * 1.8) * 7;
  const them = pop(f, tThem, 180, 12);
  const all = pop(f, tAll, 180, 12);

  return (
    <>
      <div style={{ position: "absolute", left: 0, right: 0, top: 290, textAlign: "center", opacity: numIn, transform: `scale(${lerp(0.8, 1, numIn)})` }}>
        <Mono size={32} spacing={10} color={c.muted}>REQUESTS / SECOND</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 124, letterSpacing: -5, color: f >= tDown ? c.red : c.text, lineHeight: 1.05, marginTop: 6 }}>{fmt(count)}</div>
      </div>

      {/* request grid (fixed slots, no overlap) */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 530, height: 250 }}>
        {REQ.slice(0, 12).map((r, i) => {
          const start = 6 + i * 1.4;
          const p = prog(f, start, 12);
          const noisy = i % 4 === 0;
          const col = noisy || f >= tDown ? c.red : c.accent;
          const colI = i % 4;
          const row = Math.floor(i / 4);
          const shake = f >= tDown ? Math.sin((f + i * 3) * 1.4) * 3 : 0;
          return (
            <Mono
              key={i}
              size={22}
              color={col}
              weight={700}
              spacing={1}
              style={{
                position: "absolute",
                left: colI * 240 + shake,
                top: row * 78 + (f >= tDown ? 6 : 0),
                width: 220,
                textAlign: "center",
                opacity: p * (f >= tDown && !noisy ? 0.35 : 0.95),
                padding: "8px 0",
                border: `1px solid ${alpha(col, 0.45)}`,
                background: alpha(col, 0.1),
                borderRadius: 10,
                boxSizing: "border-box",
              }}
            >
              {r}
            </Mono>
          );
        })}
      </div>

      {/* API server */}
      <div
        style={{
          position: "absolute", left: 180, right: 180, top: 820, height: 170,
          ...card(down * 0.8, f >= tDown ? c.red : c.accent),
          opacity: serverIn, transform: `translateX(${shake}px) scale(${lerp(0.92, 1, serverIn)})`,
          display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 40px",
          background: flash > 0 ? alpha(c.red, 0.18 * flash) : undefined,
        }}
      >
        <div>
          <Mono size={24} spacing={4}>API SERVER</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 52, color: c.text, letterSpacing: -1, marginTop: 4 }}>prod-api-1</div>
        </div>
        {f < tDown ? (
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 36, color: c.accent, border: `2px solid ${c.accent}`, padding: "10px 22px", borderRadius: 14 }}>UP</span>
        ) : (
          <span style={{ opacity: down, transform: `scale(${lerp(0.5, 1, down)})`, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: c.red, border: `2px solid ${c.red}`, background: alpha(c.red, 0.14), padding: "10px 24px", borderRadius: 14 }}>DOWN</span>
        )}
      </div>

      {/* them vs everyone */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 1040, display: "flex", gap: 24, opacity: Math.max(them, all * 0.2) }}>
        <div style={{ flex: 1, ...card(them * 0.6, c.red), padding: "22px 28px", opacity: them, transform: `scale(${lerp(0.9, 1, them)})` }}>
          <Mono size={22} spacing={3} color={c.red} weight={700}>THEM</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: c.text, marginTop: 6 }}>1 noisy user</div>
        </div>
        <div style={{ flex: 1, ...card(all * 0.6), padding: "22px 28px", opacity: all, transform: `scale(${lerp(0.9, 1, all)})` }}>
          <Mono size={22} spacing={3} color={c.accent} weight={700}>EVERYONE</Mono>
          <div style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 40, color: c.accent, marginTop: 6 }}>not them too. how?</div>
        </div>
      </div>
    </>
  );
};

/* ---------------------------------------------------------------------- harsh */
const PHOTOS = ["#5EE7FF", "#7AE0FF", "#9AD4FF", "#FFC857", "#FF9A6B", "#B07CFF", "#3DFFA2", "#FF5C6C", "#5EE7FF", "#FFC857", "#7C9CFF", "#3DFFA2"];

export const Harsh: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("harsh").startFrame;
  const tTwenty = wf("harsh", "twenty") - s0;
  const tWall = wf("harsh", "wall") - s0;
  const tBlocked = wf("harsh", "blocked") - s0;

  const used = f < tTwenty - 8 ? 0 : Math.min(20, Math.round(20 * prog(f, tTwenty - 8, 18, eOut)));
  const wall = pop(f, tWall - 2, 190, 12);
  const blocked = pop(f, tBlocked - 2, 200, 11);
  const flash = f >= tBlocked ? Math.max(0, 1 - (f - tBlocked) / 12) : 0;

  return (
    <>
      <SceneTitle kicker="01 / THE PROBLEM" title="A hard" accent="cap" />

      <div style={{ position: "absolute", left: 60, right: 60, top: 450, height: 130, ...card(0), display: "flex", alignItems: "center", padding: "0 32px", gap: 22, opacity: prog(f, 0, 12) }}>
        <Mono size={24} spacing={4}>USED</Mono>
        <div style={{ flex: 1, height: 28, borderRadius: 14, background: ink(0.08), overflow: "hidden", position: "relative" }}>
          <div style={{ width: `${(used / 20) * 100}%`, height: "100%", background: used >= 20 ? c.red : c.amber, borderRadius: 14 }} />
        </div>
        <Mono size={36} color={used >= 20 ? c.red : c.text} weight={700}>{used} / 20</Mono>
      </div>

      {/* photos flying into a wall */}
      <div style={{ position: "absolute", left: 60, top: 610, width: 620, height: 500 }}>
        {PHOTOS.map((col, i) => {
          const start = 8 + i * 3;
          const p = pop(f, start, 160, 14);
          const hit = f >= tWall ? clamp((f - tWall) / 10) : 0;
          const colI = i % 4;
          const row = Math.floor(i / 4);
          const x0 = colI * 140;
          const y0 = row * 150;
          const x = x0 + hit * 50;
          const y = y0 + hit * 6 * ((i % 3) - 1);
          return (
            <div
              key={i}
              style={{
                position: "absolute", left: x, top: y, width: 118, height: 132, borderRadius: 18,
                background: `linear-gradient(180deg, ${col}, ${alpha(col, 0.45)})`,
                border: `1.5px solid ${alpha("#fff", 0.15)}`,
                opacity: p * (f >= tBlocked ? 0.55 : 1),
                transform: `scale(${lerp(0.6, 1, p)}) rotate(${(i - 6) * 2 + hit * (i % 2 ? 8 : -8)}deg)`,
                boxShadow: `0 12px 30px ${alpha(col, 0.3)}`,
              }}
            />
          );
        })}
      </div>

      <div
        style={{
          position: "absolute", left: 700, top: 610, width: 28, height: 500,
          background: f >= tWall ? c.red : ink(0.15),
          borderRadius: 10,
          opacity: wall,
          transform: `scaleY(${lerp(0.4, 1, wall)})`,
          transformOrigin: "50% 50%",
          boxShadow: f >= tWall ? `0 0 40px ${alpha(c.red, 0.45)}` : "none",
        }}
      />
      <div style={{ position: "absolute", left: 748, top: 680, width: 260, opacity: wall, transform: `translateX(${(1 - wall) * 40}px)` }}>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 36, color: c.red, border: `2px solid ${c.red}`, padding: "8px 18px", borderRadius: 12, background: alpha(c.red, 0.12) }}>WALL</span>
        <div style={{ marginTop: 28, fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 48, color: c.text, lineHeight: 1.1 }}>hard cap at 20</div>
      </div>

      <div
        style={{
          position: "absolute", left: 60, right: 60, top: 1140, height: 110,
          ...card(blocked * 0.7, c.red),
          display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 36px",
          opacity: blocked, transform: `scale(${lerp(0.92, 1, blocked) + flash * 0.04})`,
          background: flash > 0 ? alpha(c.red, 0.16 * flash) : undefined,
        }}
      >
        <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 52, color: c.text, letterSpacing: -1 }}>burst of photos</span>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 36, color: c.red, border: `2px solid ${c.red}`, background: alpha(c.red, 0.14), padding: "8px 20px", borderRadius: 12 }}>BLOCKED</span>
      </div>
    </>
  );
};
