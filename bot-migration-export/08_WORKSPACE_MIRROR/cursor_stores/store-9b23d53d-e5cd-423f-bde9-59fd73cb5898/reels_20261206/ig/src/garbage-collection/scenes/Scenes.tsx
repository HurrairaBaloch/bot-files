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
const ROW = { s1: 445, g: 1345, tw: 2245, s4: 3145 };
type WFn = (sc: string, word: string, n?: number) => number;
type BP = { f: number; w: WFn };
const P = (f: number, at: number) => m1(pop(f, at - 2, 200, 13));
const fmt = (n: number) => n.toLocaleString("en-US");

/** One object box in memory. state: 0 neutral, 1 alive (marked), 2 garbage (red), 3 freed (gone). */
const Obj: React.FC<{ name: string; state?: number; w?: number; h?: number; glow?: number; tag?: string; gone?: number }> = ({ name, state = 0, w = 170, h = 110, glow = 0, tag, gone = 0 }) => {
  const col = state === 1 ? c.accent : state === 2 ? c.red : ink(0.35);
  return (
    <div style={{ width: w, height: h, position: "relative", opacity: 1 - gone, transform: `scale(${1 - 0.5 * gone})` }}>
      <div style={{
        width: w, height: h, borderRadius: 18, boxSizing: "border-box", display: "flex", alignItems: "center", justifyContent: "center", gap: 10,
        border: `3px solid ${col}`, background: state === 2 ? "rgba(0,0,0,0.8)" : state === 1 ? alpha(c.accent, 0.14) : brand.t.cardTop,
        boxShadow: state === 1 || glow > 0 ? `0 0 ${12 + 20 * glow}px ${alpha(state === 2 ? c.red : c.accent, 0.35 + 0.3 * glow)}` : undefined,
      }}>
        <Svg d={state === 1 ? I.check : I.box} col={state === 0 ? c.muted : col} size={34} sw={2.2} />
        <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 24, color: c.text, whiteSpace: "nowrap" }}>{name}</span>
      </div>
      {tag ? <div style={{ position: "absolute", left: 0, right: 0, top: h + 8, display: "flex", justifyContent: "center" }}>
        {state === 2 ? <RedTag text={tag} p={1} size={18} /> : <Chip text={tag} p={1} size={18} solid={state === 1} />}
      </div> : null}
    </div>
  );
};

const Dot: React.FC<{ x1: number; y1: number; x2: number; y2: number; t: number; col?: string; r?: number }> = ({ x1, y1, x2, y2, t, col = c.accent, r = 10 }) =>
  t <= 0 || t >= 1 ? null : (
    <div style={{ position: "absolute", left: lerp(x1, x2, t) - r, top: lerp(y1, y2, t) - r, width: r * 2, height: r * 2, borderRadius: r, background: col, boxShadow: `0 0 14px ${alpha(col, 0.8)}` }} />
  );

/** Timeline strip: app running (accent) with an optional pause segment. */
const Timeline: React.FC<{ f: number; label: string; pauseFrom?: number; pauseLen?: number; pauseCol?: string; head?: number }> = ({ f, label, pauseFrom, pauseLen = 0, pauseCol = c.red, head }) => (
  <div style={{ position: "relative", height: 90 }}>
    <Mono size={20} color={c.muted} weight={700} spacing={2}>{label}</Mono>
    <div style={{ position: "absolute", left: 0, right: 0, top: 40, height: 36, borderRadius: 10, overflow: "hidden", background: alpha(c.accent, 0.12), border: `2px solid ${alpha(c.accent, 0.4)}` }}>
      <div style={{ position: "absolute", inset: 0, background: `repeating-linear-gradient(90deg, ${alpha(c.accent, 0.55)} 0 30px, ${alpha(c.accent, 0.3)} 30px 60px)`, backgroundPositionX: -f * 3 }} />
      {pauseFrom !== undefined ? <div style={{ position: "absolute", top: 0, bottom: 0, left: `${pauseFrom}%`, width: `${pauseLen}%`, background: pauseCol, boxShadow: `0 0 16px ${pauseCol}` }} /> : null}
    </div>
    {head !== undefined ? <div style={{ position: "absolute", top: 32, left: `${head}%`, width: 5, height: 52, background: c.text, borderRadius: 3 }} /> : null}
  </div>
);

/* -------------------------------------------------------------- hook */
const HEAP = ["user", "list", "cart", "photo", "tab", "msg", "img", "temp", "file"];
export const HookBoard: React.FC<{ f: number; still?: boolean }> = ({ f, still }) => {
  const cyc = still ? 30 : (f + 20) % 60;
  return (
    <>
      <div style={{ position: "absolute", left: 30, right: 30, top: 80, display: "grid", gridTemplateColumns: "repeat(3, 1fr)", gap: 18 }}>
        {HEAP.map((n, k) => {
          const garbage = k === 3 || k === 7 || k === 5;
          const st = garbage && cyc >= 18 ? 2 : 1;
          const gone = garbage ? m1((cyc - 36) / 12) : 0;
          return <div key={n} style={{ display: "flex", justifyContent: "center" }}><Obj name={n} state={st} w={250} h={92} gone={still ? 0 : gone} /></div>;
        })}
      </div>
      <div style={{ position: "absolute", left: 30, right: 30, top: 440 }}>
        <Timeline f={still ? 0 : f} label="YOUR APP KEEPS RUNNING" pauseFrom={62} pauseLen={0.8} pauseCol={c.text} head={still ? 63 : ((f * 1.2) % 100)} />
        <div style={{ position: "absolute", left: "52%", top: 0 }}><Chip text="PAUSE < 1 ms" p={1} solid size={20} /></div>
      </div>
    </>
  );
};

export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const tN = wf("hook", "1millisecond");
  const land = f < tN ? 0 : Math.max(0, 1 - Math.abs(f - tN - 6) / 16);
  const bump = 0.06 * Math.max(0, 1 - Math.abs(f - tN - 3) / 10);
  const sweep = ((f + 12) % 75) / 75;
  return (
    <PushIn from={1.06} to={1} start={-12} dur={66}>
      <div style={{ position: "absolute", left: 60, right: 60, top: 248 }}>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 84, letterSpacing: -2, color: c.text, lineHeight: 1 }}>
          How garbage<br />collection <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 98, letterSpacing: -1 }}>works</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 450, height: 200, ...card(0.55), display: "flex", alignItems: "center", gap: 30, padding: "0 34px", boxSizing: "border-box", overflow: "hidden" }}>
        <div style={{ position: "absolute", top: 0, bottom: 0, width: 160, left: lerp(-200, 1000, sweep), background: `linear-gradient(90deg, transparent, ${alpha(c.accent, 0.12)}, transparent)`, transform: "skewX(-18deg)" }} />
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 124, letterSpacing: -5, color: c.accent, lineHeight: 1, transform: `scale(${1 + bump})`, transformOrigin: "left center", whiteSpace: "nowrap" }}>&lt;1 ms</div>
        <div>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, letterSpacing: 3, color: c.muted, whiteSpace: "nowrap" }}>PAUSE TO CLEAN MEMORY</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 60, color: c.text, letterSpacing: -2, lineHeight: 1.05, whiteSpace: "nowrap" }}>in Java</div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 450, height: 200, borderRadius: 26, pointerEvents: "none", border: `3px solid ${alpha(c.accent, 0.9 * land)}`, boxShadow: `0 0 ${50 * land}px ${alpha(c.accent, 0.55 * land)}` }} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 690, height: 560, ...card(0.25), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 30, right: 30, top: 22, display: "flex", justifyContent: "space-between", alignItems: "center", zIndex: 2 }}>
          <Mono size={24} color={c.muted} weight={700} spacing={3}>HEAP MEMORY</Mono>
          <Chip text="GC CLEANING" p={1} solid size={24} />
        </div>
        <HookBoard f={f} />
      </div>
    </PushIn>
  );
};

/* ------------------------------------------------------------- intro */
export const Intro: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("problem").startFrame;
  const t = (sc: string, word: string, n = 0) => wf(sc, word, n) - s0;
  const qS = sceneOf("question").startFrame - s0;
  const tObj = t("problem", "object");
  const tUser = t("problem", "user");
  const tList = t("problem", "list");
  const tMem = t("problem", "memory");
  const tMil = t("problem", "millions");
  const tFills = t("problem", "fills");
  const tCrash = t("problem", "crashes");
  const tThrows = t("question", "throws");
  const tBuild = t("question", "build");
  const h1 = Math.min(prog(f, 0, 8), 1 - prog(f, qS - 5, 4));
  const h2 = prog(f, qS - 1, 6);
  // object counter: first real value is 1 object (said at "object"), 2 at "list", ramps to 1,000,000 in ~1 s from "millions".
  const count = f < tObj ? 0 : f < tList ? 1 : f < tMil ? 2 : Math.min(1000000, Math.round(2 + Math.pow(m1((f - tMil) / 30), 2) * 999998));
  const used = f < tMem ? 6 : f < tMil ? 12 : f < tFills ? lerp(12, 72, m1((f - tMil) / 40)) : lerp(72, 100, m1((f - tFills) / 16));
  const full = used >= 99.5;
  const crash = f >= tCrash;
  const lit = Math.round((used / 100) * 48);
  return (
    <>
      <Headline kicker="THE PROBLEM" title="Memory" accent="fills up" p={h1} />
      <Headline kicker="THE PUZZLE" title="Who cleans" accent="up?" p={h2} />
      <Camera keys={[{ at: 0, x: 540, y: 445 }, { at: tMil - 8, x: 540, y: 435, zoom: 1.01 }, { at: tCrash - 6, x: 540, y: 440, zoom: 1.0 }, { at: qS - 8, x: 540, y: 1345 }]}>
        <div style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 890 }}>
          <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 820, ...card(0.2, crash ? c.red : c.accent), overflow: "hidden", padding: "24px 30px", boxSizing: "border-box" }}>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
              <Mono size={24} color={c.muted} weight={700} spacing={3}>EVERY OBJECT TAKES MEMORY</Mono>
              <Chip text={count > 0 ? `${fmt(count)} ${count === 1 ? "object" : "objects"}` : "app running"} p={1} solid={count > 0} size={24} />
            </div>
            <div style={{ position: "absolute", left: 30, top: 90, width: 420, height: 250, borderRadius: 18, background: "rgba(0,0,0,0.55)", border: `2px solid ${ink(0.14)}`, padding: "20px 24px", boxSizing: "border-box", fontFamily: brand.font.mono, fontSize: 30, fontWeight: 700, color: c.text, display: "flex", flexDirection: "column", gap: 14 }}>
              <Mono size={20} color={c.muted} weight={700}>YOUR CODE</Mono>
              <div style={{ opacity: Math.max(0.25, P(f, tUser)) }}>u = <span style={{ color: c.accent }}>new</span> User()</div>
              <div style={{ opacity: Math.max(0.25, P(f, tList)) }}>l = <span style={{ color: c.accent }}>new</span> List()</div>
              <div style={{ opacity: f >= tMil ? 1 : 0.25, color: c.muted }}>{"... x 1,000,000"}</div>
            </div>
            <div style={{ position: "absolute", left: 480, top: 90, width: 420, height: 250 }}>
              <div style={{ display: "grid", gridTemplateColumns: "repeat(8, 1fr)", gap: 8 }}>
                {Array.from({ length: 48 }).map((_, k) => (
                  <div key={k} style={{ height: 34, borderRadius: 7, background: k < lit ? alpha(crash ? c.red : c.accent, 0.75) : ink(0.06), border: `1.5px solid ${k < lit ? (crash ? c.red : c.accent) : ink(0.12)}` }} />
                ))}
              </div>
            </div>
            <div style={{ position: "absolute", left: 30, right: 30, top: 380 }}>
              <div style={{ display: "flex", justifyContent: "space-between" }}>
                <Mono size={22} color={c.muted} weight={700} spacing={2}>MEMORY USED</Mono>
                <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 26, color: full ? c.red : c.text, ...(full ? { background: "rgba(0,0,0,0.8)", borderRadius: 8, padding: "0 8px" } : {}) }}>{Math.round(used)}% of memory</span>
              </div>
              <div style={{ marginTop: 14, height: 46, borderRadius: 12, background: ink(0.06), border: `2px solid ${ink(0.15)}`, overflow: "hidden" }}>
                <div style={{ width: `${used}%`, height: "100%", background: full ? c.red : c.accent, boxShadow: `0 0 20px ${full ? c.red : c.accent}` }} />
              </div>
            </div>
            <div style={{ position: "absolute", left: 30, right: 30, top: 540, height: 230, borderRadius: 18, display: "flex", alignItems: "center", gap: 26, padding: "0 30px", boxSizing: "border-box", background: "rgba(0,0,0,0.6)", border: `2px solid ${crash ? c.red : ink(0.16)}` }}>
              <Svg d={crash ? I.x : I.pulse} col={crash ? c.red : c.accent} size={90} />
              <div>
                <Mono size={20} color={c.muted} weight={700} spacing={2}>IF NOBODY CLEANS UP</Mono>
                <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 56, color: crash ? c.red : c.text, letterSpacing: -2, whiteSpace: "nowrap" }}>{crash ? "app crashes" : "app is running"}</div>
              </div>
              <div style={{ marginLeft: "auto" }}>{crash ? <RedTag text="OUT OF MEMORY" p={P(f, tCrash)} size={26} /> : null}</div>
            </div>
          </div>
        </div>
        <div style={{ position: "absolute", left: 0, top: 900, width: 1080, height: 890 }}>
          <div style={{ position: "absolute", left: 60, top: 40, width: 960, height: 780, ...card(0.25), padding: "36px 40px", boxSizing: "border-box" }}>
            <Mono size={24} color={c.accent} weight={700} spacing={3}>THE PUZZLE</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 62, color: c.text, letterSpacing: -2, lineHeight: 1.1, marginTop: 16 }}>
              Who <span style={{ color: c.accent, fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400 }}>throws out</span> the objects you stopped using?
            </div>
            <div style={{ display: "flex", gap: 20, marginTop: 40 }}>
              {[
                { n: "01", t: "CAN'T REACH = GARBAGE", on: tThrows - 30 },
                { n: "02", t: "MARK", on: tThrows - 22 },
                { n: "03", t: "SWEEP", on: tThrows - 14 },
                { n: "04", t: "YOUNG AND OLD", on: tThrows - 6 },
              ].map((it) => {
                const p = P(f, it.on);
                return (
                  <div key={it.n} style={{ flex: 1, height: 220, ...card(0.2 * p), padding: 20, boxSizing: "border-box", opacity: Math.max(0.4, p), transform: `translateY(${(1 - p) * 18}px)` }}>
                    <Mono size={22} color={c.accent} weight={700}>{it.n}</Mono>
                    <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 28, color: c.text, letterSpacing: -1, marginTop: 16, lineHeight: 1.15 }}>{it.t}</div>
                  </div>
                );
              })}
            </div>
            <div style={{ marginTop: 36, display: "flex", gap: 16 }}>
              <Chip text="NO MANUAL FREE" p={1} size={26} />
              <Chip text="4 STEPS" p={Math.max(0.4, P(f, tBuild))} solid={f >= tBuild} size={26} />
            </div>
          </div>
        </div>
      </Camera>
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
    { at: w("step1", "memory") - 6, x: 540, y: ROW.s1 - 12, zoom: 1.0 },
    { at: w("step1", "garbage", 1) - 6, x: 540, y: ROW.s1 - 20, zoom: 1.0 },
    { at: cam("step2", "step"), x: 540, y: ROW.g },
    { at: w("step2", "roots") - 6, x: 534, y: ROW.g - 10, zoom: 1.01 },
    { at: w("step2", "marks") - 6, x: 540, y: ROW.g, zoom: 1.0 },
    { at: cam("step3", "step"), x: 540, y: ROW.g - 6, zoom: 1.0 },
    { at: w("step3", "two") - 6, x: 548, y: ROW.g - 16, zoom: 1.01 },
    { at: w("step3", "reaches") - 6, x: 540, y: ROW.g, zoom: 1.0 },
    { at: cam("twist", "but"), x: 540, y: ROW.tw },
    { at: w("twist", "stoptheworld") - 6, x: 540, y: ROW.tw - 10, zoom: 1.01 },
    { at: cam("step4", "step"), x: 540, y: ROW.s4 },
    { at: w("step4", "modern") - 6, x: 540, y: ROW.s4 - 8, zoom: 1.01 },
    { at: w("step4", "1millisecond") - 10, x: 540, y: ROW.s4 - 12, zoom: 1.01 },
  ];
  const vis = (from: number, to: number) => Math.min(prog(f, from - 1, 6), 1 - prog(f, to - 5, 4));
  const H = [vis(-6, S("step2")), vis(S("step2"), S("step3")), vis(S("step3"), S("twist")), vis(S("twist"), S("step4")), prog(f, S("step4") - 1, 6)];
  const tFrees = w("step3", "frees");
  return (
    <>
      <Headline kicker="STEP 1" title="Can't reach =" accent="garbage" p={H[0]} />
      <Headline kicker="STEP 2" title="Mark from" accent="the roots" p={H[1]} />
      <Headline kicker="STEP 3" title="Sweep" accent="the rest" p={H[2]} />
      <Headline kicker="THE CATCH" title="Stop the" accent="world" p={H[3]} />
      <Headline kicker="STEP 4" title="Young and" accent="old" p={H[4]} />
      <Camera keys={keys}>
        <Step1 f={f} w={w} />
        <Graph f={f} w={w} />
        <Twist f={f} w={w} />
        <Step4 f={f} w={w} />
      </Camera>
      {f >= tFrees - 4 && f < w("step3", "two") - 2 ? <StampSlam text="FREED" at={tFrees - 2} top={975} align="left" rotate={-8} /> : null}
    </>
  );
};

const Step1: React.FC<BP> = ({ f, w }) => {
  const tMem = w("step1", "memory");
  const tObjs = w("step1", "objects");
  const tGarb = w("step1", "garbage", 1);
  const tReach = w("step1", "reach");
  const objs = [
    { n: "user", x: 330, y: 70, r: true }, { n: "list", x: 540, y: 70, r: true }, { n: "photo", x: 750, y: 70, r: false },
    { n: "cart", x: 330, y: 230, r: true }, { n: "msg", x: 540, y: 230, r: true }, { n: "tab", x: 750, y: 230, r: false },
  ];
  const garb = f >= tGarb;
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s1 - 445, width: 1080, height: 890 }}>
      <AnalogyCard preset="waiter" label="REAL-LIFE ANALOGY: RESTAURANT" real="A *waiter* clears a table only when it's *empty*" tech="The collector frees objects your code can't *reach*" at={0} techAt={w("step1", "garbage") - 6} top={20} />
      <div style={{ position: "absolute", left: 60, top: 440, width: 960, height: 440, ...card(0.15 + 0.3 * P(f, tMem)), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 24, top: 18, opacity: Math.max(0.35, P(f, tMem)) }}><Mono size={22} color={c.muted} weight={700} spacing={2}>MEMORY = ROOM · OBJECTS = TABLES</Mono></div>
        <div style={{ position: "absolute", left: 24, top: 130 }}>
          <div style={{ width: 200, height: 150, borderRadius: 20, border: `3px solid ${c.accent}`, background: alpha(c.accent, 0.12), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 8 }}>
            <Svg d={I.code} col={c.accent} size={50} />
            <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 24, color: c.text }}>YOUR CODE</span>
          </div>
        </div>
        <svg width={960} height={440} style={{ position: "absolute", left: 0, top: 0 }}>
          {([[224, 205, 330, 170, 0], [510, 170, 540, 170, 6], [224, 205, 330, 330, 3], [510, 330, 540, 330, 9]] as number[][]).map(([x1, y1, x2, y2, dl], k) => {
            const d = m1(prog(f, tObjs - 6 + dl, 14));
            return <line key={k} x1={x1} y1={y1} x2={lerp(x1, x2, d)} y2={lerp(y1, y2, d)} stroke={c.accent} strokeWidth={4} strokeDasharray="10 8" strokeDashoffset={-f * 1.5} opacity={0.85} />;
          })}
        </svg>
        {objs.map((o) => (
          <div key={o.n} style={{ position: "absolute", left: o.x, top: o.y + 50, opacity: Math.max(0.35, P(f, tObjs)) }}>
            <Obj name={o.n} state={garb ? (o.r ? 1 : 2) : f >= tObjs ? 1 : 0} w={180} h={100} tag={garb && !o.r ? "GARBAGE" : undefined} glow={garb && !o.r ? 0.5 + 0.5 * Math.sin(f / 5) : 0} />
          </div>
        ))}
        <div style={{ position: "absolute", right: 24, top: 14 }}>{f >= tReach - 2 ? <Chip text="NO ARROW = CAN'T REACH" p={P(f, tReach)} size={20} solid /> : null}</div>
      </div>
    </div>
  );
};

/** Steps 2 + 3 share one board: mark from the roots, then sweep the unmarked objects. */
const Graph: React.FC<BP> = ({ f, w }) => {
  const tRoots = w("step2", "roots");
  const tRef = w("step2", "reference");
  const tMarks = w("step2", "marks");
  const tNot = w("step3", "not");
  const tFrees = w("step3", "frees");
  const tPoint = w("step3", "point");
  const tFreed = w("step3", "freed");
  const N: Record<string, { x: number; y: number }> = { A: { x: 330, y: 150 }, B: { x: 330, y: 420 }, C: { x: 590, y: 420 }, D: { x: 760, y: 150 }, F: { x: 520, y: 640 }, G: { x: 760, y: 640 } };
  const names: Record<string, string> = { A: "user", B: "list", C: "cart", D: "photo", F: "tab 1", G: "tab 2" };
  const markAt: Record<string, number> = { A: tMarks, B: tMarks + 10, C: tMarks + 20 };
  const marked = (k: string) => markAt[k] !== undefined && f >= markAt[k];
  const nMarked = ["A", "B", "C"].filter(marked).length;
  const unmarkedRed = f >= tNot;
  const goneAt: Record<string, number> = { D: tFrees, F: tFreed, G: tFreed };
  const gone = (k: string) => (goneAt[k] !== undefined ? m1((f - goneAt[k] - 30) / 14) : 0);
  const freedCount = (f >= tFrees ? 1 : 0) + (f >= tFreed ? 2 : 0);
  const cyc = f >= tPoint - 4 && f < tFreed + 8;
  const W = 170, Hh = 110;
  const cx = (k: string) => N[k].x + W / 2, cy = (k: string) => N[k].y + Hh / 2;
  const edges: [string, string, number][] = [["R", "A", 0], ["R", "B", 6], ["B", "C", 12], ["F", "G", 0], ["G", "F", 0]];
  const pt = (k: string) => (k === "R" ? { x: 220, y: 420 } : { x: cx(k), y: cy(k) });
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.g - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 830, ...card(0.2), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 28, right: 28, top: 22, display: "flex", justifyContent: "space-between", alignItems: "center", zIndex: 3 }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>HEAP: WHO CAN WE REACH?</Mono>
          {freedCount > 0 ? <Chip text={`FREED: ${freedCount} ${freedCount === 1 ? "object" : "objects"}`} p={P(f, tFrees)} solid size={22} />
            : nMarked > 0 ? <Chip text={`MARKED: ${nMarked} ${nMarked === 1 ? "object" : "objects"}`} p={1} solid size={22} />
            : <Chip text="6 objects" p={1} size={22} />}
        </div>
        <svg width={960} height={830} style={{ position: "absolute", left: 0, top: 0 }}>
          <defs>
            <marker id="gcArrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill={c.accent} /></marker>
            <marker id="gcArrowR" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill={c.red} /></marker>
          </defs>
          {edges.map(([a, b, dl], k) => {
            const isCyc = a === "F" || a === "G";
            const p0 = pt(a), p1 = pt(b);
            const off = isCyc ? (a === "F" ? -16 : 16) : 0;
            const dx = p1.x - p0.x, dy = p1.y - p0.y, L = Math.hypot(dx, dy);
            const ux = dx / L, uy = dy / L;
            const sx = p0.x + ux * (a === "R" ? 0 : 95), sy = p0.y + uy * (a === "R" ? 0 : 60) + off;
            const ex = p1.x - ux * 95, ey = p1.y - uy * 60 + off;
            const d = isCyc ? 1 : m1(prog(f, tRef - 4 + dl, 14));
            const show = isCyc ? 1 - Math.max(gone("F"), 0) : f >= tRef - 6 ? 1 : 0.25;
            const col = isCyc ? (cyc ? c.red : ink(0.4)) : c.accent;
            return <line key={k} x1={sx} y1={sy} x2={lerp(sx, ex, isCyc || f >= tRef - 4 ? d : 1)} y2={lerp(sy, ey, isCyc || f >= tRef - 4 ? d : 1)} stroke={col} strokeWidth={isCyc && cyc ? 5 : 4} opacity={show} markerEnd={isCyc ? (cyc ? "url(#gcArrowR)" : undefined) : "url(#gcArrow)"} strokeDasharray={!isCyc && f < tRef - 4 ? "8 10" : undefined} />;
          })}
        </svg>
        <div style={{ position: "absolute", left: 30, top: 340 }}>
          <div style={{ width: 190, height: 170, borderRadius: 22, border: `3px solid ${c.accent}`, background: alpha(c.accent, f >= tRoots ? 0.2 : 0.08), boxShadow: f >= tRoots ? `0 0 ${18 + 10 * Math.sin(f / 6)}px ${alpha(c.accent, 0.5)}` : undefined, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 6 }}>
            <Svg d={I.code} col={c.accent} size={46} />
            <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 26, color: c.text }}>ROOTS</span>
            <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 17, color: c.muted }}>local variables</span>
          </div>
        </div>
        {Object.keys(N).map((k) => {
          const isMarked = marked(k);
          const st = isMarked ? 1 : unmarkedRed && !markAt[k] ? 2 : 0;
          const tag = isMarked ? "ALIVE" : unmarkedRed && !markAt[k] && gone(k) <= 0 ? (goneAt[k] !== undefined && f >= goneAt[k] ? "FREED" : "NOT MARKED") : undefined;
          return (
            <div key={k} style={{ position: "absolute", left: N[k].x, top: N[k].y }}>
              <Obj name={names[k]} state={st} w={W} h={Hh} tag={tag} gone={gone(k)} glow={isMarked && f < markAt[k] + 12 ? 1 - (f - markAt[k]) / 12 : 0} />
            </div>
          );
        })}
        {cyc && gone("F") < 0.5 ? <div style={{ position: "absolute", left: 470, top: 588, width: 520, display: "flex", justifyContent: "center" }}><RedTag text="POINT AT EACH OTHER" p={P(f, tPoint)} size={20} /></div> : null}
      </div>
    </div>
  );
};

const Twist: React.FC<BP> = ({ f, w }) => {
  const tStop = w("twist", "stop");
  const tStw = w("twist", "stoptheworld");
  const tSec = w("twist", "seconds");
  const stopped = f >= tStop;
  const frozenF = stopped ? tStop : f;
  const pauseLen = stopped ? Math.min(38, (f - tStop) * 0.5) : 0;
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.tw - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 820, ...card(0.2, stopped ? c.red : c.accent), overflow: "hidden", padding: "22px 28px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>OLD COLLECTORS: TO MARK SAFELY</Mono>
          <Chip text={stopped ? "GC WORKING" : "APP RUNNING"} p={1} solid size={22} />
        </div>
        <div style={{ position: "absolute", left: 28, right: 28, top: 90, display: "flex", justifyContent: "space-between" }}>
          {["user 1", "user 2", "user 3"].map((u, k) => (
            <div key={u} style={{ width: 270, height: 230, borderRadius: 20, border: `3px solid ${stopped ? c.red : c.accent}`, background: stopped ? "rgba(0,0,0,0.8)" : alpha(c.accent, 0.1), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 10, position: "relative" }}>
              <Svg d={stopped ? I.pause : I.browser} col={stopped ? c.red : c.accent} size={70} />
              <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 24, color: c.text }}>{u}</span>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 18, color: stopped ? c.red : c.muted, background: "rgba(0,0,0,0.8)", borderRadius: 8, padding: "2px 8px" }}>{stopped ? "FROZEN" : "CLICKING"}</span>
              <Dot x1={40} y1={210} x2={230} y2={210} t={0.02 + 0.96 * (((frozenF + k * 9) % 30) / 30)} col={stopped ? c.red : c.accent} />
            </div>
          ))}
        </div>
        <div style={{ position: "absolute", left: 28, right: 28, top: 370 }}>
          <Timeline f={frozenF} label="YOUR APP" pauseFrom={40} pauseLen={pauseLen} head={stopped ? 40 + pauseLen : ((f * 0.4) % 40)} />
        </div>
        <div style={{ position: "absolute", left: 28, right: 28, top: 500, height: 140, borderRadius: 18, display: "flex", alignItems: "center", gap: 22, padding: "0 26px", boxSizing: "border-box", background: "rgba(0,0,0,0.65)", border: `2px solid ${f >= tStw ? c.red : ink(0.16)}`, opacity: Math.max(0.35, P(f, tStw)) }}>
          <Svg d={I.pause} col={c.red} size={60} />
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 52, color: f >= tStw ? c.red : c.muted, letterSpacing: -2, whiteSpace: "nowrap" }}>{f >= tStw ? "stop-the-world pause" : "..."}</div>
        </div>
        <div style={{ position: "absolute", left: 28, right: 28, top: 670, display: "flex", gap: 16, alignItems: "center" }}>
          <Chip text="BIG APPS" p={Math.max(0.35, P(f, w("twist", "big")))} size={24} />
          {f >= tSec - 2 ? <RedTag text="PAUSE CAN TAKE SECONDS" p={P(f, tSec)} size={24} /> : null}
        </div>
      </div>
    </div>
  );
};

const Step4: React.FC<BP> = ({ f, w }) => {
  const tGen = w("step4", "generations");
  const tDie = w("step4", "die");
  const tYoung = w("step4", "young", 1);
  const tOld = w("step4", "old");
  const tModern = w("step4", "modern");
  const tWhile = w("step4", "while");
  const t1 = w("step4", "1millisecond");
  const youngScan = f >= tYoung - 4 ? ((f - tYoung + 4) % 30) / 30 : -1;
  const oldScan = f >= tOld + 6 && f < tOld + 46 ? (f - tOld - 6) / 40 : -1;
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s4 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 830, ...card(0.2), overflow: "hidden", padding: "22px 28px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>HEAP SPLIT INTO GENERATIONS</Mono>
          {f >= tDie - 2 ? <Chip text="MOST OBJECTS DIE YOUNG" p={P(f, tDie)} solid size={20} /> : <Chip text="2 areas" p={Math.max(0.4, P(f, tGen))} size={20} />}
        </div>
        <div style={{ position: "absolute", left: 28, top: 80, width: 540, height: 380, borderRadius: 20, border: `3px solid ${f >= tYoung ? c.accent : alpha(c.accent, 0.4)}`, background: alpha(c.accent, 0.06), overflow: "hidden" }}>
          <div style={{ position: "absolute", left: 18, top: 14 }}><Mono size={22} color={c.accent} weight={800} spacing={2}>YOUNG</Mono></div>
          <div style={{ position: "absolute", left: 18, right: 18, top: 60, display: "grid", gridTemplateColumns: "repeat(6, 1fr)", gap: 10 }}>
            {Array.from({ length: 24 }).map((_, k) => {
              const life = (f * 1.3 + k * 37) % 60;
              const dead = f >= tDie && life > 38;
              return <div key={k} style={{ height: 50, borderRadius: 9, background: dead ? "transparent" : alpha(c.accent, 0.5), border: `2px solid ${dead ? ink(0.12) : c.accent}` }} />;
            })}
          </div>
          {youngScan >= 0 ? <div style={{ position: "absolute", top: 50, bottom: 0, width: 6, left: `${youngScan * 100}%`, background: c.text, boxShadow: `0 0 16px ${c.accent}` }} /> : null}
          <div style={{ position: "absolute", left: 18, bottom: 14 }}>{f >= tYoung - 2 ? <Chip text="CHECKED OFTEN" p={P(f, tYoung)} solid size={20} /> : null}</div>
        </div>
        <div style={{ position: "absolute", left: 590, top: 80, width: 342, height: 380, borderRadius: 20, border: `3px solid ${f >= tOld ? c.alt : alpha(c.alt, 0.4)}`, background: alpha(c.alt, 0.05), overflow: "hidden" }}>
          <div style={{ position: "absolute", left: 18, top: 14 }}><Mono size={22} color={c.alt} weight={800} spacing={2}>OLD</Mono></div>
          <div style={{ position: "absolute", left: 18, right: 18, top: 60, display: "grid", gridTemplateColumns: "repeat(3, 1fr)", gap: 10 }}>
            {Array.from({ length: 6 }).map((_, k) => <div key={k} style={{ height: 50, borderRadius: 9, background: alpha(c.alt, 0.4), border: `2px solid ${c.alt}` }} />)}
          </div>
          {oldScan >= 0 ? <div style={{ position: "absolute", top: 50, bottom: 0, width: 6, left: `${oldScan * 100}%`, background: c.text, boxShadow: `0 0 16px ${c.alt}` }} /> : null}
          <div style={{ position: "absolute", left: 18, bottom: 14 }}>{f >= tOld - 2 ? <Chip text="CHECKED RARELY" p={P(f, tOld)} col={c.alt} size={20} /> : null}</div>
        </div>
        <div style={{ position: "absolute", left: 28, right: 28, top: 500, opacity: Math.max(0.6, P(f, tModern)) }}>
          <Timeline f={f} label={f >= tModern - 2 ? "MODERN JAVA COLLECTORS: YOUR APP" : "YOUR APP"} pauseFrom={60} pauseLen={f >= t1 ? 0.8 : 0} pauseCol={c.text} head={(f * 0.5) % 100} />
          <div style={{ marginTop: 14, height: 36, borderRadius: 10, border: `2px dashed ${alpha(c.alt, 0.6)}`, position: "relative", overflow: "hidden", opacity: f >= tWhile - 4 ? 1 : 0.3 }}>
            <div style={{ position: "absolute", inset: 0, background: `repeating-linear-gradient(90deg, ${alpha(c.alt, 0.35)} 0 20px, transparent 20px 40px)`, backgroundPositionX: f * 2 }} />
          </div>
          <div style={{ marginTop: 10, display: "flex", gap: 14, alignItems: "center" }}>
            {f >= tWhile - 2 ? <Chip text="GC WORKS WHILE APP RUNS" p={P(f, tWhile)} col={c.alt} size={20} /> : null}
            {f >= t1 - 2 ? <Chip text="PAUSE < 1 ms" p={P(f, t1)} solid size={22} /> : null}
          </div>
        </div>
      </div>
    </div>
  );
};

export const Save: React.FC = () => {
  const s0 = sceneOf("save").startFrame - 16;
  return <SaveForInterview at={wf("save", "save") - s0 - 8} />;
};

/* ------------------------------------------------------------- recap */
export const Recap: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("recap").startFrame - 14;
  const t = (word: string, n = 0) => wf("recap", word, n) - s0;
  const tFour = t("four");
  const bar = pop(f, 6, 180, 14);
  const ok = pop(f, tFour - 4, 220, 11);
  const pulse = Math.max(0, 1 - Math.abs(f - t("collection") - 4) / 10, 0.35 + 0.15 * Math.sin(f / 9));
  const marks: [string, number][] = [["reach", 0], ["marks", 0], ["sweeps", 0], ["young", 0]];
  return (
    <>
      <InterviewSayThis
        items={[
          { title: "1. Can't reach = garbage", sub: "no path from your code", at: 2 },
          { title: "2. Mark from the roots", sub: "follow every reference", at: 6 },
          { title: "3. Sweep the rest", sub: "free unmarked objects", at: 10 },
          { title: "4. Young and old", sub: "check young objects most often", at: 14 },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1030, height: 190, ...card(0.1 + m1(ok) * 0.5), padding: "20px 28px", boxSizing: "border-box", opacity: m1(bar), transform: `scale(${lerp(0.94, 1, m1(bar))})`, display: "flex", alignItems: "center", gap: 20 }}>
        <div style={{ transform: `scale(${1 + 0.12 * pulse})`, filter: `drop-shadow(0 0 ${8 + 18 * pulse}px ${c.accent})` }}><Svg d={I.broom} col={c.accent} size={80} sw={2} /></div>
        <div style={{ display: "flex", alignItems: "center", gap: 12, opacity: lerp(0.45, 1, m1(ok)) }}>
          <Svg d={I.check} col={c.accent} size={40} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 34, color: c.text, lineHeight: 1.12, whiteSpace: "nowrap" }}>Four steps,<br /><span style={{ color: c.accent }}>that's garbage collection</span></span>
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
export const Edge: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("edge").startFrame;
  const tAdd = wf("edge", "adding") - s0, tCant = wf("edge", "cant") - s0, tC = wf("edge", "comment") - s0;
  const vis = pop(f, 10, 200, 13);
  const n = f < tAdd ? 0 : Math.round(1 + (f - tAdd) * 37);
  const clash = f >= tCant;
  const fill = f < tAdd ? 20 : Math.min(96, 20 + (f - tAdd) * 0.45);
  return (
    <>
      <CliffhangerCard question="Your app keeps adding objects to a *list* and never removes them." at={0} promptAt={tC - 2} prompt="Comment what this bug is called" />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1000, height: 250, ...card(0.1 + 0.35 * (clash ? 1 : 0), clash ? c.red : c.accent), overflow: "hidden", opacity: Math.max(0.35, m1(vis)), padding: "22px 28px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", gap: 22, alignItems: "center" }}>
          <div style={{ width: 200, height: 150, borderRadius: 20, border: `3px solid ${c.accent}`, background: alpha(c.accent, 0.12), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 6, transform: `scale(${1 + 0.04 * Math.sin(f / 6)})` }}>
            <Svg d={I.list} col={c.accent} size={50} />
            <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 22, color: c.text, whiteSpace: "nowrap" }}>{n > 0 ? `${fmt(n)} ${n === 1 ? "object" : "objects"}` : "empty list"}</span>
          </div>
          <div style={{ flex: 1, position: "relative", height: 150 }}>
            <Mono size={20} color={c.muted} weight={700} spacing={2}>MEMORY USED</Mono>
            <div style={{ position: "absolute", left: 0, right: 0, top: 40, height: 34, borderRadius: 10, background: ink(0.06), border: `2px solid ${ink(0.15)}`, overflow: "hidden" }}>
              <div style={{ width: `${fill}%`, height: "100%", background: clash ? c.red : c.accent, boxShadow: `0 0 16px ${clash ? c.red : c.accent}` }} />
            </div>
            <div style={{ position: "absolute", left: 0, top: 96 }}>{clash ? <RedTag text="GC CAN'T FREE: STILL REACHABLE" p={P(f, tCant)} size={20} /> : null}</div>
          </div>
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
      <CtaScene kicker="YOUR TURN" line1="Could you explain" accent="garbage collection?" typedText="reach, mark, sweep" tComment={tC} tFollow={tF} />
    </>
  );
};
