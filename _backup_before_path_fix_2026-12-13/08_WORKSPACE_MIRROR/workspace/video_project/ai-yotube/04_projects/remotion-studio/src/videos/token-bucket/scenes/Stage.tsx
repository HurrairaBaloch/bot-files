import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { clamp, lerp, pop, prog } from "../../../lib";
import { sceneOf, wf } from "../timeline";
import { card, Mono, SceneTitle } from "../../../ui";

const c = brand.color;

const CAP = 20;
const COLS = 4;
const ROWS = 5;
const TOK_R = 32;
const BX = 90;
const BY = 470;
const BW = 520;
const BH = 620;

const tokenPos = (i: number) => {
  const col = i % COLS;
  const row = Math.floor(i / COLS); // 0 at bottom of the grid
  const frac = ROWS <= 1 ? 1 : row / (ROWS - 1); // 0 = bottom (narrow), 1 = top (wide)
  const innerW = 200 + 160 * frac; // ~200 at bottom, ~360 at top, fits the taper
  const innerX = (BW - innerW) / 2;
  const innerY = 145;
  const innerH = BH - 210;
  const gx = innerW / COLS;
  const gy = innerH / ROWS;
  return { x: innerX + col * gx + gx / 2, y: innerY + (ROWS - 1 - row) * gy + gy / 2 };
};

export const Stage: React.FC = () => {
  const f = useCurrentFrame();
  const base = sceneOf("idea").startFrame;
  const A = (sc: string, w: string, n = 0) => wf(sc, w, n) - base;
  const sc = (id: string) => ({ s: sceneOf(id).startFrame - base, e: sceneOf(id).endFrame - base });

  const tBucket = A("idea", "bucket");
  const tTokens = A("idea", "tokens");
  const tOne = A("idea", "one");
  const tRefill = A("refill", "refill");
  const tTen = A("refill", "ten");
  const tSpill = A("refill", "spill");
  const tBurst = A("burst", "burst");
  const tReturn = A("burst", "return");
  const tEmpty = A("empty", "empty");
  const t429 = A("empty", "four");
  const tStays = A("empty", "stays");

  /* token count over time */
  let tokens = 0;
  if (f >= tTokens - 10 && f < tOne) {
    tokens = Math.round(CAP * prog(f, tTokens - 10, 18));
  } else if (f >= tOne && f < tRefill) {
    tokens = CAP - 1;
  } else if (f >= tRefill && f < tSpill) {
    const refillTo = CAP;
    tokens = Math.min(refillTo, CAP - 1 + Math.round((1 + 4 * prog(f, tRefill, Math.max(8, tTen - tRefill + 6)))));
    tokens = Math.min(CAP, tokens);
  } else if (f >= tSpill && f < tBurst - 4) {
    tokens = CAP;
  } else if (f >= tBurst - 4 && f < tEmpty) {
    tokens = Math.max(0, Math.round(CAP * (1 - prog(f, tBurst - 4, 16))));
  } else if (f >= tEmpty) {
    tokens = 0;
  } else if (f >= tBucket) {
    tokens = 0;
  }

  const spilling = f >= tSpill && f < tBurst - 10;
  const burstOn = f >= tBurst - 4 && f < tEmpty;
  const isEmpty = f >= tEmpty;
  const rejected = pop(f, t429 - 2, 190, 12);
  const up = pop(f, tStays - 2, 180, 12);
  const bucketIn = pop(f, Math.max(0, tBucket - 8), 160, 14);
  const spent = f >= tOne && f < tRefill;
  const spendPop = pop(f, tOne - 2, 200, 12);

  const titles = [
    { id: "idea", kicker: "02 / THE IDEA", title: "Token", accent: "bucket" },
    { id: "refill", kicker: "03 / REFILL", title: "Steady", accent: "rate" },
    { id: "burst", kicker: "04 / THE TRICK", title: "Burst,", accent: "then wait" },
    { id: "empty", kicker: "05 / WHEN EMPTY", title: "Say", accent: "slow down" },
  ].map((t) => {
    const w = sc(t.id);
    const o = Math.min(prog(f, w.s, 8, (v) => v), 1 - prog(f, w.e - 8, 8, (v) => v));
    return { ...t, o };
  });

  const rateLabel = f >= tTen ? "10 / SEC" : f >= tRefill ? "REFILLING" : "IDLE";
  const status = isEmpty ? "EMPTY" : burstOn ? "BURST" : spilling ? "FULL" : spent ? "SPENT 1" : tokens > 0 ? "READY" : "…";
  const statusCol = isEmpty ? c.red : burstOn ? c.amber : spilling ? c.accent : c.alt;

  /* incoming request chips during burst / spend */
  const reqs = burstOn
    ? Array.from({ length: 20 }, (_, i) => ({ i, start: tBurst - 4 + i * 0.7 }))
    : spent
      ? [{ i: 0, start: tOne - 6 }]
      : [];

  return (
    <>
      {titles.map((t) => (
        <div key={t.id} style={{ opacity: t.o, pointerEvents: "none" }}>
          <SceneTitle kicker={t.kicker} title={t.title} accent={t.accent} />
        </div>
      ))}

      {/* bucket */}
      <div style={{ position: "absolute", left: BX, top: BY, width: BW, height: BH, opacity: bucketIn, transform: `scale(${lerp(0.9, 1, bucketIn)})`, transformOrigin: "50% 80%" }}>
        <svg width={BW} height={BH} viewBox={`0 0 ${BW} ${BH}`} style={{ position: "absolute", left: 0, top: 0 }}>
          {/* rim */}
          <ellipse cx={BW / 2} cy={78} rx={210} ry={36} fill={ink(0.08)} stroke={isEmpty ? c.red : c.accent} strokeWidth="5" />
          {/* body */}
          <path
            d={`M ${BW / 2 - 200} 78 L ${BW / 2 - 150} ${BH - 36} Q ${BW / 2} ${BH - 8} ${BW / 2 + 150} ${BH - 36} L ${BW / 2 + 200} 78`}
            fill={alpha(isEmpty ? c.red : c.accent, isEmpty ? 0.07 : 0.1)}
            stroke={isEmpty ? c.red : alpha(c.accent, 0.7)}
            strokeWidth="4"
          />
          <ellipse cx={BW / 2} cy={78} rx={210} ry={36} fill={alpha(c.bg, 0.35)} stroke={isEmpty ? c.red : c.accent} strokeWidth="5" />
        </svg>

        {/* tokens, clipped to the bucket body */}
        <div style={{ position: "absolute", inset: 0, overflow: "hidden", clipPath: "polygon(12% 16%, 88% 16%, 80% 96%, 20% 96%)" }}>
        {Array.from({ length: CAP }).map((_, i) => {
          const p = tokenPos(i);
          const on = i < tokens;
          const appear = on ? 1 : 0;
          const spillI = spilling && i >= 16 ? (Math.sin((f + i * 7) / 5) * 18) : 0;
          const drain = !on && burstOn ? 0 : appear;
          return (
            <div
              key={i}
              style={{
                position: "absolute",
                left: p.x - TOK_R,
                top: p.y - TOK_R + (spilling && i >= 18 ? -Math.abs(spillI) : 0),
                width: TOK_R * 2,
                height: TOK_R * 2,
                borderRadius: TOK_R,
                background: `radial-gradient(circle at 35% 30%, ${alpha("#fff", 0.7)}, ${c.accent})`,
                boxShadow: `0 0 18px ${alpha(c.accent, 0.55)}`,
                opacity: drain,
                transform: `scale(${on ? 1 : 0.3})`,
                border: `2px solid ${alpha("#fff", 0.35)}`,
              }}
            />
          );
        })}
        </div>

        {/* capacity tag */}
        <div style={{ position: "absolute", left: 0, right: 0, top: 8, textAlign: "center" }}>
          <Mono size={24} color={c.muted} spacing={4}>CAPACITY {CAP}</Mono>
        </div>
      </div>

      {/* spend / incoming requests */}
      {reqs.map((r) => {
        const t = clamp((f - r.start) / 12);
        if (t <= 0 || t >= 1) return null;
        const x = lerp(-40, BX + BW / 2 - 50, t);
        const y = lerp(720, BY + 80, t);
        return (
          <div
            key={r.i}
            style={{
              position: "absolute", left: x, top: y, padding: "6px 14px",
              background: alpha(burstOn ? c.amber : c.alt, 0.2),
              border: `1.5px solid ${burstOn ? c.amber : c.alt}`,
              borderRadius: 10, opacity: 1 - Math.abs(t - 0.5) * 0.4,
              transform: `scale(${lerp(0.7, 1, t)})`,
            }}
          >
            <Mono size={20} color={burstOn ? c.amber : c.alt} weight={700}>REQ</Mono>
          </div>
        );
      })}

      {/* one token leaving at spend */}
      {spent && (
        <div
          style={{
            position: "absolute",
            left: BX + BW + 10,
            top: BY + 200,
            opacity: spendPop,
            transform: `scale(${lerp(0.5, 1, spendPop)})`,
            display: "flex", alignItems: "center", gap: 12,
          }}
        >
          <div style={{ width: 48, height: 48, borderRadius: 48, background: c.accent, boxShadow: `0 0 18px ${alpha(c.accent, 0.6)}` }} />
          <Mono size={26} color={c.accent} weight={700}>-1 TOKEN</Mono>
        </div>
      )}

      {/* spill droplets */}
      {spilling &&
        Array.from({ length: 5 }).map((_, i) => {
          const t = ((f - tSpill + i * 5) % 18) / 18;
          return (
            <div
              key={i}
              style={{
                position: "absolute",
                left: BX + BW / 2 + 80 + i * 16,
                top: BY + 40 + t * 80,
                width: 22,
                height: 22,
                borderRadius: 22,
                background: c.accent,
                opacity: 1 - t,
              }}
            />
          );
        })}

      {/* right meters */}
      <div style={{ position: "absolute", left: 650, top: 500, width: 370, display: "flex", flexDirection: "column", gap: 22, opacity: prog(f, 4, 12) }}>
        {[
          { k: "TOKENS", v: `${tokens} / ${CAP}`, col: tokens === 0 ? c.red : c.accent },
          { k: "RATE", v: rateLabel, col: c.alt },
          { k: "STATUS", v: status, col: statusCol },
        ].map((m) => (
          <div key={m.k} style={{ ...card(m.k === "STATUS" ? 0.4 : 0, m.col), padding: "22px 28px" }}>
            <Mono size={22} spacing={4}>{m.k}</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 56, color: m.col, letterSpacing: -2, lineHeight: 1.1, marginTop: 4 }}>{m.v}</div>
          </div>
        ))}
      </div>

      {/* 429 on the right, under the meters */}
      {isEmpty && (
        <div
          style={{
            position: "absolute", left: 650, top: 980, width: 370,
            ...card(rejected * 0.8, c.red), padding: "20px 28px", opacity: rejected,
            transform: `scale(${lerp(0.9, 1, rejected)})`,
            display: "flex", alignItems: "center", justifyContent: "space-between",
          }}
        >
          <Mono size={24} color={c.red} weight={700}>HTTP</Mono>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: c.red, letterSpacing: -2 }}>429</span>
        </div>
      )}
      {isEmpty && (
        <div
          style={{
            position: "absolute", left: BX, top: BY + BH - 4, width: BW,
            ...card(up * 0.7, c.alt), padding: "16px 28px", opacity: up,
            transform: `scale(${lerp(0.94, 1, up)})`,
            display: "flex", alignItems: "center", justifyContent: "center", gap: 18,
          }}
        >
          <Mono size={24} color={c.alt} weight={700}>SERVER</Mono>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, color: c.alt, border: `2px solid ${c.alt}`, padding: "6px 16px", borderRadius: 12 }}>STAYS UP</span>
        </div>
      )}

      {/* returning tokens hint */}
      {f >= tReturn && f < tEmpty && (
        <div style={{ position: "absolute", left: 90, top: 1120, opacity: prog(f, tReturn - 2, 10) }}>
          <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 44, color: c.accent }}>tokens return… slowly</span>
        </div>
      )}
    </>
  );
};
