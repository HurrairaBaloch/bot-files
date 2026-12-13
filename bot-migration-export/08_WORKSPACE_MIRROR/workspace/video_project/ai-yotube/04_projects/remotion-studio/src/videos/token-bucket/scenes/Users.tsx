import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { lerp, pop, prog } from "../../../lib";
import { sceneOf, wf } from "../timeline";
import { card, Mono, SceneTitle } from "../../../ui";

const c = brand.color;

const USERS = [
  { name: "NOISY", color: "#FF5C6C", requests: 18 },
  { name: "MAYA", color: "#5EE7FF", requests: 3 },
  { name: "SAM", color: "#3DFFA2", requests: 2 },
  { name: "ZOE", color: "#FFC857", requests: 2 },
];

export const Users: React.FC = () => {
  const f = useCurrentFrame();
  const base = sceneOf("twist").startFrame;
  const A = (sc: string, w: string, n = 0) => wf(sc, w, n) - base;
  const sc = (id: string) => ({ s: sceneOf(id).startFrame - base, e: sceneOf(id).endFrame - base });

  const tGlobal = A("twist", "global");
  const tEveryone = A("twist", "everyone");
  const tEach = A("peruser", "each");
  const tLimit = A("peruser", "limit");
  const tGoing = A("peruser", "going");
  const split = prog(f, tEach - 6, 16);
  const sharedEmpty = f >= tEveryone - 4;
  const sharedTokens = sharedEmpty ? 0 : Math.max(0, 20 - Math.round(20 * prog(f, tGlobal, 16)));

  const titles = [
    { id: "twist", kicker: "06 / THE TWIST", title: "One shared", accent: "bucket?" },
    { id: "peruser", kicker: "07 / THE FIX", title: "One bucket", accent: "each" },
  ].map((t) => {
    const w = sc(t.id);
    const o = Math.min(prog(f, w.s, 8, (v) => v), 1 - prog(f, w.e - 8, 8, (v) => v));
    return { ...t, o };
  });

  return (
    <>
      {titles.map((t) => (
        <div key={t.id} style={{ opacity: t.o, pointerEvents: "none" }}>
          <SceneTitle kicker={t.kicker} title={t.title} accent={t.accent} />
        </div>
      ))}

      {/* users row */}
      {USERS.map((u, i) => {
        const inP = pop(f, 4 + i * 3, 170, 13);
        const x = 60 + i * 240;
        const noisy = i === 0;
        const ownTokens = noisy ? (f >= tLimit ? 0 : 2) : 8;
        const denied = (split < 0.5 && sharedEmpty && !noisy) || (split >= 0.5 && noisy && f >= tLimit);
        const ok = split >= 0.5 && !noisy && f >= tGoing;
        return (
          <div key={u.name} style={{ position: "absolute", left: x, top: 470, width: 228, opacity: inP, transform: `translateY(${(1 - inP) * 30}px)` }}>
            <div style={{ ...card(noisy ? 0.5 : 0, noisy ? c.red : c.accent), padding: "18px 16px", textAlign: "center" }}>
              <div style={{ width: 64, height: 64, borderRadius: 64, margin: "0 auto 10px", background: `linear-gradient(135deg, ${u.color}, ${alpha(u.color, 0.4)})` }} />
              <Mono size={22} color={noisy ? c.red : c.text} weight={700} spacing={3}>{u.name}</Mono>
              <div style={{ marginTop: 8, fontFamily: brand.font.mono, fontSize: 22, color: c.muted }}>{u.requests} req/s</div>
            </div>

            {/* per-user bucket after the split */}
            <div style={{ marginTop: 16, height: 210, ...card(ok ? 0.5 : denied ? 0.5 : 0, ok ? c.alt : denied ? c.red : c.accent), padding: "14px 12px", opacity: split, transform: `scale(${lerp(0.85, 1, split)})`, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 10 }}>
              <Mono size={18} spacing={3} color={c.muted}>BUCKET</Mono>
              <div style={{ display: "flex", flexWrap: "wrap", gap: 6, justifyContent: "center", width: 140 }}>
                {Array.from({ length: 8 }).map((_, k) => (
                  <div key={k} style={{ width: 22, height: 22, borderRadius: 22, background: k < ownTokens ? (noisy ? c.red : c.accent) : ink(0.1) }} />
                ))}
              </div>
              {denied && <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, color: c.red }}>429</span>}
              {ok && <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, color: c.alt }}>OK</span>}
            </div>
          </div>
        );
      })}

      {/* shared bucket, fades out as it splits */}
      <div
        style={{
          position: "absolute", left: 180, top: 790, width: 720, height: 370,
          opacity: 1 - split, transform: `scale(${lerp(1, 0.85, split)})`,
          pointerEvents: "none",
        }}
      >
        <div style={{ ...card(sharedEmpty ? 0.7 : 0.3, sharedEmpty ? c.red : c.accent), height: "100%", padding: "24px 32px", display: "flex", flexDirection: "column" }}>
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
            <Mono size={26} color={sharedEmpty ? c.red : c.accent} weight={700} spacing={4}>GLOBAL BUCKET</Mono>
            <Mono size={36} color={sharedEmpty ? c.red : c.text} weight={700}>{sharedTokens} / 20</Mono>
          </div>
          <div style={{ flex: 1, display: "flex", flexWrap: "wrap", gap: 10, alignContent: "center", justifyContent: "center", marginTop: 16 }}>
            {Array.from({ length: 20 }).map((_, i) => (
              <div
                key={i}
                style={{
                  width: 34, height: 34, borderRadius: 34,
                  background: i < sharedTokens ? `radial-gradient(circle at 35% 30%, ${alpha("#fff", 0.7)}, ${c.accent})` : ink(0.1),
                  boxShadow: i < sharedTokens ? `0 0 10px ${alpha(c.accent, 0.45)}` : "none",
                }}
              />
            ))}
          </div>
          {sharedEmpty && (
            <div style={{ textAlign: "center" }}>
              <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 40, color: c.red }}>everyone pays</span>
            </div>
          )}
        </div>
      </div>

      {split > 0.7 && (
        <div style={{ position: "absolute", left: 60, right: 60, top: 1180, textAlign: "center", opacity: prog(f, tGoing - 2, 10) }}>
          <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 44, color: c.accent }}>
            {f >= tGoing ? "the rest keep going" : "one person hits the limit"}
          </span>
        </div>
      )}
    </>
  );
};

