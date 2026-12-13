/**
 * Optional presentation templates added 2026-11-14 from new reference Reels.
 * These are ADDITIVE. Existing videos do not import this file.
 * Safe area: x 60–1020, keep key type below y 230 and above y 1500.
 * Motion: ease-out, enter from scale 0.94 + fade — never scale(0).
 */
import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../brand";
import { lerp, pop, prog } from "../lib";
import { card, Mono } from "../ui";

const c = () => brand.color;

const enter = (p: number, from = 0.94) => ({
  opacity: p,
  transform: `translateY(${(1 - p) * 22}px) scale(${lerp(from, 1, p)})`,
});

/** Hook: a small "interview question" kicker, then the question with one accent phrase. From @engineeringwithmohit / @sys.design.101. */
export const InterviewHook: React.FC<{
  kicker?: string;
  question: string;
  accent?: string;
  after?: string;
}> = ({ kicker = "INTERVIEW QUESTION", question, accent, after }) => {
  const f = useCurrentFrame();
  const col = c();
  const k = prog(f, 0, 12);
  const q = prog(f, 8, 16);
  return (
    <>
      <div style={{ position: "absolute", left: 60, right: 60, top: 300, textAlign: "center", ...enter(k) }}>
        <Mono size={26} color={col.amber} weight={700} spacing={4}>?  {kicker}</Mono>
      </div>
      <div
        style={{
          position: "absolute", left: 60, right: 60, top: 400, textAlign: "center",
          fontFamily: brand.font.sans, fontWeight: 800, fontSize: 72, letterSpacing: -2.2,
          color: col.text, lineHeight: 1.12, ...enter(q),
        }}
      >
        {question}
        {accent ? (
          <>
            {" "}
            <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: col.accent, fontSize: 80 }}>
              {accent}
            </span>
          </>
        ) : null}
        {after ? ` ${after}` : null}
      </div>
    </>
  );
};

/** Full-bleed concept-name slam (RACE CONDITION / ATOMIC UPDATE). From @sys.design.101. */
export const TitleSlam: React.FC<{
  line1: string;
  line2?: string;
  sub?: string;
  tone?: "accent" | "bad" | "good";
}> = ({ line1, line2, sub, tone = "accent" }) => {
  const f = useCurrentFrame();
  const col = c();
  const color = tone === "bad" ? col.red : tone === "good" ? col.accent : col.accent;
  const p = pop(f, 2, 160, 14);
  const s = prog(f, 16, 12);
  return (
    <div
      style={{
        position: "absolute", left: 60, right: 60, top: 520, textAlign: "center",
        opacity: Math.max(p, 0.001),
        transform: `scale(${lerp(0.94, 1, p)})`,
      }}
    >
      <div
        style={{
          fontFamily: brand.font.sans, fontWeight: 800, fontSize: line2 ? 120 : 140,
          letterSpacing: -5, color, lineHeight: 0.92,
          textShadow: `0 0 60px ${alpha(color, 0.45)}`,
        }}
      >
        {line1}
        {line2 ? (
          <>
            <br />
            {line2}
          </>
        ) : null}
      </div>
      {sub ? (
        <div style={{ marginTop: 28, opacity: s, transform: `translateY(${(1 - s) * 16}px)` }}>
          <Mono size={26} color={col.muted} weight={700} spacing={4}>{sub}</Mono>
        </div>
      ) : null}
    </div>
  );
};

export type RaceActor = { name: string; item: string; detail: string; cta: string };
export type RacePhase = "idle" | "checking" | "conflict" | "resolved";

/**
 * Two users hitting the same scarce resource at once.
 * Drive `phase` from the parent (word timings) or let the built-in demo timeline run.
 * From @sys.design.101.
 */
export const DualActorRace: React.FC<{
  left: RaceActor;
  right: RaceActor;
  resourceLabel: string;
  resourceValue: string;
  conflictLabel?: string;
  /** If omitted, a short built-in timeline plays: idle → checking → conflict. */
  phase?: RacePhase;
  resolvedLeft?: string;
  resolvedRight?: string;
  resolvedValue?: string;
}> = ({
  left, right, resourceLabel, resourceValue,
  conflictLabel = "1 item  ·  2 orders",
  phase, resolvedLeft, resolvedRight, resolvedValue,
}) => {
  const f = useCurrentFrame();
  const col = c();
  const auto: RacePhase = f < 28 ? "idle" : f < 70 ? "checking" : "conflict";
  const ph = phase ?? auto;
  const inP = prog(f, 0, 14);
  const fail = ph === "conflict";
  const ok = ph === "resolved";
  const mid = fail ? col.red : ok ? col.accent : col.accent;

  const Actor = ({ side, actor, result }: { side: "left" | "right"; actor: RaceActor; result?: string }) => {
    const isLeft = side === "left";
    const shift = (1 - inP) * (isLeft ? -80 : 80);
    const press = ph === "checking" || fail || ok ? 1 : 0;
    const win = ok && result && !/out|fail|denied|0 /i.test(result);
    const lose = (ok && result && !win) || (fail && true);
    return (
      <div
        style={{
          width: 300, ...card(fail ? 0.15 : press * 0.35, fail ? col.red : col.accent),
          padding: "22px 22px 20px", boxSizing: "border-box",
          opacity: inP, transform: `translateX(${shift}px) scale(${lerp(0.94, 1, inP)})`,
        }}
      >
        <Mono size={20} color={col.muted} weight={700} spacing={3}>{actor.name}</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 36, color: col.text, marginTop: 8, letterSpacing: -1 }}>{actor.item}</div>
        <Mono size={20} color={fail ? col.red : col.muted} style={{ marginTop: 6 }}>{result ?? actor.detail}</Mono>
        <div
          style={{
            marginTop: 18, height: 64, borderRadius: 16,
            background: lose && ok ? alpha(col.red, 0.2) : col.amber,
            color: lose && ok ? col.red : col.bg,
            display: "flex", alignItems: "center", justifyContent: "center",
            fontFamily: brand.font.sans, fontWeight: 800, fontSize: 28, letterSpacing: -0.5,
            transform: `scale(${lerp(1, 0.96, press)})`,
          }}
        >
          {ok ? (win ? "Confirmed" : result ?? "Sold out") : actor.cta}
        </div>
      </div>
    );
  };

  return (
    <>
      <div style={{ position: "absolute", left: 60, right: 60, top: 300, display: "flex", justifyContent: "space-between", alignItems: "flex-start" }}>
        <Actor side="left" actor={left} result={ok ? resolvedLeft : fail ? "got it?" : undefined} />
        <Actor side="right" actor={right} result={ok ? resolvedRight : fail ? "got it?" : undefined} />
      </div>
      <div
        style={{
          position: "absolute", left: 390, width: 300, top: 720, textAlign: "center",
          ...enter(prog(f, 8, 14)),
        }}
      >
        <div
          style={{
            margin: "0 auto", width: 220, height: 160, borderRadius: "50% / 30%",
            border: `3px solid ${mid}`, background: alpha(mid, 0.1),
            display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center",
            boxShadow: fail ? `0 0 40px ${alpha(col.red, 0.35)}` : `0 0 28px ${alpha(col.accent, 0.2)}`,
          }}
        >
          <Mono size={18} color={col.muted} weight={700} spacing={3}>{resourceLabel}</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: mid, letterSpacing: -1, marginTop: 4 }}>
            {ok && resolvedValue ? resolvedValue : resourceValue}
          </div>
        </div>
      </div>
      {(fail || ok) && (
        <div
          style={{
            position: "absolute", left: 60, right: 60, top: 980, textAlign: "center",
            ...enter(prog(f, phase ? 0 : 70, 12)),
          }}
        >
          <span
            style={{
              display: "inline-block", fontFamily: brand.font.sans, fontWeight: 800, fontSize: 48,
              color: fail ? col.red : col.accent, letterSpacing: -1,
              background: alpha(fail ? col.red : col.accent, 0.12),
              border: `2px solid ${fail ? col.red : col.accent}`,
              padding: "12px 28px", borderRadius: 16,
            }}
          >
            {fail ? conflictLabel : (resolvedValue ?? "1 item  ·  1 order")}
          </span>
        </div>
      )}
    </>
  );
};

export type SideAnswer = { tag: string; title: string; lines: { text: string; color?: "text" | "accent" | "red" | "muted" | "amber" }[] };

/** Naive junior answer vs the senior one-liner, with a code card. From @sys.design.101 (15 LPA vs 45 LPA). */
export const WrongRightSplit: React.FC<{ wrong: SideAnswer; right: SideAnswer }> = ({ wrong, right }) => {
  const f = useCurrentFrame();
  const col = c();
  const wIn = pop(f, 2, 170, 13);
  const rIn = pop(f, 50, 170, 13);
  const dim = prog(f, 50, 14);

  const Block = ({ side, p, top, glow }: { side: SideAnswer; p: number; top: number; glow: "red" | "accent" }) => {
    const tone = glow === "red" ? col.red : col.accent;
    const colorOf = (k?: SideAnswer["lines"][0]["color"]) =>
      k === "accent" ? col.accent : k === "red" ? col.red : k === "muted" ? col.muted : k === "amber" ? col.amber : col.text;
    return (
      <div
        style={{
          position: "absolute", left: 60, right: 60, top, ...card(p * 0.4, tone),
          padding: "28px 34px", opacity: p, transform: `translateY(${(1 - p) * 30}px) scale(${lerp(0.94, 1, p)})`,
        }}
      >
        <Mono size={22} color={tone} weight={700} spacing={3}>{side.tag}</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: col.text, letterSpacing: -1, margin: "8px 0 18px" }}>{side.title}</div>
        <div style={{ background: brand.t.code, borderRadius: 16, padding: "16px 22px", border: `1px solid ${ink(0.08)}` }}>
          {side.lines.map((ln, i) => (
            <div key={i} style={{ fontFamily: brand.font.mono, fontWeight: 500, fontSize: 28, color: colorOf(ln.color), lineHeight: 1.45 }}>
              {ln.text}
            </div>
          ))}
        </div>
      </div>
    );
  };

  return (
    <>
      <div style={{ opacity: lerp(1, 0.45, dim) }}>
        <Block side={wrong} p={wIn} top={300} glow="red" />
      </div>
      <Block side={right} p={rIn} top={780} glow="accent" />
    </>
  );
};

/** Persistent LEVEL n / m rail plus a hero metric (99.9%, budget bar). From @_devoops. */
export const LevelMetric: React.FC<{
  level: number;
  total: number;
  name: string;
  metricLabel: string;
  metricValue: string;
  budgetLabel?: string;
  budgetText?: string;
  drained?: number; // 0..1 how empty the budget bar is
}> = ({ level, total, name, metricLabel, metricValue, budgetLabel, budgetText, drained }) => {
  const f = useCurrentFrame();
  const col = c();
  const rail = prog(f, 0, 12);
  const hero = pop(f, 8, 160, 14);
  const bar = prog(f, 24, 20);
  const empty = drained ?? Math.min(1, Math.max(0, (f - 18) / 40));
  const frozen = empty > 0.92;
  return (
    <>
      <div style={{ position: "absolute", left: 60, right: 60, top: 270, display: "flex", alignItems: "center", justifyContent: "space-between", ...enter(rail) }}>
        <Mono size={26} color={col.muted} weight={700} spacing={3}>LEVEL  {level}  /  {total}</Mono>
        <div style={{ display: "flex", gap: 8 }}>
          {Array.from({ length: total }, (_, i) => (
            <div
              key={i}
              style={{
                width: 28, height: 28, borderRadius: 8,
                border: `2px solid ${i < level ? col.accent : ink(0.2)}`,
                background: i < level ? alpha(col.accent, i === level - 1 ? 0.85 : 0.35) : "transparent",
              }}
            />
          ))}
        </div>
      </div>
      <div
        style={{
          position: "absolute", left: 60, right: 60, top: 380, height: 360, ...card(hero * 0.5),
          display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center",
          opacity: hero, transform: `scale(${lerp(0.94, 1, hero)})`,
        }}
      >
        <Mono size={26} color={col.muted} weight={700} spacing={4}>{metricLabel}</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 160, color: frozen ? col.red : col.accent, letterSpacing: -6, lineHeight: 1, marginTop: 8 }}>
          {metricValue}
        </div>
      </div>
      {budgetLabel && (
        <div style={{ position: "absolute", left: 60, right: 60, top: 780, opacity: bar, transform: `translateY(${(1 - bar) * 20}px)` }}>
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", marginBottom: 14 }}>
            <Mono size={26} color={col.muted} weight={700} spacing={3}>{budgetLabel}</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: frozen ? col.red : col.text }}>{budgetText}</div>
          </div>
          <div style={{ height: 56, borderRadius: 16, background: ink(0.08), overflow: "hidden", border: `2px solid ${frozen ? col.red : ink(0.16)}` }}>
            <div
              style={{
                width: `${Math.max(2, (1 - empty * bar) * 100)}%`, height: "100%",
                background: frozen ? alpha(col.red, 0.85) : `linear-gradient(90deg, ${col.accent}, ${col.alt})`,
              }}
            />
          </div>
          {frozen && (
            <div style={{ marginTop: 22, textAlign: "center" }}>
              <span
                style={{
                  display: "inline-block", fontFamily: brand.font.sans, fontWeight: 800, fontSize: 42,
                  color: col.bg, background: col.red, padding: "10px 28px", borderRadius: 14, letterSpacing: 2,
                  transform: `scale(${lerp(0.94, 1, prog(f, 58, 10))})`,
                }}
              >
                FREEZE
              </span>
            </div>
          )}
        </div>
      )}
      <div style={{ position: "absolute", left: 60, right: 60, top: 1180, opacity: prog(f, 10, 12) }}>
        <Mono size={28} color={col.accent} weight={700} spacing={2}>LVL {level}  ·  {name}</Mono>
      </div>
    </>
  );
};

/** Threshold slider with two failure modes (false accept vs false reject). From @engineeringwithmohit. */
export const TradeoffSlider: React.FC<{
  title: string;
  leftLabel: string;
  rightLabel: string;
  /** 0 = all the way left, 1 = right. Omit for a slow built-in sweep. */
  value?: number;
  lowCaption?: string;
  highCaption?: string;
}> = ({ title, leftLabel, rightLabel, value, lowCaption, highCaption }) => {
  const f = useCurrentFrame();
  const col = c();
  const head = prog(f, 0, 12);
  const auto = 0.15 + 0.7 * prog(f, 20, 70);
  const v = value ?? auto;
  const cap = v < 0.4 ? lowCaption : v > 0.7 ? highCaption : undefined;
  return (
    <>
      <div style={{ position: "absolute", left: 60, right: 60, top: 320, ...enter(head) }}>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: col.text, letterSpacing: -2, textAlign: "center" }}>{title}</div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 520, display: "flex", justifyContent: "space-between" }}>
        <Mono size={24} color={v < 0.4 ? col.red : col.muted} weight={700} spacing={2}>{leftLabel}</Mono>
        <Mono size={24} color={v > 0.7 ? col.amber : col.muted} weight={700} spacing={2}>{rightLabel}</Mono>
      </div>
      <div style={{ position: "absolute", left: 80, right: 80, top: 600, height: 10, borderRadius: 10, background: ink(0.16) }}>
        <div
          style={{
            position: "absolute", left: `calc(${v * 100}% - 28px)`, top: -23,
            width: 56, height: 56, borderRadius: 56, background: col.accent,
            boxShadow: `0 0 28px ${alpha(col.accent, 0.5)}`,
            transform: `scale(${lerp(0.94, 1, prog(f, 16, 12))})`,
          }}
        />
      </div>
      {cap && (
        <div
          style={{
            position: "absolute", left: 60, right: 60, top: 760, textAlign: "center",
            fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 48, color: v < 0.4 ? col.red : col.amber,
            ...enter(prog(f, 24, 10)),
          }}
        >
          {cap}
        </div>
      )}
    </>
  );
};

export type StatTile = { value: string; label: string };

/** Three (or more) big number tiles with an optional slam badge underneath. From @techbase.io. */
export const StatTiles: React.FC<{
  headline: string;
  tiles: StatTile[];
  badge?: string;
  badgeKicker?: string;
}> = ({ headline, tiles, badge, badgeKicker }) => {
  const f = useCurrentFrame();
  const col = c();
  const h = prog(f, 0, 12);
  const b = pop(f, 28, 170, 13);
  return (
    <>
      <div
        style={{
          position: "absolute", left: 60, right: 60, top: 300, textAlign: "center",
          fontFamily: brand.font.sans, fontWeight: 800, fontSize: 72, color: col.text, letterSpacing: -2, ...enter(h),
        }}
      >
        {headline}
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 460, display: "flex", gap: 22, justifyContent: "center" }}>
        {tiles.map((t, i) => {
          const p = pop(f, 8 + i * 6, 170, 13);
          return (
            <div
              key={t.label}
              style={{
                flex: 1, maxWidth: 300, height: 320, borderRadius: 36,
                background: brand.t.cardTop, border: `1.5px solid ${ink(0.14)}`,
                display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center",
                opacity: p, transform: `translateY(${(1 - p) * 28}px) scale(${lerp(0.94, 1, p)})`,
              }}
            >
              <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 120, color: col.accent, letterSpacing: -4, lineHeight: 1 }}>{t.value}</div>
              <Mono size={22} color={col.muted} weight={700} spacing={3} style={{ marginTop: 12 }}>{t.label}</Mono>
            </div>
          );
        })}
      </div>
      {badge && (
        <div
          style={{
            position: "absolute", left: 60, right: 60, top: 830, height: 200, borderRadius: 36,
            background: col.accent, color: col.bg,
            display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center",
            opacity: b, transform: `scale(${lerp(0.94, 1, b)})`,
          }}
        >
          {badgeKicker ? <Mono size={24} color={col.bg} weight={700} spacing={4}>{badgeKicker}</Mono> : null}
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 100, letterSpacing: -3, lineHeight: 1 }}>{badge}</div>
        </div>
      )}
    </>
  );
};

/** A "say this in the interview" recap card over a short checklist. From @sys.design.101 and @engineeringwithmohit. */
export const InterviewSayThis: React.FC<{
  kicker?: string;
  items: { title: string; sub: string; at?: number }[];
}> = ({ kicker = "SAY THIS IN THE INTERVIEW", items }) => {
  const f = useCurrentFrame();
  const col = c();
  const box = pop(f, 4, 170, 13);
  return (
    <div
      style={{
        position: "absolute", left: 60, right: 60, top: 360, ...card(box * 0.5),
        padding: "36px 40px", opacity: box, transform: `scale(${lerp(0.94, 1, box)})`,
      }}
    >
      <Mono size={22} color={col.accent} weight={700} spacing={3}>{kicker}</Mono>
      <div style={{ marginTop: 28, display: "flex", flexDirection: "column", gap: 28 }}>
        {items.map((it, i) => {
          const p = pop(f, (it.at ?? 16 + i * 16), 170, 13);
          return (
            <div key={it.title} style={{ opacity: p, transform: `translateX(${(1 - p) * -24}px)` }}>
              <div style={{ display: "flex", gap: 16, alignItems: "flex-start" }}>
                <div style={{ width: 28, height: 28, borderRadius: 8, background: col.accent, marginTop: 8, flexShrink: 0 }} />
                <div>
                  <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: col.text, letterSpacing: -1, lineHeight: 1.1 }}>{it.title}</div>
                  <Mono size={24} color={col.muted} style={{ marginTop: 6 }}>{it.sub}</Mono>
                </div>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};

export type StackLayer = { n: string; name: string };

/**
 * Vertical encapsulation stack: a payload travels through labeled layers.
 * From @_devoops (OSI 7 layers). Drive `active` (0 = top) from word timings, or let the built-in sweep run.
 */
export const LayerStack: React.FC<{
  layers: StackLayer[];
  /** 0-based from the top. Omit for a built-in downward sweep. */
  active?: number;
  payload?: string;
  broken?: number;
}> = ({ layers, active, payload, broken }) => {
  const f = useCurrentFrame();
  const col = c();
  const auto = Math.min(layers.length - 1, Math.floor(Math.max(0, f - 10) / 12));
  const idx = active ?? auto;
  const head = prog(f, 0, 12);
  const H = Math.min(118, Math.floor(720 / layers.length));
  return (
    <>
      <div style={{ position: "absolute", left: 160, right: 160, top: 300, ...enter(head) }}>
        {layers.map((ly, i) => {
          const on = i === idx;
          const isBroken = broken === i;
          const tone = isBroken ? col.red : on ? col.accent : ink(0.22);
          const p = pop(f, 4 + i * 3, 170, 13);
          return (
            <div
              key={ly.n}
              style={{
                height: H - 10, marginBottom: 10, borderRadius: 22,
                border: `2.5px solid ${tone}`,
                background: isBroken ? alpha(col.red, 0.16) : on ? alpha(col.accent, 0.18) : brand.t.cardTop,
                display: "flex", alignItems: "center", padding: "0 28px", gap: 22,
                opacity: p, transform: `translateY(${(1 - p) * 18}px) scale(${lerp(0.96, on ? 1 : 0.98, p)})`,
                boxShadow: on ? `0 0 28px ${alpha(tone, 0.35)}` : "none",
              }}
            >
              <div
                style={{
                  width: 64, height: 64, borderRadius: 18, flexShrink: 0,
                  background: tone, color: col.bg,
                  display: "flex", alignItems: "center", justifyContent: "center",
                  fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28,
                }}
              >
                {ly.n}
              </div>
              <div style={{ flex: 1, fontFamily: brand.font.sans, fontWeight: 800, fontSize: 36, color: col.text, letterSpacing: -1 }}>
                {ly.name}
              </div>
              {on && payload ? <Mono size={22} color={tone} weight={700} spacing={2}>{payload}</Mono> : null}
            </div>
          );
        })}
      </div>
    </>
  );
};

export type LbServer = { id: string; conns: number; health?: "up" | "slow" | "down" };

/**
 * Load-balancer board: a dispatcher and a row of backends, with connection counts and health.
 * From @kodekloud (round robin vs least connections). Pass `servers` and `algo` from the parent.
 */
export const LoadBalancerBoard: React.FC<{
  algo: string;
  servers: LbServer[];
  /** Which server is receiving the next request (0-based). Omit for a built-in cycle. */
  pointer?: number;
}> = ({ algo, servers, pointer }) => {
  const f = useCurrentFrame();
  const col = c();
  const auto = Math.floor(Math.max(0, f - 16) / 14) % Math.max(1, servers.length);
  const ptr = pointer ?? auto;
  const head = prog(f, 0, 12);
  const board = pop(f, 6, 170, 13);
  return (
    <>
      <div style={{ position: "absolute", left: 60, right: 60, top: 290, textAlign: "center", ...enter(head) }}>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 56, color: col.accent, letterSpacing: -1 }}>{algo}</div>
      </div>
      <div
        style={{
          position: "absolute", left: 300, right: 300, top: 400, height: 100, ...card(board * 0.5),
          display: "flex", alignItems: "center", justifyContent: "center", gap: 16,
          opacity: board, transform: `scale(${lerp(0.94, 1, board)})`,
        }}
      >
        <div style={{ width: 22, height: 22, borderRadius: 22, background: col.accent }} />
        <Mono size={26} color={col.text} weight={700} spacing={3}>LOAD BALANCER</Mono>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 560, display: "flex", gap: 18, justifyContent: "center" }}>
        {servers.map((s, i) => {
          const p = pop(f, 10 + i * 5, 170, 13);
          const health = s.health ?? "up";
          const tone = health === "down" ? col.red : health === "slow" ? col.amber : i === ptr ? col.accent : ink(0.22);
          const receiving = i === ptr && health !== "down";
          return (
            <div
              key={s.id}
              style={{
                flex: 1, maxWidth: 230, height: 420, borderRadius: 28,
                border: `2.5px solid ${tone}`, background: receiving ? alpha(col.accent, 0.12) : brand.t.cardTop,
                display: "flex", flexDirection: "column", alignItems: "center", padding: "22px 12px",
                opacity: p, transform: `translateY(${(1 - p) * 24}px) scale(${lerp(0.94, receiving ? 1.02 : 1, p)})`,
                boxShadow: receiving ? `0 0 24px ${alpha(col.accent, 0.3)}` : "none",
              }}
            >
              <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 52, color: tone, letterSpacing: -1 }}>{s.id}</div>
              <Mono size={20} color={health === "down" ? col.red : col.muted} weight={700} spacing={2} style={{ marginTop: 6 }}>
                {health === "down" ? "DOWN" : health === "slow" ? "SLOW" : "HEALTHY"}
              </Mono>
              <div style={{ flex: 1, width: "100%", display: "flex", flexWrap: "wrap", alignContent: "flex-start", gap: 8, padding: "20px 10px 0", justifyContent: "center" }}>
                {Array.from({ length: Math.max(0, s.conns + (receiving ? 1 : 0)) }, (_, k) => (
                  <div key={k} style={{ width: 22, height: 22, borderRadius: 6, background: health === "down" ? col.red : col.accent, opacity: 0.9 }} />
                ))}
              </div>
              <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 36, color: col.text }}>{s.conns + (receiving ? 1 : 0)}</div>
            </div>
          );
        })}
      </div>
    </>
  );
};

/**
 * Many clients hit one service; a capacity bar fills and trips OVERLOADED.
 * From @kodekloud (DoS vs DDoS). Drive `load` (0..1+, can exceed 1) or let it fill.
 */
export const FloodOverload: React.FC<{
  title?: string;
  capacityLabel?: string;
  capacityValue?: string;
  clients?: number;
  /** 0..1 is within budget; >1 overflows. Omit for a built-in fill. */
  load?: number;
}> = ({ title = "WHAT IS A DDoS?", capacityLabel = "CAPACITY", capacityValue = "2,000 req/s", clients = 12, load }) => {
  const f = useCurrentFrame();
  const col = c();
  const auto = Math.min(1.45, Math.max(0, (f - 6) / 42));
  const v = load ?? auto;
  const over = v > 1;
  const head = prog(f, 0, 12);
  const shown = Math.max(3, Math.round(clients * Math.min(1, 0.25 + v)));
  return (
    <>
      <div style={{ position: "absolute", left: 60, right: 60, top: 290, textAlign: "center", ...enter(head) }}>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 58, color: over ? col.red : col.text, letterSpacing: -1.5 }}>
          {over ? "SERVER OVERLOADED" : title}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 400, opacity: prog(f, 6, 12) }}>
        <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 10 }}>
          <Mono size={22} color={col.muted} weight={700} spacing={3}>{capacityLabel}</Mono>
          <Mono size={22} color={over ? col.red : col.text} weight={700} spacing={2}>{capacityValue}</Mono>
        </div>
        <div style={{ height: 54, borderRadius: 16, background: ink(0.1), overflow: "hidden", border: `2px solid ${over ? col.red : ink(0.16)}` }}>
          <div
            style={{
              width: `${Math.min(100, v * 100)}%`, height: "100%",
              background: over ? alpha(col.red, 0.9) : col.accent,
              boxShadow: over ? `0 0 24px ${alpha(col.red, 0.45)}` : "none",
            }}
          />
        </div>
      </div>
      <div style={{ position: "absolute", left: 80, right: 80, top: 520, display: "flex", flexWrap: "wrap", justifyContent: "center", gap: 18 }}>
        {Array.from({ length: shown }, (_, i) => {
          const p = pop(f, 8 + (i % 8) * 3, 180, 14);
          return (
            <div
              key={i}
              style={{
                width: 72, height: 72, borderRadius: 72,
                background: alpha(over ? col.red : col.accent, 0.18),
                border: `2px solid ${over ? col.red : col.accent}`,
                opacity: p, transform: `scale(${lerp(0.94, 1, p)})`,
              }}
            />
          );
        })}
      </div>
      <div
        style={{
          position: "absolute", left: 390, width: 300, top: 980, height: 140, ...card(over ? 0.4 : 0.2, over ? col.red : col.accent),
          display: "flex", alignItems: "center", justifyContent: "center",
          opacity: prog(f, 10, 12),
        }}
      >
        <Mono size={26} color={over ? col.red : col.accent} weight={700} spacing={3}>{over ? "TIMEOUT" : "SERVER"}</Mono>
      </div>
    </>
  );
};

export type GateTarget = { label: string; ok: boolean };

/**
 * A packet hits an inspection gate: some destinations pass, some are dropped, optional bypass.
 * From @app.engineering (Great Firewall). Drive `phase`: travel | inspect | verdict.
 */
export const FilterGate: React.FC<{
  source: string;
  gate: string;
  targets: GateTarget[];
  phase?: "travel" | "inspect" | "verdict";
  bypass?: string;
}> = ({ source, gate, targets, phase, bypass }) => {
  const f = useCurrentFrame();
  const col = c();
  const auto: "travel" | "inspect" | "verdict" = f < 24 ? "travel" : f < 48 ? "inspect" : "verdict";
  const ph = phase ?? auto;
  const srcP = prog(f, 0, 12);
  const gateP = pop(f, 10, 170, 13);
  const verdict = ph === "verdict";
  return (
    <>
      <div
        style={{
          position: "absolute", left: 330, width: 420, top: 320, height: 160, ...card(srcP * 0.4),
          display: "flex", alignItems: "center", justifyContent: "center",
          opacity: srcP, transform: `scale(${lerp(0.94, 1, srcP)})`,
        }}
      >
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: col.text, letterSpacing: -1 }}>{source}</div>
      </div>
      <div
        style={{
          position: "absolute", left: 240, right: 240, top: 560, height: 180,
          borderRadius: 28, border: `3px solid ${verdict ? col.amber : col.accent}`,
          background: alpha(verdict ? col.amber : col.accent, 0.12),
          display: "flex", alignItems: "center", justifyContent: "center",
          opacity: gateP, transform: `scale(${lerp(0.94, 1, gateP)})`,
          boxShadow: `0 0 30px ${alpha(verdict ? col.amber : col.accent, 0.3)}`,
        }}
      >
        <Mono size={28} color={verdict ? col.amber : col.accent} weight={700} spacing={4}>{gate}</Mono>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 800, display: "flex", gap: 16, justifyContent: "center" }}>
        {targets.map((t, i) => {
          const p = pop(f, (ph === "travel" ? 80 : 28) + i * 6, 170, 13);
          const tone = verdict ? (t.ok ? col.accent : col.red) : ink(0.25);
          return (
            <div
              key={t.label}
              style={{
                flex: 1, maxWidth: 300, height: 160, borderRadius: 24,
                border: `2.5px solid ${tone}`, background: verdict ? alpha(tone, 0.14) : brand.t.cardTop,
                display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 8,
                opacity: p, transform: `translateY(${(1 - p) * 22}px) scale(${lerp(0.94, 1, p)})`,
              }}
            >
              <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 36, color: col.text, letterSpacing: -0.5 }}>{t.label}</div>
              {verdict ? <Mono size={22} color={tone} weight={700} spacing={3}>{t.ok ? "PASS" : "BLOCKED"}</Mono> : null}
            </div>
          );
        })}
      </div>
      {bypass && verdict && (
        <div style={{ position: "absolute", left: 60, right: 60, top: 1000, textAlign: "center", ...enter(prog(f, 58, 12)) }}>
          <Mono size={24} color={col.alt} weight={700} spacing={3}>BYPASS  ·  {bypass}</Mono>
        </div>
      )}
    </>
  );
};

/**
 * Sliding-window encode: a token row, a later span is boxed and replaced by a (distance, length) pointer.
 * From @namitkumardev (how ZIP / LZ77 works). Optional before/after size bars.
 */
export const WindowEncode: React.FC<{
  tokens: string[];
  source: { start: number; len: number };
  repeat: { start: number; len: number };
  pointer: string;
  sizeFrom?: string;
  sizeTo?: string;
}> = ({ tokens, source, repeat, pointer, sizeFrom, sizeTo }) => {
  const f = useCurrentFrame();
  const col = c();
  const showSrc = prog(f, 8, 12);
  const showRep = prog(f, 22, 12);
  const showPtr = pop(f, 44, 170, 13);
  const shrink = prog(f, 10, 16);
  const cell = Math.min(78, Math.floor(900 / Math.max(8, tokens.length)));
  const inRange = (i: number, r: { start: number; len: number }) => i >= r.start && i < r.start + r.len;
  return (
    <>
      {(sizeFrom || sizeTo) && (
        <div style={{ position: "absolute", left: 60, right: 60, top: 300, display: "flex", gap: 24, ...enter(prog(f, 0, 12)) }}>
          <div style={{ flex: 1, ...card(0.2), padding: "22px 24px" }}>
            <Mono size={20} color={col.muted} weight={700} spacing={3}>BEFORE</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 56, color: col.text, marginTop: 6 }}>{sizeFrom}</div>
          </div>
          <div style={{ flex: 1, ...card(shrink * 0.4), padding: "22px 24px" }}>
            <Mono size={20} color={col.accent} weight={700} spacing={3}>AFTER</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 56, color: col.accent, marginTop: 6 }}>{sizeTo}</div>
          </div>
        </div>
      )}
      <div style={{ position: "absolute", left: 60, right: 60, top: sizeFrom ? 520 : 380, display: "flex", justifyContent: "center", gap: 8 }}>
        {tokens.map((ch, i) => {
          const p = pop(f, 2 + i * 2, 180, 14);
          const isSrc = inRange(i, source) && showSrc > 0.2;
          const isRep = inRange(i, repeat) && showRep > 0.2;
          const tone = isRep ? col.accent : isSrc ? col.alt : ink(0.18);
          const gone = isRep && showPtr > 0.6;
          return (
            <div
              key={i}
              style={{
                width: cell, height: cell, borderRadius: 14,
                border: `2px solid ${tone}`, background: isSrc || isRep ? alpha(tone, 0.16) : brand.t.cardTop,
                display: "flex", alignItems: "center", justifyContent: "center",
                fontFamily: brand.font.mono, fontWeight: 700, fontSize: 36, color: col.text,
                opacity: gone ? 0.15 : p, transform: `scale(${lerp(0.94, 1, p)})`,
              }}
            >
              {ch}
            </div>
          );
        })}
      </div>
      <div
        style={{
          position: "absolute", left: 60, right: 60, top: sizeFrom ? 680 : 540, textAlign: "center",
          opacity: showPtr, transform: `scale(${lerp(0.94, 1, showPtr)})`,
        }}
      >
        <div
          style={{
            display: "inline-block", background: col.accent, color: col.bg,
            fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, letterSpacing: -1.5,
            padding: "18px 36px", borderRadius: 24,
          }}
        >
          {pointer}
        </div>
      </div>
    </>
  );
};

type Pt = [number, number];

const toPath = (pts: Pt[], w: number, h: number) =>
  pts.map(([x, y], i) => `${i ? "L" : "M"}${(x * w).toFixed(1)},${((1 - y) * h).toFixed(1)}`).join(" ");

const along = (pts: Pt[], t: number, w: number, h: number): { x: number; y: number } => {
  const segs: { x: number; y: number; d: number }[] = [];
  let total = 0;
  for (let i = 1; i < pts.length; i++) {
    const x0 = pts[i - 1][0] * w, y0 = (1 - pts[i - 1][1]) * h;
    const x1 = pts[i][0] * w, y1 = (1 - pts[i][1]) * h;
    const d = Math.hypot(x1 - x0, y1 - y0);
    segs.push({ x: x0, y: y0, d });
    total += d;
  }
  let remain = Math.max(0, Math.min(1, t)) * total;
  for (let i = 1; i < pts.length; i++) {
    const s = segs[i - 1];
    if (remain <= s.d || i === pts.length - 1) {
      const u = s.d === 0 ? 1 : remain / s.d;
      const x1 = pts[i][0] * w, y1 = (1 - pts[i][1]) * h;
      return { x: s.x + (x1 - s.x) * u, y: s.y + (y1 - s.y) * u };
    }
    remain -= s.d;
  }
  return { x: pts[0][0] * w, y: (1 - pts[0][1]) * h };
};

const DROP_PTS: Pt[] = [[0, 1], [0.16, 0.98], [0.24, 0.9], [0.32, 0.42], [0.45, 0.16], [0.75, 0.12], [1, 0.12]];
const FLAT_PTS: Pt[] = [[0, 1], [0.35, 0.97], [0.7, 0.94], [1, 0.91]];

/**
 * A metric chart that can fall off a cliff or stay flat, with rider dots and an optional finish line.
 * From @doagenticly (retention graph: 100% → 12%, then a corrected "FLAT" curve).
 * `mode` can be driven from the parent; if omitted, a built-in drop plays after frame 20.
 */
export const DropGraph: React.FC<{
  mode?: "drop" | "flat";
  startValue?: string;
  endValue?: string;
  caption?: string;
  finishLine?: boolean;
  ghostDrop?: boolean;
  riders?: number;
}> = ({
  mode, startValue = "100%", endValue = "12%", caption = "STILL WATCHING",
  finishLine, ghostDrop, riders = 7,
}) => {
  const f = useCurrentFrame();
  const col = c();
  const auto: "drop" | "flat" = "drop";
  const md = mode ?? auto;
  const dropOn = md === "drop";
  const cliff = prog(f, 18, 8, (t) => t); // linear, the fall is a whip
  const fallen = dropOn && cliff > 0.15;
  const tone = fallen ? col.red : col.accent;
  const pts = dropOn ? DROP_PTS : FLAT_PTS;
  const draw = dropOn ? lerp(0.2, 1, prog(f, 2, 28, (t) => t)) : prog(f, 2, 20, (t) => t);
  const value = dropOn && fallen ? endValue : startValue;
  const cardIn = prog(f, 0, 12);
  const W = 880, H = 420;

  return (
    <div
      style={{
        position: "absolute", left: 100, width: W + 40, top: 400, height: H + 80,
        ...card(fallen ? 0.25 : 0.4, tone),
        padding: "28px 20px 20px", boxSizing: "border-box",
        opacity: cardIn, transform: `scale(${lerp(0.94, 1, cardIn)})`,
        borderColor: tone,
      }}
    >
      <div style={{ display: "flex", justifyContent: "space-between", padding: "0 16px 8px" }}>
        <Mono size={20} color={col.muted} weight={700} spacing={3}>Retention</Mono>
        <Mono size={18} color={col.muted} weight={700} spacing={2}>EXAMPLE</Mono>
      </div>
      <div style={{ position: "relative", width: W, height: H, margin: "0 auto" }}>
        <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
          <line x1="0" y1={H * 0.02} x2={W} y2={H * 0.02} stroke={ink(0.12)} strokeWidth="2" />
          <line x1="0" y1={H * 0.5} x2={W} y2={H * 0.5} stroke={ink(0.1)} strokeWidth="2" />
          {ghostDrop && !dropOn && (
            <path d={toPath(DROP_PTS, W, H)} fill="none" stroke={ink(0.22)} strokeWidth="3" strokeDasharray="8 8" />
          )}
          <path
            d={toPath(pts, W, H)}
            fill="none"
            stroke={tone}
            strokeWidth="6"
            strokeLinecap="round"
            strokeLinejoin="round"
            pathLength={1}
            strokeDasharray={1}
            strokeDashoffset={1 - draw}
          />
          {finishLine && (
            <g opacity={prog(f, 24, 10)}>
              {Array.from({ length: 8 }, (_, i) => (
                <rect key={i} x={W - 18} y={i * (H / 8)} width="18" height={H / 8} fill={i % 2 === 0 ? col.text : col.bg} />
              ))}
            </g>
          )}
        </svg>
        {Array.from({ length: riders }, (_, i) => {
          const t = (i / Math.max(1, riders - 1)) * Math.max(0.05, draw - 0.04);
          const p = along(pts, t, W, H);
          const vis = prog(f, 6 + i * 2, 8);
          return (
            <div
              key={i}
              style={{
                position: "absolute", left: p.x - 14, top: p.y - 14,
                width: 28, height: 28, borderRadius: 28, background: col.text,
                border: `3px solid ${col.bg}`, opacity: vis,
                boxShadow: `0 0 0 2px ${tone}`,
              }}
            />
          );
        })}
        <div style={{ position: "absolute", right: 24, top: 110, textAlign: "right" }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 100, color: tone, letterSpacing: -4, lineHeight: 1 }}>
            {value}
          </div>
          <Mono size={20} color={col.muted} weight={700} spacing={3}>{caption}</Mono>
        </div>
      </div>
    </div>
  );
};

/**
 * A rotated rubber-stamp that slams on with a short overshoot.
 * From @doagenticly (HOOK ✓, JAWAB DE DIYA, FLAT ✓, THE END, REHOOK).
 */
export const StampSlam: React.FC<{
  text: string;
  at?: number;
  rotate?: number;
  top?: number;
  align?: "left" | "center" | "right";
  inverse?: boolean;
}> = ({ text, at = 8, rotate = -9, top = 1080, align = "center", inverse }) => {
  const f = useCurrentFrame();
  const col = c();
  const raw = pop(f, at, 220, 11);
  const p = Math.min(1, raw);
  const left = align === "left" ? 80 : align === "right" ? undefined : 60;
  const right = align === "right" ? 80 : align === "left" ? undefined : 60;
  const bg = inverse ? col.bg : col.accent;
  const fg = inverse ? col.accent : col.bg;
  return (
    <div
      style={{
        position: "absolute", top, left, right,
        textAlign: align, pointerEvents: "none",
        opacity: p, transform: `scale(${lerp(0.94, 1, p)}) rotate(${rotate}deg)`,
      }}
    >
      <span
        style={{
          display: "inline-block",
          background: bg, color: fg,
          fontFamily: brand.font.sans, fontWeight: 800, fontSize: 72,
          letterSpacing: -2, lineHeight: 1, padding: "18px 32px", borderRadius: 18,
          border: inverse ? `4px solid ${col.accent}` : "none",
          boxShadow: `0 10px 0 ${ink(0.25)}, 0 0 28px ${alpha(col.accent, 0.35)}`,
        }}
      >
        {text}
      </span>
    </div>
  );
};

/**
 * Full-bleed accent punch: the whole frame flips to the accent colour for a short beat.
 * From @doagenticly (the lime "JAWAB DE DIYA" invert). Use as its own Sequence, not as a global theme change.
 */
export const AccentFlash: React.FC<{
  kicker?: string;
  line: string;
  stamp?: string;
}> = ({ kicker, line, stamp }) => {
  const f = useCurrentFrame();
  const col = c();
  const field = prog(f, 0, 6);
  const type = prog(f, 6, 10);
  return (
    <div
      style={{
        position: "absolute", inset: 0, background: col.accent,
        opacity: field,
      }}
    >
      {kicker ? (
        <div style={{ position: "absolute", left: 60, right: 60, top: 300, textAlign: "center", ...enter(type) }}>
          <Mono size={26} color={col.bg} weight={700} spacing={4}>{kicker}</Mono>
        </div>
      ) : null}
      <div
        style={{
          position: "absolute", left: 60, right: 60, top: 420, textAlign: "center",
          fontFamily: brand.font.sans, fontWeight: 800, fontSize: 88, color: col.bg,
          letterSpacing: -3, lineHeight: 1.05, ...enter(type),
        }}
      >
        {line}
      </div>
      {stamp ? <StampSlam text={stamp} at={16} top={900} inverse rotate={-8} /> : null}
    </div>
  );
};

/**
 * Film-strip of named beats with a playhead on the active step.
 * From @doagenticly (HOOK · DELAY · REHOOK · PAYOFF).
 */
export const FilmStrip: React.FC<{
  steps: string[];
  /** 0-based. Omit for a built-in walk. */
  active?: number;
}> = ({ steps, active }) => {
  const f = useCurrentFrame();
  const col = c();
  const auto = Math.min(steps.length - 1, Math.floor(Math.max(0, f - 6) / 18));
  const idx = active ?? auto;
  const inn = prog(f, 0, 12);
  return (
    <div
      style={{
        position: "absolute", left: 60, right: 60, top: 1180,
        display: "flex", gap: 0, opacity: inn, transform: `translateY(${(1 - inn) * 20}px)`,
        border: `3px solid ${ink(0.2)}`, borderRadius: 18, overflow: "hidden",
      }}
    >
      {steps.map((s, i) => {
        const on = i === idx;
        return (
          <div
            key={s}
            style={{
              flex: 1, padding: "22px 8px", textAlign: "center",
              background: on ? col.accent : brand.t.cardTop,
              borderLeft: i === 0 ? "none" : `2px solid ${ink(0.16)}`,
            }}
          >
            <Mono size={22} color={on ? col.bg : col.muted} weight={700} spacing={2}>{s}</Mono>
          </div>
        );
      })}
    </div>
  );
};
