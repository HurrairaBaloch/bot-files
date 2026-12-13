import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { eInOut, lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { Badge, CtaScene, Headline, RealCards, RecapRows } from "../../../shared/Kit";
import { sceneOf, wf } from "../timeline";

const c = brand.color;

/* ------------------------------------------------------------ shared pieces */
type TokState = "plain" | "guess" | "ok" | "bad" | "fix" | "dim";
const Tok: React.FC<{ t: string; st: TokState; p?: number; size?: number }> = ({ t, st, p = 1, size = 40 }) => {
  const col = st === "ok" ? c.accent : st === "bad" ? c.red : st === "fix" ? c.alt : st === "guess" ? c.accent : c.text;
  const dashed = st === "guess";
  return (
    <span
      style={{
        display: "inline-flex", alignItems: "center", gap: 8, padding: "10px 18px", borderRadius: 14,
        fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, color: st === "dim" ? c.muted : col,
        background: st === "plain" || st === "dim" ? ink(0.06) : alpha(col, 0.14),
        border: `2.5px ${dashed ? "dashed" : "solid"} ${st === "plain" || st === "dim" ? ink(0.16) : col}`,
        opacity: p * (st === "dim" ? 0.4 : 1), transform: `scale(${lerp(0.6, 1, p)})`,
        textDecoration: st === "dim" ? "line-through" : "none", whiteSpace: "nowrap",
      }}
    >
      {t}
      {st === "ok" && <span style={{ fontSize: size * 0.8 }}>✓</span>}
      {st === "bad" && <span style={{ fontSize: size * 0.8 }}>✗</span>}
    </span>
  );
};

/** Big model: stacked layer slab with an optional sweep highlight. */
const BigModel: React.FC<{ x: number; y: number; w: number; h: number; sweep?: number; label?: string; sub?: string; glow?: number }> = ({ x, y, w, h, sweep = -1, label = "BIG MODEL", sub = "70B weights", glow = 0 }) => {
  const layers = 10;
  return (
    <div style={{ position: "absolute", left: x, top: y, width: w, height: h, ...card(glow), padding: "20px 26px", boxSizing: "border-box" }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline" }}>
        <Mono size={26} color={c.text} weight={700} spacing={4}>{label}</Mono>
        <Mono size={24} color={c.muted}>{sub}</Mono>
      </div>
      <div style={{ display: "flex", flexDirection: "column", gap: 7, marginTop: 16 }}>
        {Array.from({ length: layers }, (_, i) => {
          const hot = sweep >= 0 && Math.abs(sweep * (layers + 2) - 1 - i) < 1.2;
          const done = sweep >= 0 && sweep * (layers + 2) - 1 > i;
          return <div key={i} style={{ height: (h - 100 - 7 * (layers - 1)) / layers, borderRadius: 6, background: hot ? c.accent : done ? alpha(c.accent, 0.3) : ink(0.07), boxShadow: hot ? `0 0 24px ${alpha(c.accent, 0.6)}` : "none" }} />;
        })}
      </div>
    </div>
  );
};

const PROMPT = "The capital of France";
const GUESS = ["is", "Paris", ",", "a", "city"];

/* ---------------------------------------------------------------------- 01 hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("hook").startFrame;
  const tFast = wf("hook", "faster") - s0;
  const t3 = wf("hook", "3x") - s0;
  const x3 = pop(f, t3 - 6, 190, 11);
  const lane = (label: string, n: number, col: string, burst: boolean, y: number) => (
    <div style={{ position: "absolute", left: 60, right: 60, top: y, height: 170, ...card(burst ? 0.35 : 0, col), padding: "18px 26px", boxSizing: "border-box" }}>
      <div style={{ display: "flex", justifyContent: "space-between" }}>
        <Mono size={24} color={col} weight={700} spacing={4}>{label}</Mono>
        <Mono size={24} color={c.muted}>{n} tokens</Mono>
      </div>
      <div style={{ display: "flex", gap: 8, marginTop: 18 }}>
        {Array.from({ length: 18 }, (_, i) => (
          <div key={i} style={{ flex: 1, height: 64, borderRadius: 8, background: i < n ? alpha(col, burst ? 0.75 : 0.45) : ink(0.05), border: `1.5px solid ${i < n ? col : ink(0.1)}` }} />
        ))}
      </div>
    </div>
  );
  const nSlow = Math.min(18, 2 + Math.floor(f / 10));
  const nFast = Math.min(18, 5 + Math.floor(f / 14) * 4);
  return (
    <>
      <Headline kicker="01 / FASTER LLMS" title="Speculative" accent="decoding" p={1} />
      {lane("NORMAL", nSlow, c.muted, false, 440)}
      {lane("SPECULATIVE", nFast, c.accent, true, 630)}
      <div style={{ position: "absolute", left: 60, right: 60, top: 830, height: 440, ...card(0.25 + x3 * 0.6), display: "flex", alignItems: "center", justifyContent: "center", gap: 40, boxSizing: "border-box", overflow: "hidden" }}>
        <svg width="190" height="190" viewBox="0 0 24 24" fill="none" stroke={c.accent} strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round" style={{ opacity: 0.9 }}>
          <path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z" />
        </svg>
        <div style={{ textAlign: "left", transform: `scale(${lerp(0.85, 1, x3)})` }}>
          <Mono size={40} color={c.muted} weight={700} spacing={8}>UP TO</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 230, color: c.text, letterSpacing: -8, lineHeight: 0.95 }}>
            3<span style={{ color: c.accent }}>×</span>
          </div>
          <div style={{ opacity: lerp(0.5, 1, prog(f, tFast - 4, 8)) }}>
            <Mono size={40} color={c.accent} weight={700} spacing={8}>FASTER</Mono>
          </div>
        </div>
      </div>
    </>
  );
};

/* ---------------------------------------------------------------------- 02 slow */
export const Slow: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("slow").startFrame;
  const tTok = wf("slow", "token") - s0;
  const tAll = wf("slow", "all") - s0;
  const tMem = wf("slow", "memory") - s0;
  const sweep = ((f - tAll + 6) / 22) % 1;
  const words = ["The", "capital", "of", "France", "is"];
  const mem = prog(f, tMem - 6, 12);
  return (
    <>
      <Headline kicker="02 / THE BOTTLENECK" title="One token" accent="at a time" p={prog(f, 0, 12)} />
      <BigModel x={60} y={440} w={520} h={540} sweep={f >= tAll - 6 ? sweep : -1} glow={f >= tAll - 6 ? 0.4 : 0} />
      <div style={{ position: "absolute", left: 610, right: 60, top: 440, height: 540, ...card(0), padding: "20px 24px", boxSizing: "border-box" }}>
        <Mono size={24} color={c.text} weight={700} spacing={4}>OUTPUT</Mono>
        <div style={{ display: "flex", flexDirection: "column", gap: 14, marginTop: 20, alignItems: "flex-start" }}>
          {words.map((w, i) => <Tok key={w} t={w} st="plain" size={34} p={pop(f, tTok - 6 + i * 12, 200, 14)} />)}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1010, height: 250, ...card(mem * 0.7, c.amber), padding: "24px 32px", boxSizing: "border-box", opacity: prog(f, tAll, 12) }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={26} color={c.text} weight={700} spacing={3}>GPU PER TOKEN</Mono>
          <Badge text="WAITING ON MEMORY" col={c.amber} p={pop(f, tMem - 4, 190, 12)} size={22} solid />
        </div>
        {[["MEMORY READS", 0.95, c.amber], ["MATH", 0.22, c.accent]].map(([l, v, col], i) => (
          <div key={i} style={{ display: "flex", alignItems: "center", gap: 20, marginTop: 22 }}>
            <div style={{ width: 230 }}><Mono size={24}>{l as string}</Mono></div>
            <div style={{ flex: 1, height: 34, borderRadius: 10, background: ink(0.06), overflow: "hidden" }}>
              <div style={{ width: `${(v as number) * 100 * prog(f, tAll + 4, 20)}%`, height: "100%", background: col as string }} />
            </div>
          </div>
        ))}
      </div>
    </>
  );
};

/* --------------------------------------------------------------------- 03 draft */
export const Draft: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("draft").startFrame;
  const tDraft = wf("draft", "draft") - s0;
  const tFive = wf("draft", "five") - s0;
  const tFast = wf("draft", "fast") - s0;
  const small = pop(f, tDraft - 8, 190, 12);
  return (
    <>
      <Headline kicker="03 / GUESS AHEAD" title="A tiny" accent="draft model" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 190, ...card(0), padding: "22px 28px", boxSizing: "border-box" }}>
        <Mono size={24} spacing={4}>PROMPT</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 60, color: c.text, marginTop: 14, letterSpacing: -1 }}>{PROMPT}…</div>
      </div>
      <div style={{ position: "absolute", left: 60, width: 330, top: 670, height: 330, ...card(small * 0.7), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 16, opacity: small, transform: `scale(${lerp(0.7, 1, small)})` }}>
        <svg width="110" height="110" viewBox="0 0 24 24" fill="none" stroke={c.accent} strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round"><rect x="5" y="5" width="14" height="14" rx="2" /><rect x="9" y="9" width="6" height="6" /><path d="M9 1v4M15 1v4M9 19v4M15 19v4M1 9h4M1 15h4M19 9h4M19 15h4" /></svg>
        <Mono size={30} color={c.text} weight={700} spacing={4}>DRAFT</Mono>
        <Mono size={24} color={c.muted}>~1B params</Mono>
      </div>
      <div style={{ position: "absolute", left: 420, right: 60, top: 670, height: 330, ...card(0), padding: "22px 24px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={24} color={c.text} weight={700} spacing={4}>GUESSES</Mono>
          <Badge text="5 TOKENS" size={22} p={pop(f, tFive - 4, 190, 12)} />
        </div>
        <div style={{ display: "flex", flexWrap: "wrap", gap: 12, marginTop: 22 }}>
          {GUESS.map((g, i) => <Tok key={i} t={g} st="guess" size={36} p={pop(f, tFive - 6 + i * 3, 220, 13)} />)}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1040, height: 220, display: "flex", gap: 30, opacity: prog(f, tFast - 6, 12) }}>
        {[["DRAFT", "fast · small", c.accent, 0.12], ["BIG", "slow · huge", c.muted, 1]].map(([l, s, col, w], i) => (
          <div key={i} style={{ flex: 1, ...card(i === 0 ? 0.6 : 0, col as string), padding: "22px 26px", boxSizing: "border-box" }}>
            <Mono size={26} color={col as string} weight={700} spacing={4}>{l as string}</Mono>
            <div style={{ marginTop: 16, height: 30, borderRadius: 10, background: ink(0.06), overflow: "hidden" }}>
              <div style={{ width: `${(w as number) * 100 * prog(f, tFast - 4, 16)}%`, height: "100%", background: col as string }} />
            </div>
            <div style={{ marginTop: 14 }}><Mono size={24}>{s as string}</Mono></div>
          </div>
        ))}
      </div>
    </>
  );
};

/* -------------------------------------------------------------------- 04 verify */
export const Verify: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("verify").startFrame;
  const tChecks = wf("verify", "checks") - s0;
  const tOne = wf("verify", "one") - s0;
  const tOne2 = wf("verify", "one", 1) - s0;
  const sweep = prog(f, tOne - 4, 26, eInOut);
  const timer = pop(f, tOne2 - 4, 190, 12);
  return (
    <>
      <Headline kicker="04 / VERIFY" title="Check all five in" accent="one pass" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, display: "flex", gap: 12, justifyContent: "center" }}>
        {GUESS.map((g, i) => <Tok key={i} t={g} st="guess" size={38} p={pop(f, tChecks - 8 + i * 2, 220, 13)} />)}
      </div>
      <svg width={1080} height={120} style={{ position: "absolute", left: 0, top: 530 }}>
        {GUESS.map((_, i) => {
          const x = 220 + i * 160;
          const d = prog(f, tChecks + i * 2, 10);
          return <line key={i} x1={x} y1={10} x2={540 + (x - 540) * 0.4} y2={10 + 100 * d} stroke={c.accent} strokeWidth={4} opacity={d} strokeLinecap="round" />;
        })}
      </svg>
      <BigModel x={160} y={660} w={760} h={380} sweep={sweep > 0 && sweep < 1 ? sweep : -1} glow={sweep > 0 ? 0.5 : 0} sub="1 forward pass" />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1080, height: 180, ...card(timer * 0.7), display: "flex", alignItems: "center", justifyContent: "space-around", opacity: timer, transform: `translateY(${(1 - timer) * 30}px)` }}>
        <div style={{ textAlign: "center" }}>
          <Mono size={24} spacing={3}>CHECK 5 TOKENS</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: c.accent }}>1 pass</div>
        </div>
        <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 72, color: c.muted }}>≈</span>
        <div style={{ textAlign: "center" }}>
          <Mono size={24} spacing={3}>WRITE 1 TOKEN</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: c.text }}>1 pass</div>
        </div>
      </div>
    </>
  );
};

/* -------------------------------------------------------------------- 05 accept */
export const Accept: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("accept").startFrame;
  const tMatch = wf("accept", "match") - s0;
  const tKeep = wf("accept", "keep") - s0;
  const tWrong = wf("accept", "wrong") - s0;
  const tAway = wf("accept", "throws") - s0;
  const tRight = wf("accept", "right") - s0;
  const st = (i: number): TokState => {
    if (i < 3) return f >= tKeep - 4 + i * 4 ? "ok" : "guess";
    if (i === 3) return f >= tWrong - 4 ? (f >= tRight - 2 ? "dim" : "bad") : "guess";
    return f >= tAway - 2 ? "dim" : "guess";
  };
  const fix = pop(f, tRight - 4, 200, 12);
  const kept = [0, 1, 2].filter((i) => f >= tKeep - 4 + i * 4).length + (f >= tRight - 4 ? 1 : 0);
  const dropped = (f >= tWrong - 4 ? 1 : 0) + (f >= tAway - 2 ? 1 : 0);
  const cardsP = prog(f, 4, 12);
  return (
    <>
      <Headline kicker="05 / ACCEPT OR REJECT" title="Keep the" accent="matches" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 160, ...card(0), padding: "20px 28px", boxSizing: "border-box", opacity: prog(f, 0, 10) }}>
        <Mono size={24} spacing={4}>PROMPT</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 52, color: c.text, marginTop: 10 }}>{PROMPT}…</div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 640, height: 300, ...card(prog(f, tMatch - 4, 10) * 0.4), padding: "24px 26px", boxSizing: "border-box" }}>
        <Mono size={24} color={c.text} weight={700} spacing={4}>DRAFT GUESSES, CHECKED</Mono>
        <div style={{ display: "flex", flexWrap: "wrap", gap: 12, marginTop: 26, alignItems: "center" }}>
          {GUESS.map((g, i) => <Tok key={i} t={g} st={st(i)} size={38} />)}
        </div>
        <div style={{ display: "flex", gap: 12, marginTop: 20, alignItems: "center", opacity: fix }}>
          <Mono size={24} color={c.alt} weight={700}>BIG MODEL WRITES →</Mono>
          <Tok t="the" st="fix" size={38} p={fix} />
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 980, height: 280, display: "flex", gap: 24, opacity: cardsP }}>
        <div style={{ flex: 1, ...card(fix * 0.7), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", transform: `scale(${lerp(1, 1.04, fix)})` }}>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 120, color: c.accent, letterSpacing: -3 }}>+{kept}</span>
          <Mono size={24} spacing={3}>TOKENS IN 1 PASS</Mono>
        </div>
        <div style={{ flex: 1, ...card(dropped > 0 ? 0.5 : 0, c.red), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center" }}>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 120, color: dropped > 0 ? c.red : c.muted, letterSpacing: -3 }}>−{dropped}</span>
          <Mono size={24} spacing={3}>GUESSES DROPPED</Mono>
        </div>
      </div>
    </>
  );
};

/* --------------------------------------------------------------------- 06 twist */
const OUT = "The capital of France is Paris, the";
export const Twist: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("twist").startFrame;
  const tEx = wf("twist", "exactly") - s0;
  const tAlone = wf("twist", "alone") - s0;
  const tSame = wf("twist", "same") - s0;
  const tFaster = wf("twist", "faster") - s0;
  const panel = (label: string, col: string, p: number, y: number, ms: string) => (
    <div style={{ position: "absolute", left: 60, right: 60, top: y, height: 210, ...card(p > 0.5 ? 0.4 : 0, col), padding: "20px 28px", boxSizing: "border-box", opacity: p, transform: `translateX(${(1 - p) * -60}px)` }}>
      <div style={{ display: "flex", justifyContent: "space-between" }}>
        <Mono size={24} color={col} weight={700} spacing={4}>{label}</Mono>
        <Mono size={24} color={c.muted}>{ms}</Mono>
      </div>
      <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 52, color: c.text, marginTop: 22 }}>{OUT}</div>
    </div>
  );
  const eq = pop(f, tAlone - 2, 190, 12);
  return (
    <>
      <Headline kicker="06 / THE TWIST" title="Exactly the" accent="same output" p={prog(f, 0, 12)} />
      {panel("BIG MODEL ALONE", c.text, prog(f, 4, 12), 440, "slow")}
      <div style={{ position: "absolute", left: 0, right: 0, top: 665, textAlign: "center", opacity: eq, transform: `scale(${lerp(0.5, 1, eq)})` }}>
        <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 90, color: c.accent, lineHeight: 1 }}>=</span>
      </div>
      {panel("WITH A DRAFT MODEL", c.accent, prog(f, tEx, 12), 780, "faster")}
      <div style={{ position: "absolute", left: 0, right: 0, top: 1040, display: "flex", justifyContent: "center", gap: 20 }}>
        <Badge text="SAME QUALITY" solid p={pop(f, tSame - 4, 190, 12)} size={32} />
        <Badge text="JUST FASTER" col={c.alt} p={pop(f, tFaster - 4, 190, 12)} size={32} />
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 1150, textAlign: "center", opacity: prog(f, tFaster + 4, 12) }}>
        <Mono size={26} color={c.muted}>the big model approves every token</Mono>
      </div>
    </>
  );
};

/* --------------------------------------------------------------------- 07 speed */
export const Speed: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("speed").startFrame;
  const tCode = wf("speed", "code") - s0;
  const tMore = wf("speed", "more") - s0;
  const tPaper = wf("speed", "paper") - s0;
  const t2 = wf("speed", "2") - s0;
  const bars: [string, number, string][] = [["CODE", 0.9, c.accent], ["CHAT", 0.65, c.alt], ["CREATIVE", 0.4, c.muted]];
  const paper = pop(f, tPaper - 6, 180, 12);
  return (
    <>
      <Headline kicker="07 / HOW MUCH FASTER" title="Up to" accent="3× faster" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 400, ...card(0.2), padding: "26px 32px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={24} color={c.text} weight={700} spacing={4}>GUESSES ACCEPTED</Mono>
          <Badge text="PREDICTABLE = MORE" size={22} p={pop(f, tMore - 4, 190, 12)} />
        </div>
        {bars.map(([l, v, col], i) => (
          <div key={l} style={{ display: "flex", alignItems: "center", gap: 20, marginTop: 34, opacity: prog(f, 4 + i * 3, 10) }}>
            <div style={{ width: 220 }}><Mono size={28} color={c.text} weight={700}>{l}</Mono></div>
            <div style={{ flex: 1, height: 48, borderRadius: 12, background: ink(0.06), overflow: "hidden" }}>
              <div style={{ width: `${v * 100 * prog(f, tCode - 4 + i * 4, 22)}%`, height: "100%", background: col }} />
            </div>
          </div>
        ))}
        <div style={{ marginTop: 22, textAlign: "right" }}><Mono size={22} color={c.muted}>illustrative</Mono></div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 880, height: 380, ...card(paper * 0.7), padding: "28px 36px", boxSizing: "border-box", opacity: paper, transform: `translateY(${(1 - paper) * 40}px)` }}>
        <Mono size={24} spacing={4}>GOOGLE RESEARCH · ICML 2023</Mono>
        <div style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 48, color: c.text, marginTop: 14, lineHeight: 1.1 }}>Fast Inference from Transformers via Speculative Decoding</div>
        <div style={{ display: "flex", alignItems: "baseline", gap: 20, marginTop: 20, opacity: prog(f, t2 - 4, 10) }}>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 110, color: c.accent, letterSpacing: -3, lineHeight: 1 }}>2–3×</span>
          <Mono size={26} color={c.muted}>speedup, same outputs</Mono>
        </div>
      </div>
    </>
  );
};

/* ------------------------------------------------------------------------ outro */
export const Real: React.FC = () => {
  const s0 = sceneOf("real").startFrame;
  return (
    <RealCards
      kicker="08 / IN THE WILD"
      tagAt={wf("real", "overviews") - s0}
      items={[
        { at: wf("real", "llama.cpp") - s0, label: "LLAMA.CPP", sub: "draft model", tag: "FLAG", code: [["$ ", c.muted], ["llama-server ", c.text], ["--model-draft ", c.accent], ["d.gguf", c.text]] },
        { at: wf("real", "vllm") - s0, label: "VLLM", sub: "serving", tag: "SPEC", code: [['"num_speculative_tokens"', c.accent], [": 5", c.text]] },
        { at: wf("real", "google") - s0, label: "GOOGLE", sub: "Search", tag: "LIVE", code: [["AI Overviews ", c.accent], ["→ faster answers", c.text]] },
      ]}
    />
  );
};

export const Recap: React.FC = () => {
  const s0 = sceneOf("recap").startFrame;
  return (
    <RecapRows
      kicker="09 / RECAP"
      title="Four"
      accent="steps"
      rows={[
        { at: wf("recap", "draft") - s0, n: "1", t: "DRAFT A FEW TOKENS", s: "tiny model guesses ahead", col: c.accent },
        { at: wf("recap", "verify") - s0, n: "2", t: "VERIFY IN ONE PASS", s: "big model checks them all", col: c.accent },
        { at: wf("recap", "keep") - s0, n: "3", t: "KEEP THE MATCHES", s: "fix the first miss", col: c.alt },
        { at: wf("recap", "same") - s0, n: "4", t: "SAME OUTPUT", s: "2-3x faster, no quality loss", col: c.amber },
      ]}
    />
  );
};

export const Cta: React.FC = () => {
  const s0 = sceneOf("cta").startFrame;
  return <CtaScene kicker="10 / YOUR TURN" line1="Would you try it" accent="locally?" typedText="Yes, with Llama" tComment={wf("cta", "comment") - s0} tFollow={wf("cta", "follow") - s0} />;
};
