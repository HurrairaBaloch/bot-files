import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { clamp, eInOut, fmt, lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { Badge, CtaScene, Headline, RecapRows } from "../../../shared/Kit";
import { FloodOverload } from "../../../shared/styles";
import { sceneOf, wf } from "../timeline";

const c = brand.color;

/* deterministic pseudo-random */
const rnd = (seed: number) => {
  let s = (seed * 2654435761) >>> 0;
  s = (s * 1103515245 + 12345) >>> 0;
  return ((s >>> 8) & 0xffff) / 0xffff;
};

/** database cylinder icon */
const DbIcon: React.FC<{ col: string; size?: number }> = ({ col, size = 86 }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={col} strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    <ellipse cx="12" cy="5" rx="8" ry="3" />
    <path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5" />
    <path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3" />
  </svg>
);
const LockIcon: React.FC<{ col: string; size?: number }> = ({ col, size = 60 }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={col} strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
    <rect x="4" y="11" width="16" height="10" rx="2" />
    <path d="M8 11V7a4 4 0 0 1 8 0v4" />
  </svg>
);

/** Stream of request dots flowing down between y0 and y1. */
const Flow: React.FC<{ f: number; y0: number; y1: number; col: string; density: number; speed?: number; opacity?: number }> = ({ f, y0, y1, col, density, speed = 9, opacity = 1 }) => {
  const lanes = 9;
  const h = y1 - y0;
  return (
    <div style={{ position: "absolute", left: 0, right: 0, top: y0, height: h, overflow: "hidden", opacity }}>
      {Array.from({ length: lanes * 3 }, (_, i) => {
        const lane = i % lanes;
        if (rnd(i + 3) > density) return null;
        const x = 200 + lane * 85;
        const y = ((f * speed + rnd(i + 7) * h * 3) % (h + 40)) - 20;
        return <div key={i} style={{ position: "absolute", left: x, top: y, width: 18, height: 18, borderRadius: 18, background: col, boxShadow: `0 0 14px ${alpha(col, 0.7)}` }} />;
      })}
    </div>
  );
};

/** Load meter row inside the DB card. */
const Meter: React.FC<{ label: string; v: number; col: string; text: string }> = ({ label, v, col, text }) => (
  <div style={{ marginTop: 18 }}>
    <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 10 }}>
      <Mono size={24} color={c.muted} weight={700} spacing={3}>{label}</Mono>
      <Mono size={26} color={col} weight={700}>{text}</Mono>
    </div>
    <div style={{ height: 34, borderRadius: 12, background: ink(0.08), overflow: "hidden", border: `1.5px solid ${ink(0.14)}` }}>
      <div style={{ width: `${clamp(v) * 100}%`, height: "100%", background: col, boxShadow: `0 0 20px ${alpha(col, 0.5)}` }} />
    </div>
  </div>
);

/* ---------------------------------------------------------------------- 01 hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("hook").startFrame;
  const tDb = wf("hook", "database") - s0;
  const shake = f > tDb - 4 && f < tDb + 12 ? Math.sin(f * 2.2) * 5 * (1 - prog(f, tDb - 4, 16)) : 0;
  const down = pop(f, tDb - 4, 200, 11);
  return (
    <>
      <Headline kicker="01 / ONE EXPIRED KEY" title="Cache" accent="stampede" p={1} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 250, ...card(0.35, c.red), padding: "26px 36px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={26} spacing={4} color={c.text} weight={700}>CACHE · key "homepage"</Mono>
          <Badge text="TTL 0 s" col={c.red} size={24} />
        </div>
        <div style={{ display: "flex", alignItems: "baseline", gap: 26, marginTop: 22 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 118, color: c.red, letterSpacing: -4, lineHeight: 1, textShadow: `0 0 40px ${alpha(c.red, 0.4)}` }}>MISS</div>
          <Mono size={40} color={c.text} weight={700}>× 10,000/s</Mono>
        </div>
      </div>
      <Flow f={f} y0={700} y1={890} col={c.red} density={0.85} speed={12} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 900, height: 370, ...card(0.3 + down * 0.5, c.red), padding: "28px 36px", boxSizing: "border-box", transform: `translateX(${shake}px)` }}>
        <div style={{ display: "flex", alignItems: "center", gap: 26 }}>
          <DbIcon col={c.red} />
          <div style={{ flex: 1 }}>
            <Mono size={30} color={c.text} weight={700} spacing={4}>DATABASE</Mono>
            <div style={{ marginTop: 6 }}><Mono size={24} color={c.muted} weight={700} spacing={2}>same query, all at once</Mono></div>
          </div>
          <Badge text="DOWN" col={c.red} solid size={34} p={Math.max(0.85, down)} />
        </div>
        <Meter label="CPU" v={1} col={c.red} text="100%" />
        <Meter label="QUERIES / S" v={1} col={c.red} text="10,000" />
      </div>
    </>
  );
};

/* -------------------------------------------------------------- 02 normal day */
export const Normal: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("normal").startFrame;
  const tHot = wf("normal", "hot") - s0;
  const tReq = wf("normal", "10000") - s0;
  const tNone = wf("normal", "none") - s0;
  const hit = pop(f, tHot - 4, 180, 13);
  const req = pop(f, tReq - 3, 190, 12);
  const none = prog(f, tNone - 4, 12);
  return (
    <>
      <Headline kicker="02 / A NORMAL DAY" title="One hot" accent="key" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 330, ...card(0.2 + hit * 0.3), padding: "26px 36px", boxSizing: "border-box", opacity: prog(f, 0, 10) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={26} spacing={4} color={c.text} weight={700}>CACHE</Mono>
          <Badge text="HIT" col={c.accent} size={26} p={hit} />
        </div>
        <div style={{ marginTop: 24, display: "inline-block", padding: "14px 26px", borderRadius: 16, border: `2px solid ${c.accent}`, background: alpha(c.accent, 0.12), opacity: Math.max(0.4, hit), transform: `scale(${lerp(0.94, 1, hit)})` }}>
          <Mono size={40} color={c.accent} weight={700}>"homepage"</Mono>
        </div>
        <div style={{ display: "flex", alignItems: "baseline", gap: 18, marginTop: 24, opacity: req, transform: `translateY(${(1 - req) * 16}px)` }}>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 84, color: c.text, letterSpacing: -3, lineHeight: 1 }}>10,000</span>
          <Mono size={30} color={c.muted} weight={700}>requests / s</Mono>
        </div>
      </div>
      <Flow f={f} y0={780} y1={890} col={c.accent} density={0.12} opacity={prog(f, 4, 10)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 900, height: 360, ...card(0.05), padding: "28px 36px", boxSizing: "border-box", opacity: lerp(0.85, 1, prog(f, 0, 10)) }}>
        <div style={{ display: "flex", alignItems: "center", gap: 26 }}>
          <DbIcon col={alpha(c.accent, 0.7)} />
          <div style={{ flex: 1 }}>
            <Mono size={30} color={c.text} weight={700} spacing={4}>DATABASE</Mono>
            <div style={{ marginTop: 6 }}><Mono size={24} color={c.muted} weight={700} spacing={2}>resting</Mono></div>
          </div>
          <Badge text="QUIET" col={c.accent} size={26} p={none} />
        </div>
        <Meter label="CPU" v={0.04} col={c.accent} text="4%" />
        <Meter label="QUERIES / S" v={0.01} col={c.accent} text={none > 0 ? "≈ 1" : "1"} />
      </div>
    </>
  );
};

/* ---------------------------------------------------------------- 03 expires */
export const Expire: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("expire").startFrame;
  const tTtl = wf("expire", "ttl") - s0;
  const tOut = wf("expire", "out") - s0;
  const t200 = wf("expire", "200") - s0;
  const tMiss = wf("expire", "miss") - s0;
  const tEvery = wf("expire", "every") - s0;
  /* TTL counts down 3 → 0 between "TTL" and "out" */
  const ttl = 3 * (1 - prog(f, tTtl - 4, Math.max(8, tOut - tTtl + 4), (t) => t));
  const expired = f >= tOut;
  const rebuild = prog(f, t200 - 4, 220, (t) => t) * 0.35; /* rebuild crawls: never finishes on screen */
  const miss = prog(f, tEvery - 6, 14);
  const missBadge = pop(f, tMiss - 4, 200, 11);
  const missCount = Math.round(lerp(200, 2000, prog(f, tEvery - 4, Math.max(10, tMiss - tEvery + 10), eInOut)));
  const dbLoad = lerp(0.04, 0.82, miss);
  return (
    <>
      <Headline kicker="03 / THE TTL RUNS OUT" title="Then it" accent="expires" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 330, ...card(expired ? 0.45 : 0.2, expired ? c.red : c.accent), padding: "26px 36px", boxSizing: "border-box", opacity: prog(f, 0, 10) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={26} spacing={4} color={c.text} weight={700}>CACHE · "homepage"</Mono>
          <Badge text={expired ? "EXPIRED" : "TTL"} col={expired ? c.red : c.accent} size={24} />
        </div>
        <div style={{ display: "flex", alignItems: "baseline", gap: 18, marginTop: 18 }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 96, color: expired ? c.red : c.accent, lineHeight: 1 }}>{ttl.toFixed(1)} s</span>
          <Mono size={28} color={c.muted} weight={700}>left</Mono>
        </div>
        <div style={{ marginTop: 26, opacity: prog(f, t200 - 4, 10) }}>
          <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 10 }}>
            <Mono size={24} color={c.muted} weight={700} spacing={3}>REBUILD · 200 ms</Mono>
            <Mono size={24} color={c.amber} weight={700}>{Math.round(rebuild * 200)} ms</Mono>
          </div>
          <div style={{ height: 30, borderRadius: 12, background: ink(0.08), overflow: "hidden" }}>
            <div style={{ width: `${rebuild * 100}%`, height: "100%", background: c.amber }} />
          </div>
        </div>
      </div>
      <Flow f={f} y0={780} y1={890} col={miss > 0.2 ? c.red : c.accent} density={lerp(0.12, 0.9, miss)} speed={lerp(9, 12, miss)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 900, height: 360, ...card(miss * 0.5, c.red), padding: "28px 36px", boxSizing: "border-box", opacity: prog(f, 2, 10) }}>
        <div style={{ display: "flex", alignItems: "center", gap: 26 }}>
          <DbIcon col={miss > 0.3 ? c.red : alpha(c.accent, 0.7)} />
          <div style={{ flex: 1 }}>
            <Mono size={30} color={c.text} weight={700} spacing={4}>DATABASE</Mono>
            <div style={{ marginTop: 6 }}><Mono size={24} color={c.muted} weight={700} spacing={2}>{miss > 0.3 ? "every request lands here" : "resting"}</Mono></div>
          </div>
          <Badge text="MISS" col={c.red} solid size={30} p={missBadge} />
        </div>
        <Meter label="CPU" v={dbLoad} col={miss > 0.3 ? c.red : c.accent} text={`${Math.round(dbLoad * 100)}%`} />
        <Meter label="MISSES IN 200 MS" v={miss * (missCount / 2000)} col={c.red} text={miss > 0.05 ? fmt(missCount) : "0"} />
      </div>
    </>
  );
};

/* ------------------------------------------------------------------ 04 flood */
export const Flood: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("flood").startFrame;
  const tSame = wf("flood", "same") - s0;
  const tSlows = wf("flood", "slows") - s0;
  const tStall = wf("flood", "stalls") - s0;
  const tMore = wf("flood", "more") - s0;
  const load = lerp(0.6, 0.98, prog(f, 0, Math.max(10, tSame))) + 0.5 * prog(f, tSlows - 6, 16);
  const q = prog(f, 4, 12);
  const stall = prog(f, tStall - 6, 10);
  const more = prog(f, tMore - 6, 30);
  return (
    <>
      <FloodOverload title="SAME QUERY × 2,000" capacityLabel="DATABASE LOAD" capacityValue={load > 1 ? "OVER CAPACITY" : "2,000 queries"} clients={30} load={load} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 830, textAlign: "center", opacity: q }}>
        <Mono size={34} color={c.text} weight={700}>SELECT * FROM feed</Mono>
        <span style={{ marginLeft: 16 }}><Mono size={34} color={c.red} weight={700}>× {fmt(2000 + more * 1600)}</Mono></span>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1150, opacity: stall }}>
        <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 10 }}>
          <Mono size={24} color={c.muted} weight={700} spacing={3}>CACHE REBUILD</Mono>
          <Mono size={24} color={c.red} weight={700} spacing={3}>STALLED</Mono>
        </div>
        <div style={{ height: 30, borderRadius: 12, background: ink(0.08), overflow: "hidden", border: `1.5px solid ${alpha(c.red, 0.6)}` }}>
          <div style={{ width: "35%", height: "100%", background: c.amber, opacity: 0.6 + 0.4 * Math.sin(f / 3) }} />
        </div>
      </div>
    </>
  );
};

/* ---------------------------------------------------------------- 05 rehook */
export const Rehook: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("rehook").startFrame;
  const tFb = wf("rehook", "facebook") - s0;
  const tH = wf("rehook", "25") - s0;
  const tDel = wf("rehook", "deleting") - s0;
  const tAsk = wf("rehook", "asking") - s0;
  const hours = pop(f, tH - 4, 190, 12);
  const loopP = prog(f, tDel - 6, 14);
  const spin = Math.max(0, f - tDel) * 2.2;
  const steps = [
    { t: "DELETE KEY", at: tDel },
    { t: "CACHE MISS", at: tDel + 8 },
    { t: "QUERY DB", at: tAsk },
    { t: "DB ERROR", at: tAsk + 10 },
  ];
  return (
    <>
      <Headline kicker="05 / IT REALLY HAPPENED" title="Facebook," accent="2010" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 350, ...card(0.2 + hours * 0.4, c.red), padding: "26px 36px", boxSizing: "border-box", opacity: prog(f, 2, 10) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={26} spacing={4} color={c.text} weight={700}>SITE DOWN</Mono>
          <Badge text="SEP 23, 2010" col={c.muted} size={22} p={Math.max(0.5, prog(f, tFb - 4, 10))} />
        </div>
        <div style={{ marginTop: 18, height: 62, borderRadius: 16, background: ink(0.06), border: `1.5px solid ${ink(0.14)}`, display: "flex", alignItems: "center", gap: 16, padding: "0 22px" }}>
          <div style={{ width: 18, height: 18, borderRadius: 18, background: c.red, opacity: 0.6 + 0.4 * Math.sin(f / 4) }} />
          <Mono size={28} color={c.text} weight={700}>facebook.com</Mono>
          <span style={{ marginLeft: "auto" }}><Mono size={24} color={c.red} weight={700} spacing={2}>CAN'T BE REACHED</Mono></span>
        </div>
        <div style={{ display: "flex", alignItems: "baseline", gap: 22, marginTop: 14, opacity: hours, transform: `scale(${lerp(0.9, 1, hours)})`, transformOrigin: "left center" }}>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 130, color: c.red, letterSpacing: -5, lineHeight: 1 }}>~2.5</span>
          <Mono size={44} color={c.text} weight={700}>hours</Mono>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 815, height: 445, ...card(loopP * 0.3, c.red), opacity: Math.max(prog(f, 6, 12) * 0.6, loopP) }}>
        <div style={{ position: "absolute", left: 36, top: 28 }}><Mono size={24} color={c.muted} weight={700} spacing={4}>FEEDBACK LOOP</Mono></div>
        <svg width={960} height={445} style={{ position: "absolute", left: 0, top: 0 }}>
          <circle cx={480} cy={245} r={140} fill="none" stroke={alpha(c.red, 0.25)} strokeWidth={3} />
          <circle cx={480} cy={245} r={140} fill="none" stroke={c.red} strokeWidth={5} strokeDasharray="60 882" strokeDashoffset={-spin * 6} strokeLinecap="round" />
        </svg>
        {steps.map((s, i) => {
          const ang = -Math.PI / 2 + (i * Math.PI) / 2;
          const x = 480 + Math.cos(ang) * 140, y = 245 + Math.sin(ang) * 140;
          const p = pop(f, s.at - 4, 190, 13);
          return (
            <div key={s.t} style={{ position: "absolute", left: x, top: y, transform: `translate(-50%, -50%) scale(${lerp(0.9, 1, p)})`, opacity: Math.max(0.3, p) }}>
              <Badge text={s.t} col={i === 3 ? c.red : c.text} size={26} solid={i === 3} style={{ background: i === 3 ? c.red : brand.color.bg }} />
            </div>
          );
        })}
      </div>
    </>
  );
};

/* ------------------------------------------------------------- 06 fix: lock */
export const Lock: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("lock").startFrame;
  const tOne = wf("lock", "one", 1) - s0;
  const tLock = wf("lock", "lock") - s0;
  const tOther = wf("lock", "1999") - s0;
  const tStale = wf("lock", "stale") - s0;
  const one = pop(f, tOne - 4, 190, 12);
  const lock = pop(f, tLock - 4, 200, 11);
  const wait = prog(f, tOther - 4, 12);
  const stale = pop(f, tStale - 4, 190, 12);
  const N = 24;
  return (
    <>
      <Headline kicker="06 / FIX ONE" title="One" accent="rebuild" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 300, ...card(0.15), padding: "26px 36px", boxSizing: "border-box", opacity: prog(f, 0, 10) }}>
        <Mono size={24} color={c.muted} weight={700} spacing={4}>2,000 MISSES</Mono>
        <div style={{ display: "flex", flexWrap: "wrap", gap: 14, marginTop: 22, width: 620 }}>
          {Array.from({ length: N }, (_, i) => {
            const first = i === 0;
            const col = first ? c.accent : wait > 0.5 ? c.amber : c.red;
            return <div key={i} style={{ width: 56, height: 56, borderRadius: 56, background: alpha(col, first ? 0.5 : 0.18), border: `2px solid ${col}`, transform: `scale(${first ? 1 + one * 0.15 : 1})`, boxShadow: first && one > 0 ? `0 0 24px ${alpha(c.accent, 0.6)}` : "none" }} />;
          })}
        </div>
        <div style={{ position: "absolute", right: 40, top: 70, display: "flex", flexDirection: "column", alignItems: "center", gap: 10, opacity: lock, transform: `scale(${lerp(0.85, 1, lock)})` }}>
          <div style={{ width: 150, height: 150, borderRadius: 30, ...card(0.6), display: "flex", alignItems: "center", justifyContent: "center" }}>
            <LockIcon col={c.accent} size={84} />
          </div>
          <Mono size={24} color={c.accent} weight={700} spacing={3}>LOCK</Mono>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 770, height: 230, display: "flex", gap: 24 }}>
        <div style={{ flex: 1, ...card(one * 0.5), padding: "24px 28px", boxSizing: "border-box", opacity: Math.max(0.35, one) }}>
          <Mono size={22} color={c.muted} weight={700} spacing={3}>REBUILDS</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 96, color: c.accent, letterSpacing: -3, lineHeight: 1.1 }}>1</div>
          <Mono size={22} color={c.text} weight={700}>query to the DB</Mono>
        </div>
        <div style={{ flex: 1, ...card(wait * 0.4, c.amber), padding: "24px 28px", boxSizing: "border-box", opacity: Math.max(0.35, wait) }}>
          <Mono size={22} color={c.muted} weight={700} spacing={3}>THE OTHERS</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 96, color: c.amber, letterSpacing: -3, lineHeight: 1.1 }}>1,999</div>
          <Mono size={22} color={c.text} weight={700}>{stale > 0.5 ? "wait or get stale" : "wait"}</Mono>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1030, height: 230, ...card(0.1), padding: "26px 36px", boxSizing: "border-box", opacity: prog(f, 4, 12) }}>
        <div style={{ display: "flex", alignItems: "center", gap: 22 }}>
          <DbIcon col={c.accent} size={64} />
          <Mono size={28} color={c.text} weight={700} spacing={4}>DATABASE</Mono>
          <div style={{ marginLeft: "auto" }}><Badge text="CALM" col={c.accent} size={26} p={Math.max(0.001, prog(f, tLock, 12))} /></div>
        </div>
        <Meter label="CPU" v={lerp(0.82, 0.06, prog(f, tLock - 2, 30, eInOut))} col={prog(f, tLock - 2, 30) > 0.5 ? c.accent : c.red} text={`${Math.round(lerp(82, 6, prog(f, tLock - 2, 30, eInOut)))}%`} />
      </div>
    </>
  );
};

/* ------------------------------------------------------------ 07 fix: jitter */
export const Jitter: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("jitter").startFrame;
  const tRand = wf("jitter", "random") - s0;
  const tTog = wf("jitter", "together") - s0;
  const spread = prog(f, tRand - 4, 22, eInOut);
  const ok = pop(f, tTog - 4, 190, 12);
  const keys = ["homepage", "trending", "profile:42", "feed:7", "prices", "top-10"];
  const L = 330, W = 560;
  return (
    <>
      <Headline kicker="07 / FIX TWO" title="Add" accent="jitter" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 660, ...card(0.15), padding: "26px 36px", boxSizing: "border-box", opacity: prog(f, 0, 10) }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={24} color={c.text} weight={700} spacing={4}>WHEN EACH KEY EXPIRES</Mono>
          <Mono size={24} color={spread > 0.5 ? c.accent : c.red} weight={700}>{spread > 0.5 ? "TTL 300 s ± 30 s" : "TTL 300 s"}</Mono>
        </div>
        <div style={{ position: "absolute", left: L + W / 2, top: 100, bottom: 70, borderLeft: `2px dashed ${alpha(c.red, lerp(0.8, 0.15, spread))}` }} />
        {keys.map((k, i) => {
          const off = (rnd(i + 21) - 0.5) * W * 0.9 * spread;
          const x = L + W / 2 + off;
          const col = spread > 0.5 ? c.accent : c.red;
          return (
            <div key={k} style={{ position: "absolute", left: 36, right: 36, top: 110 + i * 78, height: 60 }}>
              <div style={{ position: "absolute", left: 0, top: 14 }}><Mono size={26} color={c.text} weight={700}>{k}</Mono></div>
              <div style={{ position: "absolute", left: L - 36, width: W, top: 28, height: 4, borderRadius: 2, background: ink(0.12) }} />
              <div style={{ position: "absolute", left: x - 36 - 18, top: 12, width: 36, height: 36, borderRadius: 36, background: alpha(col, 0.35), border: `2.5px solid ${col}`, boxShadow: `0 0 16px ${alpha(col, 0.5)}` }} />
            </div>
          );
        })}
        <div style={{ position: "absolute", left: 36, right: 36, bottom: 26, display: "flex", justifyContent: "space-between" }}>
          <Mono size={22} color={c.muted} weight={700}>270 s</Mono>
          <Mono size={22} color={c.muted} weight={700}>300 s</Mono>
          <Mono size={22} color={c.muted} weight={700}>330 s</Mono>
        </div>
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 1150, display: "flex", justifyContent: "center" }}>
        <Badge text={spread > 0.5 ? "NO MASS EXPIRY" : "ALL AT ONCE"} col={spread > 0.5 ? c.accent : c.red} solid size={32} p={Math.max(prog(f, 4, 10), ok)} />
      </div>
    </>
  );
};

/* ------------------------------------------------------------- 08 fix: early */
export const Early: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("early").startFrame;
  const tBefore = wf("early", "before") - s0;
  const tOld = wf("early", "old") - s0;
  const tServed = wf("early", "served") - s0;
  /* TTL bar drains from 100% to 20%, refresh fires at "before", then the bar refills */
  const drain = prog(f, 0, Math.max(12, tBefore), (t) => t);
  const refill = prog(f, tServed - 2, 16, eInOut);
  const ttl = lerp(lerp(1, 0.2, drain), 1, refill);
  const fire = pop(f, tBefore - 4, 200, 11);
  const rebuild = prog(f, tBefore, Math.max(10, tServed - tBefore), (t) => t);
  const old = prog(f, tOld - 4, 10);
  return (
    <>
      <Headline kicker="08 / FIX THREE" title="Refresh" accent="early" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 340, ...card(0.2), padding: "26px 36px", boxSizing: "border-box", opacity: prog(f, 0, 10) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={26} spacing={4} color={c.text} weight={700}>CACHE · "homepage"</Mono>
          <Badge text={refill > 0.5 ? "NEW VALUE" : "HIT"} col={c.accent} size={24} />
        </div>
        <div style={{ marginTop: 30, display: "flex", justifyContent: "space-between" }}>
          <Mono size={24} color={c.muted} weight={700} spacing={3}>TTL LEFT</Mono>
          <Mono size={26} color={c.accent} weight={700}>{Math.round(ttl * 300)} s</Mono>
        </div>
        <div style={{ position: "relative", marginTop: 12, height: 52, borderRadius: 16, background: ink(0.08), overflow: "hidden", border: `1.5px solid ${ink(0.14)}` }}>
          <div style={{ width: `${ttl * 100}%`, height: "100%", background: c.accent }} />
        </div>
        <div style={{ position: "relative", height: 70 }}>
          <div style={{ position: "absolute", left: "20%", top: 6, transform: "translateX(-50%)", opacity: fire }}>
            <Badge text="REFRESH HERE" col={c.amber} size={22} />
          </div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 810, height: 200, display: "flex", gap: 24 }}>
        <div style={{ flex: 1, ...card(old * 0.4), padding: "24px 28px", boxSizing: "border-box", opacity: Math.max(0.4, old) }}>
          <Mono size={22} color={c.muted} weight={700} spacing={3}>USERS GET</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 54, color: c.accent, letterSpacing: -1.5, marginTop: 14 }}>{refill > 0.5 ? "new value" : "old value"}</div>
        </div>
        <div style={{ flex: 1, ...card(fire * 0.3, c.amber), padding: "24px 28px", boxSizing: "border-box", opacity: Math.max(0.4, fire) }}>
          <Mono size={22} color={c.muted} weight={700} spacing={3}>BACKGROUND</Mono>
          <div style={{ marginTop: 22, height: 30, borderRadius: 12, background: ink(0.08), overflow: "hidden" }}>
            <div style={{ width: `${rebuild * 100}%`, height: "100%", background: c.amber }} />
          </div>
          <div style={{ marginTop: 10 }}><Mono size={22} color={c.text} weight={700}>{rebuild >= 1 ? "rebuilt" : "rebuilding…"}</Mono></div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1040, height: 220, ...card(0.1), display: "flex", alignItems: "center", justifyContent: "center", gap: 30, opacity: prog(f, 6, 12) }}>
        <Mono size={30} color={c.muted} weight={700} spacing={3}>CACHE MISSES</Mono>
        <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 110, color: c.accent, letterSpacing: -3, lineHeight: 1 }}>0</span>
      </div>
    </>
  );
};

/* ------------------------------------------------------------------ 09 recap */
export const Recap: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("recap").startFrame;
  return (
    <>
      <RecapRows
        kicker="09 / RECAP"
        title="Three"
        accent="fixes"
        rows={[
          { at: wf("recap", "lock") - s0, n: "1", t: "LOCK THE REBUILD", s: "1 query, not 2,000", col: c.accent },
          { at: wf("recap", "jitter") - s0, n: "2", t: "JITTER THE EXPIRY", s: "keys never expire together", col: c.alt },
          { at: wf("recap", "refresh") - s0, n: "3", t: "REFRESH EARLY", s: "rebuild before the TTL ends", col: c.amber },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1060, height: 200, ...card(0.1), display: "flex", alignItems: "center", justifyContent: "center", gap: 26, opacity: prog(f, 6, 12) }}>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 50, color: c.red }}>2,000 misses</span>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 50, color: c.muted }}>→</span>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 50, color: c.accent }}>1 query</span>
      </div>
    </>
  );
};

export const Cta: React.FC = () => {
  const s0 = sceneOf("cta").startFrame;
  return <CtaScene kicker="10 / YOUR TURN" line1="Has a stampede" accent="hit you?" typedText="Yes, on launch day" tComment={wf("cta", "comment") - s0} tFollow={wf("cta", "follow") - s0} />;
};
