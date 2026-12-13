import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { lerp, pop, prog } from "../../../lib";
import { Mono, card } from "../../../ui";
import { CtaScene, Headline } from "../../../shared/Kit";
import { AnalogyCard, Camera, CliffhangerCard, PushIn, SaveForInterview } from "../../../shared/ReelUpgrades";
import { InterviewSayThis, StampSlam } from "../../../shared/styles";
import { Chip, I, RedTag, Svg } from "../Parts";
import { sceneOf, wf } from "../timeline";

const c = brand.color;
const m1 = (x: number) => Math.min(1, Math.max(0, x));
const ROW = { s1: 445, s2: 1345, s3: 2245, tw: 3145, s4: 4045 };
type WFn = (sc: string, word: string, n?: number) => number;
type BP = { f: number; w: WFn };
const P = (f: number, at: number) => m1(pop(f, at - 2, 200, 13));

/* ------------------------------------------------------------ shared props */
/** One bucket cell. state 0 idle, 1 lit (accent), 2 red (collision), 3 alt. */
export const Bucket: React.FC<{ n: number; state?: number; w?: number; h?: number; glow?: number; p?: number; items?: string[] }> = ({ n, state = 0, w = 200, h = 96, glow = 0, p = 1, items = [] }) => {
  const col = state === 1 ? c.accent : state === 2 ? c.red : state === 3 ? c.alt : ink(0.28);
  return (
    <div style={{ width: w, height: h, borderRadius: 14, boxSizing: "border-box", border: `3px solid ${col}`, background: state === 2 ? "rgba(0,0,0,0.82)" : state === 0 ? brand.t.cardTop : alpha(col, 0.14),
      boxShadow: state !== 0 ? `0 0 ${10 + 22 * glow}px ${alpha(col, 0.3 + 0.35 * glow)}` : undefined, display: "flex", alignItems: "center", gap: 8, padding: "0 10px",
      opacity: m1(p), transform: `scale(${lerp(0.8, 1, m1(p))})` }}>
      <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 24, color: state === 0 ? c.muted : col, minWidth: 34, whiteSpace: "nowrap" }}>{n}</span>
      {items.map((t) => (
        <span key={t} style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 20, color: c.text, background: alpha(c.accent, 0.22), borderRadius: 8, padding: "4px 8px", whiteSpace: "nowrap" }}>{t}</span>
      ))}
    </div>
  );
};

/** 16-bucket grid (4 x 4). lit = bucket index to light. */
const Grid: React.FC<{ f: number; lit?: number; litState?: number; items?: Record<number, string[]>; popAt?: number; upTo?: number; cols?: number; n?: number; w?: number; h?: number; gap?: number }> = ({ f, lit = -1, litState = 1, items = {}, popAt, upTo = 0, cols = 4, n = 16, w = 200, h = 84, gap = 14 }) => (
  <div style={{ display: "grid", gridTemplateColumns: `repeat(${cols}, ${w}px)`, gap }}>
    {Array.from({ length: n }, (_, k) => (
      <Bucket key={k} n={k} w={w} h={h} state={k === lit ? litState : k < upTo ? 1 : 0} glow={k === lit ? 0.5 + 0.5 * Math.sin(f / 5) : 0} p={popAt === undefined ? 1 : P(f, popAt + k * 1.5)} items={items[k]} />
    ))}
  </div>
);

/** Key chip. */
const Key: React.FC<{ t: string; col?: string; size?: number; p?: number }> = ({ t, col = c.alt, size = 34, p = 1 }) => (
  <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: size, color: c.text, border: `3px solid ${col}`, background: alpha(col, 0.14), borderRadius: 14, padding: "8px 18px", whiteSpace: "nowrap", display: "inline-block", opacity: m1(p), transform: `scale(${lerp(0.8, 1, m1(p))})` }}>{t}</span>
);

/** Hash machine box. */
const HashBox: React.FC<{ f: number; on: number; out?: string; outP?: number; label?: string }> = ({ f, on, out, outP = 0, label = "HASH FUNCTION" }) => (
  <div style={{ display: "flex", alignItems: "center", gap: 18 }}>
    <div style={{ width: 230, height: 130, borderRadius: 20, border: `3px solid ${c.accent}`, background: alpha(c.accent, 0.1 + 0.1 * on), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 6, boxShadow: `0 0 ${12 + 24 * on}px ${alpha(c.accent, 0.3 + 0.3 * on)}` }}>
      <div style={{ transform: `rotate(${on > 0 ? f * 4 : 0}deg)` }}><Svg d={I.hash} col={c.accent} size={52} sw={2.4} /></div>
      <Mono size={18} color={c.text} weight={800} spacing={2}>{label}</Mono>
    </div>
    {out ? <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 44, color: c.accent, opacity: m1(outP), transform: `translateX(${(1 - m1(outP)) * -30}px)`, whiteSpace: "nowrap" }}>{out}</span> : null}
  </div>
);

const Dot: React.FC<{ x1: number; y1: number; x2: number; y2: number; t: number; col?: string; r?: number }> = ({ x1, y1, x2, y2, t, col = c.accent, r = 11 }) =>
  t <= 0 || t >= 1 ? null : (
    <div style={{ position: "absolute", left: lerp(x1, x2, t) - r, top: lerp(y1, y2, t) - r, width: r * 2, height: r * 2, borderRadius: r, background: col, boxShadow: `0 0 14px ${alpha(col, 0.8)}` }} />
  );

/* -------------------------------------------------------------- hook */
export const HookBoard: React.FC<{ f: number; still?: boolean }> = ({ f, still }) => {
  const cyc = still ? 0.99 : ((f + 20) % 45) / 45;
  const fly = m1((cyc - 0.15) / 0.45);
  const landed = cyc > 0.6;
  return (
    <>
      <div style={{ position: "absolute", left: 40, top: 96, display: "flex", alignItems: "center", gap: 14 }}>
        <Key t='"cat"' size={30} />
        <Svg d="M4 12h14M13 6l6 6-6 6" col={c.accent} size={44} sw={2.6} />
        <HashBox f={still ? 0 : f} on={1} out="→ 6" outP={1} label="HASH" />
      </div>
      <div style={{ position: "absolute", left: 40, top: 250 }}>
        <Grid f={f} lit={landed ? 6 : -1} items={landed ? { 6: ["cat"] } : {}} w={208} h={62} gap={12} />
      </div>
      {!still ? <Dot x1={560} y1={160} x2={40 + 2 * 220 + 100} y2={250 + 1 * 74 + 31} t={fly} /> : null}
    </>
  );
};

export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const tN = wf("hook", "1million");
  const land = f < tN ? 0 : Math.max(0, 1 - Math.abs(f - tN - 6) / 16);
  const bump = 0.06 * Math.max(0, 1 - Math.abs(f - tN - 3) / 10);
  const sweep = ((f + 12) % 75) / 75;
  return (
    <PushIn from={1.06} to={1} start={-12} dur={66}>
      <div style={{ position: "absolute", left: 60, right: 60, top: 248 }}>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 84, letterSpacing: -2, color: c.text, lineHeight: 1 }}>
          How a hash map<br /><span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 98, letterSpacing: -1 }}>works</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 450, height: 200, ...card(0.55), display: "flex", alignItems: "center", gap: 26, padding: "0 30px", boxSizing: "border-box", overflow: "hidden" }}>
        <div style={{ position: "absolute", top: 0, bottom: 0, width: 160, left: lerp(-200, 1000, sweep), background: `linear-gradient(90deg, transparent, ${alpha(c.accent, 0.12)}, transparent)`, transform: "skewX(-18deg)" }} />
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 92, letterSpacing: -4, color: c.accent, lineHeight: 1, transform: `scale(${1 + bump})`, transformOrigin: "left center", whiteSpace: "nowrap" }}>1 million</div>
        <div>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, letterSpacing: 3, color: c.muted, whiteSpace: "nowrap" }}>KEYS, FOUND IN</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 56, color: c.text, letterSpacing: -2, lineHeight: 1.05, whiteSpace: "nowrap" }}>1 step</div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 450, height: 200, borderRadius: 26, pointerEvents: "none", border: `3px solid ${alpha(c.accent, 0.9 * land)}`, boxShadow: `0 0 ${50 * land}px ${alpha(c.accent, 0.55 * land)}` }} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 690, height: 560, ...card(0.25), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 30, right: 30, top: 22, display: "flex", justifyContent: "space-between", alignItems: "center", zIndex: 2 }}>
          <Mono size={24} color={c.muted} weight={700} spacing={3}>HASH MAP · 16 BUCKETS</Mono>
          <Chip text="NO SEARCH" p={1} solid size={24} />
        </div>
        <HookBoard f={f} />
      </div>
    </PushIn>
  );
};

/* ------------------------------------------------------------- intro */
const NAMES = ["Ali", "Sara", "Omar", "Zoe", "Liam", "Mia", "Noah", "Ava", "Leo", "Emma", "Ivan", "Yui"];
export const Intro: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("problem").startFrame;
  const t = (sc: string, word: string, n = 0) => wf(sc, word, n) - s0;
  const qS = sceneOf("question").startFrame - s0;
  const tList = t("problem", "list");
  const tCheck = t("problem", "check");
  const tMil = t("problem", "million", 1);
  const tSlow = t("problem", "slow");
  const tBuild = t("question", "build");
  // counter: starts at the first real value (1) when the scan starts, reaches 1,000,000 at "million checks"
  const scanP = m1((f - tCheck) / Math.max(1, tMil + 6 - tCheck));
  const count = f < tCheck ? 0 : Math.max(1, Math.round(Math.pow(scanP, 3) * 1000000));
  const scanRow = Math.floor((f - tCheck) / 3) % NAMES.length;
  const slow = f >= tSlow;
  const h1 = Math.min(prog(f, -1, 6), 1 - prog(f, qS - 6, 5));
  const h2 = prog(f, qS - 1, 6);
  const out = 1 - prog(f, qS - 6, 8);
  const cards = ["01", "02", "03", "04"];
  return (
    <>
      <Headline kicker="THE PROBLEM" title="Check them" accent="all?" p={h1} />
      <Headline kicker="THE PUZZLE" title="Jump straight" accent="there?" p={h2} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 800, ...card(0.2, slow ? c.red : c.accent), overflow: "hidden", padding: "24px 30px", boxSizing: "border-box", opacity: Math.max(out, 0) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={24} color={c.muted} weight={700} spacing={3}>PLAIN LIST · 1,000,000 NAMES</Mono>
          {count > 0 ? <Chip text="checking 1 by 1" p={1} solid size={22} /> : <Chip text={f >= tList ? "list ready" : "storing names"} p={1} size={22} />}
        </div>
        <div style={{ display: "flex", gap: 30, marginTop: 24 }}>
          <div style={{ display: "flex", flexDirection: "column", gap: 8, width: 380 }}>
            {NAMES.map((n, k) => {
              const on = count > 0 && k === scanRow;
              return (
                <div key={n} style={{ height: 40, borderRadius: 10, border: `2px solid ${on ? c.accent : ink(0.14)}`, background: on ? alpha(c.accent, 0.2) : brand.t.cardTop, display: "flex", alignItems: "center", padding: "0 14px", opacity: P(f, 4 + k * 2), fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, color: c.text, gap: 12 }}>
                  <span style={{ color: c.muted, width: 40 }}>{k + 1}</span>{n}{on ? <span style={{ marginLeft: "auto", color: c.accent }}>✗ not it</span> : null}
                </div>
              );
            })}
          </div>
          <div style={{ flex: 1, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 18 }}>
            <Svg d={I.search} col={slow ? c.red : c.accent} size={110} style={{ transform: `translateY(${count > 0 ? Math.sin(f / 3) * 10 : 0}px)` }} />
            <Mono size={22} color={c.muted} weight={700} spacing={3}>LOOKING FOR "Yui"</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: slow ? c.red : c.text, letterSpacing: -2, whiteSpace: "nowrap", ...(slow ? { background: "rgba(0,0,0,0.8)", borderRadius: 12, padding: "0 12px" } : {}), opacity: count > 0 ? 1 : 0 }}>{count.toLocaleString("en-US")} checks</div>
            {slow ? <RedTag text="WAY TOO SLOW" p={P(f, tSlow)} size={30} /> : null}
          </div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 560, display: "grid", gridTemplateColumns: "1fr 1fr", gap: 20, opacity: h2 }}>
        {cards.map((n, k) => {
          const p = P(f, qS + 8 + k * 6);
          return (
            <div key={n} style={{ height: 240, ...card(0.25 * p), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 12, opacity: p, transform: `translateY(${(1 - p) * 20}px) scale(${1 + 0.02 * Math.sin(f / 7 + k)})` }}>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 70, color: c.accent }}>{n}</span>
              <Svg d={[I.locker, I.hash, I.search, I.list][k]} col={c.text} size={60} />
            </div>
          );
        })}
      </div>
      {f >= tBuild ? <div style={{ position: "absolute", left: 0, right: 0, top: 1100, display: "flex", justifyContent: "center", opacity: h2 }}><Chip text="4 STEPS" p={P(f, tBuild)} solid size={30} /></div> : null}
    </>
  );
};

/* ------------------------------------------------------------- steps */
export const Steps: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("step1").startFrame;
  const S = (id: string) => sceneOf(id).startFrame - s0;
  const w = (sc: string, word: string, n = 0) => wf(sc, word, n) - s0;
  const cam = (sc: string, word: string) => w(sc, word) - 8;
  const keys = [
    { at: 0, x: 540, y: ROW.s1 },
    { at: w("step1", "buckets") - 6, x: 540, y: ROW.s1 - 12, zoom: 1.0 },
    { at: w("step1", "16buckets") - 6, x: 540, y: ROW.s1 - 20, zoom: 1.01 },
    { at: cam("step2", "step"), x: 540, y: ROW.s2 },
    { at: w("step2", "98262") - 6, x: 534, y: ROW.s2 - 10, zoom: 1.01 },
    { at: w("step2", "bucket6") - 6, x: 540, y: ROW.s2, zoom: 1.0 },
    { at: cam("step3", "step"), x: 540, y: ROW.s3 },
    { at: w("step3", "jumps") - 6, x: 548, y: ROW.s3 - 12, zoom: 1.01 },
    { at: w("step3", "1step") - 6, x: 540, y: ROW.s3, zoom: 1.0 },
    { at: cam("twist", "but"), x: 540, y: ROW.tw },
    { at: w("twist", "ape") - 6, x: 540, y: ROW.tw - 10, zoom: 1.01 },
    { at: cam("step4", "step"), x: 540, y: ROW.s4 },
    { at: w("step4", "java") - 8, x: 540, y: ROW.s4 - 8, zoom: 1.01 },
    { at: w("step4", "32buckets") - 10, x: 540, y: ROW.s4 - 14, zoom: 1.0 },
  ];
  const vis = (from: number, to: number) => Math.min(prog(f, from - 1, 6), 1 - prog(f, to - 5, 4));
  const H = [vis(-6, S("step2")), vis(S("step2"), S("step3")), vis(S("step3"), S("twist")), vis(S("twist"), S("step4")), prog(f, S("step4") - 1, 6)];
  const t1 = w("step3", "1step");
  return (
    <>
      <Headline kicker="01 · STEP 1" title="A row of" accent="buckets" p={H[0]} />
      <Headline kicker="02 · STEP 2" title="The hash" accent="function" p={H[1]} />
      <Headline kicker="03 · STEP 3" title="Find it in" accent="1 jump" p={H[2]} />
      <Headline kicker="THE CATCH" title="Same" accent="bucket?" p={H[3]} />
      <Headline kicker="04 · STEP 4" title="Handle" accent="collisions" p={H[4]} />
      <Camera keys={keys}>
        <Step1 f={f} w={w} />
        <Step2 f={f} w={w} />
        <Step3 f={f} w={w} />
        <Twist f={f} w={w} />
        <Step4 f={f} w={w} />
      </Camera>
      {f >= t1 - 4 && f < S("twist") - 4 ? <StampSlam text="1 STEP" at={t1 - 2} top={1060} align="right" rotate={-8} /> : null}
    </>
  );
};

const Step1: React.FC<BP> = ({ f, w }) => {
  const tB = w("step1", "buckets");
  const t16 = w("step1", "16buckets");
  const n = f < tB ? 0 : Math.min(16, 1 + Math.floor((f - tB) / 1.5));
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s1 - 445, width: 1080, height: 890 }}>
      <AnalogyCard paths={[I.locker, I.locker]} count={1} label="REAL-LIFE ANALOGY: LOCKERS" real="A wall of *lockers*, each with a *number*" tech="A hash map is a row of numbered *buckets*" at={0} techAt={tB - 6} top={20} />
      <div style={{ position: "absolute", left: 60, top: 390, width: 960, height: 440, ...card(0.15 + 0.3 * P(f, tB)), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 24, top: 18, opacity: Math.max(0.35, P(f, tB)) }}><Mono size={22} color={c.muted} weight={700} spacing={2}>LOCKER = BUCKET</Mono></div>
        <div style={{ position: "absolute", right: 24, top: 12 }}>{f >= t16 ? <Chip text="16 buckets" p={P(f, t16)} solid size={22} /> : <Chip text={n > 0 ? `${n} buckets` : "numbered lockers"} p={1} size={22} />}</div>
        <div style={{ position: "absolute", left: 32, top: 70 }}>
          <Grid f={f} popAt={4} upTo={n} w={212} h={74} gap={12} lit={f >= t16 ? Math.floor(f / 6) % 16 : -1} />
        </div>
      </div>
    </div>
  );
};

const Step2: React.FC<BP> = ({ f, w }) => {
  const tH = w("step2", "hash");
  const tNum = w("step2", "98262");
  const tDiv = w("step2", "divide");
  const tRem = w("step2", "remainder");
  const tB6 = w("step2", "bucket6");
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s2 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 400, ...card(0.25), padding: "24px 30px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>KEY → NUMBER → BUCKET</Mono>
          <Chip text={f >= tB6 ? "cat → bucket 6" : f >= tNum ? "number ready" : "hashing key"} p={1} solid={f >= tB6} size={22} />
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 18, marginTop: 34 }}>
          <Key t='"cat"' p={P(f, tH)} />
          <Svg d="M4 12h14M13 6l6 6-6 6" col={c.accent} size={44} sw={2.6} />
          <HashBox f={f} on={f >= tH && f < tNum + 10 ? 1 : 0.3} out={f >= tNum ? "98262" : undefined} outP={P(f, tNum)} />
        </div>
        <div style={{ marginTop: 34, display: "flex", alignItems: "center", gap: 18, opacity: P(f, tDiv) }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 40, color: c.text, whiteSpace: "nowrap" }}>98262 % 16 =</span>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 56, color: c.accent, opacity: P(f, tRem), whiteSpace: "nowrap" }}>6</span>
          {f >= tRem ? <Chip text="remainder" p={P(f, tRem)} size={22} /> : null}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 460, width: 960, height: 400, ...card(0.15), padding: "22px 30px", boxSizing: "border-box" }}>
        <Grid f={f} lit={f >= tB6 ? 6 : -1} items={f >= tB6 ? { 6: ["cat"] } : {}} w={208} h={76} gap={12} />
      </div>
    </div>
  );
};

const Step3: React.FC<BP> = ({ f, w }) => {
  const tAsk = w("step3", "ask");
  const tAgain = w("step3", "again");
  const tJ = w("step3", "jumps");
  const tNo = w("step3", "no");
  const jumpT = m1((f - tJ) / 10);
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s3 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 830, ...card(0.25), padding: "24px 30px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>LOOKUP</Mono>
          <Chip text={f >= tNo ? "no searching" : f >= tJ ? "jump to bucket 6" : f >= tAgain ? "same number: 98262" : "get(\"cat\")"} p={1} solid={f >= tJ} size={22} />
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 18, marginTop: 30 }}>
          <Key t='get("cat")' p={P(f, tAsk)} size={30} />
          <Svg d="M4 12h14M13 6l6 6-6 6" col={c.accent} size={44} sw={2.6} />
          <HashBox f={f} on={f >= tAgain && f < tJ ? 1 : 0.3} out={f >= tAgain ? "→ 6" : undefined} outP={P(f, tAgain)} label="SAME HASH" />
        </div>
        <div style={{ position: "absolute", left: 30, top: 250 }}>
          <Grid f={f} lit={f >= tJ + 10 ? 6 : -1} items={{ 6: ["cat: meow"] }} w={210} h={80} gap={12} />
        </div>
        <Dot x1={560} y1={180} x2={30 + 2 * 222 + 100} y2={250 + 92 + 40} t={jumpT} r={14} />
        {f >= tJ + 10 ? <div style={{ position: "absolute", left: 30, right: 30, top: 640, display: "flex", gap: 16 }}>
          <Chip text="FOUND: meow" p={P(f, tJ + 10)} solid size={26} />
          {f >= tNo ? <Chip text="0 other keys checked" p={P(f, tNo)} size={22} /> : null}
        </div> : null}
      </div>
    </div>
  );
};

const Twist: React.FC<BP> = ({ f, w }) => {
  const tSame = w("twist", "same");
  const tApe = w("twist", "ape");
  const tB6 = w("twist", "bucket6");
  const tLost = w("twist", "lost");
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.tw - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 830, ...card(0.25, f >= tB6 ? c.red : c.accent), padding: "24px 30px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>A SECOND KEY</Mono>
          {f >= tB6 ? <RedTag text="SAME BUCKET: 6" p={P(f, tB6)} size={22} /> : <Chip text={f >= tSame ? "two keys, one bucket?" : "adding a key"} p={1} size={22} />}
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 18, marginTop: 30 }}>
          <Key t='"ape"' p={P(f, tApe)} col={c.alt} />
          <Svg d="M4 12h14M13 6l6 6-6 6" col={c.accent} size={44} sw={2.6} />
          <HashBox f={f} on={f >= tApe && f < tB6 ? 1 : 0.3} out={f >= tApe + 8 ? "96790 % 16 = 6" : undefined} outP={P(f, tApe + 8)} label="HASH" />
        </div>
        <div style={{ position: "absolute", left: 30, top: 250 }}>
          <Grid f={f} lit={6} litState={f >= tB6 ? 2 : 1} items={{ 6: ["cat"] }} w={210} h={80} gap={12} />
        </div>
        {f >= tLost ? <div style={{ position: "absolute", left: 0, right: 0, top: 650, display: "flex", justifyContent: "center", transform: `rotate(${Math.sin(f / 4) * 1.5}deg)` }}><RedTag text="IS CAT LOST?" p={P(f, tLost)} size={34} /></div> : null}
      </div>
    </div>
  );
};

const Step4: React.FC<BP> = ({ f, w }) => {
  const tCol = w("step4", "collisions");
  const tList = w("step4", "list");
  const tSide = w("step4", "side");
  const tOnly = w("step4", "only");
  const tJava = w("step4", "java");
  const t75 = w("step4", "75full");
  const t32 = w("step4", "32buckets");
  const tShort = w("step4", "short", 1);
  const fill = f < tJava ? 0 : Math.min(12, 1 + Math.floor((f - tJava) / 3));
  const grown = f >= t32;
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s4 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 300, ...card(0.25), padding: "24px 30px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>BUCKET 6 KEEPS A LIST</Mono>
          <Chip text={f >= tOnly ? "checks 2 keys, not 1 million" : f >= tList ? "short list" : "collision"} p={P(f, tCol)} solid={f >= tOnly} size={22} />
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 18, marginTop: 40 }}>
          <Bucket n={6} state={1} w={130} h={100} glow={0.5 + 0.5 * Math.sin(f / 5)} />
          <Svg d="M4 12h14M13 6l6 6-6 6" col={c.accent} size={40} sw={2.6} style={{ opacity: P(f, tList) }} />
          <Key t="cat: meow" p={P(f, tList)} size={28} col={c.accent} />
          <Svg d="M4 12h14M13 6l6 6-6 6" col={c.accent} size={40} sw={2.6} style={{ opacity: P(f, tSide) }} />
          <Key t="ape: ooh" p={P(f, tSide)} size={28} />
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 360, width: 960, height: 500, ...card(0.15 + 0.25 * P(f, tJava)), padding: "22px 30px", boxSizing: "border-box", opacity: Math.max(0.8, P(f, tJava)), overflow: "hidden" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>JAVA HASHMAP · GROWS</Mono>
          {f >= tShort ? <Chip text="lists stay short" p={P(f, tShort)} solid size={22} /> : grown ? <Chip text="32 buckets" p={P(f, t32)} solid size={22} /> : f >= t75 ? <Chip text="12 of 16 = 75% full" p={P(f, t75)} solid size={22} /> : <Chip text={fill > 0 ? `${fill} of 16 filled` : "16 buckets"} p={1} size={22} />}
        </div>
        <div style={{ marginTop: 22, display: "grid", gridTemplateColumns: `repeat(${grown ? 8 : 4}, ${grown ? 104 : 212}px)`, gap: grown ? 10 : 14 }}>
          {Array.from({ length: grown ? 32 : 16 }, (_, k) => {
            const on = grown ? (k * 7) % 32 < 12 : k < fill;
            return <div key={k} style={{ height: grown ? 76 : 76, borderRadius: 12, border: `3px solid ${on ? c.accent : ink(0.22)}`, background: on ? alpha(c.accent, 0.2) : brand.t.cardTop, opacity: grown ? P(f, t32 + (k % 8)) : 1, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 800, fontSize: 20, color: on ? c.text : c.muted }}>{k}</div>;
          })}
        </div>
      </div>
    </div>
  );
};

/* -------------------------------------------------------------- save */
export const Save: React.FC = () => {
  const s0 = sceneOf("save").startFrame - 16;
  const f = useCurrentFrame();
  const at = wf("save", "save") - s0 - 8;
  const steps = ["01 BUCKETS", "02 HASH IT", "03 JUMP THERE", "04 COLLISIONS"];
  return (
    <>
      <SaveForInterview at={at} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1010, display: "grid", gridTemplateColumns: "1fr 1fr", gap: 18 }}>
        {steps.map((t, k) => {
          const p = P(f, at + 4 + k * 4);
          return (
            <div key={t} style={{ height: 96, ...card(0.25 * p), display: "flex", alignItems: "center", gap: 14, padding: "0 22px", boxSizing: "border-box", opacity: p, transform: `translateY(${(1 - p) * 18}px) scale(${1 + 0.02 * Math.sin(f / 6 + k)})` }}>
              <Svg d={[I.locker, I.hash, I.search, I.list][k]} col={c.accent} size={40} />
              <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 24, color: c.text, whiteSpace: "nowrap" }}>{t}</span>
            </div>
          );
        })}
      </div>
    </>
  );
};

/* ------------------------------------------------------------- recap */
export const Recap: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("recap").startFrame - 14;
  const t = (word: string, n = 0) => wf("recap", word, n) - s0;
  const tFour = t("foursteps");
  const bar = pop(f, 6, 180, 14);
  const ok = pop(f, tFour - 4, 220, 11);
  const pulse = Math.max(0, 1 - Math.abs(f - tFour - 4) / 10, 0.35 + 0.15 * Math.sin(f / 9));
  const marks: [string, number][] = [["buckets", 0], ["hash", 0], ["jumps", 0], ["collisions", 0]];
  return (
    <>
      <InterviewSayThis
        items={[
          { title: "1. Buckets", sub: "a hash map is a row of numbered buckets", at: 2 },
          { title: "2. Hash function", sub: "turns each key into a bucket number", at: 6 },
          { title: "3. Jump there", sub: "lookup goes straight to that bucket", at: 10 },
          { title: "4. Collisions", sub: "share a short list; the map grows", at: 14 },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1030, height: 190, ...card(0.1 + m1(ok) * 0.5), padding: "20px 28px", boxSizing: "border-box", opacity: m1(bar), transform: `scale(${lerp(0.94, 1, m1(bar))})`, display: "flex", alignItems: "center", gap: 20 }}>
        <div style={{ transform: `scale(${1 + 0.12 * pulse})`, filter: `drop-shadow(0 0 ${8 + 18 * pulse}px ${c.accent})` }}><Svg d={I.hash} col={c.accent} size={80} sw={2} /></div>
        <div style={{ display: "flex", alignItems: "center", gap: 12, opacity: lerp(0.45, 1, m1(ok)) }}>
          <Svg d={I.check} col={c.accent} size={40} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 34, color: c.text, lineHeight: 1.12, whiteSpace: "nowrap" }}>Four steps,<br /><span style={{ color: c.accent }}>that's a hash map</span></span>
        </div>
        <div style={{ display: "flex", gap: 8, marginLeft: "auto" }}>
          {marks.map(([wd, n], k) => {
            const p = pop(f, t(wd, n) - 2, 220, 12);
            return <div key={wd} style={{ width: 38, height: 38, borderRadius: 10, display: "flex", alignItems: "center", justifyContent: "center", background: p > 0.5 ? c.accent : "transparent", border: `2px solid ${p > 0.5 ? c.accent : ink(0.2)}`, transform: `scale(${lerp(0.8, 1, m1(p))})`, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 20, color: p > 0.5 ? c.bg : c.muted }}>{k + 1}</div>;
          })}
        </div>
      </div>
    </>
  );
};

/* -------------------------------------------------------------- edge */
const EDGE_KEYS = ["cat", "ape", "dog", "owl", "fox", "bee"];
export const Edge: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("edge").startFrame;
  const tSame = wf("edge", "hash") - s0, tFast = wf("edge", "fast") - s0, tC = wf("edge", "comment") - s0;
  const vis = pop(f, 10, 200, 13);
  const piled = f < tSame ? 0 : Math.min(EDGE_KEYS.length, 1 + Math.floor((f - tSame) / 4));
  return (
    <>
      <CliffhangerCard question="What if every key gives the *same hash*?" at={0} promptAt={tC - 2} prompt="Comment your answer" />
      <div style={{ position: "absolute", left: 60, right: 60, top: lerp(700, 860, m1(pop(f, tC - 2, 200, 13))), height: 250, ...card(0.1 + 0.35 * (piled > 0 ? 1 : 0), piled > 0 ? c.red : c.accent), overflow: "hidden", opacity: Math.max(0.35, m1(vis)), padding: "22px 28px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={20} color={c.muted} weight={700} spacing={2}>IF ALL KEYS → BUCKET 6</Mono>
          {f >= tFast ? <RedTag text="HOW FAST NOW?" p={P(f, tFast)} size={20} /> : null}
        </div>
        <div style={{ display: "flex", gap: 10, marginTop: 30, alignItems: "center" }}>
          <Bucket n={6} state={piled > 0 ? 2 : 1} w={100} h={90} glow={0.5 + 0.5 * Math.sin(f / 5)} />
          {EDGE_KEYS.slice(0, piled).map((k, i) => (
            <span key={k} style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 24, color: c.text, border: `2px solid ${c.red}`, background: "rgba(0,0,0,0.8)", borderRadius: 10, padding: "8px 10px", transform: `translateY(${Math.sin(f / 5 + i) * 4}px)` }}>{k}</span>
          ))}
        </div>
      </div>
    </>
  );
};

/* --------------------------------------------------------------- cta */
export const Cta: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("cta").startFrame - 20;
  const tC = wf("cta", "comment") - s0;
  const tF = wf("cta", "follow") - s0;
  const tEnd = wf("cta", "more") - s0 + 34;
  const ghosts = [
    { l: "SAVE", d: "M6 3h12v18l-6-4-6 4z", at: tC + 10 },
    { l: "SHARE", d: "M22 2L11 13M22 2l-7 20-4-9-9-4z", at: tC + 22 },
    { l: "FOLLOW", d: "M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM19 8v6M22 11h-6", at: tF - 2 },
  ];
  return (
    <>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1000, display: "flex", justifyContent: "center", gap: 70 }}>
        {ghosts.map((g) => (
          <div key={g.l} style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 16, opacity: 0.4 * (1 - prog(f, g.at, 6)) * prog(f, 0, 8) }}>
            <div style={{ width: 150, height: 150, ...card(0), borderStyle: "dashed", display: "flex", alignItems: "center", justifyContent: "center", borderRadius: 38 }}>
              <Svg d={g.d} col={c.muted} size={70} />
            </div>
            <Mono size={28} color={c.muted} weight={700} spacing={4}>{g.l}</Mono>
          </div>
        ))}
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 640, height: 230, borderRadius: 26, overflow: "hidden", pointerEvents: "none", zIndex: 2 }}>
        <div style={{ position: "absolute", top: 0, bottom: 0, width: 180, left: lerp(-220, 1000, ((Math.max(0, f - tEnd)) % 60) / 60), background: `linear-gradient(90deg, transparent, ${alpha(c.accent, 0.22)}, transparent)`, transform: "skewX(-18deg)", opacity: f >= tEnd ? 1 : 0 }} />
      </div>
      <CtaScene kicker="YOUR TURN" line1="Could you explain" accent="a hash map?" typedText="buckets, hash, jump, list" tComment={tC} tFollow={tF} />
    </>
  );
};
