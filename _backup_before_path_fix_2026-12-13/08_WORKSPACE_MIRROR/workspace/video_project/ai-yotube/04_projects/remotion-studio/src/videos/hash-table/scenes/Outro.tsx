import React from "react";
import { useCurrentFrame } from "remotion";
import { brand, ink } from "../../../brand";
import { lerp, pop, prog } from "../../../lib";
import { sceneOf, wf } from "../timeline";
import { card, Mono, SceneTitle } from "../../../ui";

const c = brand.color;

/* ---------------------------------------------------------------- in the wild */
const Code: React.FC<{ parts: [string, string][] }> = ({ parts }) => (
  <span style={{ fontFamily: brand.font.mono, fontWeight: 500, fontSize: 40 }}>
    {parts.map(([t, col], i) => <span key={i} style={{ color: col }}>{t}</span>)}
  </span>
);

export const Real: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("real").startFrame;
  const items = [
    { at: wf("real", "dicts") - s0, label: "PYTHON", sub: "dict", code: [["users", c.alt], ["[", c.muted], ['"alex"', c.amber], ["]", c.muted]] as [string, string][] },
    { at: wf("real", "maps") - s0, label: "JAVASCRIPT", sub: "Map", code: [["users", c.alt], [".get(", c.muted], ['"alex"', c.amber], [")", c.muted]] as [string, string][] },
    { at: wf("real", "redis") - s0, label: "REDIS", sub: "key-value store", code: [["GET ", c.accent], ["users:alex", c.amber]] as [string, string][] },
  ];
  const inst = prog(f, wf("real", "instantly") - s0, 10);
  return (
    <>
      <SceneTitle kicker="08 / IN THE WILD" title="You use it" accent="daily" />
      {items.map((it, i) => {
        const p = pop(f, it.at - 6, 170, 13);
        return (
          <div
            key={it.label}
            style={{
              position: "absolute", left: 60, right: 60, top: 480 + i * 258, height: 222, ...card(inst * 0.5),
              padding: "26px 36px", opacity: p, transform: `translateX(${(1 - p) * 90}px) scale(${lerp(0.96, 1, p)})`,
              display: "flex", flexDirection: "column", justifyContent: "space-between",
            }}
          >
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
              <div style={{ display: "flex", alignItems: "baseline", gap: 16 }}>
                <Mono size={28} color={c.accent} weight={700} spacing={4}>{it.label}</Mono>
                <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 40, color: c.text }}>{it.sub}</span>
              </div>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 30, color: c.bg, background: c.accent, padding: "4px 16px", borderRadius: 10, opacity: inst }}>O(1)</span>
            </div>
            <div style={{ background: brand.t.code, borderRadius: 16, padding: "20px 26px", border: `1px solid ${ink(0.08)}` }}>
              <Code parts={it.code} />
            </div>
          </div>
        );
      })}
    </>
  );
};

/* ---------------------------------------------------------------------- recap */
export const Recap: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("recap").startFrame;
  const rows = [
    { at: wf("recap", "hash") - s0, n: "1", t: "HASH IT", s: "key  ->  number" },
    { at: wf("recap", "jump") - s0, n: "2", t: "JUMP TO THE SLOT", s: "no searching, O(1)" },
    { at: wf("recap", "collisions") - s0, n: "3", t: "HANDLE COLLISIONS", s: "chain the keys together" },
    { at: wf("recap", "grow") - s0, n: "4", t: "GROW WHEN FULL", s: "double the slots, re-hash" },
  ];
  return (
    <>
      <SceneTitle kicker="09 / RECAP" title="Four" accent="steps" />
      {rows.map((r, i) => {
        const p = pop(f, r.at - 4, 180, 13);
        const done = prog(f, r.at + 10, 10);
        return (
          <div
            key={r.n}
            style={{
              position: "absolute", left: 60, right: 60, top: 470 + i * 195, height: 165, ...card(done * 0.6),
              display: "flex", alignItems: "center", gap: 30, padding: "0 36px", opacity: p, transform: `translateX(${(1 - p) * -90}px)`,
            }}
          >
            <div style={{ width: 84, height: 84, borderRadius: 24, background: c.accent, color: c.bg, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 48 }}>{r.n}</div>
            <div style={{ flex: 1 }}>
              <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 48, color: c.text, letterSpacing: -1 }}>{r.t}</div>
              <Mono size={26} color={c.muted}>{r.s}</Mono>
            </div>
            <svg width="54" height="54" viewBox="0 0 24 24" fill="none" stroke={c.accent} strokeWidth="2.6" strokeLinecap="round" strokeLinejoin="round" style={{ opacity: done, transform: `scale(${lerp(0.4, 1, done)})` }}>
              <path d="M5 12.5l4.5 4.5L19 7.5" />
            </svg>
          </div>
        );
      })}
    </>
  );
};

/* ------------------------------------------------------------------------ CTA */
const Icon: React.FC<{ d: string; label: string; at: number; f: number }> = ({ d, label, at, f }) => {
  const p = pop(f, at, 190, 11);
  const pulse = f > at + 20 ? 1 + Math.sin((f - at) / 7) * 0.03 : 1;
  return (
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 16, opacity: p, transform: `scale(${lerp(0.5, 1, p) * pulse})` }}>
      <div style={{ width: 150, height: 150, ...card(p * 0.5), display: "flex", alignItems: "center", justifyContent: "center", borderRadius: 38 }}>
        <svg width="70" height="70" viewBox="0 0 24 24" fill="none" stroke={c.accent} strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>
      </div>
      <Mono size={28} color={c.text} weight={700} spacing={4}>{label}</Mono>
    </div>
  );
};

export const Cta: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("cta").startFrame;
  const tComment = wf("cta", "comment") - s0;
  const tSave = wf("cta", "save") - s0;
  const tFollow = wf("cta", "follow") - s0;
  const q = pop(f, 2, 160, 14);
  const box = pop(f, tComment - 4, 170, 13);
  const text = "B-trees?";
  const typed = Math.floor(Math.max(0, f - (tComment + 6)) / 3);
  const caret = Math.floor(f / 8) % 2 === 0;
  const sendP = prog(f, tComment + 6 + text.length * 3 + 4, 10);
  return (
    <>
      <div style={{ position: "absolute", left: 60, right: 60, top: 268, opacity: q, transform: `translateY(${(1 - q) * 30}px)` }}>
        <Mono size={28} color={c.accent} weight={700} spacing={5}>10 / YOUR TURN</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 84, color: c.text, letterSpacing: -2.5, lineHeight: 1.02, marginTop: 14 }}>
          Which structure <br />
          <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 100 }}>should be next?</span>
        </div>
      </div>

      <div style={{ position: "absolute", left: 60, right: 60, top: 640, ...card(box * 0.4), padding: "30px 36px", opacity: box, transform: `scale(${lerp(0.92, 1, box)})` }}>
        <div style={{ display: "flex", alignItems: "center", gap: 18, marginBottom: 22 }}>
          <div style={{ width: 54, height: 54, borderRadius: 54, background: `linear-gradient(135deg, ${c.accent}, ${c.alt})` }} />
          <Mono size={26} color={c.muted} spacing={3}>YOUR COMMENT</Mono>
        </div>
        <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between" }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 70, color: c.text, letterSpacing: -1.5 }}>
            {text.slice(0, typed)}
            <span style={{ display: "inline-block", width: 5, height: 62, background: caret ? c.accent : "transparent", marginLeft: 4, verticalAlign: "middle" }} />
          </div>
          <div style={{ width: 84, height: 84, borderRadius: 84, background: c.accent, display: "flex", alignItems: "center", justifyContent: "center", transform: `scale(${lerp(1, 1.12, sendP)})`, boxShadow: sendP > 0 ? `0 0 ${40 * sendP}px ${c.accent}88` : "none" }}>
            <svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke={c.bg} strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round"><path d="M22 2L11 13M22 2l-7 20-4-9-9-4z" /></svg>
          </div>
        </div>
      </div>

      <div style={{ position: "absolute", left: 60, right: 60, top: 1010, display: "flex", justifyContent: "center", gap: 70 }}>
        <Icon f={f} at={tSave - 2} label="SAVE" d="M6 3h12v18l-6-4-6 4z" />
        <Icon f={f} at={tSave + 14} label="SHARE" d="M22 2L11 13M22 2l-7 20-4-9-9-4z" />
        <Icon f={f} at={tFollow - 2} label="FOLLOW" d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM19 8v6M22 11h-6" />
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 1235, textAlign: "center", opacity: prog(f, tFollow, 14) }}>
        <Mono size={32} color={c.accent} weight={700} spacing={3}>{brand.handle}</Mono>
      </div>
    </>
  );
};
