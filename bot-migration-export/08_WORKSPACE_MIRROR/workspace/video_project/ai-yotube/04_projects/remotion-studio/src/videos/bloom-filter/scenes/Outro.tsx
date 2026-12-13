import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { lerp, pop, prog } from "../../../lib";
import { sceneOf, wf } from "../timeline";
import { card, Mono, SceneTitle } from "../../../ui";

const c = brand.color;

/* ---------------------------------------------------------------------- size */
export const Size: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("size").startFrame;
  const tTen = wf("size", "ten") - s0;
  const tPct = wf("size", "percent") - s0;
  const tBillion = wf("size", "billion") - s0;
  const tGb = wf("size", "gigabytes") - s0;
  const ten = pop(f, tTen - 4, 170, 13);
  const pct = pop(f, tPct - 4, 170, 13);
  const math = prog(f, tBillion - 6, 14);
  const gb = pop(f, tGb - 4, 180, 12);
  const bits = Array.from({ length: 10 });
  return (
    <>
      <SceneTitle kicker="07 / HOW BIG?" title="Tiny" accent="on purpose" />
      <div style={{ position: "absolute", left: 60, right: 60, top: 450, ...card(ten * 0.5), padding: "30px 36px", opacity: ten, transform: `scale(${lerp(0.92, 1, ten)})` }}>
        <Mono size={24} spacing={4}>PER NAME</Mono>
        <div style={{ display: "flex", alignItems: "baseline", gap: 20, marginTop: 6 }}>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 130, color: c.accent, letterSpacing: -5, lineHeight: 1 }}>~10</span>
          <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 70, color: c.text }}>bits</span>
        </div>
        <div style={{ display: "flex", gap: 8, marginTop: 20 }}>
          {bits.map((_, i) => {
            const p = prog(f, tTen + i * 2, 8);
            return <div key={i} style={{ flex: 1, height: 54, borderRadius: 10, background: alpha(c.accent, 0.2 + 0.6 * p), border: `1.5px solid ${alpha(c.accent, p)}` }} />;
          })}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 820, display: "flex", alignItems: "center", gap: 24, opacity: pct, transform: `translateX(${(1 - pct) * 60}px)` }}>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 60, color: c.amber }}>≈ 1%</span>
        <Mono size={28} color={c.text} spacing={3}>FALSE POSITIVES</Mono>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 960, ...card(gb * 0.6), padding: "26px 36px", opacity: math }}>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 500, fontSize: 36, color: c.muted }}>
          1,000,000,000 × ~9.6 bits
        </div>
        <div style={{ display: "flex", alignItems: "baseline", gap: 18, marginTop: 10, opacity: gb, transform: `scale(${lerp(0.85, 1, gb)})`, transformOrigin: "0 50%" }}>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 96, color: c.text, letterSpacing: -3 }}>≈ 1.2 GB</span>
          <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 54, color: c.accent }}>fits in RAM</span>
        </div>
      </div>
    </>
  );
};

/* ---------------------------------------------------------------- in the wild */
export const Real: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("real").startFrame;
  const tDisk = wf("real", "disk") - s0;
  const items = [
    { at: wf("real", "cassandra") - s0, label: "CASSANDRA", sub: "per SSTable", code: "bloom_filter_fp_chance = 0.01" },
    { at: wf("real", "hbase") - s0, label: "HBASE", sub: "per column family", code: "BLOOMFILTER => 'ROW'" },
    { at: wf("real", "bigtable") - s0, label: "BIGTABLE", sub: "Google, 2006 paper", code: "fewer disk seeks" },
  ];
  const skip = prog(f, tDisk, 10);
  return (
    <>
      <SceneTitle kicker="08 / IN THE WILD" title="Databases" accent="use it" />
      {items.map((it, i) => {
        const p = pop(f, it.at - 6, 170, 13);
        return (
          <div key={it.label} style={{ position: "absolute", left: 60, right: 60, top: 470 + i * 255, height: 220, ...card(skip * 0.5), padding: "24px 34px", opacity: p, transform: `translateX(${(1 - p) * 90}px) scale(${lerp(0.96, 1, p)})`, display: "flex", flexDirection: "column", justifyContent: "space-between" }}>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
              <div style={{ display: "flex", alignItems: "baseline", gap: 16 }}>
                <Mono size={30} color={c.accent} weight={700} spacing={4}>{it.label}</Mono>
                <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 38, color: c.text }}>{it.sub}</span>
              </div>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, color: c.bg, background: c.accent, padding: "4px 14px", borderRadius: 10, opacity: skip }}>SKIP DISK</span>
            </div>
            <div style={{ background: brand.t.code, borderRadius: 16, padding: "18px 24px", border: `1px solid ${ink(0.08)}` }}>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 500, fontSize: 34, color: c.amber }}>{it.code}</span>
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
    { at: wf("recap", "hash") - s0, n: "1", t: "HASH IT", s: "3 hash functions → 3 bits", col: c.accent },
    { at: wf("recap", "bits") - s0, n: "2", t: "CHECK THE BITS", s: "no database yet", col: c.accent },
    { at: wf("recap", "no") - s0, n: "3", t: "ANY ZERO → NO", s: "definitely not in the set", col: c.alt },
    { at: wf("recap", "maybe") - s0, n: "4", t: "ALL ONES → MAYBE", s: "then confirm in the DB", col: c.amber },
  ];
  return (
    <>
      <SceneTitle kicker="09 / RECAP" title="Four" accent="rules" />
      {rows.map((r, i) => {
        const p = pop(f, r.at - 4, 180, 13);
        const done = prog(f, r.at + 10, 10);
        return (
          <div key={r.n} style={{ position: "absolute", left: 60, right: 60, top: 470 + i * 195, height: 165, ...card(done * 0.6, r.col), display: "flex", alignItems: "center", gap: 30, padding: "0 36px", opacity: p, transform: `translateX(${(1 - p) * -90}px)` }}>
            <div style={{ width: 84, height: 84, borderRadius: 24, background: r.col, color: c.bg, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 48 }}>{r.n}</div>
            <div style={{ flex: 1 }}>
              <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 48, color: c.text, letterSpacing: -1 }}>{r.t}</div>
              <Mono size={26} color={c.muted}>{r.s}</Mono>
            </div>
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
  const tFollow = wf("cta", "follow") - s0;
  const q = pop(f, 2, 160, 14);
  const box = pop(f, 10, 170, 13);
  const text = "spam filter?";
  const typed = Math.floor(Math.max(0, f - (tComment + 2)) / 2);
  const caret = Math.floor(f / 8) % 2 === 0;
  const sendP = prog(f, tComment + 2 + text.length * 2 + 4, 10);
  return (
    <>
      <div style={{ position: "absolute", left: 60, right: 60, top: 268, opacity: q, transform: `translateY(${(1 - q) * 30}px)` }}>
        <Mono size={28} color={c.accent} weight={700} spacing={5}>10 / YOUR TURN</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 84, color: c.text, letterSpacing: -2.5, lineHeight: 1.02, marginTop: 14 }}>
          Where would you <br />
          <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 100 }}>use one?</span>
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
          <div style={{ width: 84, height: 84, borderRadius: 84, background: c.accent, display: "flex", alignItems: "center", justifyContent: "center", transform: `scale(${lerp(1, 1.12, sendP)})`, boxShadow: sendP > 0 ? `0 0 ${40 * sendP}px ${alpha(c.accent, 0.55)}` : "none" }}>
            <svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke={c.bg} strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round"><path d="M22 2L11 13M22 2l-7 20-4-9-9-4z" /></svg>
          </div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1010, display: "flex", justifyContent: "center", gap: 70 }}>
        <Icon f={f} at={tComment + 10} label="SAVE" d="M6 3h12v18l-6-4-6 4z" />
        <Icon f={f} at={tComment + 22} label="SHARE" d="M22 2L11 13M22 2l-7 20-4-9-9-4z" />
        <Icon f={f} at={tFollow - 2} label="FOLLOW" d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM19 8v6M22 11h-6" />
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 1235, textAlign: "center", opacity: prog(f, tFollow, 14) }}>
        <Mono size={32} color={c.accent} weight={700} spacing={3}>{brand.handle}</Mono>
      </div>
    </>
  );
};
