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
const m1 = (x: number) => Math.min(1, x);
const ROW = { s1: 445, s2: 1345, s3: 2245, tw: 3145, s4: 4045 };
type WFn = (sc: string, word: string, n?: number) => number;
type BP = { f: number; w: WFn };

/** Server / node tile (icon + name + optional status line). */
const Tile: React.FC<{ d: string; name: string; col?: string; on?: number; status?: string; statusCol?: string; w?: number; h?: number; dim?: number; sub?: string }> = ({
  d, name, col = c.accent, on = 0, status, statusCol, w = 190, h = 170, dim = 1, sub,
}) => (
  <div style={{
    width: w, height: h, borderRadius: 22, boxSizing: "border-box", display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 6,
    border: `3px solid ${on > 0.5 ? col : alpha(col, 0.45)}`, background: on > 0.5 ? alpha(col, 0.16) : brand.t.cardTop,
    boxShadow: on > 0 ? `0 0 ${10 + 24 * on}px ${alpha(col, 0.2 + 0.35 * on)}` : undefined, opacity: dim, transform: `scale(${1 + 0.04 * on})`,
  }}>
    <Svg d={d} col={col} size={Math.round(h * 0.3)} />
    <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 26, color: c.text, whiteSpace: "nowrap" }}>{name}</span>
    {status ? (
      <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 18, letterSpacing: 1, color: statusCol ?? c.muted, background: statusCol && statusCol !== c.accent ? "rgba(0,0,0,0.78)" : undefined, borderRadius: 8, padding: statusCol && statusCol !== c.accent ? "2px 8px" : 0, whiteSpace: "nowrap" }}>{status}</span>
    ) : null}
    {sub ? <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 20, color: c.accent, whiteSpace: "nowrap" }}>{sub}</span> : null}
  </div>
);

/** Glowing packet dot on a straight line (container coordinates). */
const Dot: React.FC<{ x1: number; y1: number; x2: number; y2: number; t: number; col?: string; r?: number }> = ({ x1, y1, x2, y2, t, col = c.accent, r = 9 }) =>
  t <= 0 || t >= 1 ? null : (
    <div style={{ position: "absolute", left: lerp(x1, x2, t) - r, top: lerp(y1, y2, t) - r, width: r * 2, height: r * 2, borderRadius: r, background: col, boxShadow: `0 0 14px ${alpha(col, 0.8)}` }} />
  );
/** there-and-back position 0..1..0 */
const pingPong = (t: number) => (t < 0.5 ? t * 2 : 2 - t * 2);

/** Small file card (name + version). */
const FileCard: React.FC<{ name: string; ver?: string; col?: string; on?: number; dim?: number; w?: number }> = ({ name, ver, col = c.accent, on = 0, dim = 1, w = 300 }) => (
  <div style={{ width: w, height: 70, borderRadius: 14, boxSizing: "border-box", display: "flex", alignItems: "center", gap: 12, padding: "0 16px", opacity: dim,
    border: `2.5px solid ${on > 0.5 ? col : alpha(col, 0.4)}`, background: on > 0.5 ? (col === c.accent ? alpha(col, 0.16) : "rgba(0,0,0,0.78)") : ink(0.05),
    boxShadow: on > 0 ? `0 0 ${8 + 18 * on}px ${alpha(col, 0.2 + 0.3 * on)}` : undefined }}>
    <Svg d={I.image} col={col} size={34} />
    <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 24, color: c.text, whiteSpace: "nowrap" }}>{name}</span>
    {ver ? <span style={{ marginLeft: "auto", fontFamily: brand.font.mono, fontWeight: 800, fontSize: 22, color: col, whiteSpace: "nowrap" }}>{ver}</span> : null}
  </div>
);

/** Shared "you · edge · far main server" map used by the hook (and the cover). */
export const TripMap: React.FC<{ f: number; land20: number; still?: boolean }> = ({ f, land20, still }) => {
  const you = { x: 150, y: 400 }, edge = { x: 360, y: 430 }, main = { x: 790, y: 150 };
  const farT = still ? 0.45 : ((f + 40) % 90) / 90;
  const nearT = still ? 0.5 : ((f + 4) % 16) / 16;
  return (
    <>
      <svg width={960} height={560} style={{ position: "absolute", left: 0, top: 0 }}>
        <path d={`M${you.x} ${you.y} Q 470 60 ${main.x} ${main.y}`} stroke={alpha(c.red, 0.75)} strokeWidth={3} fill="none" strokeDasharray="10 12" strokeDashoffset={-f * 1.2} />
        <line x1={you.x} y1={you.y} x2={edge.x} y2={edge.y} stroke={alpha(c.accent, 0.5 + 0.5 * land20)} strokeWidth={3 + 3 * land20} strokeDasharray="8 8" strokeDashoffset={-f * 3} />
      </svg>
      {/* slow packet on the long way (quadratic curve) */}
      {(() => {
        const t = pingPong(farT);
        const x = (1 - t) * (1 - t) * you.x + 2 * (1 - t) * t * 470 + t * t * main.x;
        const y = (1 - t) * (1 - t) * you.y + 2 * (1 - t) * t * 60 + t * t * main.y;
        return <div style={{ position: "absolute", left: x - 9, top: y - 9, width: 18, height: 18, borderRadius: 9, background: c.red, boxShadow: `0 0 14px ${c.red}` }} />;
      })()}
      <Dot x1={you.x} y1={you.y} x2={edge.x} y2={edge.y} t={0.02 + 0.96 * pingPong(nearT)} r={10} />
      <div style={{ position: "absolute", left: main.x - 95, top: main.y - 85 }}><Tile d={I.server} name="MAIN SERVER" w={190} h={150} col={c.muted} /></div>
      <div style={{ position: "absolute", left: 360, top: 100 }}><RedTag text="12,000 km" p={1} size={30} /></div>
      <div style={{ position: "absolute", left: you.x - 75, top: you.y - 70 }}><Tile d={I.user} name="YOU" w={150} h={140} on={1} /></div>
      <div style={{ position: "absolute", left: edge.x + 40, top: edge.y - 75 }}><Tile d={I.server} name="EDGE" w={170} h={150} on={land20} sub="NEAR YOU" /></div>
      <div style={{ position: "absolute", left: 175, top: 488 }}><Chip text="20 km" p={1} solid={land20 > 0.5} size={30} /></div>
    </>
  );
};

/* -------------------------------------------------------------- hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const t12 = wf("hook", "12000km");
  const t20 = wf("hook", "20km");
  const land12 = f < t12 ? 0 : Math.max(0, 1 - Math.abs(f - t12 - 6) / 16);
  const land20 = f < t20 - 2 ? 0 : m1(pop(f, t20 - 2, 200, 13));
  const bump = 0.06 * Math.max(0, 1 - Math.abs(f - t12 - 3) / 10);
  const sweep = ((f + 12) % 75) / 75;
  return (
    <PushIn from={1.06} to={1} start={-12} dur={66}>
      <div style={{ position: "absolute", left: 60, right: 60, top: 252 }}>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 84, letterSpacing: -2, color: c.text, lineHeight: 1 }}>
          How a CDN <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 98, letterSpacing: -1 }}>works</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 390, height: 200, ...card(0.55), display: "flex", alignItems: "center", gap: 28, padding: "0 34px", boxSizing: "border-box", overflow: "hidden" }}>
        <div style={{ position: "absolute", top: 0, bottom: 0, width: 160, left: lerp(-200, 1000, sweep), background: `linear-gradient(90deg, transparent, ${alpha(c.accent, 0.12)}, transparent)`, transform: "skewX(-18deg)" }} />
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 118, letterSpacing: -5, color: c.accent, lineHeight: 1, transform: `scale(${1 + bump})`, transformOrigin: "left center", whiteSpace: "nowrap" }}>12,000 km</div>
        <div>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, letterSpacing: 3, color: c.muted, whiteSpace: "nowrap" }}>TRIP, TURNED INTO</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: c.text, letterSpacing: -2, lineHeight: 1.05, whiteSpace: "nowrap" }}>20 km</div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 390, height: 200, borderRadius: 26, pointerEvents: "none", border: `3px solid ${alpha(c.accent, 0.9 * land12)}`, boxShadow: `0 0 ${50 * land12}px ${alpha(c.accent, 0.55 * land12)}` }} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 630, height: 610, ...card(0.25), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 30, right: 30, top: 22, display: "flex", justifyContent: "space-between", alignItems: "center", zIndex: 2 }}>
          <Mono size={24} color={c.muted} weight={700} spacing={3}>YOUR PAGE · LIVE</Mono>
          <Chip text="WITH A CDN" p={1} solid={land20 > 0.5} size={24} />
        </div>
        <div style={{ position: "absolute", left: 0, top: 30, width: 960, height: 560 }}>
          <TripMap f={f} land20={land20} />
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
  const t12 = t("problem", "12000km");
  const tLight = t("problem", "light");
  const t200 = t("problem", "200000km");
  const tRound = t("problem", "round");
  const t120 = t("problem", "120milliseconds");
  const t3 = t("problem", "3roundtrips");
  const t360 = t("problem", "360milliseconds");
  const tSee = t("problem", "see");
  const tCut = t("question", "cut");
  const tBuild = t("question", "build");
  const h1 = Math.min(prog(f, 0, 8), 1 - prog(f, qS - 5, 4));
  const h2 = prog(f, qS - 1, 6);
  const trips = [
    { n: "TRIP 1", what: "CONNECT", at: t3 + 2 },
    { n: "TRIP 2", what: "MAKE IT SECURE", at: t3 + 12 },
    { n: "TRIP 3", what: "ASK FOR THE PAGE", at: t3 + 22 },
  ];
  const shown = trips.filter((x) => f >= x.at).length;
  const waitMs = Math.max(1, shown) * 120; // first real value is 120 ms, never 0
  const loopT = f >= tRound - 4 ? ((f - (tRound - 4)) % 40) / 40 : 0.25;
  const pkt = pingPong(loopT);
  const late = f >= t360;
  return (
    <>
      <Headline kicker="THE PROBLEM" title="One server," accent="far away" p={h1} />
      <Headline kicker="THE PUZZLE" title="Cut the" accent="wait?" p={h2} />
      <Camera keys={[{ at: 0, x: 540, y: 445 }, { at: t3 - 8, x: 540, y: 455, zoom: 1.015 }, { at: t360 - 6, x: 540, y: 450, zoom: 1.0 }, { at: qS - 8, x: 540, y: 1345 }]}>
        <div style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 890 }}>
          <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 820, ...card(0.2, late ? c.red : c.accent), overflow: "hidden", padding: "24px 30px", boxSizing: "border-box" }}>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
              <Mono size={24} color={c.muted} weight={700} spacing={3}>ONE SERVER · FAR AWAY</Mono>
              <Chip text="LIGHT: 200,000 km A SECOND" p={Math.max(0.35, pop(f, t200 - 2, 200, 12))} solid={f >= t200} size={22} />
            </div>
            {/* you ---- 12,000 km ---- server */}
            <div style={{ position: "absolute", left: 30, right: 30, top: 90, height: 230 }}>
              <div style={{ position: "absolute", left: 0, top: 30 }}><Tile d={I.user} name="YOU" w={170} h={160} on={1} /></div>
              <div style={{ position: "absolute", right: 0, top: 30 }}><Tile d={I.server} name="SERVER" w={190} h={160} on={f >= t12 ? 1 : 0} /></div>
              <div style={{ position: "absolute", left: 190, right: 210, top: 108, height: 4, background: `repeating-linear-gradient(90deg, ${alpha(c.accent, 0.6)} 0 14px, transparent 14px 26px)`, backgroundPositionX: -f * 2 }} />
              <div style={{ position: "absolute", left: 190 + pkt * 470 - 11, top: 99, width: 22, height: 22, borderRadius: 11, background: c.accent, boxShadow: `0 0 16px ${c.accent}`, opacity: f >= tLight - 4 ? 1 : 0.4 }} />
              <div style={{ position: "absolute", left: 0, right: 0, top: 20, display: "flex", justifyContent: "center" }}>
                <Chip text="12,000 km" p={Math.max(0.4, pop(f, t12 - 2, 200, 12))} solid={f >= t12} size={32} />
              </div>
              <div style={{ position: "absolute", left: 0, right: 0, top: 150, display: "flex", justifyContent: "center" }}>
                <Chip text="THERE AND BACK = 1 ROUND TRIP" p={pop(f, tRound - 2, 200, 12)} size={20} />
              </div>
            </div>
            {/* round trips */}
            <div style={{ position: "absolute", left: 30, right: 30, top: 340, display: "flex", flexDirection: "column", gap: 14 }}>
              {trips.map((tr, i) => {
                const p = pop(f, tr.at - 2, 200, 13);
                const active = i === 0 ? f >= t120 - 2 : f >= tr.at;
                return (
                  <div key={tr.n} style={{ height: 78, borderRadius: 16, display: "flex", alignItems: "center", gap: 18, padding: "0 22px", boxSizing: "border-box",
                    border: `2px solid ${active ? c.accent : ink(0.14)}`, background: active ? alpha(c.accent, 0.12) : ink(0.04), opacity: Math.max(0.35, i === 0 ? m1(pop(f, t120 - 4, 200, 13)) : m1(p)) }}>
                    <Mono size={24} color={active ? c.accent : c.muted} weight={800}>{tr.n}</Mono>
                    <Mono size={22} color={c.text} weight={700}>{tr.what}</Mono>
                    <div style={{ marginLeft: "auto" }}><Mono size={26} color={active ? c.accent : c.muted} weight={800}>120 ms</Mono></div>
                  </div>
                );
              })}
            </div>
            {/* waiting browser */}
            <div style={{ position: "absolute", left: 30, right: 30, top: 640, height: 150, borderRadius: 18, display: "flex", alignItems: "center", gap: 24, padding: "0 26px", boxSizing: "border-box",
              background: "rgba(0,0,0,0.78)", border: `2px solid ${late ? c.red : ink(0.16)}`, opacity: Math.max(0.4, m1(pop(f, t120 - 4, 200, 13))) }}>
              <div style={{ width: 60, height: 60, borderRadius: 30, border: `6px solid ${ink(0.15)}`, borderTopColor: late ? c.red : c.accent, transform: `rotate(${f * 12}deg)` }} />
              <div>
                <Mono size={20} color={c.muted} weight={700} spacing={2}>WAITING BEFORE YOU SEE ANYTHING</Mono>
                <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: late ? c.red : c.text, letterSpacing: -2, lineHeight: 1.05, whiteSpace: "nowrap" }}>{waitMs} ms</div>
              </div>
              <div style={{ marginLeft: "auto" }}><RedTag text="BLANK PAGE" p={pop(f, tSee - 4, 200, 12)} size={24} /></div>
            </div>
          </div>
        </div>
        <div style={{ position: "absolute", left: 0, top: 900, width: 1080, height: 890 }}>
          <div style={{ position: "absolute", left: 60, top: 40, width: 960, height: 780, ...card(0.25), padding: "36px 40px", boxSizing: "border-box" }}>
            <Mono size={24} color={c.accent} weight={700} spacing={3}>THE PUZZLE</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: c.text, letterSpacing: -2, lineHeight: 1.1, marginTop: 16 }}>
              How does a <span style={{ color: c.accent, fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400 }}>CDN</span> cut the wait?
            </div>
            <div style={{ display: "flex", gap: 20, marginTop: 40 }}>
              {[
                { n: "01", t: "COPIES NEAR YOU", on: tCut },
                { n: "02", t: "THE NEAREST EDGE", on: tCut + 8 },
                { n: "03", t: "HIT OR MISS", on: tCut + 16 },
                { n: "04", t: "COPIES EXPIRE", on: tCut + 24 },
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
            <div style={{ marginTop: 36, display: "flex", gap: 16 }}>
              <Chip text="NOW: 360 ms" p={1} size={28} col={c.red} />
              <Chip text="4 STEPS" p={Math.max(0.4, pop(f, tBuild - 2, 200, 12))} solid={f >= tBuild} size={28} />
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
    { at: w("step1", "branch") - 6, x: 540, y: ROW.s1 + 8, zoom: 1.01 },
    { at: w("step1", "copies", 1) - 6, x: 540, y: ROW.s1 + 14, zoom: 1.015 },
    { at: cam("step2", "step"), x: 540, y: ROW.s2 },
    { at: w("step2", "nearest") - 6, x: 540, y: ROW.s2 + 10, zoom: 1.015 },
    { at: w("step2", "1millisecond") - 6, x: 540, y: ROW.s2, zoom: 1.0 },
    { at: cam("step3", "step"), x: 540, y: ROW.s3 },
    { at: w("step3", "miss") - 6, x: 540, y: ROW.s3 + 10, zoom: 1.01 },
    { at: w("step3", "next") - 6, x: 540, y: ROW.s3 - 4, zoom: 1.0 },
    { at: cam("twist", "but"), x: 540, y: ROW.tw },
    { at: w("twist", "old", 1) - 6, x: 540, y: ROW.tw + 8, zoom: 1.015 },
    { at: cam("step4", "step"), x: 540, y: ROW.s4 },
    { at: w("step4", "purge") - 6, x: 540, y: ROW.s4 + 10, zoom: 1.01 },
    { at: w("step4", "12000km") - 6, x: 540, y: ROW.s4, zoom: 1.0 },
  ];
  const vis = (from: number, to: number) => Math.min(prog(f, from - 1, 6), 1 - prog(f, to - 5, 4));
  const H = [vis(-6, S("step2")), vis(S("step2"), S("step3")), vis(S("step3"), S("twist")), vis(S("twist"), S("step4")), prog(f, S("step4") - 1, 6)];
  return (
    <>
      <Headline kicker="STEP 1" title="Copies" accent="near you" p={H[0]} />
      <Headline kicker="STEP 2" title="The nearest" accent="edge" p={H[1]} />
      <Headline kicker="STEP 3" title="Hit or" accent="miss" p={H[2]} />
      <Headline kicker="THE CATCH" title="The" accent="old copy" p={H[3]} />
      <Headline kicker="STEP 4" title="Copies" accent="expire" p={H[4]} />
      <Camera keys={keys}>
        <Step1 f={f} w={w} />
        <Step2 f={f} w={w} />
        <Step3 f={f} w={w} />
        <Twist f={f} w={w} />
        <Step4 f={f} w={w} />
      </Camera>
    </>
  );
};

const EDGES = [
  { x: 120, y: 250 }, { x: 330, y: 150 }, { x: 520, y: 300 }, { x: 250, y: 290 }, { x: 440, y: 120 },
];
const Step1: React.FC<BP> = ({ f, w }) => {
  const tCdn = w("step1", "cdn");
  const tCopies = w("step1", "copies", 1);
  const tEdge = w("step1", "edge");
  const tCities = w("step1", "cities");
  const main = { x: 790, y: 210 };
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s1 - 445, width: 1080, height: 890 }}>
      <AnalogyCard preset="library" label="REAL-LIFE ANALOGY: LIBRARY" real="A small *branch* keeps copies of popular books" tech="A *CDN* keeps copies on *edge servers*" at={0} techAt={tCdn - 6} top={20} />
      <div style={{ position: "absolute", left: 60, top: 400, width: 960, height: 450, ...card(0.15 + 0.3 * m1(pop(f, tCopies - 3, 200, 13))), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 24, top: 18 }}><Mono size={22} color={c.muted} weight={700} spacing={2}>ONE MAIN SERVER → COPIES IN MANY CITIES</Mono></div>
        <svg width={960} height={450} style={{ position: "absolute", left: 0, top: 0 }}>
          {EDGES.map((e, i) => {
            const on = pop(f, tCopies + i * 4 - 3, 200, 13);
            return <line key={i} x1={main.x} y1={main.y} x2={e.x + 40} y2={e.y + 30} stroke={alpha(c.accent, 0.15 + 0.4 * m1(on))} strokeWidth={2.5} strokeDasharray="8 8" strokeDashoffset={-f * 2} />;
          })}
        </svg>
        <div style={{ position: "absolute", left: main.x - 95, top: main.y - 80 }}><Tile d={I.server} name="MAIN SERVER" w={190} h={160} on={1} /></div>
        {EDGES.map((e, i) => {
          const on = pop(f, tCopies + i * 4 - 3, 200, 13);
          const fly = f >= tCopies + i * 4 - 18 && f < tCopies + i * 4 ? (f - (tCopies + i * 4 - 18)) / 18 : -1;
          const lit = f >= tEdge - 2 ? 0.5 + 0.5 * Math.sin((f + i * 9) / 7) : 0;
          return (
            <React.Fragment key={i}>
              {fly >= 0 ? <div style={{ position: "absolute", left: lerp(main.x, e.x + 40, fly) - 14, top: lerp(main.y, e.y + 30, fly) - 14, width: 28, height: 28 }}><Svg d={I.file} col={c.accent} size={28} /></div> : null}
              <div style={{ position: "absolute", left: e.x, top: e.y, width: 80, height: 70, borderRadius: 14, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center",
                border: `2.5px solid ${alpha(c.accent, 0.3 + 0.7 * m1(on))}`, background: m1(on) > 0.5 ? alpha(c.accent, 0.14) : ink(0.04), opacity: Math.max(0.3, m1(on)),
                boxShadow: `0 0 ${6 + 14 * lit}px ${alpha(c.accent, 0.2 + 0.3 * lit)}`, transform: `scale(${lerp(0.85, 1, m1(on))})` }}>
                <Svg d={I.pin} col={c.accent} size={30} />
                <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 15, color: c.text }}>EDGE</span>
              </div>
            </React.Fragment>
          );
        })}
        <div style={{ position: "absolute", left: 24, bottom: 20, display: "flex", gap: 12 }}>
          <Chip text="EDGE SERVERS" p={Math.max(0.35, pop(f, tEdge - 2, 200, 12))} solid={f >= tEdge} size={22} />
          <Chip text="MANY CITIES" p={Math.max(0.35, pop(f, tCities - 2, 200, 12))} solid={f >= tCities} size={22} />
        </div>
      </div>
    </div>
  );
};

const Step2: React.FC<BP> = ({ f, w }) => {
  const tType = w("step2", "type");
  const tNear = w("step2", "nearest");
  const t20 = w("step2", "20km");
  const t12 = w("step2", "12000km");
  const t1 = w("step2", "1millisecond");
  const ghost = prog(f, w("step2", "step") - 24, 12);
  const url = "www.example.com";
  const typed = Math.max(0, Math.min(url.length, Math.floor((f - tType) / 1.2)));
  const nearP = pop(f, tNear - 3, 200, 12);
  const ring = f >= tNear ? ((f - tNear) % 30) / 30 : 0;
  const you = { x: 170, y: 560 }, edge = { x: 440, y: 560 }, main = { x: 800, y: 200 };
  const near = pingPong(((f + 3) % 14) / 14);
  const far = pingPong(((f + 20) % 80) / 80);
  const strike = pop(f, t12 - 2, 200, 12);
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s2 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 10, width: 960, height: 850, ...card(0.2), boxSizing: "border-box", opacity: Math.max(0.5, ghost), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 30, right: 30, top: 26, height: 80, borderRadius: 40, background: "rgba(0,0,0,0.6)", border: `2px solid ${f >= tType ? c.accent : ink(0.16)}`, display: "flex", alignItems: "center", gap: 16, padding: "0 26px", boxSizing: "border-box" }}>
          <Svg d={I.lock} col={c.accent} size={34} />
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 32, color: c.text }}>{f >= tType ? url.slice(0, typed) : ""}</span>
          <span style={{ width: 3, height: 36, background: Math.floor(f / 8) % 2 === 0 ? c.accent : "transparent" }} />
          <Mono size={20} color={c.muted} weight={700} style={{ marginLeft: "auto" }}>YOU TYPE</Mono>
        </div>
        <svg width={960} height={850} style={{ position: "absolute", left: 0, top: 0 }}>
          <path d={`M${you.x} ${you.y} Q 520 140 ${main.x} ${main.y}`} stroke={alpha(c.red, 0.25 + 0.4 * (1 - m1(strike)))} strokeWidth={3} fill="none" strokeDasharray="10 12" strokeDashoffset={-f * 1.2} />
          <line x1={you.x} y1={you.y} x2={edge.x} y2={edge.y} stroke={alpha(c.accent, 0.35 + 0.6 * m1(nearP))} strokeWidth={3 + 3 * m1(nearP)} strokeDasharray="8 8" strokeDashoffset={-f * 3} />
        </svg>
        {f < t12 ? (() => {
          const t = far;
          const x = (1 - t) * (1 - t) * you.x + 2 * (1 - t) * t * 520 + t * t * main.x;
          const y = (1 - t) * (1 - t) * you.y + 2 * (1 - t) * t * 140 + t * t * main.y;
          return <div style={{ position: "absolute", left: x - 9, top: y - 9, width: 18, height: 18, borderRadius: 9, background: c.red, opacity: 0.8 }} />;
        })() : null}
        {f >= tNear - 3 ? <Dot x1={you.x} y1={you.y} x2={edge.x} y2={edge.y} t={0.03 + 0.94 * near} r={11} /> : null}
        <div style={{ position: "absolute", left: main.x - 95, top: main.y - 80, opacity: lerp(1, 0.5, m1(strike)) }}><Tile d={I.server} name="MAIN SERVER" w={190} h={160} col={c.muted} /></div>
        <div style={{ position: "absolute", left: 330, top: 240 }}><RedTag text={f >= t12 ? "NOT 12,000 km" : "12,000 km"} p={1} size={26} /></div>
        <div style={{ position: "absolute", left: you.x - 80, top: you.y - 75 }}><Tile d={I.user} name="YOU" w={160} h={150} on={1} /></div>
        <div style={{ position: "absolute", left: edge.x + 10, top: edge.y - 85 }}>
          <div style={{ position: "absolute", left: -10, top: -10, right: -10, bottom: -10, borderRadius: 28, border: `3px solid ${alpha(c.accent, (1 - ring) * m1(nearP))}`, transform: `scale(${1 + ring * 0.25})` }} />
          <Tile d={I.server} name="EDGE" w={190} h={170} on={m1(nearP)} status={f >= tNear ? "NEAREST" : "EDGE SERVER"} statusCol={c.accent} />
        </div>
        <div style={{ position: "absolute", left: 220, top: 600 }}><Chip text="20 km" p={Math.max(0.35, pop(f, t20 - 2, 200, 12))} solid={f >= t20} size={30} /></div>
        <div style={{ position: "absolute", left: 30, right: 30, top: 730, display: "flex", justifyContent: "center" }}>
          <Chip text="LIGHT: UNDER 1 ms" p={Math.max(0.35, pop(f, t1 - 2, 200, 12))} solid={f >= t1} size={30} />
        </div>
      </div>
    </div>
  );
};

const Step3: React.FC<BP> = ({ f, w }) => {
  const tChecks = w("step3", "checks");
  const tDo = w("step3", "do");
  const tHit = w("step3", "hit");
  const tSends = w("step3", "sends");
  const tNot = w("step3", "not");
  const tMiss = w("step3", "miss");
  const tGets = w("step3", "gets");
  const tOnce = w("step3", "once");
  const tKeeps = w("step3", "keeps");
  const tNext = w("step3", "next");
  const tHit2 = w("step3", "hit", 1);
  const ghost = prog(f, w("step3", "step") - 24, 12);
  const phase = f < tNot - 4 ? "a" : "b"; // request 1 (logo.png) then request 2 (photo.jpg)
  const missOn = f >= tMiss - 2;
  const fetchT = f >= tGets && f < tKeeps ? ((f - tGets) % 30) / 30 : -1;
  const kept = f >= tKeeps - 2;
  const banner =
    f < tDo - 2 ? { t: "REQUEST: GET logo.png", col: c.muted } :
    f < tHit - 2 ? { t: "CHECKING: DO I HAVE IT?", col: c.amber } :
    f < tNot - 4 ? { t: "CACHE HIT · SENT RIGHT AWAY", col: c.accent } :
    f < tMiss - 2 ? { t: "REQUEST: GET photo.jpg", col: c.muted } :
    f < tGets - 2 ? { t: "CACHE MISS · NOT ON THE SHELF", col: c.red } :
    f < tKeeps - 2 ? { t: "FETCHING FROM MAIN SERVER · ONCE", col: c.amber } :
    f < tHit2 - 2 ? { t: "COPY KEPT ON THE EDGE", col: c.accent } :
    { t: "NEXT PERSON NEARBY · CACHE HIT", col: c.accent };
  const reqT = phase === "a" ? m1(prog(f, tChecks - 10, 14)) : m1(prog(f, tNot - 4, 14));
  const stampOut = 1 - prog(f, tNot - 6, 6);
  const nextP = pop(f, tNext - 3, 200, 12);
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s3 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 10, width: 960, height: 850, ...card(0.2), boxSizing: "border-box", opacity: Math.max(0.5, ghost), overflow: "hidden" }}>
        {/* users column */}
        <div style={{ position: "absolute", left: 24, top: 150, display: "flex", flexDirection: "column", gap: 20 }}>
          <Tile d={I.user} name="USER A" w={150} h={130} on={phase === "a" ? 1 : 0} />
          <Tile d={I.user} name="USER B" w={150} h={130} on={phase === "b" && f < tNext ? 1 : 0} />
          <Tile d={I.user} name="USER C" w={150} h={130} on={f >= tNext ? 1 : 0} dim={Math.max(0.45, m1(nextP))} sub={f >= tHit2 ? "HIT ✓" : undefined} />
        </div>
        {/* request packet */}
        {reqT < 1 && reqT > 0 ? <div style={{ position: "absolute", left: lerp(180, 300, reqT), top: phase === "a" ? 205 : 355, width: 22, height: 22, borderRadius: 11, background: c.accent, boxShadow: `0 0 14px ${c.accent}` }} /> : null}
        {f >= tSends && f < tNot - 4 ? <Dot x1={310} y1={216} x2={180} y2={216} t={((f - tSends) % 16) / 16} r={11} /> : null}
        {f >= tNext ? <Dot x1={180} y1={505} x2={310} y2={505} t={((f - tNext) % 18) / 18} r={11} /> : null}
        {/* edge with a shelf of cached files */}
        <div style={{ position: "absolute", left: 310, top: 130, width: 380, height: 520, ...card(0.3), padding: 20, boxSizing: "border-box" }}>
          <div style={{ display: "flex", alignItems: "center", gap: 12 }}>
            <Svg d={I.server} col={c.accent} size={40} />
            <Mono size={24} color={c.text} weight={800}>EDGE SERVER</Mono>
          </div>
          <Mono size={18} color={c.muted} weight={700} spacing={2} style={{ display: "block", marginTop: 10 }}>CACHED COPIES</Mono>
          <div style={{ display: "flex", flexDirection: "column", gap: 12, marginTop: 12 }}>
            <FileCard name="logo.png" on={f >= tHit - 2 && f < tNot - 4 ? 1 : 0} w={340} />
            <FileCard name="app.js" w={340} dim={0.75} />
            <FileCard name="style.css" w={340} dim={0.75} />
            <div style={{ opacity: kept ? 1 : missOn ? 0.9 : 0.35 }}>
              {kept ? <FileCard name="photo.jpg" on={1} w={340} ver="NEW" /> : (
                <div style={{ width: 340, height: 70, borderRadius: 14, border: `2.5px dashed ${missOn ? c.red : ink(0.2)}`, display: "flex", alignItems: "center", justifyContent: "center", background: missOn ? "rgba(0,0,0,0.78)" : "transparent" }}>
                  <Mono size={22} color={missOn ? c.red : c.muted} weight={800}>{missOn ? "photo.jpg · NOT HERE" : "empty slot"}</Mono>
                </div>
              )}
            </div>
          </div>
          {f >= tDo - 2 && f < tHit - 2 ? <div style={{ position: "absolute", right: 16, top: 14 }}><Chip text="HAVE IT?" p={pop(f, tDo - 2, 200, 12)} col={c.amber} size={20} /></div> : null}
        </div>
        {/* main server, far right */}
        <div style={{ position: "absolute", left: 730, top: 200, opacity: missOn ? 1 : 0.45 }}>
          <Tile d={I.server} name="MAIN" w={190} h={170} col={missOn ? c.accent : c.muted} on={f >= tGets - 2 && f < tKeeps ? 1 : 0} sub={f >= tOnce ? "ASKED ONCE" : undefined} />
        </div>
        <svg width={960} height={850} style={{ position: "absolute", left: 0, top: 0 }}>
          <line x1={690} y1={380} x2={800} y2={380} stroke={alpha(missOn ? c.accent : c.muted, 0.5)} strokeWidth={3} strokeDasharray="8 8" strokeDashoffset={-f * 2} />
        </svg>
        {fetchT >= 0 ? <div style={{ position: "absolute", left: lerp(800, 690, fetchT) - 14, top: 366 }}><Svg d={I.file} col={c.accent} size={28} /></div> : null}
        {/* status banner (matches the board) */}
        <div style={{ position: "absolute", left: 24, right: 24, top: 690, height: 120, borderRadius: 20, background: "rgba(0,0,0,0.78)", border: `2.5px solid ${banner.col}`, display: "flex", alignItems: "center", justifyContent: "center" }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 32, letterSpacing: 1, color: banner.col, whiteSpace: "nowrap" }}>{banner.t}</span>
        </div>
      </div>
      {/* device: StampSlam on the first cache hit */}
      <div style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 890, opacity: stampOut, pointerEvents: "none" }}>
        {f >= tHit - 3 ? <StampSlamAt f={f} at={tHit - 1} /> : null}
      </div>
    </div>
  );
};
/** StampSlam (styles.tsx) re-timed to the board clock. */
const StampSlamAt: React.FC<{ f: number; at: number }> = ({ at }) => <StampSlam text="CACHE HIT ✓" at={at} rotate={-8} top={520} align="center" />;

const Twist: React.FC<BP> = ({ f, w }) => {
  const tChanges = w("twist", "changes");
  const tOld = w("twist", "old");
  const tPage = w("twist", "old", 1);
  const ghost = prog(f, w("twist", "but") - 24, 12);
  const changed = f >= tChanges;
  const oldOn = f >= tOld - 2;
  const pageOn = f >= tPage - 2;
  const shake = pageOn && f < tPage + 14 ? Math.sin(f * 2.2) * 5 : 0;
  const flowT = ((f % 24) / 24);
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.tw - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 10, width: 960, height: 850, ...card(0.2, pageOn ? c.red : c.accent), boxSizing: "border-box", opacity: Math.max(0.5, ghost), overflow: "hidden", padding: 26 }}>
        <div style={{ display: "flex", gap: 24 }}>
          <div style={{ flex: 1, ...card(0.1), padding: 20, boxSizing: "border-box", height: 300 }}>
            <Mono size={22} color={c.muted} weight={700} spacing={2}>MAIN SERVER</Mono>
            <div style={{ marginTop: 20 }}><FileCard name="logo.png" ver={changed ? "v2 NEW" : "v1"} on={changed ? 1 : 0} w={380} /></div>
            <div style={{ marginTop: 18 }}><Chip text="FILE CHANGED" p={pop(f, tChanges - 2, 200, 12)} solid size={22} /></div>
          </div>
          <div style={{ flex: 1, ...card(0.1, oldOn ? c.red : c.accent), padding: 20, boxSizing: "border-box", height: 300 }}>
            <Mono size={22} color={c.muted} weight={700} spacing={2}>EDGE SERVER</Mono>
            <div style={{ marginTop: 20 }}><FileCard name="logo.png" ver="v1" col={oldOn ? c.red : c.accent} on={oldOn ? 1 : 0} w={380} /></div>
            <div style={{ marginTop: 18 }}><RedTag text="STILL THE OLD COPY" p={Math.max(0.3, pop(f, tOld - 2, 200, 12))} size={22} /></div>
          </div>
        </div>
        <svg width={960} height={850} style={{ position: "absolute", left: 0, top: 0 }}>
          <line x1={700} y1={330} x2={480} y2={470} stroke={alpha(pageOn ? c.red : c.accent, 0.5)} strokeWidth={3} strokeDasharray="8 8" strokeDashoffset={-f * 2} />
        </svg>
        <Dot x1={700} y1={330} x2={480} y2={470} t={0.05 + 0.9 * flowT} col={oldOn ? c.red : c.accent} r={10} />
        <div style={{ position: "absolute", left: 200, right: 200, top: 470, height: 330, borderRadius: 24, background: "rgba(0,0,0,0.78)", border: `3px solid ${pageOn ? c.red : ink(0.2)}`, transform: `translateX(${shake}px)`, padding: 22, boxSizing: "border-box" }}>
          <Mono size={20} color={c.muted} weight={700} spacing={2}>WHAT USERS SEE</Mono>
          <div style={{ display: "flex", alignItems: "center", gap: 20, marginTop: 20 }}>
            <div style={{ width: 120, height: 120, borderRadius: 18, border: `3px solid ${pageOn ? c.red : c.muted}`, display: "flex", alignItems: "center", justifyContent: "center" }}><Svg d={I.image} col={pageOn ? c.red : c.muted} size={70} /></div>
            <div>
              <div style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 30, color: c.text }}>logo.png v1</div>
              <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 50, color: pageOn ? c.red : c.muted, letterSpacing: -1 }}>{pageOn ? "OLD PAGE" : "loading…"}</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

const Step4: React.FC<BP> = ({ f, w }) => {
  const tExp = w("step4", "expiry");
  const tHour = w("step4", "1hour");
  const tTtl = w("step4", "ttl");
  const tAfter = w("step4", "after");
  const tChecks = w("step4", "checks");
  const tAgain = w("step4", "again");
  const tPurge = w("step4", "purge");
  const tDel = w("step4", "deletes");
  const tEvery = w("step4", "everywhere");
  const t12 = w("step4", "12000km");
  const t20 = w("step4", "20km");
  const ghost = prog(f, w("step4", "step") - 24, 12);
  const drain = prog(f, tHour, Math.max(10, tAfter - tHour), (x) => x);
  const minsLeft = Math.round(60 * (1 - drain));
  const expired = f >= tAfter;
  const fresh = f >= tAgain - 2;
  const askT = f >= tChecks - 4 && f < tAgain ? ((f - tChecks + 4) % 20) / 20 : -1;
  const purgeP = pop(f, tPurge - 2, 220, 12);
  const finalP = pop(f, t12 - 2, 200, 12);
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s4 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 10, width: 960, height: 850, ...card(0.2), boxSizing: "border-box", opacity: Math.max(0.5, ghost), overflow: "hidden", padding: 26 }}>
        <div style={{ display: "flex", gap: 22, alignItems: "stretch" }}>
          <div style={{ flex: 1.3, ...card(0.1 + 0.3 * m1(pop(f, tExp - 2, 200, 12))), padding: 22, boxSizing: "border-box" }}>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
              <Mono size={22} color={c.muted} weight={700} spacing={2}>EDGE COPY</Mono>
              <Chip text="TTL = TIME TO LIVE" p={Math.max(0.3, pop(f, tTtl - 2, 200, 12))} solid={f >= tTtl} size={20} />
            </div>
            <div style={{ marginTop: 18 }}><FileCard name="logo.png" ver={fresh ? "v2 FRESH" : "v1"} on={fresh ? 1 : 0} w={490} /></div>
            <div style={{ display: "flex", alignItems: "center", gap: 14, marginTop: 22 }}>
              <Svg d={I.clock} col={expired && !fresh ? c.amber : c.accent} size={44} />
              <Mono size={24} color={c.text} weight={800}>EXPIRES IN 1 hour</Mono>
            </div>
            <div style={{ height: 34, borderRadius: 10, background: ink(0.1), overflow: "hidden", marginTop: 14, border: `2px solid ${alpha(expired && !fresh ? c.amber : c.accent, 0.7)}` }}>
              <div style={{ width: `${fresh ? 100 : (1 - drain) * 100}%`, height: "100%", background: expired && !fresh ? c.amber : c.accent }} />
            </div>
            <div style={{ marginTop: 10, height: 34 }}>
              {fresh ? <Chip text="RESET · 60 min LEFT" p={1} size={20} /> : expired ? <RedTag text="EXPIRED → ASK MAIN SERVER" p={1} size={20} col={c.amber} /> : <Mono size={22} color={c.muted} weight={700}>{minsLeft} min left (fast-forward)</Mono>}
            </div>
          </div>
          <div style={{ flex: 0.8, ...card(0.1), padding: 18, boxSizing: "border-box", display: "flex", flexDirection: "column", alignItems: "center", gap: 14, position: "relative" }}>
            <Mono size={20} color={c.muted} weight={700} spacing={2}>MAIN SERVER</Mono>
            <Tile d={I.server} name="logo.png v2" w={250} h={170} on={askT >= 0 || (fresh && f < tAgain + 30) ? 1 : 0} />
            {askT >= 0 ? <div style={{ position: "absolute", left: lerp(-60, 120, pingPong(askT)), top: 120, width: 20, height: 20, borderRadius: 10, background: c.accent, boxShadow: `0 0 12px ${c.accent}` }} /> : null}
            <Chip text="CHECKED AGAIN" p={pop(f, tChecks - 2, 200, 12)} size={18} solid={fresh} />
          </div>
        </div>
        {/* purge row */}
        <div style={{ marginTop: 24, ...card(0.1 + 0.3 * m1(purgeP)), padding: 20, boxSizing: "border-box", display: "flex", alignItems: "center", gap: 18 }}>
          <div style={{ padding: "14px 22px", borderRadius: 14, background: m1(purgeP) > 0.5 ? c.accent : ink(0.06), border: `2px solid ${c.accent}`, display: "flex", alignItems: "center", gap: 10, transform: `scale(${f >= tPurge && f < tPurge + 6 ? 0.92 : 1})` }}>
            <Svg d={I.trash} col={m1(purgeP) > 0.5 ? c.bg : c.accent} size={32} />
            <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 26, color: m1(purgeP) > 0.5 ? c.bg : c.accent }}>PURGE</span>
          </div>
          <div style={{ display: "flex", gap: 12, flex: 1, justifyContent: "space-around" }}>
            {[0, 1, 2, 3].map((k) => {
              const gone = f >= tDel + k * 5;
              return (
                <div key={k} style={{ width: 120, height: 92, borderRadius: 14, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 4,
                  border: `2px solid ${gone ? c.red : alpha(c.accent, 0.5)}`, background: gone ? "rgba(0,0,0,0.78)" : ink(0.05) }}>
                  <Svg d={gone ? I.x : I.pin} col={gone ? c.red : c.accent} size={30} />
                  <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 16, color: gone ? c.red : c.text }}>{gone ? "DELETED" : `EDGE ${k + 1}`}</span>
                </div>
              );
            })}
          </div>
        </div>
        <div style={{ marginTop: 14, display: "flex", justifyContent: "center" }}>
          <Chip text="OLD COPIES DELETED EVERYWHERE" p={Math.max(0.3, pop(f, tEvery - 2, 200, 12))} solid={f >= tEvery} size={22} />
        </div>
        <div style={{ position: "absolute", left: 26, right: 26, bottom: 24, height: 110, borderRadius: 20, ...card(m1(finalP) * 0.6), display: "flex", alignItems: "center", justifyContent: "center", gap: 22, opacity: Math.max(0.35, m1(finalP)) }}>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 56, color: c.muted, letterSpacing: -2, textDecoration: f >= t20 ? "line-through" : "none" }}>12,000 km</span>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 56, color: c.text }}>→</span>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: c.accent, letterSpacing: -2, opacity: Math.max(0.35, m1(pop(f, t20 - 2, 200, 12))) }}>20 km</span>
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
  const pulse = Math.max(0, 1 - Math.abs(f - t("cdn", 1) - 4) / 10, 0.35 + 0.15 * Math.sin(f / 9));
  const marks = ["copies", "nearest", "hit", "expire"];
  return (
    <>
      <InterviewSayThis
        items={[
          { title: "1. Copies near you", sub: "edge servers in many cities", at: 2 },
          { title: "2. The nearest edge", sub: "about 20 km, not 12,000 km", at: 6 },
          { title: "3. Hit or miss", sub: "a miss asks the main server once", at: 10 },
          { title: "4. Copies expire", sub: "TTL, or purge everywhere", at: 14 },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1030, height: 190, ...card(0.1 + m1(ok) * 0.5), padding: "20px 32px", boxSizing: "border-box", opacity: m1(bar), transform: `scale(${lerp(0.94, 1, m1(bar))})`, display: "flex", alignItems: "center", gap: 26 }}>
        <div style={{ transform: `scale(${1 + 0.12 * pulse})`, filter: `drop-shadow(0 0 ${8 + 18 * pulse}px ${c.accent})` }}><Svg d={I.pin} col={c.accent} size={90} sw={2} /></div>
        <div style={{ display: "flex", alignItems: "center", gap: 14, opacity: lerp(0.45, 1, m1(ok)) }}>
          <Svg d={I.check} col={c.accent} size={44} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 38, color: c.text, lineHeight: 1.12, whiteSpace: "nowrap" }}>Four steps,<br /><span style={{ color: c.accent }}>and that's a CDN</span></span>
        </div>
        <div style={{ display: "flex", gap: 10, marginLeft: "auto" }}>
          {marks.map((wd, k) => {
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
  const tWhat = wf("edge", "what") - s0, tBank = wf("edge", "bank") - s0, tC = wf("edge", "comment") - s0;
  const vis = pop(f, Math.min(tWhat - 4, 10), 200, 13);
  const clash = pop(f, tBank + 4, 220, 12);
  const on = clash > 0.5;
  const dotT = (f % 40) / 40;
  const q = 1 + 0.08 * Math.sin(f / 5);
  return (
    <>
      <CliffhangerCard question="What if the page shows your own *bank balance*?" at={0} promptAt={tC - 2} prompt="Comment how you'd handle it" />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1000, height: 250, ...card(0.1 + 0.35 * (on ? 1 : 0), on ? c.red : c.accent), overflow: "hidden", opacity: Math.max(0.35, m1(vis)), padding: "22px 28px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", gap: 18, alignItems: "center" }}>
          <Tile d={I.bank} name="YOUR PAGE" w={190} h={150} on={1} status="BALANCE ••••" statusCol={c.accent} />
          <div style={{ flex: 1, position: "relative", height: 150 }}>
            <Mono size={20} color={c.muted} weight={700} spacing={2}>CACHED ON THE EDGE?</Mono>
            <div style={{ position: "absolute", left: 0, right: 0, top: 70, height: 4, background: alpha(c.accent, 0.3), borderRadius: 2 }} />
            <div style={{ position: "absolute", left: `${dotT * 90}%`, top: 61, width: 22, height: 22, borderRadius: 11, background: on ? c.red : c.accent, boxShadow: `0 0 14px ${on ? c.red : c.accent}` }} />
            <div style={{ position: "absolute", left: 0, top: 100 }}><RedTag text="NEXT USER GETS IT?" p={Math.max(0.3, clash)} size={20} /></div>
          </div>
          <div style={{ transform: `scale(${q})` }}>
            <Tile d={I.user} name="NEXT USER" w={170} h={150} col={on ? c.red : c.accent} on={on ? 1 : 0} status="?" statusCol={on ? c.red : c.accent} />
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
        <div style={{ position: "absolute", top: 0, bottom: 0, width: 180, left: lerp(-220, 1000, prog(f, tEnd, 24, (x) => x)), background: `linear-gradient(90deg, transparent, ${alpha(c.accent, 0.22)}, transparent)`, transform: "skewX(-18deg)", opacity: f >= tEnd ? 1 : 0 }} />
      </div>
      <CtaScene kicker="YOUR TURN" line1="Could you explain" accent="a CDN?" typedText="copies, nearest edge, TTL" tComment={tC} tFollow={tF} />
    </>
  );
};
