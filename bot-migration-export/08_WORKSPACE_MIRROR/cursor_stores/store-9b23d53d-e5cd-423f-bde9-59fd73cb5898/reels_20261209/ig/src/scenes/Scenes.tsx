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
const ARROW = "M4 12h14M13 6l6 6-6 6";

/* Example data (RFC 6238 test key, verified in Python): 12:00:10 UTC on 9 Dec 2026 -> window 59,893,920. */
export const SECRET = "GEZD GNBV GY3T";
export const WIN = "59,893,920";
export const WIN_NEXT = "59,893,921";
export const WIN_PREV = "59,893,919";
export const CODE = "785 982";
export const CODE_NEXT = "202 497";
export const CODE_PREV = "522 304";

/* ------------------------------------------------------------ shared props */
/** Phone with a 6-digit code and a 30 s ring. ring = 0..1 of the window used. */
export const Phone: React.FC<{ code?: string; ring?: number; label?: string; col?: string; p?: number; plane?: boolean; w?: number; codeP?: number; sub?: string }> = ({ code, ring = 0, label = "YOUR APP", col = c.accent, p = 1, plane, w = 250, codeP = 1, sub }) => {
  const h = w * 1.55;
  const R = 34, C = 2 * Math.PI * R;
  return (
    <div style={{ width: w, height: h, borderRadius: 34, border: `4px solid ${col}`, background: "rgba(0,0,0,0.55)", boxShadow: `0 0 26px ${alpha(col, 0.35)}`, position: "relative", opacity: m1(p), transform: `scale(${lerp(0.85, 1, m1(p))})`, display: "flex", flexDirection: "column", alignItems: "center", paddingTop: 22, boxSizing: "border-box", gap: 12 }}>
      <div style={{ width: 60, height: 8, borderRadius: 4, background: ink(0.25) }} />
      <Mono size={20} color={c.muted} weight={700} spacing={2}>{label}</Mono>
      {plane ? <div style={{ position: "absolute", top: 18, right: 18 }}><Svg d={I.plane} col={c.amber} size={34} sw={1.8} /></div> : null}
      <svg width={84} height={84} viewBox="0 0 84 84" style={{ transform: "rotate(-90deg)" }}>
        <circle cx={42} cy={42} r={R} stroke={ink(0.15)} strokeWidth={8} fill="none" />
        <circle cx={42} cy={42} r={R} stroke={col} strokeWidth={8} fill="none" strokeDasharray={C} strokeDashoffset={C * ring} strokeLinecap="round" />
      </svg>
      {code ? <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: w * 0.17, color: c.text, letterSpacing: 1, whiteSpace: "nowrap", opacity: m1(codeP), transform: `translateY(${(1 - m1(codeP)) * 12}px)` }}>{code}</span> : null}
      {sub ? <Mono size={20} color={c.muted} weight={700} spacing={1}>{sub}</Mono> : null}
    </div>
  );
};

/** Server box with an "expects" code. */
export const Server: React.FC<{ code?: string; label?: string; col?: string; p?: number; codeP?: number; w?: number; sub?: string }> = ({ code, label = "SERVER", col = c.alt, p = 1, codeP = 1, w = 270, sub }) => (
  <div style={{ width: w, borderRadius: 24, border: `4px solid ${col}`, background: "rgba(0,0,0,0.55)", boxShadow: `0 0 22px ${alpha(col, 0.3)}`, padding: "20px 16px", boxSizing: "border-box", display: "flex", flexDirection: "column", alignItems: "center", gap: 12, opacity: m1(p), transform: `scale(${lerp(0.85, 1, m1(p))})` }}>
    <Svg d={I.server} col={col} size={72} />
    <Mono size={20} color={c.muted} weight={700} spacing={2}>{label}</Mono>
    {code ? <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: w * 0.15, color: c.text, whiteSpace: "nowrap", opacity: m1(codeP) }}>{code}</span> : null}
    {sub ? <Mono size={20} color={c.muted} weight={700} spacing={1}>{sub}</Mono> : null}
  </div>
);

const Key: React.FC<{ t: string; col?: string; size?: number; p?: number }> = ({ t, col = c.alt, size = 30, p = 1 }) => (
  <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: size, color: c.text, border: `3px solid ${col}`, background: alpha(col, 0.14), borderRadius: 14, padding: "8px 16px", whiteSpace: "nowrap", display: "inline-block", opacity: m1(p), transform: `scale(${lerp(0.8, 1, m1(p))})` }}>{t}</span>
);

/** QR code drawn from a fixed pattern. */
const QR: React.FC<{ size?: number; p?: number; f: number }> = ({ size = 200, p = 1, f }) => {
  const N = 11, cell = size / N;
  const on = (x: number, y: number) => {
    const fin = (a: number, b: number) => x >= a && x < a + 3 && y >= b && y < b + 3;
    if (fin(0, 0) || fin(8, 0) || fin(0, 8)) return !(x % 8 === 1 && y % 8 === 1);
    return ((x * 7 + y * 13 + x * y) % 5) < 2;
  };
  const scan = (f % 40) / 40;
  return (
    <div style={{ width: size, height: size, position: "relative", background: "#F3F7F5", borderRadius: 14, padding: 10, opacity: m1(p), transform: `scale(${lerp(0.8, 1, m1(p))})` }}>
      {Array.from({ length: N * N }, (_, k) => { const x = k % N, y = Math.floor(k / N); return on(x, y) ? <div key={k} style={{ position: "absolute", left: 10 + x * cell, top: 10 + y * cell, width: cell, height: cell, background: "#0B0F08" }} /> : null; })}
      <div style={{ position: "absolute", left: 4, right: 4, top: 10 + scan * size, height: 4, background: c.accent, boxShadow: `0 0 12px ${c.accent}` }} />
    </div>
  );
};

/** 30 s window strip: 3 windows, marker position in seconds from 12:00:00 (0..90). */
const WindowStrip: React.FC<{ f: number; sec: number; lit?: number; heads?: string[]; labels?: string[]; codes?: string[]; ok?: boolean[]; w?: number; red?: number }> = ({ sec, lit = -1, heads = ["WINDOW 1", "WINDOW 2", "WINDOW 3"], labels = ["12:00:00", "12:00:30", "12:01:00"], codes, ok, w = 900, red = -1 }) => {
  const cw = w / 3;
  return (
    <div style={{ position: "relative", width: w, height: codes ? 190 : 130 }}>
      {[0, 1, 2].map((k) => {
        const col = k === red ? c.red : k === lit || (ok && ok[k]) ? c.accent : ink(0.25);
        return (
          <div key={k} style={{ position: "absolute", left: k * cw + 4, width: cw - 8, top: 0, height: codes ? 150 : 90, borderRadius: 14, border: `3px solid ${col}`, background: k === red ? "rgba(0,0,0,0.82)" : k === lit || (ok && ok[k]) ? alpha(c.accent, 0.14) : brand.t.cardTop, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 6 }}>
            <Mono size={20} color={c.muted} weight={700} spacing={1}>{heads[k]}</Mono>
            <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 22, color: c.text }}>{labels[k]}</span>
            {codes ? <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 30, color: k === red ? c.red : c.text }}>{codes[k]}{ok ? (ok[k] ? " ✓" : "") : ""}</span> : null}
          </div>
        );
      })}
      <div style={{ position: "absolute", left: (sec / 90) * w - 3, top: -8, width: 6, height: codes ? 166 : 106, background: c.amber, borderRadius: 3, boxShadow: `0 0 12px ${c.amber}` }} />
    </div>
  );
};

/* -------------------------------------------------------------- hook */
export const HookBoard: React.FC<{ f: number; still?: boolean }> = ({ f, still }) => {
  const ring = still ? 0.33 : ((f + 10) % 60) / 60;
  const pulse = still ? 1 : 0.5 + 0.5 * Math.sin(f / 5);
  return (
    <>
      <div style={{ position: "absolute", left: 40, top: 90 }}><Phone code={CODE} ring={ring} plane label="YOUR APP" w={240} sub="OFFLINE" /></div>
      <div style={{ position: "absolute", left: 300, right: 300, top: 220, display: "flex", flexDirection: "column", alignItems: "center", gap: 10 }}>
        <div style={{ width: "100%", height: 0, borderTop: `4px dashed ${ink(0.3)}` }} />
        <div style={{ ...{ background: "rgba(0,0,0,0.8)", border: `2px solid ${c.amber}`, borderRadius: 12, padding: "6px 12px" }, fontFamily: brand.font.mono, fontWeight: 800, fontSize: 22, color: c.amber, whiteSpace: "nowrap" }}>NO INTERNET</div>
      </div>
      <div style={{ position: "absolute", right: 40, top: 120 }}><Server code={CODE} w={240} sub="EXPECTS" /></div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 420, display: "flex", justifyContent: "center" }}>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 30, color: c.bg, background: c.accent, borderRadius: 12, padding: "8px 18px", boxShadow: `0 0 ${10 + 20 * pulse}px ${alpha(c.accent, 0.6)}` }}>SAME CODE ✓</span>
      </div>
    </>
  );
};

export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const tN = wf("hook", "30seconds");
  const land = f < tN ? 0 : Math.max(0, 1 - Math.abs(f - tN - 6) / 16);
  const bump = 0.06 * Math.max(0, 1 - Math.abs(f - tN - 3) / 10);
  const sweep = ((f + 12) % 75) / 75;
  return (
    <PushIn from={1.06} to={1} start={-12} dur={66}>
      <div style={{ position: "absolute", left: 60, right: 60, top: 248 }}>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 84, letterSpacing: -2, color: c.text, lineHeight: 1 }}>
          How 2FA codes<br /><span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 98, letterSpacing: -1 }}>work</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 450, height: 200, ...card(0.55), display: "flex", alignItems: "center", gap: 26, padding: "0 30px", boxSizing: "border-box", overflow: "hidden" }}>
        <div style={{ position: "absolute", top: 0, bottom: 0, width: 160, left: lerp(-200, 1000, sweep), background: `linear-gradient(90deg, transparent, ${alpha(c.accent, 0.12)}, transparent)`, transform: "skewX(-18deg)" }} />
        <div>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, letterSpacing: 3, color: c.muted, whiteSpace: "nowrap" }}>NEW CODE EVERY</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 92, letterSpacing: -4, color: c.accent, lineHeight: 1, transform: `scale(${1 + bump})`, transformOrigin: "left center", whiteSpace: "nowrap" }}>30 seconds</div>
        </div>
        <div style={{ marginLeft: "auto", textAlign: "right" }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, letterSpacing: 3, color: c.muted, whiteSpace: "nowrap" }}>WITH</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: c.text, letterSpacing: -1, lineHeight: 1.05, whiteSpace: "nowrap" }}>no internet</div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 450, height: 200, borderRadius: 26, pointerEvents: "none", border: `3px solid ${alpha(c.accent, 0.9 * land)}`, boxShadow: `0 0 ${50 * land}px ${alpha(c.accent, 0.55 * land)}` }} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 690, height: 560, ...card(0.25), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 30, right: 30, top: 22, zIndex: 2 }}>
          <Mono size={24} color={c.muted} weight={700} spacing={3}>2FA APP · 6-DIGIT CODE</Mono>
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
  const tLog = t("problem", "log");
  const t6 = t("problem", "6digits");
  const tPlane = t("problem", "airplane");
  const tNever = t("problem", "never");
  const tKnows = t("problem", "knows");
  const tMagic = t("problem", "magic");
  const tBuild = t("question", "build");
  const h1 = Math.min(prog(f, -1, 6), 1 - prog(f, qS - 6, 5));
  const h2 = prog(f, qS - 1, 6);
  const out = 1 - prog(f, qS - 6, 8);
  const cards = ["01", "02", "03", "04"];
  const status = f >= tMagic ? "" : f >= tKnows ? "server knows it" : f >= tNever ? "no connection" : f >= tPlane ? "airplane mode" : f >= t6 ? "6 digits shown" : "logging in";
  return (
    <>
      <Headline kicker="THE PROBLEM" title="No internet." accent="Same code?" p={h1} />
      <Headline kicker="THE PUZZLE" title="Agree without" accent="talking?" p={h2} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 800, ...card(0.2), overflow: "hidden", padding: "24px 30px", boxSizing: "border-box", opacity: Math.max(out, 0) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", height: 50 }}>
          <Mono size={24} color={c.muted} weight={700} spacing={3}>LOGIN · 2FA CHECK</Mono>
          {f >= tMagic ? <span style={{ background: "rgba(0,0,0,0.82)", border: `2px solid ${c.amber}`, borderRadius: 12, padding: "6px 14px", fontFamily: brand.font.mono, fontWeight: 800, fontSize: 24, color: c.amber, opacity: P(f, tMagic) }}>MAGIC?</span> : <Chip text={status} p={1} size={22} />}
        </div>
        <div style={{ position: "absolute", left: 40, top: 130 }}>
          <Phone code={CODE} codeP={P(f, t6)} ring={f >= t6 ? m1((f - t6) / 300) : 0} plane={f >= tPlane} label="YOUR APP" w={280} p={P(f, tLog)} sub={f >= tPlane ? "AIRPLANE MODE" : undefined} />
        </div>
        <div style={{ position: "absolute", left: 360, right: 330, top: 330, height: 0, borderTop: `4px dashed ${f >= tNever ? c.red : ink(0.3)}`, opacity: P(f, tNever) }} />
        {f >= tNever ? <div style={{ position: "absolute", left: 420, top: 300, opacity: P(f, tNever) }}><RedTag text="✗ NO LINK" p={P(f, tNever)} size={24} /></div> : null}
        <div style={{ position: "absolute", right: 40, top: 170 }}><Server code={CODE} codeP={P(f, tKnows)} w={270} p={P(f, tLog + 6)} sub={f >= tKnows ? "EXPECTS THIS" : "WAITING"} /></div>
        <div style={{ position: "absolute", left: 40, right: 40, top: 640, display: "flex", justifyContent: "center", gap: 20, opacity: P(f, t6) }}>
          {CODE.replace(" ", "").split("").map((d, k) => (
            <div key={k} style={{ width: 90, height: 100, borderRadius: 16, border: `3px solid ${f >= tKnows ? c.accent : ink(0.25)}`, background: brand.t.cardTop, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 800, fontSize: 52, color: c.text, opacity: P(f, t6 + k * 2), transform: `translateY(${Math.sin(f / 6 + k) * 3}px)` }}>{d}</div>
          ))}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 560, display: "grid", gridTemplateColumns: "1fr 1fr", gap: 20, opacity: h2 }}>
        {cards.map((n, k) => {
          const p = P(f, qS + 8 + k * 6);
          return (
            <div key={n} style={{ height: 240, ...card(0.25 * p), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 12, opacity: p, transform: `translateY(${(1 - p) * 20}px) scale(${1 + 0.02 * Math.sin(f / 7 + k)})` }}>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 70, color: c.accent }}>{n}</span>
              <Svg d={[I.key, I.clock, I.blender, I.check][k]} col={c.text} size={60} />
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
    { at: w("step1", "scan") - 6, x: 540, y: ROW.s1 - 12, zoom: 1.0 },
    { at: w("step1", "once") - 6, x: 540, y: ROW.s1 - 20, zoom: 1.01 },
    { at: cam("step2", "step"), x: 540, y: ROW.s2 },
    { at: w("step2", "30second") - 6, x: 534, y: ROW.s2 - 10, zoom: 1.01 },
    { at: w("step2", "new") - 6, x: 540, y: ROW.s2, zoom: 1.0 },
    { at: cam("step3", "step"), x: 540, y: ROW.s3 },
    { at: w("step3", "blender") - 6, x: 548, y: ROW.s3 - 12, zoom: 1.01 },
    { at: w("step3", "server") - 6, x: 540, y: ROW.s3, zoom: 1.0 },
    { at: cam("twist", "but"), x: 540, y: ROW.tw },
    { at: w("twist", "off") - 6, x: 540, y: ROW.tw - 10, zoom: 1.01 },
    { at: cam("step4", "step"), x: 540, y: ROW.s4 },
    { at: w("step4", "drift") - 8, x: 540, y: ROW.s4 - 8, zoom: 1.01 },
    { at: w("step4", "1million") - 10, x: 540, y: ROW.s4 - 14, zoom: 1.0 },
  ];
  const vis = (from: number, to: number) => Math.min(prog(f, from - 1, 6), 1 - prog(f, to - 5, 4));
  const H = [vis(-6, S("step2")), vis(S("step2"), S("step3")), vis(S("step3"), S("twist")), vis(S("twist"), S("step4")), prog(f, S("step4") - 1, 6)];
  const tSame = w("step3", "same", 2);
  return (
    <>
      <Headline kicker="01 · STEP 1" title="A shared" accent="secret" p={H[0]} />
      <Headline kicker="02 · STEP 2" title="The" accent="clock" p={H[1]} />
      <Headline kicker="03 · STEP 3" title="Mix" accent="them" p={H[2]} />
      <Headline kicker="THE CATCH" title="Clock is" accent="off?" p={H[3]} />
      <Headline kicker="04 · STEP 4" title="A grace" accent="window" p={H[4]} />
      <Camera keys={keys}>
        <Step1 f={f} w={w} />
        <Step2 f={f} w={w} />
        <Step3 f={f} w={w} />
        <Twist f={f} w={w} />
        <Step4 f={f} w={w} />
      </Camera>
      {f >= tSame - 4 && f < S("twist") - 4 ? <StampSlam text="SAME CODE" at={tSame - 2} top={1110} align="right" rotate={-8} /> : null}
    </>
  );
};

const Step1: React.FC<BP> = ({ f, w }) => {
  const tScan = w("step1", "scan");
  const tSame = w("step1", "same", 1);
  const tOnce = w("step1", "once");
  const shared = f >= tSame;
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s1 - 445, width: 1080, height: 890 }}>
      <AnalogyCard paths={[I.users]} count={1} label="REAL-LIFE ANALOGY: SECRET RECIPE" real="Two friends know the same *secret recipe*" tech="Your app and the server share one *secret key*" at={0} techAt={tScan - 6} top={20} />
      <div style={{ position: "absolute", left: 60, top: 400, width: 960, height: 440, ...card(0.15 + 0.3 * P(f, tScan)), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 24, top: 18 }}><Mono size={22} color={c.muted} weight={700} spacing={2}>SETUP · HAPPENS ONCE</Mono></div>
        <div style={{ position: "absolute", right: 24, top: 12 }}>{f >= tOnce ? <Chip text="shared just once" p={P(f, tOnce)} solid size={22} /> : shared ? <Chip text="same secret key" p={P(f, tSame)} solid size={22} /> : <Chip text={f >= tScan ? "scanning QR" : "QR on screen"} p={1} size={22} />}</div>
        <div style={{ position: "absolute", left: 370, top: 90 }}><QR f={f} size={210} p={1} /></div>
        <div style={{ position: "absolute", left: 30, top: 110, display: "flex", flexDirection: "column", alignItems: "center", gap: 14 }}>
          <Svg d={I.phone} col={c.accent} size={110} />
          <Mono size={20} color={c.text} weight={800} spacing={2}>YOUR APP</Mono>
          <Key t={SECRET + "…"} size={22} col={c.accent} p={P(f, tSame)} />
        </div>
        <div style={{ position: "absolute", right: 30, top: 110, display: "flex", flexDirection: "column", alignItems: "center", gap: 14 }}>
          <Svg d={I.server} col={c.alt} size={110} />
          <Mono size={20} color={c.text} weight={800} spacing={2}>SERVER</Mono>
          <Key t={SECRET + "…"} size={22} col={c.alt} p={P(f, tSame + 4)} />
        </div>
        <Svg d="M20 12H6M11 6l-6 6 6 6" col={c.accent} size={70} sw={2.4} style={{ position: "absolute", left: 270, top: 160, opacity: P(f, tScan) }} />
        <Svg d={ARROW} col={c.alt} size={70} sw={2.4} style={{ position: "absolute", left: 610, top: 160, opacity: P(f, tScan + 4) }} />
        <div style={{ position: "absolute", left: 0, right: 0, top: 340, display: "flex", justifyContent: "center", opacity: P(f, tSame) }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>SECRET KEY (SAMPLE) · NEVER SENT AGAIN</Mono>
        </div>
      </div>
    </div>
  );
};

const Step2: React.FC<BP> = ({ f, w }) => {
  const tClock = w("step2", "clock");
  const t30 = w("step2", "30second");
  const t10 = w("step2", "120010");
  const tSame = w("step2", "same");
  const tNew = w("step2", "new");
  // marker: 12:00:10 until "new window", then slides to 12:00:30
  const sec = f < tNew - 4 ? 10 + m1((f - t10) / 40) * 2 : lerp(12, 31, m1((f - tNew + 4) / 12));
  const inNew = f >= tNew + 6;
  const clock = inNew ? "12:00:31" : f >= t10 ? "12:00:1" + (f < t10 + 30 ? "0" : f < t10 + 60 ? "1" : "2") : "12:00:10";
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s2 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 360, ...card(0.25), padding: "24px 30px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>BOTH CLOCKS · UTC · 9 DEC 2026</Mono>
          <Chip text={inNew ? "new window" : f >= tSame ? "same window" : f >= t30 ? "30 s windows" : "reading time"} p={1} solid={f >= tSame} size={22} />
        </div>
        <div style={{ display: "flex", justifyContent: "space-around", marginTop: 34 }}>
          {[{ l: "YOUR APP", d: I.phone, col: c.accent }, { l: "SERVER", d: I.server, col: c.alt }].map((x, k) => (
            <div key={x.l} style={{ display: "flex", alignItems: "center", gap: 18, opacity: P(f, tClock + k * 4) }}>
              <Svg d={x.d} col={x.col} size={70} />
              <div>
                <Mono size={18} color={c.muted} weight={700} spacing={2}>{x.l}</Mono>
                <div style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 50, color: c.text, whiteSpace: "nowrap" }}>{clock}</div>
              </div>
            </div>
          ))}
        </div>
        <div style={{ marginTop: 30, display: "flex", justifyContent: "center", opacity: P(f, tSame) }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 32, color: c.accent, whiteSpace: "nowrap" }}>{inNew ? `window # ${WIN_NEXT}` : `window # ${WIN}`}</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 420, width: 960, height: 420, ...card(0.15 + 0.2 * P(f, t30)), padding: "22px 30px", boxSizing: "border-box" }}>
        <Mono size={22} color={c.muted} weight={700} spacing={2}>TIME, CUT INTO 30 S WINDOWS</Mono>
        <div style={{ marginTop: 50, opacity: Math.max(0.35, P(f, t30)) }}>
          <WindowStrip f={f} sec={f >= t10 ? sec : 10} lit={f >= tSame ? (inNew ? 1 : 0) : -1} />
        </div>
        <div style={{ marginTop: 20, display: "flex", justifyContent: "center", opacity: P(f, t30) }}>
          <Mono size={22} color={c.text} weight={700} spacing={1}>WINDOW # = SECONDS SINCE 1970 ÷ 30</Mono>
        </div>
      </div>
    </div>
  );
};

const Step3: React.FC<BP> = ({ f, w }) => {
  const tMix = w("step3", "mix");
  const tHash = w("step3", "hash");
  const tBl = w("step3", "blender");
  const tKeep = w("step3", "keeps");
  const t6 = w("step3", "6digits");
  const tServer = w("step3", "server");
  const tSame = w("step3", "same", 2);
  const spin = f >= tHash && f < t6 + 10 ? f * 6 : 0;
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s3 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 820, ...card(0.25), padding: "24px 30px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>SECRET + WINDOW → CODE</Mono>
          <Chip text={f >= tSame ? "same code" : f >= t6 ? "6 digits kept" : f >= tHash ? "hashing" : "two inputs"} p={1} solid={f >= tSame} size={22} />
        </div>
        <div style={{ display: "flex", gap: 16, marginTop: 30, alignItems: "center" }}>
          <Key t={SECRET + "…"} size={24} col={c.accent} p={P(f, tMix)} />
          <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 40, color: c.muted, opacity: P(f, tMix) }}>+</span>
          <Key t={`window ${WIN}`} size={24} p={P(f, tMix + 6)} />
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 22, marginTop: 30 }}>
          <div style={{ width: 230, height: 190, borderRadius: 22, border: `3px solid ${c.accent}`, background: alpha(c.accent, f >= tHash ? 0.18 : 0.06), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 8, opacity: P(f, tHash), boxShadow: `0 0 ${f >= tHash ? 30 : 0}px ${alpha(c.accent, 0.4)}` }}>
            <div style={{ transform: `rotate(${spin}deg)` }}><Svg d={I.blender} col={c.accent} size={80} sw={2} /></div>
            <Mono size={21} color={c.text} weight={800} spacing={1}>HASH FUNCTION</Mono>
            <Mono size={20} color={c.muted} weight={700} spacing={1}>(HMAC-SHA1)</Mono>
          </div>
          <Svg d={ARROW} col={c.accent} size={50} sw={2.6} style={{ opacity: P(f, tBl) }} />
          <div style={{ opacity: P(f, tBl) }}>
            <Mono size={21} color={c.muted} weight={700} spacing={2}>OUTPUT (LONG NUMBER)</Mono>
            <div style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 30, color: c.text, marginTop: 8, whiteSpace: "nowrap" }}>2613ac071d32b2f8…</div>
            {f >= tBl ? <div style={{ marginTop: 10 }}><Chip text="same in → same out" p={P(f, tBl + 6)} size={20} /></div> : null}
          </div>
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 20, marginTop: 30, opacity: P(f, tKeep) }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>KEEP 6 DIGITS →</Mono>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 64, color: c.accent, whiteSpace: "nowrap", opacity: P(f, t6) }}>{CODE}</span>
        </div>
        <div style={{ display: "flex", justifyContent: "space-between", marginTop: 26, padding: "0 20px" }}>
          <div style={{ display: "flex", alignItems: "center", gap: 14, opacity: P(f, t6) }}><Svg d={I.phone} col={c.accent} size={56} /><span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 40, color: c.text }}>{CODE}</span></div>
          <div style={{ display: "flex", alignItems: "center", gap: 14, opacity: P(f, tServer) }}><Svg d={I.server} col={c.alt} size={56} /><span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 40, color: c.text, opacity: P(f, tSame - 6) }}>{CODE}</span></div>
        </div>
      </div>
    </div>
  );
};

const Twist: React.FC<BP> = ({ f, w }) => {
  const tClock = w("twist", "clock");
  const tOff = w("twist", "off");
  const tWrong = w("twist", "wrong");
  const bad = f >= tOff;
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.tw - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 820, ...card(0.25, bad ? c.red : c.accent), padding: "24px 30px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", height: 50 }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>{bad ? "PHONE CLOCK 5 S FAST" : "WHAT IF THE CLOCKS DIFFER?"}</Mono>
          {bad ? <RedTag text="DIFFERENT WINDOWS" p={P(f, tOff)} size={22} /> : <Chip text="checking clocks" p={1} size={22} />}
        </div>
        <div style={{ display: "flex", justifyContent: "space-around", marginTop: 30 }}>
          <Phone code={CODE_NEXT} ring={0.1} label="12:00:33" w={230} p={P(f, tClock)} col={bad ? c.red : c.accent} sub={`WINDOW 2`} />
          <Server code={CODE} label="12:00:28" w={250} p={P(f, tClock + 4)} sub="WINDOW 1" />
        </div>
        <div style={{ marginTop: 40, opacity: Math.max(0.4, P(f, tOff)) }}>
          <WindowStrip f={f} sec={33 + 0.6 * Math.sin(f / 6)} lit={0} red={bad ? 1 : -1} />
        </div>
        {f >= tWrong ? <div style={{ position: "absolute", left: 0, right: 0, top: 700, display: "flex", justifyContent: "center", transform: `rotate(${Math.sin(f / 4) * 1.5}deg)` }}><RedTag text={`${CODE_NEXT} ≠ ${CODE}?`} p={P(f, tWrong)} size={34} /></div> : null}
      </div>
    </div>
  );
};

const Step4: React.FC<BP> = ({ f, w }) => {
  const tGrace = w("step4", "grace");
  const tOne = w("step4", "one");
  const tDrift = w("step4", "drift");
  const tMil = w("step4", "1million");
  const tGuess = w("step4", "guessing");
  const ok = [f >= tOne, f >= tGrace, f >= tOne];
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s4 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 400, ...card(0.25), padding: "24px 30px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>SERVER ACCEPTS ±1 WINDOW</Mono>
          <Chip text={f >= tDrift ? "202 497 accepted" : f >= tOne ? "3 windows OK" : "grace window"} p={P(f, tGrace)} solid={f >= tDrift} size={22} />
        </div>
        <div style={{ marginTop: 40 }}>
          <WindowStrip f={f} sec={45 + 6 * Math.sin(f / 20)} heads={["BEFORE", "NOW", "AFTER"]} labels={[`#…${WIN_PREV.slice(-3)}`, `#…${WIN.slice(-3)}`, `#…${WIN_NEXT.slice(-3)}`]} codes={[CODE_PREV, CODE, CODE_NEXT]} ok={ok} />
        </div>
        <div style={{ display: "flex", justifyContent: "center", marginTop: 8, opacity: P(f, tOne) }}><Mono size={21} color={c.muted} weight={700} spacing={1}>SERVER TIME IS IN THE 'NOW' WINDOW</Mono></div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 460, width: 960, height: 390, ...card(0.15 + 0.25 * P(f, tMil)), padding: "22px 30px", boxSizing: "border-box", opacity: Math.max(0.85, P(f, tDrift)) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>HOW MANY CODES?</Mono>
          {f >= tGuess ? <Chip text="guessing is hard" p={P(f, tGuess)} solid size={22} /> : <Chip text={f >= tMil ? "1 million codes" : "6 digits"} p={1} size={22} />}
        </div>
        <div style={{ display: "flex", alignItems: "center", justifyContent: "center", gap: 24, marginTop: 50 }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 48, color: c.text, whiteSpace: "nowrap" }}>000 000</span>
          <Svg d={ARROW} col={c.accent} size={50} sw={2.6} />
          <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 48, color: c.text, whiteSpace: "nowrap" }}>999 999</span>
        </div>
        <div style={{ display: "flex", justifyContent: "center", marginTop: 30, opacity: P(f, tMil) }}>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 80, color: c.accent, letterSpacing: -3, whiteSpace: "nowrap", transform: `scale(${1 + 0.03 * Math.sin(f / 7)})` }}>1 million codes</span>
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
  const steps = ["01 SHARED SECRET", "02 THE CLOCK", "03 MIX THEM", "04 GRACE WINDOW"];
  return (
    <>
      <SaveForInterview at={at} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1010, display: "grid", gridTemplateColumns: "1fr 1fr", gap: 18 }}>
        {steps.map((t, k) => {
          const p = P(f, Math.min(at + 4 + k * 4, 6 + k * 3));
          return (
            <div key={t} style={{ height: 100, ...card(0.25 * p), display: "flex", alignItems: "center", gap: 14, padding: "0 20px", boxSizing: "border-box", opacity: p, transform: `translateY(${(1 - p) * 18}px) scale(${1 + 0.02 * Math.sin(f / 6 + k)})` }}>
              <Svg d={[I.key, I.clock, I.blender, I.check][k]} col={c.accent} size={40} />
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
  const marks: [string, number][] = [["shared", 0], ["clock", 0], ["hash", 0], ["grace", 0]];
  return (
    <>
      <InterviewSayThis
        items={[
          { title: "1. Shared secret", sub: "the QR code gives app and server one key", at: 2 },
          { title: "2. The clock", sub: "time is cut into 30-second windows", at: 6 },
          { title: "3. Mix them", sub: "hash(secret + window) → keep 6 digits", at: 10 },
          { title: "4. Grace window", sub: "accept ±1 window for clock drift", at: 14 },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1030, height: 190, ...card(0.1 + m1(ok) * 0.5), padding: "20px 28px", boxSizing: "border-box", opacity: m1(bar), transform: `scale(${lerp(0.94, 1, m1(bar))})`, display: "flex", alignItems: "center", gap: 20 }}>
        <div style={{ transform: `scale(${1 + 0.12 * pulse})`, filter: `drop-shadow(0 0 ${8 + 18 * pulse}px ${c.accent})` }}><Svg d={I.phone} col={c.accent} size={80} sw={2} /></div>
        <div style={{ display: "flex", alignItems: "center", gap: 12, opacity: lerp(0.45, 1, m1(ok)) }}>
          <Svg d={I.check} col={c.accent} size={40} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 34, color: c.text, lineHeight: 1.12, whiteSpace: "nowrap" }}>Four steps,<br /><span style={{ color: c.accent }}>that's a 2FA code</span></span>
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
  const tSteal = wf("edge", "steals") - s0, tLog = wf("edge", "log") - s0, tC = wf("edge", "comment") - s0;
  const vis = pop(f, 10, 200, 13);
  const thief = f >= tSteal;
  return (
    <>
      <CliffhangerCard question="Someone *steals* a code you just used. Can they log in?" at={0} promptAt={tC - 2} prompt="Comment your answer" />
      <div style={{ position: "absolute", left: 60, right: 60, top: lerp(760, 900, m1(pop(f, tC - 2, 200, 13))), height: 230, ...card(0.1 + 0.35 * (thief ? 1 : 0), thief ? c.red : c.accent), overflow: "hidden", opacity: Math.max(0.35, m1(vis)), padding: "22px 28px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={20} color={c.muted} weight={700} spacing={2}>{`CODE ${CODE} · JUST USED ✓`}</Mono>
          {f >= tLog ? <RedTag text="LOG IN AGAIN?" p={P(f, tLog)} size={20} /> : null}
        </div>
        <div style={{ display: "flex", gap: 24, marginTop: 30, alignItems: "center" }}>
          <Svg d={I.phone} col={c.accent} size={80} />
          <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 40, color: c.text, transform: `translateX(${thief ? Math.min(1, (f - tSteal) / 14) * 220 : 0}px)` }}>{CODE}</span>
          <div style={{ marginLeft: "auto", opacity: P(f, tSteal), transform: `translateY(${Math.sin(f / 5) * 4}px)` }}><Svg d={I.thief} col={c.red} size={90} /></div>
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
      <CtaScene kicker="YOUR TURN" line1="Could you explain" accent="2FA codes?" typedText="secret, clock, hash, grace" tComment={tC} tFollow={tF} />
    </>
  );
};
