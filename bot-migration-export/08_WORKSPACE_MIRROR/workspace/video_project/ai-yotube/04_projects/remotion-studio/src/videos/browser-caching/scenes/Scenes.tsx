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

/** One cached file tile. state: 0 neutral, 1 fresh (accent), 2 stale (red), 3 alt (server / new). */
export const FileTile: React.FC<{ name: string; state?: number; w?: number; h?: number; glow?: number; tag?: string; p?: number }> = ({ name, state = 0, w = 220, h = 84, glow = 0, tag, p = 1 }) => {
  const col = state === 1 ? c.accent : state === 2 ? c.red : state === 3 ? c.alt : ink(0.35);
  return (
    <div style={{ width: w, position: "relative", opacity: m1(p), transform: `translateY(${(1 - m1(p)) * 20}px) scale(${lerp(0.85, 1, m1(p))})` }}>
      <div style={{
        width: w, height: h, borderRadius: 16, boxSizing: "border-box", display: "flex", alignItems: "center", justifyContent: "center", gap: 10,
        border: `3px solid ${col}`, background: state === 2 ? "rgba(0,0,0,0.82)" : state === 0 ? brand.t.cardTop : alpha(col, 0.14),
        boxShadow: state !== 0 ? `0 0 ${10 + 22 * glow}px ${alpha(col, 0.3 + 0.35 * glow)}` : undefined,
      }}>
        <Svg d={I.file} col={state === 0 ? c.muted : col} size={32} sw={2.2} />
        <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 24, color: c.text, whiteSpace: "nowrap" }}>{name}</span>
      </div>
      {tag ? <div style={{ position: "absolute", left: 0, right: 0, top: h + 8, display: "flex", justifyContent: "center" }}>
        {state === 2 ? <RedTag text={tag} p={1} size={18} /> : <Chip text={tag} p={1} size={18} solid={state === 1} col={state === 3 ? c.alt : c.accent} />}
      </div> : null}
    </div>
  );
};

/** Big labelled box: browser / cache / server. */
const Box: React.FC<{ d: string; label: string; sub?: string; col?: string; w?: number; h?: number; dim?: number; glow?: number }> = ({ d, label, sub, col = c.accent, w = 220, h = 190, dim = 1, glow = 0 }) => (
  <div style={{ width: w, height: h, borderRadius: 22, border: `3px solid ${col}`, background: alpha(col, 0.1), opacity: dim, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 8, boxSizing: "border-box", boxShadow: glow > 0 ? `0 0 ${14 + 20 * glow}px ${alpha(col, 0.5 * glow)}` : undefined }}>
    <Svg d={d} col={col} size={62} />
    <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 24, color: c.text, whiteSpace: "nowrap" }}>{label}</span>
    {sub ? <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 17, color: c.muted, whiteSpace: "nowrap" }}>{sub}</span> : null}
  </div>
);

const Dot: React.FC<{ x1: number; y1: number; x2: number; y2: number; t: number; col?: string; r?: number }> = ({ x1, y1, x2, y2, t, col = c.accent, r = 11 }) =>
  t <= 0 || t >= 1 ? null : (
    <div style={{ position: "absolute", left: lerp(x1, x2, t) - r, top: lerp(y1, y2, t) - r, width: r * 2, height: r * 2, borderRadius: r, background: col, boxShadow: `0 0 14px ${alpha(col, 0.8)}` }} />
  );

/** Code panel with header lines; `hi` = index of the highlighted line. */
const Code: React.FC<{ lines: { t: string; on?: number; hi?: boolean; col?: string }[]; f: number; size?: number }> = ({ lines, f, size = 30 }) => (
  <div style={{ borderRadius: 16, background: "rgba(0,0,0,0.6)", border: `2px solid ${ink(0.14)}`, padding: "16px 22px", boxSizing: "border-box", fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, color: c.text, display: "flex", flexDirection: "column", gap: 10 }}>
    {lines.map((l, k) => {
      const on = l.on === undefined ? 1 : P(f, l.on);
      const col = l.col ?? c.accent;
      return (
        <div key={k} style={{ whiteSpace: "nowrap", opacity: Math.max(0.3, on), color: l.hi ? col : c.text, background: l.hi ? alpha(col, 0.14 * on) : undefined, borderRadius: 8, padding: "2px 8px", marginLeft: -8, boxShadow: l.hi ? `0 0 ${16 * on}px ${alpha(col, 0.3 * on)}` : undefined }}>{l.t}</div>
      );
    })}
  </div>
);

/** Freshness bar: full = fresh, empty = stale. */
const FreshBar: React.FC<{ left: number; label: string; right: string; stale?: boolean }> = ({ left, label, right, stale }) => (
  <div>
    <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
      <Mono size={22} color={c.muted} weight={700} spacing={2}>{label}</Mono>
      <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 26, color: stale ? c.red : c.text, ...(stale ? { background: "rgba(0,0,0,0.8)", borderRadius: 8, padding: "0 8px" } : {}), whiteSpace: "nowrap" }}>{right}</span>
    </div>
    <div style={{ marginTop: 12, height: 40, borderRadius: 12, background: ink(0.06), border: `2px solid ${stale ? c.red : ink(0.15)}`, overflow: "hidden" }}>
      <div style={{ width: `${left}%`, height: "100%", background: c.accent, boxShadow: `0 0 18px ${c.accent}` }} />
    </div>
  </div>
);

/* -------------------------------------------------------------- hook */
const HOOK_FILES = ["logo.png", "style.css", "app.js"];
export const HookBoard: React.FC<{ f: number; still?: boolean }> = ({ f, still }) => {
  const cyc = still ? 0.5 : ((f + 10) % 36) / 36;
  return (
    <>
      <div style={{ position: "absolute", left: 30, top: 90 }}><Box d={I.browser} label="BROWSER" sub="your device" w={240} h={200} glow={still ? 0.5 : 0.5 + 0.5 * Math.sin(f / 5)} /></div>
      <div style={{ position: "absolute", left: 330, top: 76, width: 300, height: 340, borderRadius: 24, border: `3px solid ${c.accent}`, background: alpha(c.accent, 0.08), padding: "16px 20px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", alignItems: "center", gap: 10 }}><Svg d={I.fridge} col={c.accent} size={34} /><Mono size={22} color={c.accent} weight={800} spacing={2}>CACHE</Mono></div>
        <div style={{ display: "flex", flexDirection: "column", gap: 14, marginTop: 16 }}>
          {HOOK_FILES.map((n, k) => <FileTile key={n} name={n} state={1} w={256} h={68} glow={still ? 0 : Math.max(0, 1 - Math.abs(((f + 10) % 36) - k * 8) / 8)} />)}
        </div>
      </div>
      <div style={{ position: "absolute", left: 680, top: 90 }}><Box d={I.server} label="SERVER" sub="far away" col={c.muted} w={220} h={200} dim={0.55} /></div>
      <div style={{ position: "absolute", left: 650, top: 300, width: 280, display: "flex", justifyContent: "center" }}><Chip text="NOT ASKED" p={1} size={20} col={c.muted} /></div>
      {[0, 0.33, 0.66].map((o) => <Dot key={o} x1={330} y1={190} x2={270} y2={190} t={(cyc + o) % 1} />)}
      <div style={{ position: "absolute", left: 30, right: 30, top: 440 }}>
        <Code f={f} size={28} lines={[{ t: "Cache-Control: max-age=31536000", hi: true }]} />
      </div>
    </>
  );
};

export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const tN = wf("hook", "1year");
  const land = f < tN ? 0 : Math.max(0, 1 - Math.abs(f - tN - 6) / 16);
  const bump = 0.06 * Math.max(0, 1 - Math.abs(f - tN - 3) / 10);
  const sweep = ((f + 12) % 75) / 75;
  return (
    <PushIn from={1.06} to={1} start={-12} dur={66}>
      <div style={{ position: "absolute", left: 60, right: 60, top: 248 }}>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 84, letterSpacing: -2, color: c.text, lineHeight: 1 }}>
          How browser<br />caching <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 98, letterSpacing: -1 }}>works</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 450, height: 200, ...card(0.55), display: "flex", alignItems: "center", gap: 34, padding: "0 34px", boxSizing: "border-box", overflow: "hidden" }}>
        <div style={{ position: "absolute", top: 0, bottom: 0, width: 160, left: lerp(-200, 1000, sweep), background: `linear-gradient(90deg, transparent, ${alpha(c.accent, 0.12)}, transparent)`, transform: "skewX(-18deg)" }} />
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 124, letterSpacing: -5, color: c.accent, lineHeight: 1, transform: `scale(${1 + bump})`, transformOrigin: "left center", whiteSpace: "nowrap" }}>1 year</div>
        <div>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, letterSpacing: 3, color: c.muted, whiteSpace: "nowrap" }}>ONE FILE, KEPT FOR</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 56, color: c.text, letterSpacing: -2, lineHeight: 1.05, whiteSpace: "nowrap" }}>in your browser</div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 450, height: 200, borderRadius: 26, pointerEvents: "none", border: `3px solid ${alpha(c.accent, 0.9 * land)}`, boxShadow: `0 0 ${50 * land}px ${alpha(c.accent, 0.55 * land)}` }} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 690, height: 560, ...card(0.25), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 30, right: 30, top: 22, display: "flex", justifyContent: "space-between", alignItems: "center", zIndex: 2 }}>
          <Mono size={24} color={c.muted} weight={700} spacing={3}>YOUR DEVICE</Mono>
          <Chip text="CACHE HIT" p={1} solid size={24} />
        </div>
        <HookBoard f={f} />
      </div>
    </PushIn>
  );
};

/* ------------------------------------------------------------- intro */
const FILES = ["photo.jpg", "style.css", "app.js"];
export const Intro: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("problem").startFrame;
  const t = (sc: string, word: string, n = 0) => wf(sc, word, n) - s0;
  const qS = sceneOf("question").startFrame - s0;
  const tOpen = t("problem", "open");
  const tFiles = t("problem", "files");
  const tPics = t("problem", "pictures");
  const tStyles = t("problem", "styles");
  const tCode = t("problem", "code");
  const tAgain = t("problem", "again");
  const tVisit = t("problem", "visit");
  const tSlow = t("problem", "slow");
  const tData = t("problem", "data");
  const tSkip = t("question", "skip");
  const tBuild = t("question", "build");
  const h1 = Math.min(prog(f, 0, 8), 1 - prog(f, qS - 5, 4));
  const h2 = prog(f, qS - 1, 6);
  // visit counter starts at its first real value (visit 1 when "open" is said), +1 at "again" and at "visit".
  const visits = f < tOpen ? 0 : f < tAgain ? 1 : f < tVisit ? 2 : 3;
  const vStart = visits === 1 ? tFiles : visits === 2 ? tAgain : tVisit;
  const onAt = [tPics, tStyles, tCode];
  const dl = (k: number) => (visits === 0 || f < onAt[k] - 4 ? 0 : m1((f - Math.max(vStart, visits === 1 ? onAt[k] - 4 : vStart) - k * 4) / 22));
  const data = f < tAgain ? 8 : f < tData ? lerp(8, 60, m1((f - tAgain) / 60)) : lerp(60, 92, m1((f - tData) / 20));
  const slow = f >= tSlow;
  // "N downloads" counts only finished visits (all 3 bars full).
  const doneN = [tCode + 26, tAgain + 30, tVisit + 30].filter((e) => f >= e).length;
  return (
    <>
      <Headline kicker="THE PROBLEM" title="Download it" accent="again?" p={h1} />
      <Headline kicker="THE PUZZLE" title="Skip the" accent="download?" p={h2} />
      <Camera keys={[{ at: 0, x: 540, y: 445 }, { at: tAgain - 8, x: 540, y: 435, zoom: 1.01 }, { at: tData - 6, x: 540, y: 440, zoom: 1.0 }, { at: qS - 8, x: 540, y: 1345 }]}>
        <div style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 890 }}>
          <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 820, ...card(0.2, slow ? c.red : c.accent), overflow: "hidden", padding: "24px 30px", boxSizing: "border-box" }}>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
              <Mono size={24} color={c.muted} weight={700} spacing={3}>NO CACHE: EVERY VISIT</Mono>
              <Chip text={visits > 0 ? `visit ${visits}` : "opening site"} p={1} solid={visits > 0} size={24} />
            </div>
            <div style={{ position: "absolute", left: 30, top: 100 }}><Box d={I.browser} label="BROWSER" w={210} h={180} /></div>
            <div style={{ position: "absolute", right: 30, top: 100 }}><Box d={I.server} label="SERVER" col={c.alt} w={210} h={180} /></div>
            <div style={{ position: "absolute", left: 270, right: 270, top: 96, display: "flex", flexDirection: "column", gap: 16 }}>
              {FILES.map((n, k) => {
                const p = P(f, onAt[k]);
                const d = dl(k);
                return (
                  <div key={n} style={{ opacity: Math.max(0.3, p) }}>
                    <div style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 22, color: c.text, whiteSpace: "nowrap" }}>{n}</div>
                    <div style={{ marginTop: 6, height: 22, borderRadius: 8, background: ink(0.06), border: `2px solid ${ink(0.15)}`, overflow: "hidden", display: "flex", justifyContent: "flex-end" }}>
                      <div style={{ width: `${d * 100}%`, height: "100%", background: slow ? c.amber : c.alt, boxShadow: `0 0 12px ${slow ? c.amber : c.alt}` }} />
                    </div>
                  </div>
                );
              })}
            </div>
            <div style={{ position: "absolute", left: 30, right: 30, top: 380 }}>
              <div style={{ display: "flex", justifyContent: "space-between" }}>
                <Mono size={22} color={c.muted} weight={700} spacing={2}>YOUR DATA USED</Mono>
                <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 26, color: c.text, whiteSpace: "nowrap" }}>{doneN > 0 ? `${doneN} ${doneN === 1 ? "download" : "downloads"} of each file` : "downloading..."}</span>
              </div>
              <div style={{ marginTop: 14, height: 46, borderRadius: 12, background: ink(0.06), border: `2px solid ${ink(0.15)}`, overflow: "hidden" }}>
                <div style={{ width: `${data}%`, height: "100%", background: f >= tData ? c.red : c.accent, boxShadow: `0 0 20px ${f >= tData ? c.red : c.accent}` }} />
              </div>
            </div>
            <div style={{ position: "absolute", left: 30, right: 30, top: 540, height: 230, borderRadius: 18, display: "flex", alignItems: "center", gap: 26, padding: "0 30px", boxSizing: "border-box", background: "rgba(0,0,0,0.6)", border: `2px solid ${slow ? c.red : ink(0.16)}` }}>
              <Svg d={slow ? I.clock : I.refresh} col={slow ? c.red : c.accent} size={90} style={{ transform: `rotate(${slow ? 0 : f * 4}deg)` }} />
              <div>
                <Mono size={20} color={c.muted} weight={700} spacing={2}>EVERY VISIT</Mono>
                <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 52, color: slow ? c.red : c.text, letterSpacing: -2, whiteSpace: "nowrap", ...(slow ? { background: "rgba(0,0,0,0.6)", borderRadius: 10, padding: "0 10px" } : {}) }}>{slow ? "slow page" : "downloads again"}</div>
              </div>
              <div style={{ marginLeft: "auto" }}>{f >= tData ? <RedTag text="WASTES DATA" p={P(f, tData)} size={26} /> : null}</div>
            </div>
          </div>
        </div>
        <div style={{ position: "absolute", left: 0, top: 900, width: 1080, height: 890 }}>
          <div style={{ position: "absolute", left: 60, top: 40, width: 960, height: 780, ...card(0.25), padding: "36px 40px", boxSizing: "border-box" }}>
            <Mono size={24} color={c.accent} weight={700} spacing={3}>THE PUZZLE</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 62, color: c.text, letterSpacing: -2, lineHeight: 1.1, marginTop: 16 }}>
              How does the browser <span style={{ color: c.accent, fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400 }}>skip</span> the download?
            </div>
            <div style={{ display: "flex", gap: 20, marginTop: 40 }}>
              {[
                { n: "01", t: "KEEP A COPY", on: tSkip - 6 },
                { n: "02", t: "THE LABEL", on: tSkip + 2 },
                { n: "03", t: "CACHE HIT", on: tSkip + 10 },
                { n: "04", t: "ASK FIRST", on: tSkip + 18 },
              ].map((it) => {
                const p = P(f, it.on);
                return (
                  <div key={it.n} style={{ flex: 1, height: 220, ...card(0.2 * p), padding: 20, boxSizing: "border-box", opacity: Math.max(0.4, p), transform: `translateY(${(1 - p) * 18}px)` }}>
                    <Mono size={22} color={c.accent} weight={700}>{it.n}</Mono>
                    <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 30, color: c.text, letterSpacing: -1, marginTop: 16, lineHeight: 1.15 }}>{it.t}</div>
                  </div>
                );
              })}
            </div>
            <div style={{ marginTop: 36, display: "flex", gap: 16 }}>
              <Chip text="FASTER PAGES" p={1} size={26} />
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
    { at: w("step1", "cache") - 6, x: 540, y: ROW.s1 - 12, zoom: 1.0 },
    { at: w("step1", "copies") - 6, x: 540, y: ROW.s1 - 20, zoom: 1.0 },
    { at: cam("step2", "step"), x: 540, y: ROW.s2 },
    { at: w("step2", "cachecontrol") - 6, x: 534, y: ROW.s2 - 10, zoom: 1.01 },
    { at: w("step2", "1hour") - 6, x: 540, y: ROW.s2, zoom: 1.0 },
    { at: cam("step3", "step"), x: 540, y: ROW.s3 },
    { at: w("step3", "uses") - 6, x: 548, y: ROW.s3 - 12, zoom: 1.01 },
    { at: w("step3", "fast") - 6, x: 540, y: ROW.s3, zoom: 1.0 },
    { at: cam("twist", "but"), x: 540, y: ROW.tw },
    { at: w("twist", "stale") - 6, x: 540, y: ROW.tw - 10, zoom: 1.01 },
    { at: cam("step4", "step"), x: 540, y: ROW.s4 },
    { at: w("step4", "304notmodified") - 8, x: 540, y: ROW.s4 - 8, zoom: 1.01 },
    { at: w("step4", "1year") - 10, x: 540, y: ROW.s4 - 14, zoom: 1.01 },
  ];
  const vis = (from: number, to: number) => Math.min(prog(f, from - 1, 6), 1 - prog(f, to - 5, 4));
  const H = [vis(-6, S("step2")), vis(S("step2"), S("step3")), vis(S("step3"), S("twist")), vis(S("twist"), S("step4")), prog(f, S("step4") - 1, 6)];
  const tHit = w("step3", "hit");
  return (
    <>
      <Headline kicker="STEP 1" title="Keep a" accent="copy" p={H[0]} />
      <Headline kicker="STEP 2" title="The" accent="label" p={H[1]} />
      <Headline kicker="STEP 3" title="Cache" accent="hit" p={H[2]} />
      <Headline kicker="THE CATCH" title="The copy goes" accent="stale" p={H[3]} />
      <Headline kicker="STEP 4" title="Ask" accent="first" p={H[4]} />
      <Camera keys={keys}>
        <Step1 f={f} w={w} />
        <Step2 f={f} w={w} />
        <Step3 f={f} w={w} />
        <Twist f={f} w={w} />
        <Step4 f={f} w={w} />
      </Camera>
      {f >= tHit - 4 && f < w("step3", "still") - 2 ? <StampSlam text="HIT" at={tHit - 2} top={1010} align="right" rotate={-8} /> : null}
    </>
  );
};

const Step1: React.FC<BP> = ({ f, w }) => {
  const tCache = w("step1", "cache");
  const tCopies = w("step1", "copies");
  const tDevice = w("step1", "device");
  const n = [0, 1, 2].filter((k) => f >= tCopies + k * 6).length;
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s1 - 445, width: 1080, height: 890 }}>
      <AnalogyCard paths={[I.fridge, I.milk]} label="REAL-LIFE ANALOGY: YOUR FRIDGE" real="Keep *milk* in your *fridge*. No trip to the store for every glass" tech="The browser *cache* keeps *copies* of files" at={0} techAt={tCache - 6} top={20} />
      <div style={{ position: "absolute", left: 60, top: 440, width: 960, height: 440, ...card(0.15 + 0.3 * P(f, tCache)), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 24, top: 18, opacity: Math.max(0.35, P(f, tCache)) }}><Mono size={22} color={c.muted} weight={700} spacing={2}>FRIDGE = CACHE · STORE = SERVER</Mono></div>
        <div style={{ position: "absolute", right: 24, top: 12 }}>{n > 0 ? <Chip text={`${n} ${n === 1 ? "copy" : "copies"} saved`} p={1} solid size={20} /> : <Chip text="cache empty" p={1} size={20} />}</div>
        <div style={{ position: "absolute", left: 24, top: 110 }}><Box d={I.browser} label="BROWSER" w={200} h={170} /></div>
        <div style={{ position: "absolute", left: 270, top: 76, width: 420, height: 330, borderRadius: 22, border: `3px solid ${f >= tCache ? c.accent : alpha(c.accent, 0.4)}`, background: alpha(c.accent, 0.06), padding: "14px 18px", boxSizing: "border-box" }}>
          <div style={{ display: "flex", alignItems: "center", gap: 10 }}><Svg d={I.fridge} col={c.accent} size={32} /><Mono size={22} color={c.accent} weight={800} spacing={2}>CACHE ON YOUR DEVICE</Mono></div>
          <div style={{ display: "flex", flexDirection: "column", gap: 12, marginTop: 14, alignItems: "center" }}>
            {FILES.map((nm, k) => <FileTile key={nm} name={nm} state={1} w={300} h={64} p={P(f, tCopies + k * 6)} glow={f >= tDevice ? 0.5 + 0.5 * Math.sin(f / 6 + k) : 0} />)}
          </div>
        </div>
        <div style={{ position: "absolute", right: 24, top: 110 }}><Box d={I.store} label="SERVER" sub="the store" col={c.alt} w={200} h={170} dim={0.6} /></div>
        {[0, 1, 2].map((k) => <Dot key={k} x1={740} y1={195} x2={630} y2={150 + k * 76} t={f >= tCopies - 10 + k * 6 ? (f - (tCopies - 10 + k * 6)) / 12 : 0} col={c.alt} />)}
      </div>
    </div>
  );
};

const Step2: React.FC<BP> = ({ f, w }) => {
  const tSends = w("step2", "sends");
  const tCC = w("step2", "cachecontrol");
  const tSec = w("step2", "3600seconds");
  const tFresh = w("step2", "fresh");
  const tHour = w("step2", "1hour") - 6; // "1" is spoken ~0.2 s before "hour"
  const got = f >= tSends + 12;
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s2 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 830, ...card(0.2), overflow: "hidden", padding: "22px 28px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>SERVER SENDS: FILE + LABEL</Mono>
          {f >= tHour - 2 ? <Chip text="FRESH FOR 1 hour" p={P(f, tHour)} solid size={22} /> : got ? <Chip text="label received" p={1} size={22} /> : <Chip text="downloading" p={1} size={22} col={c.alt} />}
        </div>
        <div style={{ position: "absolute", left: 28, right: 28, top: 84, display: "flex", alignItems: "center", justifyContent: "space-between" }}>
          <Box d={I.server} label="SERVER" col={c.alt} w={200} h={150} />
          <div style={{ position: "relative", flex: 1, height: 150 }}>
            <div style={{ position: "absolute", left: 20, right: 20, top: 74, height: 3, background: alpha(c.alt, 0.4) }} />
            <div style={{ position: "absolute", top: 40, left: `${lerp(4, 56, m1((f - tSends + 6) / 18))}%` }}><FileTile name="style.css" state={got ? 1 : 3} w={210} h={70} p={P(f, tSends - 6)} /></div>
          </div>
          <Box d={I.browser} label="BROWSER" w={200} h={150} />
        </div>
        <div style={{ position: "absolute", left: 28, right: 28, top: 270 }}>
          <Mono size={20} color={c.muted} weight={700} spacing={2}>THE LABEL (RESPONSE HEADERS)</Mono>
          <div style={{ marginTop: 10 }}>
            <Code f={f} size={30} lines={[
              { t: "HTTP/1.1 200 OK", on: tSends },
              { t: "Content-Type: text/css", on: tSends + 4 },
              { t: "Cache-Control: max-age=3600", on: tCC - 2, hi: f >= tCC - 2 },
              { t: 'ETag: "v7"', on: tSends + 8 },
            ]} />
          </div>
        </div>
        <div style={{ position: "absolute", left: 28, right: 28, top: 560, opacity: Math.max(0.35, P(f, tSec)) }}>
          <FreshBar left={f >= tSec ? 100 : 0} label="COPY STAYS FRESH" right={f >= tHour ? "3600 seconds = 1 hour" : f >= tSec ? "3600 seconds" : "..."} />
          <div style={{ marginTop: 18, display: "flex", gap: 14 }}>
            {f >= tFresh - 2 ? <Chip text="FRESH = SAFE TO REUSE" p={P(f, tFresh)} size={22} /> : null}
            <Svg d={I.clock} col={c.accent} size={46} style={{ transform: `rotate(${f * 3}deg)`, opacity: f >= tSec ? 1 : 0.3 }} />
          </div>
        </div>
      </div>
    </div>
  );
};

const Step3: React.FC<BP> = ({ f, w }) => {
  const tHit = w("step3", "hit");
  const tOpen = w("step3", "open");
  const tStill = w("step3", "still");
  const tUses = w("step3", "uses");
  const tNo = w("step3", "no");
  const tFast = w("step3", "fast");
  const flow = f >= tUses - 4 ? ((f - tUses + 4) % 24) / 24 : -1;
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s3 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 830, ...card(0.2), overflow: "hidden", padding: "22px 28px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>{f >= tOpen - 2 ? "VISIT 2: SAME PAGE" : "BROWSER CHECKS ITS CACHE"}</Mono>
          {f >= tHit - 2 ? <Chip text="CACHE HIT" p={P(f, tHit)} solid size={22} /> : <Chip text="checking cache" p={1} size={22} />}
        </div>
        <div style={{ position: "absolute", left: 28, top: 100 }}><Box d={I.browser} label="BROWSER" w={220} h={190} glow={flow >= 0 ? 0.6 : 0} /></div>
        <div style={{ position: "absolute", left: 320, top: 84, width: 320, height: 230, borderRadius: 22, border: `3px solid ${c.accent}`, background: alpha(c.accent, 0.08), padding: "14px 18px", boxSizing: "border-box" }}>
          <div style={{ display: "flex", alignItems: "center", gap: 10 }}><Svg d={I.fridge} col={c.accent} size={30} /><Mono size={22} color={c.accent} weight={800} spacing={2}>CACHE</Mono></div>
          <div style={{ marginTop: 18, display: "flex", justifyContent: "center" }}><FileTile name="style.css" state={1} w={270} h={70} tag={f >= tStill - 2 ? "STILL FRESH" : undefined} glow={flow >= 0 ? 1 - flow : 0} /></div>
        </div>
        {flow >= 0 ? <Dot x1={320} y1={200} x2={250} y2={200} t={0.05 + 0.9 * flow} /> : null}
        <div style={{ position: "absolute", right: 28, top: 100 }}><Box d={I.server} label="SERVER" col={c.muted} w={210} h={190} dim={f >= tNo ? 0.45 : 0.8} /></div>
        <div style={{ position: "absolute", left: 28, right: 28, top: 360, height: 70, display: "flex", alignItems: "center" }}>
          <div style={{ flex: 1, height: 4, background: `repeating-linear-gradient(90deg, ${ink(0.35)} 0 14px, transparent 14px 26px)`, opacity: f >= tNo ? 0.4 : 0.8 }} />
          <div style={{ position: "absolute", left: "50%", transform: "translateX(-50%)" }}>{f >= tNo - 2 ? <RedTag text="NO REQUEST TO SERVER" p={P(f, tNo)} size={24} col={c.amber} /> : <span style={{ background: "rgba(0,0,0,0.85)", borderRadius: 12, display: "inline-block" }}><Chip text="server not needed?" p={1} size={22} col={c.muted} /></span>}</div>
        </div>
        <div style={{ position: "absolute", left: 28, right: 28, top: 470, display: "flex", gap: 20 }}>
          {[{ l: "CACHE HIT", s: "fresh copy found", on: tHit }, { l: "CACHE MISS", s: "no copy: download", on: tHit + 8 }].map((b, k) => (
            <div key={b.l} style={{ flex: 1, height: 150, ...card(0.2 * P(f, b.on), k === 0 ? c.accent : c.muted), padding: "18px 22px", boxSizing: "border-box", opacity: Math.max(0.35, P(f, b.on)) }}>
              <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: k === 0 ? c.accent : c.muted, letterSpacing: -1 }}>{b.l}</div>
              <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, color: c.text, marginTop: 10 }}>{b.s}</div>
            </div>
          ))}
        </div>
        <div style={{ position: "absolute", left: 28, right: 28, top: 660, display: "flex", gap: 16, alignItems: "center" }}>
          <Chip text="0 bytes downloaded" p={Math.max(0.35, P(f, tNo))} solid={f >= tNo} size={24} />
          {f >= tFast - 2 ? <Chip text="LOADS FROM YOUR DEVICE" p={P(f, tFast)} size={24} /> : null}
        </div>
      </div>
    </div>
  );
};

const Twist: React.FC<BP> = ({ f, w }) => {
  const tAfter = w("twist", "after");
  const tHour = w("twist", "hour");
  const tStale = w("twist", "stale");
  const tTrust = w("twist", "trust");
  const tDl = w("twist", "download");
  const left = f < tAfter ? 70 : lerp(70, 0, m1((f - tAfter) / Math.max(8, tHour + 8 - tAfter)));
  const stale = f >= tStale;
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.tw - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 820, ...card(0.2, stale ? c.red : c.accent), overflow: "hidden", padding: "22px 28px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>{f >= tAfter - 2 ? "1 HOUR LATER" : "TIME PASSES"}</Mono>
          {stale ? <RedTag text="STALE" p={P(f, tStale)} size={22} /> : <Chip text="FRESH" p={1} solid size={22} />}
        </div>
        <div style={{ position: "absolute", left: 28, right: 28, top: 90, display: "flex", alignItems: "center", gap: 30 }}>
          <FileTile name="style.css" state={stale ? 2 : 1} w={300} h={90} glow={stale ? 0.5 + 0.5 * Math.sin(f / 5) : 0} />
          <Svg d={I.clock} col={stale ? c.red : c.accent} size={90} style={{ transform: `rotate(${f < tAfter ? f * 2 : tAfter * 2 + (Math.min(f, tHour + 8) - tAfter) * 14}deg)` }} />
          <div style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 30, color: stale ? c.red : c.text, whiteSpace: "nowrap", background: "rgba(0,0,0,0.7)", borderRadius: 10, padding: "4px 12px" }}>max-age=3600</div>
        </div>
        <div style={{ position: "absolute", left: 28, right: 28, top: 260 }}>
          <FreshBar left={left} label="FRESH TIME LEFT" right={left <= 0.5 ? "0 seconds left" : f >= tAfter ? "running out" : "still fresh"} stale={left <= 0.5} />
        </div>
        <div style={{ position: "absolute", left: 28, right: 28, top: 420, height: 150, borderRadius: 18, display: "flex", alignItems: "center", gap: 22, padding: "0 26px", boxSizing: "border-box", background: "rgba(0,0,0,0.65)", border: `2px solid ${stale ? c.red : ink(0.16)}`, opacity: Math.max(0.35, P(f, tStale)) }}>
          <Svg d={I.x} col={c.red} size={60} />
          <div>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 52, color: stale ? c.red : c.muted, letterSpacing: -2, whiteSpace: "nowrap" }}>{stale ? "stale copy" : "..."}</div>
            {f >= tTrust - 2 ? <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, color: c.text, opacity: P(f, tTrust) }}>too old to trust</div> : null}
          </div>
        </div>
        <div style={{ position: "absolute", left: 28, right: 28, top: 610, display: "flex", alignItems: "center", gap: 20 }}>
          <Box d={I.server} label="SERVER" col={c.alt} w={190} h={150} dim={f >= tDl ? 1 : 0.5} />
          <div style={{ flex: 1, height: 4, background: `repeating-linear-gradient(90deg, ${c.amber} 0 14px, transparent 14px 26px)`, backgroundPositionX: f * 2, opacity: f >= tDl ? 1 : 0.25 }} />
          {f >= tDl - 2 ? <RedTag text="DOWNLOAD IT ALL AGAIN?" p={P(f, tDl)} size={24} col={c.amber} /> : <Chip text="what now?" p={1} size={22} col={c.muted} />}
        </div>
      </div>
    </div>
  );
};

const Step4: React.FC<BP> = ({ f, w }) => {
  const tEtag = w("step4", "etag");
  const tId = w("step4", "id");
  const tNothing = w("step4", "nothing");
  const t304 = w("step4", "304notmodified");
  const tNoFile = w("step4", "no");
  const tKeeps = w("step4", "keeps");
  const tNever = w("step4", "never");
  const t1 = w("step4", "1year") - 6; // "1" is spoken ~0.2 s before "year"
  const reqDot = f >= tEtag ? ((f - tEtag) % 40) / 40 : -1;
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s4 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 830, ...card(0.2), overflow: "hidden", padding: "22px 28px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>BROWSER ASKS: DID IT CHANGE?</Mono>
          {f >= tKeeps - 2 ? <Chip text="COPY KEPT" p={P(f, tKeeps)} solid size={22} /> : f >= t304 - 2 ? <Chip text="304 Not Modified" p={P(f, t304)} solid size={22} /> : <Chip text="asking server" p={1} size={22} />}
        </div>
        <div style={{ position: "absolute", left: 28, right: 28, top: 72 }}>
          <Mono size={20} color={c.accent} weight={700} spacing={2}>BROWSER → SERVER</Mono>
          <div style={{ marginTop: 8 }}>
            <Code f={f} size={28} lines={[
              { t: "GET /style.css", on: tEtag - 8 },
              { t: 'If-None-Match: "v7"', on: tEtag - 2, hi: f >= tEtag - 2 },
            ]} />
          </div>
          <div style={{ position: "absolute", right: 16, top: 52 }}>{f >= tId - 2 ? <Chip text='ETAG "v7" = VERSION ID' p={P(f, tId)} size={20} /> : null}</div>
          {reqDot >= 0 && f < t304 ? <Dot x1={40} y1={30} x2={860} y2={30} t={reqDot} r={9} /> : null}
        </div>
        <div style={{ position: "absolute", left: 28, right: 28, top: 268, display: "flex", gap: 14, alignItems: "center" }}>
          <Svg d={I.server} col={c.alt} size={46} />
          {f >= tNothing - 2 ? <Chip text='file still "v7": NOTHING CHANGED' p={P(f, tNothing)} col={c.alt} size={22} /> : <Chip text="server compares" p={1} size={22} col={c.muted} />}
        </div>
        <div style={{ position: "absolute", left: 28, right: 28, top: 340, opacity: Math.max(0.3, P(f, t304)) }}>
          <Mono size={20} color={c.alt} weight={700} spacing={2}>SERVER → BROWSER</Mono>
          <div style={{ marginTop: 8 }}>
            <Code f={f} size={28} lines={[
              { t: "HTTP/1.1 304 Not Modified", on: t304 - 2, hi: f >= t304 - 2, col: c.alt },
              { t: "(no body: the file is not sent)", on: tNoFile - 2 },
            ]} />
          </div>
        </div>
        <div style={{ position: "absolute", left: 28, right: 28, top: 540, display: "flex", gap: 16, alignItems: "center" }}>
          <FileTile name="style.css" state={1} w={250} h={64} glow={f >= tKeeps ? 0.5 + 0.5 * Math.sin(f / 6) : 0} p={Math.max(0.35, P(f, tKeeps))} />
          {f >= tKeeps - 2 ? <Chip text="KEEP USING THE COPY" p={P(f, tKeeps)} size={22} /> : null}
        </div>
        <div style={{ position: "absolute", left: 28, right: 28, top: 640, height: 160, borderRadius: 18, background: "rgba(0,0,0,0.6)", border: `2px solid ${f >= t1 ? c.accent : ink(0.16)}`, padding: "14px 22px", boxSizing: "border-box", opacity: Math.max(0.3, P(f, tNever)), boxShadow: f >= t1 ? `0 0 ${16 + 10 * Math.sin(f / 6)}px ${alpha(c.accent, 0.45)}` : undefined }}>
          <Mono size={20} color={c.muted} weight={700} spacing={2}>FILES THAT NEVER CHANGE</Mono>
          <div style={{ display: "flex", alignItems: "center", gap: 20, marginTop: 14 }}>
            <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 30, color: c.text, whiteSpace: "nowrap" }}>max-age=31536000</span>
            {f >= t1 - 2 ? <Chip text="= 1 year" p={P(f, t1)} solid size={30} /> : null}
          </div>
        </div>
      </div>
    </div>
  );
};

export const Save: React.FC = () => {
  const s0 = sceneOf("save").startFrame - 16;
  const f = useCurrentFrame();
  const at = wf("save", "save") - s0 - 8;
  const steps = ["01 KEEP A COPY", "02 THE LABEL", "03 CACHE HIT", "04 ASK FIRST"];
  return (
    <>
      <SaveForInterview at={at} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1010, display: "grid", gridTemplateColumns: "1fr 1fr", gap: 18 }}>
        {steps.map((t, k) => {
          const p = P(f, at + 4 + k * 4);
          return (
            <div key={t} style={{ height: 96, ...card(0.25 * p), display: "flex", alignItems: "center", gap: 14, padding: "0 22px", boxSizing: "border-box", opacity: p, transform: `translateY(${(1 - p) * 18}px) scale(${1 + 0.02 * Math.sin(f / 6 + k)})` }}>
              <Svg d={[I.fridge, I.file, I.check, I.refresh][k]} col={c.accent} size={40} />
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
  const pulse = Math.max(0, 1 - Math.abs(f - t("caching") - 4) / 10, 0.35 + 0.15 * Math.sin(f / 9));
  const marks: [string, number][] = [["copies", 0], ["cachecontrol", 0], ["hit", 0], ["etag", 0]];
  return (
    <>
      <InterviewSayThis
        items={[
          { title: "1. Keep a copy", sub: "the cache stores files on your device", at: 2 },
          { title: "2. The label", sub: "Cache-Control: how long it stays fresh", at: 6 },
          { title: "3. Cache hit", sub: "fresh copy, no request", at: 10 },
          { title: "4. Ask first", sub: "send the ETag, get 304 if unchanged", at: 14 },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1030, height: 190, ...card(0.1 + m1(ok) * 0.5), padding: "20px 28px", boxSizing: "border-box", opacity: m1(bar), transform: `scale(${lerp(0.94, 1, m1(bar))})`, display: "flex", alignItems: "center", gap: 20 }}>
        <div style={{ transform: `scale(${1 + 0.12 * pulse})`, filter: `drop-shadow(0 0 ${8 + 18 * pulse}px ${c.accent})` }}><Svg d={I.fridge} col={c.accent} size={80} sw={2} /></div>
        <div style={{ display: "flex", alignItems: "center", gap: 12, opacity: lerp(0.45, 1, m1(ok)) }}>
          <Svg d={I.check} col={c.accent} size={40} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 34, color: c.text, lineHeight: 1.12, whiteSpace: "nowrap" }}>Four steps,<br /><span style={{ color: c.accent }}>that's browser caching</span></span>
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
  const tFix = wf("edge", "fix") - s0, tYear = wf("edge", "year") - s0, tC = wf("edge", "comment") - s0;
  const vis = pop(f, 10, 200, 13);
  const clash = f >= tYear;
  return (
    <>
      <CliffhangerCard question="You fix a bug. But users keep the *old copy* for a whole *year*." at={0} promptAt={tC - 2} prompt="Comment how you would fix it" />
      <div style={{ position: "absolute", left: 60, right: 60, top: lerp(700, 860, m1(pop(f, tC - 2, 200, 13))), height: 250, ...card(0.1 + 0.35 * (clash ? 1 : 0), clash ? c.red : c.accent), overflow: "hidden", opacity: Math.max(0.35, m1(vis)), padding: "22px 28px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", gap: 22, alignItems: "center", justifyContent: "space-between" }}>
          <div style={{ display: "flex", flexDirection: "column", gap: 10, alignItems: "center" }}>
            <Mono size={20} color={c.muted} weight={700} spacing={2}>SERVER</Mono>
            <FileTile name="app.js (fixed)" state={3} w={300} h={70} p={Math.max(0.4, P(f, tFix))} glow={0.5 + 0.5 * Math.sin(f / 6)} />
          </div>
          <Svg d={I.x} col={clash ? c.red : ink(0.3)} size={56} style={{ transform: `scale(${1 + 0.06 * Math.sin(f / 5)})` }} />
          <div style={{ display: "flex", flexDirection: "column", gap: 10, alignItems: "center" }}>
            <Mono size={20} color={c.muted} weight={700} spacing={2}>USER'S CACHE</Mono>
            <FileTile name="app.js (old)" state={clash ? 2 : 1} w={300} h={70} glow={clash ? 0.5 + 0.5 * Math.sin(f / 5) : 0} />
          </div>
        </div>
        <div style={{ marginTop: 26, display: "flex", justifyContent: "center", gap: 16 }}>
          <Chip text="max-age=31536000" p={1} size={22} col={c.muted} />
          {clash ? <RedTag text="OLD COPY FOR 1 year" p={P(f, tYear)} size={22} /> : null}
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
      <CtaScene kicker="YOUR TURN" line1="Could you explain" accent="browser caching?" typedText="copy, label, hit, ask" tComment={tC} tFollow={tF} />
    </>
  );
};
