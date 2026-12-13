import React from "react";
import { Sequence, useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { fmt, lerp, pop, prog } from "../../../lib";
import { Mono, card } from "../../../ui";
import { CtaScene, Headline } from "../../../shared/Kit";
import { AnalogyCard, Camera, CliffhangerCard, PushIn, SaveForInterview } from "../../../shared/ReelUpgrades";
import { InterviewSayThis, LoadBalancerBoard } from "../../../shared/styles";
import { Chip, I, RedTag, Svg } from "../Parts";
import { sceneOf, wf } from "../timeline";

const c = brand.color;
const m1 = (x: number) => Math.min(1, x);
const ROW = { s1: 445, s2: 1345, s3: 2245, tw: 3145, s4: 4045 };
type WFn = (sc: string, word: string, n?: number) => number;
type BP = { f: number; w: WFn };
const SERVERS = ["S1", "S2", "S3", "S4"];

/** A small server tile (icon + name + optional status line). */
const ServerTile: React.FC<{ name: string; col?: string; on?: number; status?: string; statusCol?: string; w?: number; h?: number; dim?: number; sub?: string }> = ({
  name, col = c.accent, on = 0, status, statusCol, w = 190, h = 170, dim = 1, sub,
}) => (
  <div style={{
    width: w, height: h, borderRadius: 22, boxSizing: "border-box", display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 6,
    border: `3px solid ${on > 0.5 ? col : alpha(col, 0.45)}`, background: on > 0.5 ? alpha(col, 0.16) : brand.t.cardTop,
    boxShadow: on > 0 ? `0 0 ${10 + 24 * on}px ${alpha(col, 0.2 + 0.35 * on)}` : undefined, opacity: dim, transform: `scale(${1 + 0.04 * on})`,
  }}>
    <Svg d={I.server} col={col} size={Math.round(h * 0.32)} />
    <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 30, color: c.text }}>{name}</span>
    {status ? (
      <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 18, letterSpacing: 1, color: statusCol ?? c.muted, background: statusCol && statusCol !== c.accent ? "rgba(0,0,0,0.78)" : undefined, borderRadius: 8, padding: statusCol && statusCol !== c.accent ? "2px 8px" : 0 }}>{status}</span>
    ) : null}
    {sub ? <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 20, color: c.accent }}>{sub}</span> : null}
  </div>
);

/** Glowing request dot travelling a straight line (board coordinates). */
const Dot: React.FC<{ x1: number; y1: number; x2: number; y2: number; t: number; col?: string; r?: number }> = ({ x1, y1, x2, y2, t, col = c.accent, r = 9 }) =>
  t <= 0 || t >= 1 ? null : (
    <div style={{ position: "absolute", left: lerp(x1, x2, t) - r, top: lerp(y1, y2, t) - r, width: r * 2, height: r * 2, borderRadius: r, background: col, boxShadow: `0 0 14px ${alpha(col, 0.8)}` }} />
  );

/* -------------------------------------------------------------- hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const t1 = wf("hook", "1");
  const t4 = wf("hook", "4");
  const land1 = f < t1 ? 0 : Math.max(0, 1 - Math.abs(f - t1 - 6) / 16);
  const land4 = f < t4 ? 0 : Math.max(0, 1 - Math.abs(f - t4 - 6) / 16);
  const bump = 0.06 * Math.max(0, 1 - Math.abs(f - t1 - 3) / 10);
  const caret = Math.floor(f / 8) % 2 === 0;
  const sweep = ((f + 12) % 75) / 75;
  const xs = [120, 360, 600, 840];
  const ptr = Math.floor((f + 4) / 7) % 4;
  return (
    <PushIn from={1.06} to={1} start={-12} dur={66}>
      <div style={{ position: "absolute", left: 60, right: 60, top: 248 }}>
        <div style={{ display: "inline-flex", alignItems: "center", gap: 10, padding: "6px 14px", borderRadius: 10, background: "rgba(0,0,0,0.6)", border: `1.5px solid ${alpha(c.accent, 0.6)}` }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, letterSpacing: 4, color: c.accent }}>INTERVIEWER ASKED:</span>
          <span style={{ width: 4, height: 26, background: caret ? c.accent : "transparent" }} />
        </div>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 72, letterSpacing: -2, color: c.text, lineHeight: 0.98, marginTop: 12 }}>
          How a load<br />
          <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 84, letterSpacing: -1 }}>balancer works</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 500, height: 190, ...card(0.55), display: "flex", alignItems: "center", gap: 30, padding: "0 34px", boxSizing: "border-box", overflow: "hidden" }}>
        <div style={{ position: "absolute", top: 0, bottom: 0, width: 160, left: lerp(-200, 1000, sweep), background: `linear-gradient(90deg, transparent, ${alpha(c.accent, 0.12)}, transparent)`, transform: "skewX(-18deg)" }} />
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 112, letterSpacing: -5, color: c.accent, lineHeight: 1, transform: `scale(${1 + bump})`, transformOrigin: "left center", whiteSpace: "nowrap" }}>1 million</div>
        <div>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, letterSpacing: 3, color: c.muted }}>REQUESTS</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 52, color: c.text, letterSpacing: -2, lineHeight: 1.1, whiteSpace: "nowrap" }}>4 servers</div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 500, height: 190, borderRadius: 26, pointerEvents: "none", border: `3px solid ${alpha(c.accent, 0.9 * land1)}`, boxShadow: `0 0 ${50 * land1}px ${alpha(c.accent, 0.55 * land1)}, inset 0 0 ${40 * land1}px ${alpha(c.accent, 0.25 * land1)}` }} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 720, height: 500, ...card(0.25), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 30, right: 30, top: 24, display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={24} color={c.muted} weight={700} spacing={3}>TRAFFIC · LIVE</Mono>
          <Chip text="4 SERVERS" p={Math.max(0.5, 0.5 + land4)} solid={f >= t4} size={24} />
        </div>
        <div style={{ position: "absolute", left: 330, top: 80, width: 300, height: 70, borderRadius: 16, background: c.accent, display: "flex", alignItems: "center", justifyContent: "center", gap: 12, boxShadow: `0 0 ${20 + 10 * Math.sin(f / 5)}px ${alpha(c.accent, 0.6)}` }}>
          <Svg d={I.lb} col={c.bg} size={38} sw={2.2} />
          <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 24, letterSpacing: 2, color: c.bg }}>LOAD BALANCER</span>
        </div>
        <svg width={960} height={500} style={{ position: "absolute", left: 0, top: 0 }}>
          {xs.map((x, i) => <line key={i} x1={480} y1={150} x2={x} y2={250} stroke={alpha(c.accent, i === ptr ? 0.9 : 0.3)} strokeWidth={i === ptr ? 4 : 2} strokeDasharray="8 8" strokeDashoffset={-f * 2} />)}
        </svg>
        {Array.from({ length: 8 }).map((_, k) => {
          const t = ((f + k * 7) % 28) / 28;
          return <Dot key={k} x1={480} y1={150} x2={xs[(Math.floor((f + k * 7) / 28) + k) % 4]} y2={250} t={t} />;
        })}
        {Array.from({ length: 4 }).map((_, k) => <Dot key={`in${k}`} x1={480} y1={-20} x2={480} y2={80} t={((f + k * 7) % 28) / 28} r={7} />)}
        <div style={{ position: "absolute", left: 0, right: 0, top: 255, display: "flex", justifyContent: "space-around", padding: "0 10px" }}>
          {SERVERS.map((s, i) => <ServerTile key={s} name={s} on={i === ptr ? 1 : land4} sub="250,000" h={160} />)}
        </div>
        <div style={{ position: "absolute", left: 30, right: 30, bottom: 22, display: "flex", justifyContent: "center" }}>
          <Mono size={24} color={c.muted} weight={700} spacing={2}>1,000,000 ÷ 4 = 250,000 requests each</Mono>
        </div>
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
  const tMil = t("problem", "1");
  const tSlow = t("problem", "slow");
  const tCrash = t("problem", "crashes");
  const tErr = t("problem", "errors");
  const t4 = t("question", "4");
  const t250 = t("question", "250000");
  const h1 = Math.min(prog(f, 0, 8), 1 - prog(f, qS - 5, 4));
  const h2 = prog(f, qS - 1, 6);
  // requests counter starts at a real mid-load value, never 0
  const reqs = Math.min(1_000_000, 412_000 + Math.floor(f * 4_900));
  const load = f >= tMil ? Math.min(1.45, 0.98 + (f - tMil) / 60) : 0.62 + (f / Math.max(1, tMil)) * 0.36;
  const crashed = f >= tCrash;
  const shake = crashed && f < tCrash + 14 ? Math.sin(f * 2.2) * 6 : 0;
  const barCol = crashed ? c.red : f >= tSlow ? c.amber : c.accent;
  return (
    <>
      <Headline kicker="THE PROBLEM" title="One server," accent="too much" p={h1} />
      <Headline kicker="THE PUZZLE" title="Split it" accent="4 ways?" p={h2} />
      <Camera keys={[{ at: 0, x: 540, y: 445 }, { at: tCrash - 8, x: 540, y: 435, zoom: 1.015 }, { at: qS - 8, x: 540, y: 1345 }]}>
        <div style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 890 }}>
          <div style={{ position: "absolute", left: 60, top: 40, width: 960, height: 780, ...card(0.2, crashed ? c.red : c.accent), overflow: "hidden", padding: "26px 30px", boxSizing: "border-box", transform: `translateX(${shake}px)` }}>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
              <Mono size={24} color={c.muted} weight={700} spacing={3}>ONE SERVER · ALL TRAFFIC</Mono>
              <Chip text={`${fmt(reqs)} REQUESTS`} p={1} size={24} solid={f >= tMil} />
            </div>
            <div style={{ display: "flex", alignItems: "center", gap: 36, marginTop: 34 }}>
              <ServerTile name="S1" col={crashed ? c.red : c.accent} on={1} w={260} h={250} status={crashed ? "CRASHED" : f >= tSlow ? "SLOW" : "BUSY"} statusCol={crashed ? c.red : f >= tSlow ? c.amber : c.muted} />
              <div style={{ flex: 1 }}>
                <div style={{ display: "flex", justifyContent: "space-between" }}>
                  <Mono size={22} color={c.muted} weight={700} spacing={2}>LOAD</Mono>
                  <Mono size={22} color={barCol} weight={700}>{load > 1 ? "OVERLOADED" : `${Math.round(load * 100)}%`}</Mono>
                </div>
                <div style={{ height: 50, borderRadius: 14, background: ink(0.1), overflow: "hidden", border: `2px solid ${alpha(barCol, 0.7)}`, marginTop: 8 }}>
                  <div style={{ width: `${Math.min(100, load * 100)}%`, height: "100%", background: barCol, boxShadow: `0 0 20px ${alpha(barCol, 0.6)}` }} />
                </div>
                <div style={{ display: "flex", gap: 12, marginTop: 20, flexWrap: "wrap" }}>
                  <RedTag text="SLOW" p={pop(f, tSlow - 2, 200, 12)} col={c.amber} size={24} />
                  <RedTag text="CRASHED" p={pop(f, tCrash - 2, 200, 12)} size={24} />
                </div>
              </div>
            </div>
            <div style={{ marginTop: 60 }}>
              <Mono size={22} color={c.muted} weight={700} spacing={2}>USERS</Mono>
              <div style={{ display: "flex", gap: 14, marginTop: 12 }}>
                {Array.from({ length: 6 }).map((_, i) => {
                  const e = pop(f, tErr - 4 + i * 3, 220, 12);
                  return (
                    <div key={i} style={{ flex: 1, height: 200, borderRadius: 18, background: e > 0.5 ? "rgba(0,0,0,0.78)" : ink(0.06), border: `2px solid ${e > 0.5 ? c.red : ink(0.14)}`, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 8, transform: `scale(${lerp(1, 1.04, m1(e))})` }}>
                      <Svg d={e > 0.5 ? I.x : I.user} col={e > 0.5 ? c.red : c.muted} size={54} sw={2} />
                      <Mono size={18} color={e > 0.5 ? c.red : c.muted} weight={700}>{e > 0.5 ? "ERROR" : "waiting"}</Mono>
                    </div>
                  );
                })}
              </div>
            </div>
          </div>
        </div>
        <div style={{ position: "absolute", left: 0, top: 900, width: 1080, height: 890 }}>
          <div style={{ position: "absolute", left: 60, top: 40, width: 960, height: 780, ...card(0.25), padding: "36px 40px", boxSizing: "border-box" }}>
            <Mono size={24} color={c.accent} weight={700} spacing={3}>THE PUZZLE</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: c.text, letterSpacing: -2, lineHeight: 1.1, marginTop: 16 }}>
              How do <span style={{ color: c.accent, fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400 }}>4 servers</span> split it?
            </div>
            <div style={{ display: "flex", gap: 20, marginTop: 40 }}>
              {[
                { n: "01", t: "HELPER AT THE DOOR", on: t4 },
                { n: "02", t: "ONE ADDRESS", on: t4 + 8 },
                { n: "03", t: "PICK A SERVER", on: t4 + 16 },
                { n: "04", t: "HEALTH CHECKS", on: t4 + 24 },
              ].map((it) => {
                const p = pop(f, it.on - 2, 200, 13);
                return (
                  <div key={it.n} style={{ flex: 1, height: 220, ...card(0.2 * m1(p)), padding: 20, boxSizing: "border-box", opacity: Math.max(0.4, m1(p)), transform: `translateY(${(1 - m1(p)) * 18}px)` }}>
                    <Mono size={22} color={c.accent} weight={700}>{it.n}</Mono>
                    <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 30, color: c.text, letterSpacing: -1, marginTop: 16, lineHeight: 1.15 }}>{it.t}</div>
                  </div>
                );
              })}
            </div>
            <div style={{ marginTop: 36 }}>
              <Chip text="250,000 REQUESTS EACH" p={Math.max(0.4, pop(f, t250 - 2, 200, 12))} solid={f >= t250} size={28} />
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
    { at: w("step1", "long") - 6, x: 540, y: ROW.s1 + 8, zoom: 1.01 },
    { at: w("step1", "helper") - 4, x: 540, y: ROW.s1 - 6, zoom: 1.015 },
    { at: w("step1", "balancer") - 4, x: 540, y: ROW.s1 + 6, zoom: 1.01 },
    { at: cam("step2", "step"), x: 540, y: ROW.s2 },
    { at: w("step2", "forwards") - 6, x: 540, y: ROW.s2 - 22 },
    { at: cam("step3", "step"), x: 540, y: ROW.s3 },
    { at: w("step3", "250000") - 6, x: 540, y: ROW.s3 + 14 },
    { at: w("step3", "least") - 6, x: 540, y: ROW.s3 - 4, zoom: 1.0 },
    { at: cam("twist", "but"), x: 540, y: ROW.tw },
    { at: w("twist", "fourth") - 6, x: 540, y: ROW.tw - 8, zoom: 1.015 },
    { at: cam("step4", "step"), x: 540, y: ROW.s4 },
    { at: w("step4", "out") - 6, x: 540, y: ROW.s4 + 6, zoom: 1.01 },
    { at: w("step4", "thats") - 6, x: 540, y: ROW.s4, zoom: 1.0 },
  ];
  const vis = (from: number, to: number) => Math.min(prog(f, from - 1, 6), 1 - prog(f, to - 5, 4));
  const H = [vis(-6, S("step2")), vis(S("step2"), S("step3")), vis(S("step3"), S("twist")), vis(S("twist"), S("step4")), prog(f, S("step4") - 1, 6)];
  return (
    <>
      <Headline kicker="STEP 1" title="A helper at" accent="the door" p={H[0]} />
      <Headline kicker="STEP 2" title="One" accent="address" p={H[1]} />
      <Headline kicker="STEP 3" title="Pick a" accent="server" p={H[2]} />
      <Headline kicker="THE CATCH" title="One server" accent="crashes" p={H[3]} />
      <Headline kicker="STEP 4" title="Health" accent="checks" p={H[4]} />
      <Camera keys={keys}>
        <Step1 f={f} w={w} />
        <Step2 f={f} w={w} />
        <Step3 f={f} w={w} s3={S("step3")} />
        <Twist f={f} w={w} />
        <Step4 f={f} w={w} />
      </Camera>
    </>
  );
};

const Step1: React.FC<BP> = ({ f, w }) => {
  const at = w("step1", "step") + 2;
  const tLong = w("step1", "long");
  const tOpen = w("step1", "4");
  const tHelper = w("step1", "helper");
  const tReq = w("step1", "requests");
  const lanes = pop(f, tOpen - 3, 200, 13);
  const help = pop(f, tHelper - 3, 200, 13);
  const laneX = [70, 160, 250, 340];
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s1 - 445, width: 1080, height: 890 }}>
      <AnalogyCard preset="queue" label="REAL-LIFE ANALOGY: SUPERMARKET" real="A *helper* sends each shopper to a free lane" tech="A *load balancer* does that for requests" at={Math.min(at, 0)} techAt={tReq - 10} top={20} />
      <div style={{ position: "absolute", left: 60, top: 400, width: 960, height: 450, display: "flex", gap: 20 }}>
        <div style={{ flex: 1, ...card(0.15), padding: 24, boxSizing: "border-box", position: "relative", overflow: "hidden" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>1 CASHIER</Mono>
          <div style={{ position: "absolute", left: 40, top: 80, width: 70, height: 70, borderRadius: 14, border: `2px solid ${c.muted}`, display: "flex", alignItems: "center", justifyContent: "center" }}><Svg d={I.cart} col={c.muted} size={44} /></div>
          {Array.from({ length: 9 }).map((_, i) => {
            const y = 175 + i * 26 + Math.sin((f + i * 9) / 10) * 2;
            return <div key={i} style={{ position: "absolute", left: 62 + (i % 2) * 8, top: y, width: 24, height: 24, borderRadius: 12, background: f >= tLong ? c.red : c.muted, opacity: 0.9 - i * 0.05 }} />;
          })}
          <div style={{ position: "absolute", left: 140, top: 200 }}><RedTag text="LONG LINE" p={Math.max(0.3, pop(f, tLong - 2, 200, 12))} size={22} /></div>
          <div style={{ position: "absolute", left: 140, top: 270 }}><Mono size={22} color={c.muted} weight={700}>everyone waits</Mono></div>
        </div>
        <div style={{ flex: 1, ...card(0.2 + 0.3 * m1(lanes)), padding: 24, boxSizing: "border-box", position: "relative", overflow: "hidden" }}>
          <Mono size={22} color={c.accent} weight={700} spacing={2}>4 LANES + HELPER</Mono>
          <div style={{ position: "absolute", left: 175, top: 70, width: 90, height: 64, borderRadius: 14, background: help > 0.5 ? c.accent : ink(0.08), border: `2px solid ${c.accent}`, display: "flex", alignItems: "center", justifyContent: "center", transform: `scale(${lerp(0.9, 1, m1(help))})`, boxShadow: help > 0.5 ? `0 0 20px ${alpha(c.accent, 0.6)}` : undefined }}>
            <Svg d={I.user} col={help > 0.5 ? c.bg : c.accent} size={40} sw={2.2} />
          </div>
          {laneX.map((x, i) => (
            <div key={i} style={{ position: "absolute", left: x + 20, top: 170, width: 60, height: 230, borderRadius: 12, border: `2px dashed ${alpha(c.accent, 0.5 * m1(lanes) + 0.15)}`, opacity: Math.max(0.3, m1(lanes)) }}>
              <div style={{ position: "absolute", bottom: 6, left: 6, right: 6, height: 40, borderRadius: 8, background: alpha(c.accent, 0.2), display: "flex", alignItems: "center", justifyContent: "center" }}>
                <Mono size={18} color={c.accent} weight={700}>{i + 1}</Mono>
              </div>
            </div>
          ))}
          {f >= tOpen ? Array.from({ length: 6 }).map((_, k) => {
            const cyc = Math.floor((f - tOpen + k * 8) / 32);
            const t = ((f - tOpen + k * 8) % 32) / 32;
            const lane = (cyc + k) % 4;
            return <Dot key={k} x1={220} y1={140} x2={laneX[lane] + 50} y2={340} t={t} r={11} />;
          }) : null}
        </div>
      </div>
    </div>
  );
};

const Step2: React.FC<BP> = ({ f, w }) => {
  const tOne = w("step2", "one");
  const tSits = w("step2", "sits");
  const tFirst = w("step2", "first");
  const tFwd = w("step2", "forwards");
  const tNever = w("step2", "never");
  const ghost = prog(f, w("step2", "step") - 20, 12);
  const addr = pop(f, tOne - 3, 200, 12);
  const lbOn = pop(f, tSits - 3, 200, 12);
  const firstGlow = f >= tFirst ? 0.5 + 0.5 * Math.sin(f / 5) : 0;
  const hid = pop(f, tFwd - 4, 200, 13);
  const xs = [150, 370, 590, 810];
  const ptr = Math.floor(Math.max(0, f - tFwd) / 18) % 4;
  const cyc = (f % 36) / 36;
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s2 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 20, width: 960, height: 830, ...card(0.2), boxSizing: "border-box", opacity: Math.max(0.5, ghost), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 0, right: 0, top: 24, display: "flex", justifyContent: "center", gap: 26 }}>
          {Array.from({ length: 5 }).map((_, i) => (
            <div key={i} style={{ width: 80, height: 80, borderRadius: 40, border: `2px solid ${alpha(c.accent, 0.5)}`, display: "flex", alignItems: "center", justifyContent: "center", transform: `translateY(${Math.sin((f + i * 11) / 12) * 3}px)` }}>
              <Svg d={I.user} col={c.text} size={46} />
            </div>
          ))}
        </div>
        <div style={{ position: "absolute", left: 30, top: 50 }}><Mono size={20} color={c.muted} weight={700} spacing={2}>USERS</Mono></div>
        <div style={{ position: "absolute", left: 0, right: 0, top: 150, display: "flex", justifyContent: "center" }}>
          <div style={{ display: "flex", alignItems: "center", gap: 14, ...card(0.2 + 0.5 * m1(addr)), padding: "14px 26px", transform: `scale(${lerp(0.94, 1, m1(addr))})` }}>
            <Svg d={I.globe} col={c.accent} size={40} />
            <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 32, color: c.text }}>shop.example.com</span>
            <Chip text="ONE ADDRESS" p={Math.max(0.35, addr)} solid={f >= tOne} size={22} />
          </div>
        </div>
        <div style={{ position: "absolute", left: 300, top: 290, width: 360, height: 90, borderRadius: 18, background: lbOn > 0.5 ? c.accent : ink(0.08), border: `3px solid ${c.accent}`, display: "flex", alignItems: "center", justifyContent: "center", gap: 14, boxShadow: `0 0 ${16 + 24 * firstGlow}px ${alpha(c.accent, 0.3 + 0.4 * firstGlow)}` }}>
          <Svg d={I.lb} col={lbOn > 0.5 ? c.bg : c.accent} size={46} sw={2.2} />
          <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 28, letterSpacing: 2, color: lbOn > 0.5 ? c.bg : c.accent }}>LOAD BALANCER</span>
        </div>
        <div style={{ position: "absolute", left: 40, top: 316 }}><Chip text="HITS IT FIRST" p={pop(f, tFirst - 2, 200, 12)} size={20} solid={f >= tFirst} /></div>
        <Dot x1={480} y1={110} x2={480} y2={290} t={cyc} r={11} />
        <svg width={960} height={830} style={{ position: "absolute", left: 0, top: 0 }}>
          {xs.map((x, i) => <line key={i} x1={480} y1={380} x2={x} y2={520} stroke={alpha(c.accent, f >= tFwd && i === ptr ? 0.9 : 0.25)} strokeWidth={f >= tFwd && i === ptr ? 4 : 2} strokeDasharray="8 8" strokeDashoffset={-f * 2} />)}
        </svg>
        {f >= tFwd ? <Dot x1={480} y1={380} x2={xs[ptr]} y2={520} t={((f - tFwd) % 18) / 18} r={11} /> : null}
        <div style={{ position: "absolute", left: 40, right: 40, top: 520, height: 280, borderRadius: 24, border: `3px dashed ${alpha(c.accent, 0.25 + 0.35 * m1(hid))}`, background: ink(0.03) }}>
          <div style={{ position: "absolute", left: 20, top: 14 }}><Mono size={20} color={c.muted} weight={700} spacing={2}>BEHIND IT</Mono></div>
          <div style={{ position: "absolute", left: 0, right: 0, top: 80, display: "flex", justifyContent: "space-around" }}>
            {SERVERS.map((s, i) => <ServerTile key={s} name={s} h={150} w={170} on={f >= tFwd && i === ptr ? 1 : 0} dim={Math.max(0.45, m1(hid))} />)}
          </div>
          <div style={{ position: "absolute", right: 20, top: 12 }}><Chip text="USERS NEVER SEE THESE" p={pop(f, tNever - 2, 200, 12)} size={20} solid={f >= tNever} /></div>
        </div>
      </div>
    </div>
  );
};

const Step3: React.FC<BP & { s3: number }> = ({ f, w, s3 }) => {
  const tRound = w("step3", "round");
  const words = [w("step3", "one"), w("step3", "two"), w("step3", "three", 1), w("step3", "four"), w("step3", "one", 1)];
  const t250 = w("step3", "250000");
  const tLeast = w("step3", "least");
  const tFew = w("step3", "fewest");
  const ghost = prog(f, s3 - 24, 12);
  const least = f >= tLeast - 4;
  let ptr: number;
  if (least) ptr = 1;
  else if (f >= words[4] + 12) ptr = Math.floor((f - words[4]) / 10) % 4;
  else {
    const k = words.reduce((a, t, i) => (f >= t - 2 ? i : a), -1);
    ptr = k < 0 ? Math.floor(Math.max(0, f - s3) / 14) % 4 : k % 4;
  }
  const rrConns = [3, 3, 3, 3];
  const lcConns = [6, 2, 5, 4];
  const servers = SERVERS.map((id, i) => ({ id, conns: least ? lcConns[i] : rrConns[i], health: "up" as const }));
  const algo = least ? "LEAST CONNECTIONS" : f >= tRound - 4 ? "ROUND ROBIN" : "HOW DOES IT PICK?";
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s3 - 445, width: 1080, height: 890, opacity: Math.max(0.5, ghost) }}>
      <div style={{ position: "absolute", left: 60, top: 10, width: 960, height: 860, ...card(0.15), boxSizing: "border-box" }} />
      <Sequence from={s3 - 30} layout="none">
        <div style={{ position: "absolute", left: 0, top: -250, width: 1080, height: 1140 }}>
          <LoadBalancerBoard algo={algo} servers={servers} pointer={ptr} />
        </div>
      </Sequence>
      <div style={{ position: "absolute", left: 60, right: 60, top: 760, display: "flex", justifyContent: "center", gap: 14, flexWrap: "nowrap" }}>
        {f < tLeast - 4 ? (
          <Chip text="1,000,000 ÷ 4 = 250,000 REQUESTS EACH" p={Math.max(0.4, pop(f, t250 - 2, 200, 12))} solid={f >= t250} size={26} />
        ) : (
          <Chip text="NEXT REQUEST → FEWEST OPEN (S2)" p={Math.max(0.4, pop(f, tFew - 2, 200, 12))} solid={f >= tFew} size={26} />
        )}
      </div>
    </div>
  );
};

const Twist: React.FC<BP> = ({ f, w }) => {
  const tCrash = w("twist", "crashes");
  const tFourth = w("twist", "fourth");
  const tFail = w("twist", "one", 1);
  const ghost = prog(f, w("twist", "but") - 16, 12);
  const down = f >= tCrash;
  const ptr = Math.floor(Math.max(0, f - (tCrash - 20)) / 9) % 4;
  const n = Math.max(0, Math.floor((f - (tCrash - 20)) / 9));
  const log = Array.from({ length: 5 }).map((_, k) => n - 4 + k).filter((i) => i >= 0);
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.tw - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 20, width: 960, height: 830, ...card(0.2, c.red), padding: "26px 30px", boxSizing: "border-box", opacity: Math.max(0.5, ghost) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <RedTag text="THE CATCH" p={1} size={24} />
          <Chip text="ROUND ROBIN" p={0.8} size={22} />
        </div>
        <div style={{ display: "flex", justifyContent: "space-around", marginTop: 26 }}>
          {SERVERS.map((s, i) => {
            const isDown = down && i === 2;
            return <ServerTile key={s} name={s} h={170} w={190} col={isDown ? c.red : c.accent} on={i === ptr ? 1 : 0} status={isDown ? "DOWN" : "UP"} statusCol={isDown ? c.red : c.accent} />;
          })}
        </div>
        <div style={{ marginTop: 24, ...card(0.05), padding: "16px 22px", height: 330, boxSizing: "border-box", overflow: "hidden" }}>
          <Mono size={20} color={c.muted} weight={700} spacing={2}>REQUEST LOG</Mono>
          {log.map((i) => {
            const srv = i % 4;
            const bad = down && srv === 2 && i >= 2;
            return (
              <div key={i} style={{ display: "flex", alignItems: "center", gap: 18, height: 50, marginTop: 6, borderRadius: 10, padding: "0 14px", background: bad ? "rgba(0,0,0,0.78)" : ink(0.05), border: `2px solid ${bad ? c.red : ink(0.1)}` }}>
                <Mono size={22} color={c.muted} weight={700}>#{fmt(1001 + i)}</Mono>
                <Mono size={22} color={c.text} weight={700}>→ {SERVERS[srv]}</Mono>
                <span style={{ marginLeft: "auto", display: "flex", alignItems: "center", gap: 8 }}>
                  <Svg d={bad ? I.x : I.check} col={bad ? c.red : c.accent} size={30} sw={2.6} />
                  <Mono size={20} color={bad ? c.red : c.accent} weight={700}>{bad ? "ERROR" : "OK"}</Mono>
                </span>
              </div>
            );
          })}
        </div>
        <div style={{ marginTop: 22, display: "flex", gap: 12, flexWrap: "wrap" }}>
          <RedTag text="STILL SENDS EVERY 4TH REQUEST" p={pop(f, tFourth - 2, 200, 12)} size={22} col={c.amber} />
          <RedTag text="ONE IN FOUR REQUESTS FAIL" p={pop(f, tFail - 2, 200, 12)} size={22} />
        </div>
      </div>
    </div>
  );
};

const Step4: React.FC<BP> = ({ f, w }) => {
  const tHealth = w("step4", "health");
  const tSec = w("step4", "seconds");
  const tChecks = w("step4", "checks", 1);
  const tAns = w("step4", "answering");
  const tOut = w("step4", "out");
  const t3 = w("step4", "3");
  const tBack = w("step4", "back");
  const tMil = w("step4", "million");
  const ghost = prog(f, w("step4", "step") - 20, 12);
  const xs = [150, 370, 590, 810];
  const out = f >= tOut && f < tBack;
  const noAns = f >= tAns - 4 && f < tBack;
  const backP = pop(f, tBack - 2, 200, 12);
  const beat = f >= tChecks - 6 ? ((f - (tChecks - 6)) % 30) / 30 : -1;
  const outP = pop(f, tOut - 2, 200, 13);
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s4 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 10, width: 960, height: 850, ...card(0.2), boxSizing: "border-box", opacity: Math.max(0.5, ghost), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 28, right: 28, top: 22, display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Chip text="HEALTH CHECKS" p={Math.max(0.45, pop(f, tHealth - 2, 200, 12))} solid={f >= tHealth} size={24} />
          <Chip text="EVERY FEW SECONDS" p={Math.max(0.35, pop(f, tSec - 2, 200, 12))} size={22} />
        </div>
        <div style={{ position: "absolute", left: 300, top: 100, width: 360, height: 90, borderRadius: 18, background: c.accent, display: "flex", alignItems: "center", justifyContent: "center", gap: 14, boxShadow: `0 0 ${18 + 10 * Math.sin(f / 6)}px ${alpha(c.accent, 0.55)}` }}>
          <Svg d={I.pulse} col={c.bg} size={46} sw={2.4} />
          <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 28, letterSpacing: 2, color: c.bg }}>LOAD BALANCER</span>
        </div>
        <svg width={960} height={850} style={{ position: "absolute", left: 0, top: 0 }}>
          {xs.map((x, i) => {
            const cut = i === 2 && out;
            return <line key={i} x1={480} y1={190} x2={x} y2={360} stroke={cut ? alpha(c.red, 0.5) : alpha(c.accent, 0.35)} strokeWidth={2.5} strokeDasharray={cut ? "4 14" : "8 8"} strokeDashoffset={-f * 2} />;
          })}
        </svg>
        {beat >= 0 ? xs.map((x, i) => <Dot key={i} x1={480} y1={190} x2={x} y2={360} t={beat} r={10} col={i === 2 && noAns ? c.red : c.accent} />) : null}
        <div style={{ position: "absolute", left: 0, right: 0, top: 602, display: "flex", justifyContent: "space-around" }}>
          {xs.map((x, i) => {
            const bad = i === 2 && noAns;
            const reply = beat > 0.7 || (beat >= 0 && beat < 0.25);
            return (
              <div key={i} style={{ width: 170, height: 40, display: "flex", justifyContent: "center", opacity: f >= tChecks - 6 ? 1 : 0 }}>
                {bad ? <RedTag text="NO ANSWER" p={1} size={18} /> : reply ? <Chip text="200 OK ✓" p={1} size={18} /> : <Mono size={18} color={c.muted} weight={700}>GET /health</Mono>}
              </div>
            );
          })}
        </div>
        <div style={{ position: "absolute", left: 0, right: 0, top: 370, display: "flex", justifyContent: "space-around" }}>
          {SERVERS.map((s, i) => {
            const isOut = i === 2 && out;
            const isBad = i === 2 && noAns;
            const isBack = i === 2 && f >= tBack;
            const sharing = f >= t3 && !isOut && i !== 2 && f < tBack;
            return (
              <div key={s} style={{ transform: `translateY(${isOut ? 22 * m1(outP) : 0}px)`, opacity: isOut ? lerp(1, 0.45, m1(outP)) : 1 }}>
                <ServerTile name={s} w={190} h={180} col={isBad ? c.red : c.accent} on={sharing || isBack ? 1 : 0}
                  status={isBack ? "BACK IN" : isOut ? "TAKEN OUT" : isBad ? "NO ANSWER" : "HEALTHY"} statusCol={isBad || isOut ? c.red : c.accent} />
              </div>
            );
          })}
        </div>
        <div style={{ position: "absolute", left: 28, right: 28, top: 668, display: "flex", gap: 12, flexWrap: "wrap", justifyContent: "center" }}>
          {f < tBack ? (
            <Chip text="S1 · S2 · S4 SHARE THE LOAD" p={Math.max(0.35, pop(f, t3 - 2, 200, 12))} solid={f >= t3} size={24} />
          ) : (
            <Chip text="S3 IS HEALTHY → BACK IN" p={Math.max(0.5, backP)} solid size={24} />
          )}
        </div>
        <div style={{ position: "absolute", left: 28, right: 28, top: 740, display: "flex", justifyContent: "center" }}>
          <Chip text="4 SERVERS · 1 MILLION REQUESTS" p={Math.max(0.35, pop(f, tMil - 2, 200, 12))} solid={f >= tMil} size={28} />
        </div>
      </div>
    </div>
  );
};

/* -------------------------------------------------------------- save */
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
  const pulse = Math.max(0, 1 - Math.abs(f - t("thats") - 4) / 10, 0.35 + 0.15 * Math.sin(f / 9));
  return (
    <>
      <InterviewSayThis
        items={[
          { title: "1. A helper at the door", sub: "sends each request to a server", at: Math.min(t("helper") - 6, 2) },
          { title: "2. One address in front", sub: "users never see the servers", at: Math.min(t("sits") - 6, 6) },
          { title: "3. Picks a server", sub: "round robin · least connections", at: Math.min(t("picks") - 6, 10) },
          { title: "4. Health checks", sub: "broken servers are taken out", at: Math.min(t("health") - 6, 14) },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1010, height: 190, ...card(0.1 + m1(ok) * 0.5), padding: "20px 32px", boxSizing: "border-box", opacity: m1(bar), transform: `scale(${lerp(0.94, 1, m1(bar))})`, display: "flex", alignItems: "center", gap: 26 }}>
        <div style={{ transform: `scale(${1 + 0.12 * pulse})`, filter: `drop-shadow(0 0 ${8 + 18 * pulse}px ${c.accent})` }}><Svg d={I.lb} col={c.accent} size={90} sw={2} /></div>
        <div style={{ display: "flex", alignItems: "center", gap: 14, opacity: lerp(0.45, 1, m1(ok)) }}>
          <Svg d={I.check} col={c.accent} size={44} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 36, color: c.text, lineHeight: 1.12, whiteSpace: "nowrap" }}>Four steps,<br /><span style={{ color: c.accent }}>and that's a load balancer</span></span>
        </div>
        <div style={{ display: "flex", gap: 10, marginLeft: "auto" }}>
          {["helper", "sits", "picks", "health"].map((wd, k) => {
            const p = pop(f, t(wd) - 2, 220, 12);
            return <div key={wd} style={{ width: 40, height: 40, borderRadius: 10, display: "flex", alignItems: "center", justifyContent: "center", background: p > 0.5 ? c.accent : "transparent", border: `2px solid ${p > 0.5 ? c.accent : ink(0.2)}`, transform: `scale(${lerp(0.8, 1, m1(p))})`, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, color: p > 0.5 ? c.bg : c.muted }}>{k + 1}</div>;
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
  const tWhat = wf("edge", "what") - s0, tLogin = wf("edge", "login") - s0, t2 = wf("edge", "2") - s0, tC = wf("edge", "comment") - s0;
  const vis = pop(f, tWhat - 4, 200, 13);
  const saved = pop(f, tLogin - 3, 200, 12);
  const clash = pop(f, t2 + 6, 220, 12);
  const on = clash > 0.5;
  const shake = on && f < t2 + 20 ? Math.sin(f * 2.2) * 5 : 0;
  const dotT = ((f % 40) / 40);
  return (
    <>
      <CliffhangerCard question="What if a user's *login* lives only on *server 2*?" at={0} promptAt={tC - 2} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 980, height: 270, ...card(0.1 + 0.35 * (on ? 1 : 0), on ? c.red : c.accent), overflow: "hidden", opacity: Math.max(0.35, m1(vis)), transform: `translateX(${shake}px)`, padding: "22px 28px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", gap: 18, alignItems: "center" }}>
          <ServerTile name="S2" w={170} h={150} on={saved > 0.5 ? 1 : 0} status="LOGIN SAVED" statusCol={c.accent} />
          <div style={{ flex: 1, position: "relative", height: 150 }}>
            <Mono size={20} color={c.muted} weight={700} spacing={2}>NEXT REQUEST</Mono>
            <div style={{ position: "absolute", left: 0, right: 0, top: 70, height: 4, background: alpha(c.accent, 0.3), borderRadius: 2 }} />
            <div style={{ position: "absolute", left: `${dotT * 90}%`, top: 61, width: 22, height: 22, borderRadius: 11, background: on ? c.red : c.accent, boxShadow: `0 0 14px ${on ? c.red : c.accent}` }} />
            <div style={{ position: "absolute", left: 0, top: 100 }}><RedTag text="SENT TO S3 · WHO ARE YOU?" p={Math.max(0.3, clash)} size={20} /></div>
          </div>
          <ServerTile name="S3" w={170} h={150} col={on ? c.red : c.accent} on={on ? 1 : 0} status={on ? "NO LOGIN" : "UP"} statusCol={on ? c.red : c.accent} />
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
        <div style={{ position: "absolute", top: 0, bottom: 0, width: 180, left: lerp(-220, 1000, prog(f, tEnd, 24, (x) => x)), background: `linear-gradient(90deg, transparent, ${alpha(c.accent, 0.22)}, transparent)`, transform: "skewX(-18deg)", opacity: f >= tEnd ? 1 : 0 }} />
      </div>
      <CtaScene kicker="YOUR TURN" line1="Could you explain" accent="a load balancer?" typedText="helper, address, health" tComment={tC} tFollow={tF} />
    </>
  );
};
