import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { clamp, eInOut, lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { Badge, CtaScene, Headline, RecapRows } from "../../../shared/Kit";
import { LevelMetric } from "../../../shared/styles";
import { sceneOf, wf } from "../timeline";

const c = brand.color;

/** 30 day cells of one month; `down` = total downtime minutes drawn as red slivers spread over the days. */
const MonthStrip: React.FC<{ f: number; down: number; at?: number }> = ({ f, down, at = 0 }) => {
  const share = clamp(down / 43.2);
  return (
    <div style={{ display: "grid", gridTemplateColumns: "repeat(10, 1fr)", gap: 10 }}>
      {Array.from({ length: 30 }, (_, i) => {
        const p = prog(f, at + i * 0.4, 8);
        const bad = [3, 11, 17, 24].includes(i);
        return (
          <div key={i} style={{ height: 52, borderRadius: 10, background: alpha(c.accent, 0.16), border: `1.5px solid ${alpha(c.accent, 0.45)}`, position: "relative", overflow: "hidden", opacity: Math.max(p, at < 0 ? 1 : 0) }}>
            {bad && <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: `${share * 30}%`, background: c.red }} />}
          </div>
        );
      })}
    </div>
  );
};

const Bar: React.FC<{ v: number; col: string; h?: number }> = ({ v, col, h = 40 }) => (
  <div style={{ height: h, borderRadius: 14, background: ink(0.08), overflow: "hidden", border: `1.5px solid ${ink(0.14)}` }}>
    <div style={{ width: `${clamp(v) * 100}%`, height: "100%", background: col, boxShadow: `0 0 20px ${alpha(col, 0.45)}` }} />
  </div>
);

/* ---------------------------------------------------------------------- 01 hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("hook").startFrame;
  const t43 = wf("hook", "43") - s0;
  const big = pop(f, t43 - 4, 190, 11);
  return (
    <>
      <Headline kicker="01 / THREE NINES" title="Error" accent="budget" p={1} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 380, ...card(0.3 + big * 0.3, c.red), padding: "26px 36px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={26} spacing={4} color={c.text} weight={700}>UPTIME</Mono>
          <Badge text="SLO" col={c.accent} size={22} />
        </div>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 120, color: c.accent, letterSpacing: -4, lineHeight: 1, marginTop: 14 }}>99.9%</div>
        <div style={{ display: "flex", alignItems: "baseline", gap: 20, marginTop: 18, transform: `scale(${lerp(0.96, 1, big)})`, transformOrigin: "left center" }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: c.muted }}>=</span>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 96, color: c.red, letterSpacing: -3, lineHeight: 1, textShadow: `0 0 40px ${alpha(c.red, 0.4)}` }}>43 min</span>
          <Mono size={30} color={c.text} weight={700}>down / month</Mono>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 850, height: 420, ...card(0.15), padding: "26px 36px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 20 }}>
          <Mono size={24} color={c.text} weight={700} spacing={4}>ONE MONTH · 30 DAYS</Mono>
          <Mono size={24} color={c.red} weight={700}>■ downtime</Mono>
        </div>
        <MonthStrip f={f} down={43.2} at={-30} />
        <div style={{ marginTop: 22 }}><Mono size={24} color={c.muted} weight={700} spacing={2}>still "99.9% up"</Mono></div>
      </div>
    </>
  );
};

/* ---------------------------------------------------------------------- 02 math */
export const MathScene: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("math").startFrame;
  const tMin = wf("math", "43200") - s0;
  const tTenth = wf("math", "tenth") - s0;
  const t43 = wf("math", "43") - s0;
  const tErr = wf("math", "error") - s0;
  const tAllow = wf("math", "allowed") - s0;
  const r1 = pop(f, tMin - 4, 190, 12);
  const r2 = pop(f, tTenth - 4, 190, 12);
  const r3 = pop(f, t43 - 4, 190, 12);
  const eb = pop(f, tErr - 4, 190, 12);
  const allow = prog(f, tAllow - 4, 12);
  const row = (p: number, k: string, v: string, col: string) => (
    <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", opacity: Math.max(0.12, p), transform: `translateX(${(1 - p) * -30}px)`, marginTop: 18 }}>
      <Mono size={30} color={c.muted} weight={700}>{k}</Mono>
      <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 62, color: col }}>{v}</span>
    </div>
  );
  return (
    <>
      <Headline kicker="02 / THE MATH" title="Count the" accent="minutes" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 420, ...card(0.15 + r3 * 0.3), padding: "26px 36px", boxSizing: "border-box", opacity: prog(f, 0, 10) }}>
        <Mono size={24} color={c.text} weight={700} spacing={4}>30 DAYS × 24 H × 60 MIN</Mono>
        {row(r1, "one month", "43,200 min", c.text)}
        {row(r2, "× 0.1%", "÷ 1,000", c.text)}
        <div style={{ height: 2, background: ink(0.14), marginTop: 22, opacity: r3 }} />
        {row(r3, "allowed down", "43.2 min", c.accent)}
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 890, height: 370, ...card(eb * 0.5), padding: "28px 36px", boxSizing: "border-box", opacity: Math.max(prog(f, 6, 10) * 0.45, eb) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={26} color={c.text} weight={700} spacing={4}>ERROR BUDGET</Mono>
          <Badge text="= 1 − SLO" col={c.accent} size={24} p={eb} />
        </div>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 104, color: c.accent, letterSpacing: -3, lineHeight: 1, marginTop: 20 }}>43 min</div>
        <div style={{ marginTop: 22 }}><Bar v={1} col={c.accent} /></div>
        <div style={{ marginTop: 16, opacity: allow }}><Mono size={26} color={c.text} weight={700} spacing={2}>downtime you're allowed</Mono></div>
      </div>
    </>
  );
};

/* --------------------------------------------------------------------- 03 nines */
export const Nines: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("nines").startFrame;
  const tN4 = wf("nines", "9999") - s0;
  const t4 = wf("nines", "4") - s0;
  const tFive = wf("nines", "five") - s0;
  const t26 = wf("nines", "26") - s0;
  const rows = [
    { k: "99.9%", v: "43 min", w: 1, at: -20, vAt: -20, col: c.red },
    { k: "99.99%", v: "4.3 min", w: 0.1, at: tN4, vAt: t4, col: c.amber },
    { k: "99.999%", v: "26 s", w: 0.01, at: tFive, vAt: t26, col: c.accent },
  ];
  return (
    <>
      <Headline kicker="03 / ADD A NINE" title="99.9 vs" accent="99.99" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 600, ...card(0.15), padding: "26px 36px", boxSizing: "border-box", opacity: prog(f, 0, 10) }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={24} color={c.text} weight={700} spacing={4}>DOWNTIME PER MONTH</Mono>
          <Mono size={24} color={c.muted} weight={700}>each nine ÷ 10</Mono>
        </div>
        {rows.map((r) => {
          const p = r.at < 0 ? 1 : pop(f, r.at - 4, 190, 12);
          const v = r.vAt < 0 ? 1 : pop(f, r.vAt - 4, 190, 12);
          return (
            <div key={r.k} style={{ marginTop: 40, opacity: Math.max(0.15, p), transform: `translateY(${(1 - p) * 20}px)` }}>
              <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", marginBottom: 12 }}>
                <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 60, color: c.text, letterSpacing: -2 }}>{r.k}</span>
                <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 56, color: r.col, opacity: v }}>{r.v}</span>
              </div>
              <Bar v={r.w * v} col={r.col} h={34} />
            </div>
          );
        })}
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 1110, display: "flex", justifyContent: "center" }}>
        <Badge text="ONE MORE NINE = 10× LESS" col={c.accent} solid size={30} p={pop(f, tN4 + 6, 190, 12)} />
      </div>
    </>
  );
};

/* ------------------------------------------------------------------- 04 rehook */
export const Rehook: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("rehook").startFrame;
  const tNo = wf("rehook", "no") - s0;
  const tG = wf("rehook", "googles") - s0;
  const tWrong = wf("rehook", "wrong") - s0;
  const strike = prog(f, tNo - 2, 8);
  const quote = pop(f, tG - 4, 170, 13);
  const wrong = prog(f, tWrong - 4, 10);
  return (
    <>
      <Headline kicker="04 / AIM HIGHER?" title="Why not" accent="100%?" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 330, ...card(strike * 0.5, c.red), display: "flex", alignItems: "center", justifyContent: "center", opacity: prog(f, 2, 10) }}>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 210, color: lerp(0, 1, strike) > 0.5 ? c.muted : c.text, letterSpacing: -8, lineHeight: 1 }}>100%</div>
        <div style={{ position: "absolute", left: 80, right: 80, top: 160, height: 14, borderRadius: 7, background: c.red, transform: `scaleX(${strike}) rotate(-8deg)`, transformOrigin: "left center", boxShadow: `0 0 20px ${alpha(c.red, 0.6)}` }} />
        <div style={{ position: "absolute", right: 40, top: 30, opacity: strike }}><Badge text="NO." col={c.red} solid size={34} /></div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 810, height: 450, ...card(quote * 0.35), padding: "36px 40px", boxSizing: "border-box", opacity: Math.max(prog(f, 6, 10) * 0.4, quote), transform: `scale(${lerp(0.96, 1, quote)})` }}>
        <Mono size={24} color={c.accent} weight={700} spacing={4}>GOOGLE · SRE BOOK</Mono>
        <div style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 66, color: c.text, lineHeight: 1.12, marginTop: 24 }}>
          “100% is the <span style={{ color: wrong > 0.5 ? c.red : c.text }}>wrong</span> reliability target for basically everything.”
        </div>
      </div>
    </>
  );
};

/* -------------------------------------------------------------------- 05 spend */
export const Spend: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("spend").startFrame;
  const tDep = wf("spend", "deploys") - s0;
  const tExp = wf("spend", "experiments") - s0;
  const tRisk = wf("spend", "risky") - s0;
  const tShip = wf("spend", "ship") - s0;
  const items = [
    { t: "DEPLOYS", cost: 8, at: tDep },
    { t: "EXPERIMENTS", cost: 7, at: tExp },
    { t: "RISKY CHANGES", cost: 6, at: tRisk },
  ];
  const spent = items.reduce((a, it) => a + it.cost * prog(f, it.at - 2, 14, eInOut), 0);
  const left = 43 - spent;
  const ship = pop(f, tShip - 4, 190, 12);
  return (
    <>
      <Headline kicker="05 / SPEND IT" title="Budget is" accent="for shipping" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 330, ...card(0.25), padding: "26px 36px", boxSizing: "border-box", opacity: prog(f, 0, 10) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={26} color={c.text} weight={700} spacing={4}>BUDGET LEFT</Mono>
          <Badge text="HEALTHY" col={c.alt} size={22} />
        </div>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 110, color: c.accent, letterSpacing: -4, lineHeight: 1, marginTop: 16 }}>{Math.round(left)} min</div>
        <div style={{ marginTop: 26 }}><Bar v={left / 43} col={c.accent} h={44} /></div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 800, display: "flex", flexDirection: "column", gap: 18 }}>
        {items.map((it) => {
          const p = pop(f, it.at - 4, 190, 12);
          return (
            <div key={it.t} style={{ height: 96, ...card(p * 0.3), display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 34px", opacity: Math.max(0.15, p), transform: `translateX(${(1 - p) * 40}px)` }}>
              <Mono size={30} color={c.text} weight={700} spacing={3}>{it.t}</Mono>
              <Mono size={30} color={c.amber} weight={700}>−{it.cost} min</Mono>
            </div>
          );
        })}
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 1170, display: "flex", justifyContent: "center" }}>
        <Badge text="FULL BUDGET = SHIP FAST" col={c.accent} solid size={32} p={Math.max(0.001, ship)} />
      </div>
    </>
  );
};

/* ------------------------------------------------------------------- 06 freeze */
export const Freeze: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("freeze").startFrame;
  const tZero = wf("freeze", "zero") - s0;
  const tExc = wf("freeze", "except") - s0;
  const tUntil = wf("freeze", "until") - s0;
  const drained = lerp(22 / 43, 1, prog(f, 4, Math.max(10, tZero - 4), eInOut));
  const left = Math.round(43 * (1 - drained));
  const exc = pop(f, tExc - 4, 190, 12);
  const until = pop(f, tUntil - 4, 190, 12);
  return (
    <>
      <LevelMetric level={3} total={5} name={until > 0.5 ? "FROZEN UNTIL BACK WITHIN SLO" : "99.9% SLO · 3 OF 5 NINES"} metricLabel="ERROR BUDGET LEFT" metricValue={`${left} min`} budgetLabel="THIS MONTH" budgetText={`${left} / 43 min`} drained={drained} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1022, height: 140, display: "flex", gap: 22 }}>
        <div style={{ flex: 1, ...card(exc * 0.3, c.red), padding: "18px 26px", boxSizing: "border-box", opacity: Math.max(0.35 * prog(f, 6, 10), exc) }}>
          <Mono size={22} color={c.muted} weight={700} spacing={3}>NEW FEATURES</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 50, color: c.red, marginTop: 10 }}>blocked</div>
        </div>
        <div style={{ flex: 1, ...card(exc * 0.3, c.alt), padding: "18px 26px", boxSizing: "border-box", opacity: Math.max(0.35 * prog(f, 6, 10), exc) }}>
          <Mono size={22} color={c.muted} weight={700} spacing={3}>URGENT FIXES</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 50, color: c.alt, marginTop: 10 }}>allowed</div>
        </div>
      </div>
    </>
  );
};

/* -------------------------------------------------------------------- 07 chain */
export const Chain: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("chain").startFrame;
  const tThree = wf("chain", "three") - s0;
  const t997 = wf("chain", "997") - s0;
  const t130 = wf("chain", "130") - s0;
  const deps = ["AUTH", "DATABASE", "PAYMENTS"];
  const draw = prog(f, tThree - 4, 16);
  const res = pop(f, t997 - 4, 190, 12);
  const big = pop(f, t130 - 4, 190, 11);
  const appX = 540, appY = 470;
  return (
    <>
      <Headline kicker="07 / THE CATCH" title="Your" accent="dependencies" p={prog(f, 0, 12)} />
      <svg width={1080} height={1920} style={{ position: "absolute", left: 0, top: 0 }}>
        {deps.map((d, i) => {
          const x = 200 + i * 340;
          return <line key={d} x1={appX} y1={appY + 60} x2={lerp(appX, x, draw)} y2={lerp(appY + 60, 660, draw)} stroke={alpha(c.accent, 0.6)} strokeWidth={3} />;
        })}
      </svg>
      <div style={{ position: "absolute", left: appX - 170, top: appY - 50, width: 340, height: 110, ...card(0.4), display: "flex", alignItems: "center", justifyContent: "center", opacity: prog(f, 0, 10) }}>
        <Mono size={34} color={c.text} weight={700} spacing={3}>YOUR APP</Mono>
      </div>
      {deps.map((d, i) => {
        const p = pop(f, tThree - 2 + i * 4, 190, 12);
        return (
          <div key={d} style={{ position: "absolute", left: 200 + i * 340 - 145, top: 660, width: 290, height: 170, ...card(0.15), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 10, opacity: Math.max(0.15, p), transform: `scale(${lerp(0.92, 1, p)})` }}>
            <Mono size={26} color={c.muted} weight={700} spacing={3}>{d}</Mono>
            <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 48, color: c.accent }}>99.9%</span>
          </div>
        );
      })}
      <div style={{ position: "absolute", left: 60, right: 60, top: 870, height: 390, ...card(0.2 + big * 0.4, c.red), padding: "26px 36px", boxSizing: "border-box", opacity: Math.max(prog(f, 6, 10) * 0.4, res) }}>
        <div style={{ display: "flex", alignItems: "baseline", gap: 22 }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 56, color: c.text }}>
            0.999<sup style={{ fontSize: 32, color: c.accent }}>3</sup> ≈
          </span>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 96, color: c.amber, letterSpacing: -3, opacity: res }}>99.7%</span>
        </div>
        <div style={{ display: "flex", alignItems: "baseline", gap: 22, marginTop: 30, opacity: big, transform: `scale(${lerp(0.92, 1, big)})`, transformOrigin: "left center" }}>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 130, color: c.red, letterSpacing: -5, lineHeight: 1, textShadow: `0 0 40px ${alpha(c.red, 0.4)}` }}>130 min</span>
          <Mono size={30} color={c.text} weight={700}>down / month</Mono>
        </div>
      </div>
    </>
  );
};

/* -------------------------------------------------------------------- 08 recap */
export const Recap: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("recap").startFrame;
  return (
    <>
      <RecapRows
        kicker="08 / RECAP"
        title="Three"
        accent="rules"
        rows={[
          { at: wf("recap", "count") - s0, n: "1", t: "COUNT THE MINUTES", s: "99.9% = 43 min a month", col: c.accent },
          { at: wf("recap", "spend") - s0, n: "2", t: "SPEND THE BUDGET", s: "ship while it's full", col: c.alt },
          { at: wf("recap", "freeze") - s0, n: "3", t: "FREEZE WHEN IT'S GONE", s: "only urgent fixes ship", col: c.red },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1060, height: 200, ...card(0.1), display: "flex", alignItems: "center", justifyContent: "center", gap: 26, opacity: prog(f, 6, 12) }}>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 50, color: c.text }}>budget = 1 − SLO</span>
      </div>
    </>
  );
};

export const Cta: React.FC = () => {
  const s0 = sceneOf("cta").startFrame;
  return <CtaScene kicker="09 / YOUR TURN" line1="How many nines" accent="do you need?" typedText="Four, for payments" tComment={wf("cta", "comment") - s0} tFollow={wf("cta", "follow") - s0} />;
};
