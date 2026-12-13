import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand } from "../../../brand";
import { clamp, lerp, pop, prog } from "../../../lib";
import { Badge, CtaScene, Headline, RecapRows } from "../../../shared/Kit";
import { card, Mono } from "../../../ui";
import { sceneOf, wf } from "../timeline";

const c = brand.color;

const better = (day: number) => Math.pow(1.01, day);
const worse = (day: number) => Math.pow(0.99, day);

const CHART = { x: 60, y: 500, w: 960, h: 720, pl: 100, pr: 48, pt: 36, pb: 64 };

const xOf = (day: number, days = 365, box = CHART) => box.pl + (day / days) * (box.w - box.pl - box.pr);
const yOf = (value: number, vmax: number, box = CHART) => box.pt + (1 - value / vmax) * (box.h - box.pt - box.pb);

const seriesPath = (upto: number, fn: (d: number) => number, vmax: number, days = 365, box = CHART) => {
  const end = Math.max(0, Math.min(days, upto));
  const step = end > 80 ? 3 : 1;
  const pts: string[] = [];
  for (let d = 0; d <= end; d += step) pts.push(`${xOf(d, days, box).toFixed(1)},${yOf(fn(d), vmax, box).toFixed(1)}`);
  if (end % step !== 0) pts.push(`${xOf(end, days, box).toFixed(1)},${yOf(fn(end), vmax, box).toFixed(1)}`);
  return pts.length ? `M ${pts.join(" L ")}` : "";
};

const Axis: React.FC<{ vmax: number; unit?: string; box?: typeof CHART; days?: number }> = ({ vmax, unit = "×", box = CHART, days = 365 }) => {
  const ticks = [0, 100, 200, 365].filter((d) => d <= days);
  const raw = vmax > 16 ? [0, 10, 20, 30, 37]
    : vmax > 8 ? [0, 2, 4, 6, 8, 10]
    : vmax > 3.5 ? [0, 1, 2, 3, 4]
    : vmax > 1.2 ? [0, 0.5, 1]
    : [0, 0.25, 0.5, 0.75, 1];
  const yTicks = raw.filter((v) => v <= vmax + 0.02);
  return (
    <svg width={box.w} height={box.h} style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}>
      {yTicks.map((v) => {
        const y = yOf(v, vmax, box);
        return (
          <g key={v}>
            <line x1={box.pl} y1={y} x2={box.w - box.pr} y2={y} stroke={alpha("#FFFFFF", 0.08)} strokeWidth={1.5} />
            <text x={box.pl - 12} y={y + 8} textAnchor="end" fill={c.muted} fontFamily={brand.font.mono} fontSize={20} fontWeight={600}>
              {Number.isInteger(v) ? v : v.toFixed(2)}{unit}
            </text>
          </g>
        );
      })}
      <line x1={box.pl} y1={yOf(0, vmax, box)} x2={box.w - box.pr} y2={yOf(0, vmax, box)} stroke={alpha("#FFFFFF", 0.22)} strokeWidth={2} />
      {ticks.map((d) => (
        <text key={d} x={xOf(d, days, box)} y={box.h - 18} textAnchor="middle" fill={c.muted} fontFamily={brand.font.mono} fontSize={20} fontWeight={600}>
          {d === 0 ? "DAY 0" : d}
        </text>
      ))}
    </svg>
  );
};

const Curve: React.FC<{
  upto: number; fn: (d: number) => number; vmax: number; color: string; width?: number;
  days?: number; box?: typeof CHART; dot?: boolean;
}> = ({ upto, fn, vmax, color, width = 7, days = 365, box = CHART, dot = true }) => {
  const d = Math.max(0, upto);
  const path = seriesPath(d, fn, vmax, days, box);
  const cx = xOf(d, days, box);
  const cy = yOf(fn(d), vmax, box);
  return (
    <svg width={box.w} height={box.h} style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}>
      {path && <path d={path} fill="none" stroke={alpha(color, 0.22)} strokeWidth={width + 10} strokeLinecap="round" strokeLinejoin="round" />}
      {path && <path d={path} fill="none" stroke={color} strokeWidth={width} strokeLinecap="round" strokeLinejoin="round" />}
      {dot && d > 0.2 && (
        <>
          <circle cx={cx} cy={cy} r={16} fill={alpha(color, 0.25)} />
          <circle cx={cx} cy={cy} r={8} fill={color} />
        </>
      )}
    </svg>
  );
};

const Marker: React.FC<{
  day: number; fn: (d: number) => number; vmax: number; label: string; sub?: string; color: string; p: number;
  days?: number; box?: typeof CHART;
}> = ({ day, fn, vmax, label, sub, color, p, days = 365, box = CHART }) => {
  if (p <= 0) return null;
  const x = xOf(day, days, box);
  const y = yOf(fn(day), vmax, box);
  const shift = x > box.w - 130 ? -130 : x < box.pl + 80 ? 10 : -70;
  return (
    <div
      style={{
        position: "absolute", left: x + shift, top: Math.max(8, y - 92), width: 140, opacity: p, transform: `translateY(${(1 - p) * 12}px) scale(${lerp(0.94, 1, p)})`,
        textAlign: shift < -90 ? "right" : "center", pointerEvents: "none",
      }}
    >
      <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 20, letterSpacing: 1.5, color }}>{label}</div>
      {sub && <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 28, color: c.text, letterSpacing: -0.5 }}>{sub}</div>}
      <div style={{ width: 2, height: 18, background: color, margin: "6px auto 0" }} />
    </div>
  );
};

/* ------------------------------------------------------------------ hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const pulse = 1 + Math.sin(f / 18) * 0.012;
  return (
    <>
      <div style={{ position: "absolute", left: 60, right: 60, top: 262 }}>
        <Mono size={28} color={c.accent} weight={700} spacing={5}>01 / LIFE</Mono>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 430, textAlign: "center", transform: `scale(${pulse})` }}>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 340, letterSpacing: -18, color: c.accent, lineHeight: 0.82, textShadow: `0 0 80px ${alpha(c.accent, 0.35)}` }}>
          1<span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, fontSize: 300, marginLeft: -8 }}>%</span>
        </div>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 86, color: c.text, letterSpacing: -2.5, marginTop: 20 }}>
          better every day
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1120, display: "flex", justifyContent: "center" }}>
        <Badge text="THE COMPOUND RULE" p={1} size={26} />
      </div>
    </>
  );
};

/* ---------------------------------------------------------------- answer */
export const Answer: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("answer").startFrame;
  const t37 = wf("answer", "thirty-seven") - s0;
  const tComp = wf("answer", "compounding") - s0;
  const rise = prog(f, t37 - 6, 30);
  const value = lerp(1, 37.78, rise);
  const shown = rise < 1 ? value.toFixed(1) : "37.8";
  const formula = pop(f, 4, 180, 14);
  const tag = pop(f, tComp - 2, 200, 12);
  return (
    <>
      <Headline kicker="02 / A YEAR LATER" title="In one year" accent="it compounds" p={f < t37 - 4 ? prog(f, 0, 10) : 1 - prog(f, t37 - 4, 8)} />
      <Headline kicker="02 / A YEAR LATER" title="You are" accent="37× better" p={prog(f, t37 - 4, 10)} />
      <div
        style={{
          position: "absolute", left: 60, right: 60, top: 520, height: 720, ...card(rise * 0.7),
          display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center",
        }}
      >
        <Mono size={28} color={c.muted} weight={700} spacing={4}>1.01 TO THE POWER OF 365</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 240, letterSpacing: -10, color: c.accent, lineHeight: 0.9, marginTop: 10, textShadow: `0 0 60px ${alpha(c.accent, 0.35 * rise)}` }}>
          {shown}<span style={{ fontSize: 140 }}>×</span>
        </div>
        <div style={{ opacity: formula, transform: `scale(${lerp(0.94, 1, formula)})`, marginTop: 8 }}>
          <Mono size={30} color={c.text} weight={700} spacing={2}>STARTING VALUE × {shown}</Mono>
        </div>
        <div style={{ marginTop: 28, opacity: tag, transform: `scale(${lerp(0.94, 1, tag)})` }}>
          <Badge text="COMPOUNDING" solid p={tag} size={30} />
        </div>
      </div>
    </>
  );
};

/* ----------------------------------------------------------------- idea */
export const Idea: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("idea").startFrame;
  const tFade = wf("idea", "fades") - s0;
  const tTiny = wf("idea", "Tiny") - s0;
  const showM = pop(f, 4, 180, 14);
  const fade = prog(f, tFade - 2, 20);
  const showT = pop(f, 8, 200, 12);
  const bricks = 8;
  return (
    <>
      <Headline kicker="03 / THE TRAP" title="Don't wait for" accent="motivation" p={prog(f, 0, 10)} />
      <div
        style={{
          position: "absolute", left: 60, width: 450, top: 540, height: 680, ...card(0.15),
          display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center",
          opacity: showM, transform: `translateY(${(1 - showM) * 24}px) scale(${lerp(0.95, 1, showM)})`,
          filter: `grayscale(${fade}) blur(${fade * 3}px)`,
        }}
      >
        <Mono size={24} color={c.muted} weight={700} spacing={3}>THE FEELING</Mono>
        <div style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 72, color: c.text, marginTop: 16, opacity: 1 - fade * 0.55 }}>Motivation</div>
        <div style={{ marginTop: 28, opacity: fade }}>
          <Badge text="IT FADES" col={c.red} solid p={fade} size={26} />
        </div>
      </div>
      <div
        style={{
          position: "absolute", right: 60, width: 450, top: 540, height: 680, ...card(showT * 0.55),
          padding: "40px 36px", opacity: showT, transform: `translateY(${(1 - showT) * 24}px) scale(${lerp(0.95, 1, showT)})`,
        }}
      >
        <Mono size={24} color={c.accent} weight={700} spacing={3}>THE WORK</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 56, color: c.text, letterSpacing: -1.5, margin: "12px 0 28px" }}>Tiny, daily</div>
        <div style={{ display: "flex", flexWrap: "wrap", gap: 12 }}>
          {Array.from({ length: bricks }, (_, i) => {
            const p = pop(f, tTiny + i * 3, 260, 14);
            return (
              <div
                key={i}
                style={{
                  width: 86, height: 86, borderRadius: 16, background: c.accent,
                  opacity: p, transform: `scale(${lerp(0.94, 1, p)})`,
                  boxShadow: `0 0 ${18 * p}px ${alpha(c.accent, 0.4)}`,
                }}
              />
            );
          })}
        </div>
        <div style={{ marginTop: 28 }}>
          <Badge text="IT STAYS" solid p={prog(f, tTiny + 16, 12)} size={26} />
        </div>
      </div>
    </>
  );
};

/* ---------------------------------------------------------- curve (math–year) */
export const CurveStage: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("math").startFrame;
  const tOne = wf("math", "one") - s0;
  const tDay1 = wf("curve", "one", 0) - s0;
  const tFlat = wf("curve", "flat") - s0;
  const t100 = wf("curve", "hundred") - s0;
  const t365 = wf("year", "sixty-five") - s0;
  const t37 = wf("year", "thirty-seven") - s0;

  const along = (from: number, a: number, b: number, to: number) =>
    lerp(a, b, clamp((f - from) / Math.max(1, to - from)));
  const days = f >= t100 ? along(t100, 100, 365, t365)
    : f >= tDay1 ? along(tDay1, 1, 100, t100)
    : along(tOne, 0, 1, tDay1);
  const vmax = Math.max(4, Math.min(40, better(days) * 1.22));

  const pA = f < tDay1 - 6 ? prog(f, 0, 12) : 1 - prog(f, tDay1 - 6, 8);
  const pB = f < tDay1 - 6 ? 0 : f < t100 - 4 ? prog(f, tDay1 - 6, 10) : 1 - prog(f, t100 - 4, 8);
  const pC = f < t100 - 4 ? 0 : f < t37 - 8 ? prog(f, t100 - 4, 10) : 1 - prog(f, t37 - 8, 8);
  const pD = f >= t37 - 8 ? prog(f, t37 - 8, 10) : 0;

  const m100 = pop(f, t100 - 2, 180, 14);
  const big = pop(f, t37 - 2, 200, 12);
  const formula = pop(f, tOne - 2, 200, 12);

  return (
    <>
      <Headline kicker="04 / THE MATH" title="Multiply by" accent="1.01" p={pA} />
      <Headline kicker="05 / DAY ONE" title="Looks" accent="flat" p={pB} />
      <Headline kicker="06 / DAY 100" title="The curve goes" accent="steep" p={pC} />
      <Headline kicker="07 / DAY 365" title="The line hits" accent="37×" p={pD} />

      <div style={{ position: "absolute", left: CHART.x, top: CHART.y, width: CHART.w, height: CHART.h, ...card(0.2), overflow: "hidden" }}>
        <Axis vmax={vmax} />
        <Curve upto={days} fn={better} vmax={vmax} color={c.accent} />
        <Marker day={1} fn={better} vmax={vmax} label="DAY 1" sub={`${better(1).toFixed(2)}×`} color={c.muted} p={prog(f, tFlat - 2, 10) * (1 - prog(f, t100, 12) * 0.35)} />
        <Marker day={100} fn={better} vmax={vmax} label="DAY 100" sub={`${better(100).toFixed(1)}×`} color={c.alt} p={m100} />
        <div style={{ position: "absolute", right: 28, top: 24, opacity: formula * (1 - big), transform: `scale(${lerp(0.94, 1, formula)})` }}>
          <Badge text="× 1.01 EACH DAY" p={formula * (1 - big)} size={22} />
        </div>
        <div
          style={{
            position: "absolute", left: 120, top: 28, opacity: big, transform: `scale(${lerp(0.94, 1, big)})`,
            fontFamily: brand.font.sans, fontWeight: 800, fontSize: 92, color: c.accent, letterSpacing: -3, lineHeight: 1,
            textShadow: `0 0 40px ${alpha(c.accent, 0.4)}`,
          }}
        >
          37.8×
        </div>
      </div>
    </>
  );
};

/* ----------------------------------------------------------------- down */
export const Down: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("down").startFrame;
  const tWorse = wf("down", "worse") - s0;
  const tZero = wf("down", "zero") - s0;
  const leftP = pop(f, 2, 180, 14);
  const rightP = pop(f, 8, 200, 12);
  const upDays = 365;
  const downDays = lerp(0, 365, prog(f, tWorse - 2, Math.max(1, tZero - (tWorse - 2) + 8), (t) => t));
  const boxL = { ...CHART, w: 456, h: 620, pl: 72, pr: 16, pt: 70, pb: 50 };
  const boxR = boxL;
  const zeroTag = pop(f, tZero - 2, 200, 12);
  return (
    <>
      <Headline kicker="08 / THE FLIP SIDE" title="One percent" accent="worse" p={prog(f, 0, 10)} />
      <div
        style={{
          position: "absolute", left: 60, top: 520, width: 456, height: 700, ...card(0.25),
          opacity: leftP, transform: `translateX(${(1 - leftP) * -40}px) scale(${lerp(0.95, 1, leftP)})`, overflow: "hidden",
        }}
      >
        <div style={{ position: "absolute", left: 24, top: 20, right: 24, display: "flex", justifyContent: "space-between", alignItems: "baseline" }}>
          <Badge text="1% BETTER" solid p={1} size={20} />
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 48, color: c.accent }}>37.8×</div>
        </div>
        <div style={{ position: "absolute", left: 0, top: 80, width: boxL.w, height: boxL.h }}>
          <Axis vmax={38} box={boxL} />
          <Curve upto={upDays} fn={better} vmax={38} color={c.accent} box={boxL} width={5} />
        </div>
      </div>
      <div
        style={{
          position: "absolute", right: 60, top: 520, width: 456, height: 700, ...card(rightP * 0.45, c.red),
          opacity: rightP, transform: `translateX(${(1 - rightP) * 40}px) scale(${lerp(0.95, 1, rightP)})`, overflow: "hidden",
        }}
      >
        <div style={{ position: "absolute", left: 24, top: 20, right: 24, display: "flex", justifyContent: "space-between", alignItems: "baseline" }}>
          <Badge text="1% WORSE" col={c.red} solid p={1} size={20} />
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 48, color: c.red, opacity: zeroTag, transform: `scale(${lerp(0.94, 1, zeroTag)})` }}>0.03×</div>
        </div>
        <div style={{ position: "absolute", left: 0, top: 80, width: boxR.w, height: boxR.h }}>
          <Axis vmax={1.05} unit="" box={boxR} />
          <Curve upto={downDays} fn={worse} vmax={1.05} color={c.red} box={boxR} width={5} />
        </div>
      </div>
    </>
  );
};

/* ----------------------------------------------------------- twist + do */
export const Streak: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("twist").startFrame;
  const tOne = wf("twist", "one") - s0;
  const tTwo = wf("twist", "two") - s0;
  const tHabit = wf("twist", "habit") - s0;
  const tStreak = wf("do", "streak") - s0;
  const tSmall = wf("do", "small") - s0;

  const healed = f >= tStreak - 4;
  const pTwistHead = f < tStreak - 8 ? prog(f, 0, 10) : 1 - prog(f, tStreak - 8, 8);
  const pDoHead = f >= tStreak - 8 ? prog(f, tStreak - 8, 10) : 0;

  const cols = 7;
  const rows = 6;
  const n = cols * rows;
  const missOne = 12;
  const missTwo = [18, 19];
  const gap = 14;
  const cell = 96;
  const gridW = cols * cell + (cols - 1) * gap;
  const gridH = rows * cell + (rows - 1) * gap;

  const fillAt = (i: number) => 8 + i * 3;

  return (
    <>
      <Headline kicker="09 / THE TWIST" title="Here's the" accent="twist" p={pTwistHead} />
      <Headline kicker="10 / WHAT TO DO" title="Protect the" accent="streak" p={pDoHead} />

      <div style={{ position: "absolute", left: (1080 - gridW) / 2, top: 530, width: gridW, height: gridH }}>
        {Array.from({ length: n }, (_, i) => {
          const isMiss1 = i === missOne;
          const isMiss2 = missTwo.includes(i);
          let kind: "fill" | "miss1" | "miss2" | "empty" = "empty";
          let appear = 0;

          if (!healed) {
            if (isMiss1) {
              kind = "miss1";
              appear = pop(f, tOne - 2, 220, 12);
            } else if (isMiss2) {
              kind = "miss2";
              appear = pop(f, tTwo - 2 + (i - missTwo[0]) * 4, 220, 12);
            } else if (i < missOne) {
              kind = "fill";
              appear = pop(f, fillAt(i), 260, 14);
            } else if (i > missOne && i < missTwo[0]) {
              kind = "fill";
              appear = pop(f, tOne + 6 + (i - missOne) * 3, 260, 14);
            } else {
              kind = "empty";
              appear = prog(f, tHabit - 4, 14) * 0.35;
            }
          } else {
            // Healthy streak: one allowed miss, everything else filled.
            kind = isMiss1 ? "miss1" : "fill";
            appear = pop(f, tStreak - 2 + (i % cols) * 2 + Math.floor(i / cols) * 2, 240, 14);
          }

          const col = kind === "fill" ? c.accent : kind === "miss1" ? c.amber : kind === "miss2" ? c.red : inkMuted();
          const solid = kind === "fill" || kind === "miss2" || (kind === "miss1" && !healed);
          const label = kind === "miss1" ? "1" : kind === "miss2" ? "2" : "";
          const pulse = healed && kind === "fill" && i === n - 1 ? pop(f, tSmall - 2, 200, 12) : 0;
          return (
            <div
              key={i}
              style={{
                position: "absolute",
                left: (i % cols) * (cell + gap),
                top: Math.floor(i / cols) * (cell + gap),
                width: cell, height: cell, borderRadius: 18,
                background: solid ? col : alpha(col, kind === "empty" ? 0.12 : 0.2),
                border: `2.5px solid ${alpha(col, kind === "empty" ? 0.35 : 1)}`,
                opacity: Math.max(appear, kind === "empty" ? 0.4 : 0),
                transform: `scale(${lerp(0.94, 1 + pulse * 0.08, Math.max(appear, 0.4))})`,
                boxShadow: kind === "fill" && appear > 0.6 ? `0 0 18px ${alpha(c.accent, 0.35)}` : "none",
                display: "flex", alignItems: "center", justifyContent: "center",
                fontFamily: brand.font.mono, fontWeight: 800, fontSize: 32, color: solid ? c.bg : col,
              }}
            >
              {label}
            </div>
          );
        })}
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1210, display: "flex", justifyContent: "center", gap: 18 }}>
        <Badge text="MISS ONE? FINE" col={c.amber} p={prog(f, tOne - 2, 10) * (healed ? 0.35 : 1)} size={22} />
        <Badge text="MISS TWO? THE HABIT" col={c.red} p={prog(f, tTwo - 2, 10) * (healed ? 0.35 : 1)} size={22} />
        <Badge text="SHOW UP SMALL" solid p={pop(f, tSmall - 2, 200, 12)} size={22} />
      </div>
    </>
  );
};

const inkMuted = () => c.muted;

/* ---------------------------------------------------------------- recap */
export const Recap: React.FC = () => {
  const s0 = sceneOf("recap").startFrame;
  return (
    <RecapRows
      kicker="11 / RECAP"
      title="Three"
      accent="moves"
      rows={[
        { at: wf("recap", "One") - s0, n: "1", t: "ONE PERCENT DAILY", s: "a small gain, every single day", col: c.accent },
        { at: wf("recap", "Compound") - s0, n: "2", t: "COMPOUND THE GAIN", s: "1.01 to the power of 365 ≈ 37×", col: c.alt },
        { at: wf("recap", "twice") - s0, n: "3", t: "NEVER SKIP TWICE", s: "one miss is fine — two becomes a habit", col: c.red },
      ]}
    />
  );
};

/* ------------------------------------------------------------------ cta */
export const Cta: React.FC = () => {
  const s0 = sceneOf("cta").startFrame;
  return (
    <CtaScene
      kicker="12 / YOUR TURN"
      line1="What's your"
      accent="one percent?"
      typedText="today: one page"
      tComment={wf("cta", "Comment") - s0}
      tFollow={wf("cta", "follow") - s0}
    />
  );
};
