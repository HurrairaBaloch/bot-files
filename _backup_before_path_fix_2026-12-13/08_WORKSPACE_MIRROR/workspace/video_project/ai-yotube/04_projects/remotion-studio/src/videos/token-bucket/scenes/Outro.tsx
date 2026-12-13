import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { lerp, pop, prog } from "../../../lib";
import { sceneOf, wf } from "../timeline";
import { card, Mono, SceneTitle } from "../../../ui";

const c = brand.color;

const Code: React.FC<{ parts: [string, string][] }> = ({ parts }) => (
  <span style={{ fontFamily: brand.font.mono, fontWeight: 500, fontSize: 32 }}>
    {parts.map(([t, col], i) => <span key={i} style={{ color: col }}>{t}</span>)}
  </span>
);

export const Real: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("real").startFrame;
  const items = [
    { at: wf("real", "amazon") - s0, label: "AMAZON API GW", sub: "token bucket, official", code: [["burst", c.alt], [" + ", c.muted], ["rate", c.amber], ["  =  limit", c.muted]] as [string, string][] },
    { at: wf("real", "envoy") - s0, label: "ENVOY", sub: "local rate limit", code: [["token_bucket", c.accent], [": { max: 20 }", c.muted]] as [string, string][] },
    { at: wf("real", "guava") - s0, label: "GUAVA", sub: "RateLimiter", code: [["RateLimiter", c.alt], [".create(", c.muted], ["10.0", c.amber], [")", c.muted]] as [string, string][] },
  ];
  const used = prog(f, wf("real", "bucket") - s0, 10);
  return (
    <>
      <SceneTitle kicker="08 / IN THE WILD" title="Used in" accent="production" />
      {items.map((it, i) => {
        const p = pop(f, it.at - 6, 170, 13);
        return (
          <div
            key={it.label}
            style={{
              position: "absolute", left: 60, right: 60, top: 470 + i * 250, height: 220, ...card(used * 0.5),
              padding: "22px 34px", opacity: p, transform: `translateX(${(1 - p) * 90}px) scale(${lerp(0.96, 1, p)})`,
              display: "flex", flexDirection: "column", justifyContent: "space-between",
            }}
          >
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
              <div style={{ display: "flex", alignItems: "baseline", gap: 16 }}>
                <Mono size={28} color={c.accent} weight={700} spacing={3}>{it.label}</Mono>
                <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 36, color: c.text }}>{it.sub}</span>
              </div>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, color: c.bg, background: c.accent, padding: "4px 12px", borderRadius: 10, opacity: used }}>TOKEN BUCKET</span>
            </div>
            <div style={{ background: brand.t.code, borderRadius: 16, padding: "16px 24px", border: `1px solid ${ink(0.08)}` }}>
              <Code parts={it.code} />
            </div>
          </div>
        );
      })}
    </>
  );
};

export const Recap: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("recap").startFrame;
  const rows = [
    { at: wf("recap", "bucket") - s0, n: "1", t: "GIVE EACH USER A BUCKET", s: "don't share one global limit", col: c.accent },
    { at: wf("recap", "token") - s0, n: "2", t: "SPEND A TOKEN PER REQUEST", s: "no token, no request", col: c.accent },
    { at: wf("recap", "refill") - s0, n: "3", t: "REFILL AT A RATE", s: "steady drip, burst when full", col: c.alt },
    { at: wf("recap", "reject") - s0, n: "4", t: "REJECT WHEN EMPTY", s: "HTTP 429, server stays up", col: c.amber },
  ];
  return (
    <>
      <SceneTitle kicker="09 / RECAP" title="Four" accent="rules" />
      {rows.map((r) => {
        const p = pop(f, r.at - 4, 180, 13);
        const done = prog(f, r.at + 10, 10);
        return (
          <div
            key={r.n}
            style={{
              position: "absolute", left: 60, right: 60, top: 470 + (Number(r.n) - 1) * 195, height: 165, ...card(done * 0.6, r.col),
              display: "flex", alignItems: "center", gap: 30, padding: "0 36px", opacity: p, transform: `translateX(${(1 - p) * -90}px)`,
            }}
          >
            <div style={{ width: 84, height: 84, borderRadius: 24, background: r.col, color: c.bg, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 48, flexShrink: 0 }}>{r.n}</div>
            <div style={{ flex: 1 }}>
              <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: c.text, letterSpacing: -1, lineHeight: 1.1 }}>{r.t}</div>
              <Mono size={24} color={c.muted}>{r.s}</Mono>
            </div>
          </div>
        );
      })}
    </>
  );
};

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
  const text = "per user?";
  const typed = Math.floor(Math.max(0, f - (tComment + 2)) / 2);
  const caret = Math.floor(f / 8) % 2 === 0;
  const sendP = prog(f, tComment + 2 + text.length * 2 + 4, 10);
  return (
    <>
      <div style={{ position: "absolute", left: 60, right: 60, top: 268, opacity: q, transform: `translateY(${(1 - q) * 30}px)` }}>
        <Mono size={28} color={c.accent} weight={700} spacing={5}>10 / YOUR TURN</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 84, color: c.text, letterSpacing: -2.5, lineHeight: 1.02, marginTop: 14 }}>
          Where would you <br />
          <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 100 }}>put the limit?</span>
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
