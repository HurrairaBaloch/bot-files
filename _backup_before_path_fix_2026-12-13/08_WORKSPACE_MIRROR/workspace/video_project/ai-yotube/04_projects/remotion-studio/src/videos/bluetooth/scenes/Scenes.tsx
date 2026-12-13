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
const ROW = { s1: 445, s2: 1345, tw: 2245, s3: 3145, s4: 4045 };
type WFn = (sc: string, word: string, n?: number) => number;
type BP = { f: number; w: WFn };
const P = (f: number, at: number) => m1(pop(f, at - 2, 200, 13));

/* Example data (made up, for illustration only). */
export const NAME = "My Earbuds";
export const KEY = "7F3A 91C2 5B0D";
export const HOPS = [23, 61, 7, 44, 15, 70, 32, 52];
export const BUSY = [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]; // a Wi-Fi network sits on these
const SAFE_HOPS = [61, 44, 70, 32, 52, 28, 66, 39];

const amberPlate = (size = 22): React.CSSProperties => ({ background: "rgba(0,0,0,0.82)", border: `2px solid ${c.amber}`, borderRadius: 12, padding: "6px 14px", fontFamily: brand.font.mono, fontWeight: 800, fontSize: size, color: c.amber, whiteSpace: "nowrap", display: "inline-block" });

/* ------------------------------------------------------------ shared props */
/** Radio waves: arcs that ripple out from (x, y) to the right. */
const Waves: React.FC<{ f: number; x: number; y: number; col?: string; n?: number; r0?: number; step?: number; on?: number; flip?: boolean }> = ({ f, x, y, col = c.accent, n = 3, r0 = 30, step = 40, on = 1, flip }) => {
  const R = r0 + step * n + 20;
  return (
    <svg width={R} height={R * 2} style={{ position: "absolute", left: flip ? x - R : x, top: y - R, overflow: "visible", opacity: on, transform: flip ? "scaleX(-1)" : undefined }}>
      {Array.from({ length: n }).map((_, k) => {
        const ph = (f / 24 + k / n) % 1;
        const r = r0 + step * n * ph;
        return <path key={k} d={`M ${r * 0.5} ${R - r * 0.866} A ${r} ${r} 0 0 1 ${r * 0.5} ${R + r * 0.866}`} stroke={col} strokeWidth={5} fill="none" strokeLinecap="round" opacity={0.9 * (1 - ph)} />;
      })}
    </svg>
  );
};

/** Phone with a small screen. */
export const Phone: React.FC<{ w?: number; p?: number; col?: string; children?: React.ReactNode }> = ({ w = 170, p = 1, col = c.accent, children }) => (
  <div style={{ width: w, height: w * 1.8, borderRadius: 28, border: `4px solid ${col}`, background: "rgba(0,0,0,0.6)", boxShadow: `0 0 22px ${alpha(col, 0.35)}`, display: "flex", flexDirection: "column", alignItems: "center", paddingTop: 16, boxSizing: "border-box", gap: 10, opacity: m1(p) }}>
    <div style={{ width: 50, height: 7, borderRadius: 4, background: ink(0.25) }} />
    {children ?? <Svg d={I.bt} col={col} size={w * 0.4} sw={2} />}
  </div>
);

/** A pair of earbuds. */
export const Buds: React.FC<{ size?: number; col?: string; glow?: number; label?: string }> = ({ size = 150, col = c.alt, glow = 0, label }) => (
  <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 8 }}>
    <div style={{ width: size, height: size, borderRadius: size / 2, background: brand.t.code, border: `3px solid ${col}`, display: "flex", alignItems: "center", justifyContent: "center", boxShadow: `0 0 ${12 + 26 * glow}px ${alpha(col, 0.25 + 0.45 * glow)}` }}>
      <Svg d={I.earbuds} col={col} size={size * 0.6} />
    </div>
    {label ? <Mono size={20} color={c.text} weight={800} spacing={2}>{label}</Mono> : null}
  </div>
);

/** 79 channel bars; `on` = lit channel index (0-78), `busy` = red channels. */
const Channels: React.FC<{ w: number; h: number; on: number; busy?: number[]; dimAll?: boolean }> = ({ w, h, on, busy = [], dimAll }) => {
  const bw = w / 79;
  return (
    <div style={{ position: "relative", width: w, height: h }}>
      {Array.from({ length: 79 }).map((_, k) => {
        const lit = k === on;
        const bad = busy.includes(k);
        return <div key={k} style={{ position: "absolute", left: k * bw, bottom: 0, width: bw - 3, height: lit ? h : h * 0.55, borderRadius: 3, background: lit ? c.accent : bad ? alpha(c.red, 0.75) : ink(dimAll ? 0.12 : 0.22), boxShadow: lit ? `0 0 16px ${c.accent}` : "none" }} />;
      })}
    </div>
  );
};

/* -------------------------------------------------------------- hook */
export const HookBoard: React.FC<{ f: number; still?: boolean }> = ({ f, still }) => {
  const idx = still ? 2 : Math.floor(f / 3) % HOPS.length;
  const ch = HOPS[idx];
  const pulse = still ? 1 : 0.5 + 0.5 * Math.sin(f / 5);
  return (
    <>
      <div style={{ position: "absolute", left: 50, top: 70 }}><Phone w={150} /></div>
      <Waves f={still ? 10 : f} x={230} y={200} col={c.accent} />
      <div style={{ position: "absolute", right: 50, top: 90 }}><Buds size={190} glow={pulse} /></div>
      <div style={{ position: "absolute", left: 40, right: 40, top: 360 }}>
        <Channels w={880} h={70} on={ch} />
      </div>
      <div style={{ position: "absolute", left: 40, top: 445, display: "flex", gap: 16, alignItems: "center" }}>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 28, color: c.bg, background: c.accent, borderRadius: 12, padding: "8px 16px", boxShadow: `0 0 ${10 + 20 * pulse}px ${alpha(c.accent, 0.6)}`, whiteSpace: "nowrap" }}>NOW ON CHANNEL {String(ch).padStart(2, "0")}</span>
      </div>
    </>
  );
};

/** Frame-0 real-life scenario line. */
export const Scenario: React.FC<{ f: number; top?: number }> = ({ f, top = 236 }) => (
  <div style={{ position: "absolute", left: 60, right: 60, top, display: "flex", alignItems: "center", gap: 16 }}>
    <div style={{ transform: `rotate(${Math.sin(f / 6) * 6}deg)` }}><Svg d={I.music} col={c.accent} size={52} sw={2} /></div>
    <span style={{ fontFamily: brand.font.sans, fontWeight: 700, fontSize: 40, color: c.text, letterSpacing: -0.5, whiteSpace: "nowrap" }}>You just put in your <span style={{ color: c.accent }}>earbuds</span></span>
  </div>
);

export const HookCard: React.FC<{ f: number; land?: number; bump?: number }> = ({ f, land = 0, bump = 0 }) => {
  const sweep = ((f + 12) % 75) / 75;
  return (
    <>
      <div style={{ position: "absolute", left: 60, right: 60, top: 520, height: 190, ...card(0.55), display: "flex", alignItems: "center", gap: 26, padding: "0 30px", boxSizing: "border-box", overflow: "hidden" }}>
        <div style={{ position: "absolute", top: 0, bottom: 0, width: 160, left: lerp(-200, 1000, sweep), background: `linear-gradient(90deg, transparent, ${alpha(c.accent, 0.12)}, transparent)`, transform: "skewX(-18deg)" }} />
        <div>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, letterSpacing: 3, color: c.muted, whiteSpace: "nowrap" }}>EARBUDS JUMP CHANNELS</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 96, letterSpacing: -4, color: c.accent, lineHeight: 1, transform: `scale(${1 + bump})`, transformOrigin: "left center", whiteSpace: "nowrap" }}>1,600 times</div>
        </div>
        <div style={{ marginLeft: "auto", textAlign: "right" }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, letterSpacing: 3, color: c.muted, whiteSpace: "nowrap" }}>&nbsp;</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 54, color: c.text, letterSpacing: -1, lineHeight: 1.05, whiteSpace: "nowrap" }}>a second</div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 520, height: 190, borderRadius: 26, pointerEvents: "none", border: `3px solid ${alpha(c.accent, 0.9 * land)}`, boxShadow: `0 0 ${50 * land}px ${alpha(c.accent, 0.55 * land)}` }} />
    </>
  );
};

export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const tN = wf("hook", "1600times");
  const land = f < tN ? 0 : Math.max(0, 1 - Math.abs(f - tN - 6) / 16);
  const bump = 0.06 * Math.max(0, 1 - Math.abs(f - tN - 3) / 10);
  return (
    <PushIn from={1.06} to={1} start={-12} dur={66}>
      <Scenario f={f} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 316 }}>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 84, letterSpacing: -2, color: c.text, lineHeight: 1 }}>
          How Bluetooth<br /><span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 98, letterSpacing: -1 }}>works</span>
        </div>
      </div>
      <HookCard f={f} land={land} bump={bump} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 740, height: 520, ...card(0.25), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 30, right: 30, top: 22, zIndex: 2 }}>
          <Mono size={24} color={c.muted} weight={700} spacing={3}>PHONE · EARBUDS · CHANNEL HOPS</Mono>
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
  const tOpen = t("problem", "open");
  const tPop = t("problem", "pop");
  const tMusic = t("problem", "music");
  const tWires = t("problem", "wires");
  const tPhones = t("problem", "phones");
  const tStay = t("problem", "stay");
  const tBuild = t("question", "build");
  const h1 = Math.min(prog(f, -1, 6), 1 - prog(f, qS - 6, 5));
  const h2 = prog(f, qS - 1, 6);
  const out = 1 - prog(f, qS - 6, 8);
  const open = m1((f - tOpen) / 14);
  const cards = ["01", "02", "03", "04"];
  const status = f >= tMusic ? "music plays" : f >= tPop ? "earbuds found" : "case opens";
  return (
    <>
      <Headline kicker="THE PROBLEM" title="No wires," accent="crowded room" p={h1} />
      <Headline kicker="THE PUZZLE" title="How do they" accent="connect?" p={h2} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 800, ...card(0.2), overflow: "hidden", padding: "24px 30px", boxSizing: "border-box", opacity: Math.max(out, 0) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", height: 50 }}>
          <Mono size={24} color={c.muted} weight={700} spacing={3}>OPEN THE CASE · MUSIC ON</Mono>
          {f >= tStay ? <span style={{ ...amberPlate(24), opacity: P(f, tStay) }}>STAY TOGETHER?</span> : f >= tWires ? <span style={{ ...amberPlate(22), opacity: P(f, tWires) }}>NO WIRES</span> : <Chip text={status} p={1} size={22} />}
        </div>
        <div style={{ position: "absolute", left: 40, top: 100 }}>
          <Phone w={200}>
            <div style={{ opacity: P(f, tPop), display: "flex", flexDirection: "column", alignItems: "center", gap: 8, marginTop: 10 }}>
              <Svg d={I.earbuds} col={c.accent} size={70} />
              <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 19, color: c.text, whiteSpace: "nowrap" }}>{NAME}</span>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 18, color: c.accent, whiteSpace: "nowrap", opacity: P(f, tMusic) }}>♪ PLAYING</span>
            </div>
          </Phone>
        </div>
        <Waves f={f} x={260} y={290} col={c.accent} on={P(f, tMusic)} />
        <div style={{ position: "absolute", right: 50, top: 110, display: "flex", flexDirection: "column", alignItems: "center", gap: 6 }}>
          <div style={{ transform: `translateY(${-30 * open}px)`, opacity: lerp(0.4, 1, open) }}><Buds size={170} glow={f >= tMusic ? 0.5 + 0.5 * Math.sin(f / 5) : 0} /></div>
          <Svg d={I.case} col={c.text} size={120} />
        </div>
        {f >= tMusic ? <div style={{ position: "absolute", left: 470, top: 130, opacity: P(f, tMusic), transform: `translateY(${Math.sin(f / 6) * 8}px)` }}><Svg d={I.music} col={c.accent} size={70} /></div> : null}
        <div style={{ position: "absolute", left: 30, right: 30, top: 520, height: 250, ...card(0.1, f >= tPhones ? c.amber : c.accent), opacity: Math.max(0.5, P(f, tWires)), padding: "18px 24px", boxSizing: "border-box" }}>
          <Mono size={20} color={c.muted} weight={700} spacing={2}>{f >= tPhones ? "THE ROOM · 6 OTHER PHONES" : "THE ROOM"}</Mono>
          <div style={{ display: "flex", alignItems: "center", gap: 22, marginTop: 26 }}>
            <div style={{ opacity: P(f, tWires) }}><Svg d={I.wireOff} col={c.amber} size={90} /></div>
            {Array.from({ length: 6 }).map((_, k) => (
              <div key={k} style={{ opacity: P(f, tPhones + k * 2), transform: `translateY(${Math.sin(f / 7 + k) * 5}px)` }}><Svg d={I.phone} col={c.muted} size={80} /></div>
            ))}
          </div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 560, display: "grid", gridTemplateColumns: "1fr 1fr", gap: 20, opacity: h2 }}>
        {cards.map((n, k) => {
          const p = P(f, qS + 8 + k * 6);
          return (
            <div key={n} style={{ height: 240, ...card(0.25 * p), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 12, opacity: p, transform: `translateY(${(1 - p) * 20}px) scale(${1 + 0.02 * Math.sin(f / 7 + k)})` }}>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 70, color: c.accent }}>{n}</span>
              <Svg d={[I.search, I.key, I.hop, I.packet][k]} col={c.text} size={60} />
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
    { at: w("step1", "search") - 6, x: 540, y: ROW.s1 + 14, zoom: 1.01 },
    { at: w("step1", "shows") - 6, x: 546, y: ROW.s1 + 24, zoom: 1.02 },
    { at: cam("step2", "step"), x: 540, y: ROW.s2 },
    { at: w("step2", "secret", 1) - 6, x: 534, y: ROW.s2 + 10, zoom: 1.01 },
    { at: w("step2", "reconnect") - 6, x: 540, y: ROW.s2, zoom: 1.0 },
    { at: cam("twist", "but"), x: 540, y: ROW.tw },
    { at: w("twist", "cut") - 6, x: 540, y: ROW.tw - 10, zoom: 1.01 },
    { at: cam("step3", "step"), x: 540, y: ROW.s3 },
    { at: w("step3", "1600times") - 6, x: 546, y: ROW.s3 - 10, zoom: 1.01 },
    { at: w("step3", "skipped") - 6, x: 540, y: ROW.s3 + 10, zoom: 1.0 },
    { at: cam("step4", "step"), x: 540, y: ROW.s4 },
    { at: w("step4", "broken") - 8, x: 540, y: ROW.s4 - 8, zoom: 1.01 },
    { at: w("step4", "never") - 10, x: 540, y: ROW.s4 + 14, zoom: 1.0 },
  ];
  const vis = (from: number, to: number) => Math.min(prog(f, from - 1, 6), 1 - prog(f, to - 5, 4));
  const H = [vis(-6, S("step2")), vis(S("step2"), S("twist")), vis(S("twist"), S("step3")), vis(S("step3"), S("step4")), prog(f, S("step4") - 1, 6)];
  const tSkip = w("step3", "skipped");
  return (
    <>
      <Headline kicker="01 · STEP 1" title="Ask who" accent="is near" p={H[0]} />
      <Headline kicker="02 · STEP 2" title="A secret" accent="handshake" p={H[1]} />
      <Headline kicker="THE CATCH" title="A crowded" accent="radio band" p={H[2]} />
      <Headline kicker="03 · STEP 3" title="Hop" accent="channels" p={H[3]} />
      <Headline kicker="04 · STEP 4" title="Small" accent="packets" p={H[4]} />
      <Camera keys={keys}>
        <Step1 f={f} w={w} />
        <Step2 f={f} w={w} />
        <Twist f={f} w={w} />
        <Step3 f={f} w={w} />
        <Step4 f={f} w={w} />
      </Camera>
      {f >= tSkip - 4 && f < S("step4") - 4 ? <StampSlam text="SKIPPED" at={tSkip - 2} top={1185} align="right" rotate={-8} /> : null}
    </>
  );
};

const Step1: React.FC<BP> = ({ f, w }) => {
  const tSearch = w("step1", "search");
  const tMode = w("step1", "pairing");
  const tAns = w("step1", "answer");
  const tShows = w("step1", "shows");
  const chip = f >= tShows ? "shown in a list" : f >= tAns ? "earbuds answer" : f >= tMode ? "pairing mode" : f >= tSearch ? "phone searches" : "who is near?";
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s1 - 445, width: 1080, height: 890 }}>
      <AnalogyCard paths={[I.users]} count={1} label="REAL-LIFE ANALOGY: CALL OUT" real="Call out in a dark room, a friend *calls back*" tech="Phone *searches*, earbuds *answer* with their name" at={0} techAt={tSearch - 4} top={20} />
      <div style={{ position: "absolute", left: 60, top: 360, width: 960, height: 490, ...card(0.15 + 0.3 * P(f, tSearch)), overflow: "hidden", opacity: Math.max(0.5, P(f, tSearch - 10)) }}>
        <div style={{ position: "absolute", left: 24, top: 18 }}><Mono size={22} color={c.muted} weight={700} spacing={2}>FINDING DEVICES</Mono></div>
        <div style={{ position: "absolute", right: 24, top: 12 }}><Chip text={chip} p={1} solid={f >= tShows} size={22} /></div>
        <div style={{ position: "absolute", left: 40, top: 80 }}>
          <Phone w={200}>
            {f >= tShows ? (
              <div style={{ display: "flex", flexDirection: "column", alignItems: "stretch", gap: 6, width: 170, opacity: P(f, tShows) }}>
                <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 15, color: c.muted, whiteSpace: "nowrap" }}>DEVICES NEAR</span>
                <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 18, color: c.bg, background: c.accent, borderRadius: 8, padding: "6px 8px", whiteSpace: "nowrap" }}>{NAME}</span>
              </div>
            ) : (
              <div style={{ opacity: P(f, tSearch), transform: `rotate(${Math.sin(f / 5) * 12}deg)`, marginTop: 20 }}><Svg d={I.search} col={c.accent} size={80} /></div>
            )}
          </Phone>
        </div>
        <Waves f={f} x={260} y={250} col={c.accent} on={P(f, tSearch)} />
        <Waves f={f + 12} x={700} y={250} col={c.alt} on={P(f, tAns)} flip />
        <div style={{ position: "absolute", right: 40, top: 90 }}><Buds size={190} glow={f >= tMode ? 0.5 + 0.5 * Math.sin(f / 4) : 0} label={f >= tMode ? "PAIRING MODE" : "EARBUDS"} /></div>
        {f >= tAns ? <div style={{ position: "absolute", left: 300, top: 370, opacity: P(f, tAns), transform: `translateY(${Math.sin(f / 6) * 4}px)` }}>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 36, color: c.text, background: alpha(c.alt, 0.16), border: `2px solid ${c.alt}`, borderRadius: 18, padding: "10px 20px", whiteSpace: "nowrap" }}>"I'm here: <span style={{ color: c.alt }}>{NAME}</span>"</span>
        </div> : null}
      </div>
    </div>
  );
};

const Step2: React.FC<BP> = ({ f, w }) => {
  const tTap = w("step2", "tap");
  const tKey = w("step2", "secret", 1);
  const tPair = w("step2", "pairing");
  const tSave = w("step2", "save");
  const tRe = w("step2", "reconnect");
  const meet = m1((f - tKey) / 16);
  const chip = f >= tRe ? "auto reconnect" : f >= tSave ? "key saved" : f >= tPair ? "pairing" : f >= tKey ? "shared secret key" : f >= tTap ? "tap connect" : "not paired yet";
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s2 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 820, ...card(0.25), padding: "24px 30px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>{f >= tPair ? "PAIRING · A SHARED KEY" : f >= tKey ? "MAKING A SHARED KEY" : "PHONE · EARBUDS"}</Mono>
          <Chip text={chip} p={1} solid={f >= tRe} size={22} />
        </div>
        <div style={{ position: "absolute", left: 40, top: 100 }}>
          <Phone w={170}>
            <span style={{ marginTop: 20, fontFamily: brand.font.mono, fontWeight: 800, fontSize: 20, color: f >= tTap ? c.bg : c.accent, background: f >= tTap ? c.accent : "transparent", border: `2px solid ${c.accent}`, borderRadius: 10, padding: "6px 10px", whiteSpace: "nowrap", transform: `scale(${f >= tTap && f < tTap + 8 ? 0.9 : 1})` }}>CONNECT</span>
          </Phone>
        </div>
        <div style={{ position: "absolute", right: 40, top: 110 }}><Buds size={180} glow={f >= tKey ? 0.6 : 0} /></div>
        {f >= tKey ? <>
          <div style={{ position: "absolute", left: lerp(230, 360, meet), top: 180, opacity: P(f, tKey) }}><Svg d={I.key} col={c.accent} size={80} sw={2.2} /></div>
          <div style={{ position: "absolute", right: lerp(250, 380, meet), top: 180, opacity: P(f, tKey), transform: "scaleX(-1)" }}><Svg d={I.key} col={c.accent} size={80} sw={2.2} /></div>
        </> : null}
        <div style={{ position: "absolute", left: 30, right: 30, top: 450, height: 150, ...card(0.1 + 0.35 * P(f, tKey)), opacity: Math.max(0.35, P(f, tKey)), padding: "16px 24px", boxSizing: "border-box" }}>
          <Mono size={20} color={c.muted} weight={700} spacing={2}>SHARED SECRET KEY</Mono>
          <div style={{ marginTop: 14, fontFamily: brand.font.mono, fontWeight: 800, fontSize: 48, color: f >= tKey ? c.text : ink(0.3), whiteSpace: "nowrap" }}>{f >= tKey ? KEY : "•••• •••• ••••"}</div>
        </div>
        <div style={{ position: "absolute", left: 30, right: 30, top: 630, display: "flex", gap: 20 }}>
          {["PHONE", "EARBUDS"].map((l, k) => (
            <div key={l} style={{ flex: 1, height: 130, ...card(0.1 + 0.3 * P(f, tSave + k * 3)), display: "flex", alignItems: "center", justifyContent: "center", gap: 14, opacity: Math.max(0.3, P(f, tSave + k * 3)) }}>
              <Svg d={k ? I.earbuds : I.phone} col={c.accent} size={56} />
              <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 26, color: c.text, whiteSpace: "nowrap" }}>{l}: {f >= tSave ? "KEY SAVED ✓" : "…"}</span>
            </div>
          ))}
        </div>
        {f >= tRe ? <div style={{ position: "absolute", left: 30, right: 30, top: 380, display: "flex", justifyContent: "center", opacity: P(f, tRe) }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 26, color: c.bg, background: c.accent, borderRadius: 12, padding: "8px 16px", whiteSpace: "nowrap", boxShadow: `0 0 ${14 + 10 * Math.sin(f / 5)}px ${alpha(c.accent, 0.6)}` }}>NEXT TIME: RECONNECT ON THEIR OWN</span>
        </div> : null}
      </div>
    </div>
  );
};

const Twist: React.FC<BP> = ({ f, w }) => {
  const tBut = w("twist", "but");
  const tWifi = w("twist", "wifi");
  const tMic = w("twist", "microwave");
  const tCut = w("twist", "cut");
  const tSame = w("twist", "same");
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.tw - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 820, ...card(0.1 + 0.3 * P(f, tWifi), f >= tCut ? c.red : c.accent), padding: "24px 30px", boxSizing: "border-box", opacity: Math.max(0.6, P(f, tBut)) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", height: 50 }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>THE SAME RADIO BAND</Mono>
          {f >= tCut ? <RedTag text="MUSIC CUT OUT?" p={P(f, tCut)} size={22} /> : f >= tSame ? <span style={{ ...amberPlate(22), opacity: P(f, tSame) }}>SAME BAND</span> : null}
        </div>
        <div style={{ position: "absolute", left: 40, right: 40, top: 130 }}>
          <Channels w={840} h={110} on={HOPS[Math.floor(f / 3) % HOPS.length]} busy={f >= tWifi ? BUSY : []} />
        </div>
        <div style={{ position: "absolute", left: 40, top: 300, display: "flex", gap: 40 }}>
          <div style={{ display: "flex", alignItems: "center", gap: 14, opacity: Math.max(0.25, P(f, tBut)) }}><Svg d={I.earbuds} col={c.accent} size={80} /><Mono size={24} color={c.text} weight={800}>YOUR MUSIC</Mono></div>
          <div style={{ display: "flex", alignItems: "center", gap: 14, opacity: P(f, tWifi), transform: `translateY(${Math.sin(f / 6) * 4}px)` }}><Svg d={I.wifi} col={c.red} size={80} /><Mono size={24} color={c.text} weight={800}>WI-FI</Mono></div>
        </div>
        <div style={{ position: "absolute", left: 40, top: 430, display: "flex", alignItems: "center", gap: 14, opacity: P(f, tMic), transform: `translateY(${Math.sin(f / 5) * 4}px)` }}>
          <Svg d={I.microwave} col={c.red} size={90} /><Mono size={24} color={c.text} weight={800}>MICROWAVE OVEN</Mono>
        </div>
        {f >= tCut ? <div style={{ position: "absolute", left: 40, top: 600, display: "flex", alignItems: "center", gap: 16, opacity: P(f, tCut) }}>
          <Svg d={I.music} col={c.amber} size={70} style={{ opacity: Math.floor(f / 5) % 2 ? 0.3 : 1 }} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: c.text, whiteSpace: "nowrap" }}>Why doesn't it <span style={{ color: c.amber }}>cut out?</span></span>
        </div> : null}
      </div>
    </div>
  );
};

const Step3: React.FC<BP> = ({ f, w }) => {
  const t79 = w("step3", "79channels");
  const tHop = w("step3", "1600times");
  const tPat = w("step3", "pattern");
  const tSkip = w("step3", "skipped");
  const hopping = f >= tHop;
  const list = f >= tSkip ? SAFE_HOPS : HOPS;
  const idx = hopping ? Math.floor((f - tHop) / 3) % list.length : 0;
  const ch = hopping ? list[idx] : -1;
  const chip = f >= tSkip ? "busy ones skipped" : f >= tPat ? "same hop pattern" : f >= tHop ? "1,600 hops a second" : f >= t79 ? "79 channels" : "one radio band";
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s3 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 820, ...card(0.25), padding: "24px 30px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>CHANNEL HOPPING</Mono>
          <Chip text={chip} p={1} solid={f >= tHop} size={22} />
        </div>
        <div style={{ position: "absolute", left: 40, right: 40, top: 110, opacity: Math.max(0.3, P(f, t79)) }}>
          <Channels w={840} h={120} on={ch} busy={f >= tSkip ? BUSY : []} />
          <div style={{ display: "flex", justifyContent: "space-between", marginTop: 8 }}>
            <Mono size={20} color={c.muted} weight={700}>CH 00</Mono>
            {f >= t79 ? <span style={{ ...amberPlate(26), opacity: P(f, t79) }}>79 channels</span> : null}
            <Mono size={20} color={c.muted} weight={700}>CH 78</Mono>
          </div>
        </div>
        <div style={{ position: "absolute", left: 30, right: 30, top: 340, height: 170, ...card(0.1 + 0.35 * P(f, tHop)), opacity: Math.max(0.3, P(f, tHop)), display: "flex", alignItems: "center", gap: 30, padding: "0 30px", boxSizing: "border-box" }}>
          <Svg d={I.hop} col={c.accent} size={90} sw={2.4} style={{ transform: `translateX(${Math.sin(f / 3) * 6}px)` }} />
          <div>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: c.accent, letterSpacing: -2, lineHeight: 1, whiteSpace: "nowrap", opacity: f >= tHop ? 1 : 0 }}>1,600 times</div>
            <div style={{ opacity: f >= tHop ? 1 : 0 }}><Mono size={22} color={c.text} weight={800} spacing={2}>A SECOND · NEW CHANNEL EACH HOP</Mono></div>
          </div>
        </div>
        <div style={{ position: "absolute", left: 30, right: 30, top: 540, display: "flex", flexDirection: "column", gap: 16, opacity: Math.max(0.25, P(f, tPat)) }}>
          {["PHONE", "EARBUDS"].map((l, k) => (
            <div key={l} style={{ height: 110, ...card(0.1 + 0.25 * P(f, tPat)), display: "flex", alignItems: "center", gap: 18, padding: "0 22px", boxSizing: "border-box" }}>
              <Svg d={k ? I.earbuds : I.phone} col={c.accent} size={50} />
              <Mono size={22} color={c.muted} weight={700}>{l}</Mono>
              <div style={{ display: "flex", gap: 10, marginLeft: "auto" }}>
                {list.slice(0, 5).map((n, j) => (
                  <span key={j} style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 30, color: hopping && list[idx] === n ? c.bg : c.text, background: hopping && list[idx] === n ? c.accent : alpha(c.accent, 0.1), border: `2px solid ${alpha(c.accent, 0.6)}`, borderRadius: 10, padding: "4px 10px" }}>{String(n).padStart(2, "0")}</span>
                ))}
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

const Step4: React.FC<BP> = ({ f, w }) => {
  const tCut = w("step4", "cut");
  const tCheck = w("step4", "check");
  const tBroken = w("step4", "broken");
  const tAgain = w("step4", "again");
  const tGap = w("step4", "never");
  const chip = f >= tGap ? "usually no gap" : f >= tAgain ? "sent again" : f >= tBroken ? "packet broken" : f >= tCheck ? "check code" : f >= tCut ? "music → packets" : "your music";
  const pk = ["P1", "P2", "P3", "P4", "P5", "P6"];
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s4 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 820, ...card(0.25), padding: "24px 30px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>MUSIC IN SMALL PIECES</Mono>
          {f >= tBroken && f < tAgain ? <RedTag text="✗ P4 BROKEN" p={P(f, tBroken)} size={22} /> : <Chip text={chip} p={1} solid={f >= tAgain} size={22} />}
        </div>
        <div style={{ position: "absolute", left: 40, top: 100, display: "flex", alignItems: "center", gap: 20 }}>
          <Phone w={120} />
          <svg width={600} height={120} style={{ overflow: "visible" }}>
            <path d={Array.from({ length: 60 }).map((_, k) => `${k ? "L" : "M"} ${k * 10} ${60 + Math.sin(k / 2 + f / 4) * 40 * Math.sin(k / 7)}`).join(" ")} stroke={c.accent} strokeWidth={4} fill="none" />
          </svg>
        </div>
        <div style={{ position: "absolute", left: 30, right: 30, top: 360, display: "flex", gap: 14 }}>
          {pk.map((p, k) => {
            const at = tCut + 4 + k * 3;
            const broken = k === 3 && f >= tBroken && f < tAgain;
            const resent = k === 3 && f >= tAgain;
            const col = broken ? c.red : c.accent;
            return (
              <div key={p} style={{ flex: 1, height: 170, ...card(0.15 * P(f, at), col), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 8, opacity: Math.max(0.2, P(f, at)), transform: `translateY(${resent ? -10 * Math.abs(Math.sin(f / 6)) : Math.sin(f / 8 + k) * 3}px)` }}>
                <Svg d={I.packet} col={col} size={50} />
                <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 30, color: c.text }}>{p}</span>
                {f >= tCheck ? <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 18, color: broken ? c.red : c.accent, opacity: P(f, tCheck + k * 2), whiteSpace: "nowrap", ...(broken ? { background: "rgba(0,0,0,0.8)", borderRadius: 6, padding: "2px 6px" } : {}) }}>{broken ? "✗ BAD" : "✓ OK"}</span> : null}
              </div>
            );
          })}
        </div>
        {f >= tAgain ? <div style={{ position: "absolute", left: 30, right: 30, top: 570, display: "flex", alignItems: "center", gap: 16, opacity: P(f, tAgain) }}>
          <Svg d={I.refresh} col={c.accent} size={60} style={{ transform: `rotate(${f * 4}deg)` }} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: c.text, whiteSpace: "nowrap" }}>P4 sent <span style={{ color: c.accent }}>again</span> on the next hop</span>
        </div> : null}
        {f >= tGap ? <div style={{ position: "absolute", left: 30, right: 30, top: 680, display: "flex", alignItems: "center", gap: 16, opacity: P(f, tGap) }}>
          <Svg d={I.earbuds} col={c.accent} size={60} style={{ filter: `drop-shadow(0 0 ${10 + 8 * Math.sin(f / 4)}px ${c.accent})` }} />
          <Mono size={28} color={c.text} weight={800} spacing={2}>MOST OF THE TIME: NO GAP</Mono>
        </div> : null}
      </div>
    </div>
  );
};

/* -------------------------------------------------------------- save */
export const Save: React.FC = () => {
  const s0 = sceneOf("save").startFrame - 16;
  const f = useCurrentFrame();
  const at = wf("save", "save") - s0 - 8;
  const steps = ["01 ASK WHO IS NEAR", "02 SECRET KEY", "03 HOP CHANNELS", "04 SMALL PACKETS"];
  return (
    <>
      <SaveForInterview at={at} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1010, display: "grid", gridTemplateColumns: "1fr 1fr", gap: 18 }}>
        {steps.map((t, k) => {
          const p = P(f, Math.min(at + 4 + k * 4, 6 + k * 3));
          return (
            <div key={t} style={{ height: 100, ...card(0.25 * p), display: "flex", alignItems: "center", gap: 14, padding: "0 20px", boxSizing: "border-box", opacity: p, transform: `translateY(${(1 - p) * 18}px) scale(${1 + 0.02 * Math.sin(f / 6 + k)})` }}>
              <Svg d={[I.search, I.key, I.hop, I.packet][k]} col={c.accent} size={40} />
              <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 25, color: c.text, whiteSpace: "nowrap" }}>{t}</span>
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
  const marks: [string, number][] = [["asks", 0], ["secret", 0], ["hop", 0], ["packets", 0]];
  return (
    <>
      <InterviewSayThis
        items={[
          { title: "1. Ask who is near", sub: "phone searches, earbuds answer", at: 2 },
          { title: "2. Secret key (pairing)", sub: "both save it for next time", at: 6 },
          { title: "3. Hop channels", sub: "79 channels, 1,600 times a second", at: 10 },
          { title: "4. Small packets", sub: "broken ones are sent again", at: 14 },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1030, height: 190, ...card(0.1 + m1(ok) * 0.5), padding: "20px 28px", boxSizing: "border-box", opacity: m1(bar), transform: `scale(${lerp(0.94, 1, m1(bar))})`, display: "flex", alignItems: "center", gap: 20 }}>
        <div style={{ transform: `scale(${1 + 0.12 * pulse})`, filter: `drop-shadow(0 0 ${8 + 18 * pulse}px ${c.accent})` }}><Svg d={I.bt} col={c.accent} size={80} sw={2} /></div>
        <div style={{ display: "flex", alignItems: "center", gap: 12, opacity: lerp(0.45, 1, m1(ok)) }}>
          <Svg d={I.check} col={c.accent} size={40} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 34, color: c.text, lineHeight: 1.12, whiteSpace: "nowrap" }}>Four steps,<br /><span style={{ color: c.accent }}>that's Bluetooth</span></span>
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
  const tRoom = wf("edge", "another") - s0, tWall = wf("edge", "wall") - s0, tPlay = wf("edge", "playing") - s0, tC = wf("edge", "comment") - s0;
  const vis = pop(f, 10, 200, 13);
  const away = m1((f - tRoom) / 30);
  return (
    <>
      <CliffhangerCard question="You leave your phone in *another room*, behind a wall. Will the music keep playing?" at={0} promptAt={tC - 2} prompt="Comment your answer" />
      <div style={{ position: "absolute", left: 60, right: 60, top: lerp(760, 900, m1(pop(f, tC - 2, 200, 13))), height: 360, ...card(0.1 + 0.35 * (f >= tPlay ? 1 : 0), f >= tPlay ? c.amber : c.accent), overflow: "hidden", opacity: Math.max(0.35, m1(vis)), padding: "22px 28px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>EARBUDS IN · PHONE ELSEWHERE</Mono>
          {f >= tPlay ? <span style={{ ...amberPlate(22), opacity: P(f, tPlay) }}>STILL PLAYING?</span> : null}
        </div>
        <div style={{ position: "absolute", left: 28, top: 90, display: "flex", flexDirection: "column", alignItems: "center", gap: 8 }}>
          <Svg d={I.earbuds} col={c.accent} size={130} style={{ filter: `drop-shadow(0 0 ${8 + 6 * Math.sin(f / 5)}px ${c.accent})` }} />
          <Mono size={20} color={c.text} weight={800} spacing={2}>YOU · ROOM 1</Mono>
        </div>
        <Waves f={f} x={200} y={160} col={c.accent} n={3} r0={24} step={46} on={1 - 0.6 * away} />
        <div style={{ position: "absolute", left: 420, top: 70, opacity: P(f, tWall), display: "flex", flexDirection: "column", alignItems: "center", gap: 6 }}>
          <Svg d={I.wall} col={c.amber} size={170} />
          <Mono size={20} color={c.amber} weight={800} spacing={2}>WALL</Mono>
        </div>
        <div style={{ position: "absolute", right: 40, top: 90, display: "flex", flexDirection: "column", alignItems: "center", gap: 8, opacity: Math.max(0.4, P(f, tRoom)), transform: `translateX(${away * 20}px) translateY(${Math.sin(f / 5) * 4}px)` }}>
          <Svg d={I.phone} col={c.text} size={130} />
          <Mono size={20} color={c.text} weight={800} spacing={2}>{f >= tRoom ? "PHONE · ROOM 2" : "PHONE"}</Mono>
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
      <CtaScene kicker="YOUR TURN" line1="Guess how many" accent="Bluetooth devices?" typedText="my guess: 6 devices" tComment={tC} tFollow={tF} />
    </>
  );
};
