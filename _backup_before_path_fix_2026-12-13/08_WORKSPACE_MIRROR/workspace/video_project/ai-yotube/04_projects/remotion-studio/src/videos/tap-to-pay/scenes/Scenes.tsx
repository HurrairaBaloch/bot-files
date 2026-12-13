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
const ARROW = "M4 12h14M13 6l6 6-6 6";

/* Example data (made up, for illustration only). */
export const REAL = "4000 1234 5678 9010";
export const TOKEN = "4895 3702 1146 8821";
export const CRYPTO = "9C4E 21A7 5B0D 3F68";
export const AMOUNT = "$4.50";
export const CTR = "#0042";
export const RAND = "7F3A 91C2";

const amberPlate = (size = 22): React.CSSProperties => ({ background: "rgba(0,0,0,0.82)", border: `2px solid ${c.amber}`, borderRadius: 12, padding: "6px 14px", fontFamily: brand.font.mono, fontWeight: 800, fontSize: size, color: c.amber, whiteSpace: "nowrap", display: "inline-block" });

/* ------------------------------------------------------------ shared props */
/** NFC waves: arcs that ripple out from (x, y) to the left. */
const Waves: React.FC<{ f: number; x: number; y: number; col?: string; n?: number; r0?: number; step?: number; on?: number }> = ({ f, x, y, col = c.accent, n = 3, r0 = 40, step = 42, on = 1 }) => (
  <svg width={r0 + step * n + 20} height={(r0 + step * n) * 2} style={{ position: "absolute", left: x - (r0 + step * n + 20), top: y - (r0 + step * n), overflow: "visible", opacity: on }}>
    {Array.from({ length: n }).map((_, k) => {
      const ph = ((f / 24 + k / n) % 1);
      const r = r0 + step * n * ph;
      const R = r0 + step * n + 20;
      const a = 0.9 * (1 - ph);
      return <path key={k} d={`M ${R - r * 0.5} ${(r0 + step * n) - r * 0.866} A ${r} ${r} 0 0 0 ${R - r * 0.5} ${(r0 + step * n) + r * 0.866}`} transform={`translate(${-r * 0.5} 0)`} stroke={col} strokeWidth={5} fill="none" strokeLinecap="round" opacity={a} />;
    })}
  </svg>
);

/** Payment reader with a small screen. */
export const Reader: React.FC<{ screen?: string; screenCol?: string; label?: string; w?: number; glow?: number; p?: number }> = ({ screen = AMOUNT, screenCol = c.text, label = "READER", w = 220, glow = 0, p = 1 }) => {
  const h = w * 1.35;
  return (
    <div style={{ width: w, height: h, borderRadius: 26, border: `4px solid ${c.alt}`, background: "rgba(0,0,0,0.6)", boxShadow: `0 0 ${16 + 30 * glow}px ${alpha(c.alt, 0.3 + 0.4 * glow)}`, display: "flex", flexDirection: "column", alignItems: "center", padding: 16, boxSizing: "border-box", gap: 12, opacity: m1(p), transform: `scale(${lerp(0.85, 1, m1(p))})` }}>
      <div style={{ width: "100%", height: h * 0.36, borderRadius: 12, background: alpha(c.alt, 0.12), border: `2px solid ${alpha(c.alt, 0.5)}`, display: "flex", alignItems: "center", justifyContent: "center" }}>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: w * 0.15, color: screenCol, whiteSpace: "nowrap" }}>{screen}</span>
      </div>
      <Svg d={I.wave} col={c.alt} size={w * 0.3} sw={2} />
      <Mono size={20} color={c.muted} weight={700} spacing={2}>{label}</Mono>
    </div>
  );
};

/** Phone with a wallet card on screen. */
export const Phone: React.FC<{ w?: number; label?: string; p?: number; col?: string }> = ({ w = 170, label = "WALLET", p = 1, col = c.accent }) => (
  <div style={{ width: w, height: w * 1.8, borderRadius: 28, border: `4px solid ${col}`, background: "rgba(0,0,0,0.6)", boxShadow: `0 0 22px ${alpha(col, 0.35)}`, display: "flex", flexDirection: "column", alignItems: "center", paddingTop: 18, boxSizing: "border-box", gap: 14, opacity: m1(p) }}>
    <div style={{ width: 50, height: 7, borderRadius: 4, background: ink(0.25) }} />
    <div style={{ width: w * 0.78, height: w * 0.5, borderRadius: 12, background: `linear-gradient(135deg, ${col}, ${alpha(col, 0.45)})`, display: "flex", alignItems: "flex-end", padding: 8, boxSizing: "border-box" }}>
      <div style={{ width: 28, height: 20, borderRadius: 4, background: "rgba(0,0,0,0.35)" }} />
    </div>
    <Mono size={18} color={c.muted} weight={700} spacing={2}>{label}</Mono>
  </div>
);

const Num: React.FC<{ t: string; col?: string; size?: number; p?: number; strike?: boolean }> = ({ t, col = c.accent, size = 40, p = 1, strike }) => (
  <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: size, color: c.text, border: `3px solid ${col}`, background: alpha(col, 0.14), borderRadius: 14, padding: "8px 18px", whiteSpace: "nowrap", display: "inline-block", opacity: m1(p), transform: `scale(${lerp(0.85, 1, m1(p))})`, textDecoration: strike ? "line-through" : "none", textDecorationColor: c.red }}>{t}</span>
);

/* -------------------------------------------------------------- hook */
export const HookBoard: React.FC<{ f: number; still?: boolean }> = ({ f, still }) => {
  const cyc = still ? 0.5 : (f % 60) / 60;
  const near = still ? 1 : Math.min(1, Math.max(0, Math.sin(cyc * Math.PI) * 1.5));
  const px = lerp(90, 330, near);
  const paid = near > 0.95;
  const pulse = still ? 1 : 0.5 + 0.5 * Math.sin(f / 5);
  return (
    <>
      <div style={{ position: "absolute", left: px, top: 80 }}><Phone w={190} /></div>
      <Waves f={still ? 10 : f} x={640} y={250} col={c.alt} />
      <div style={{ position: "absolute", right: 60, top: 80 }}><Reader w={250} screen={paid ? "PAID ✓" : AMOUNT} screenCol={paid ? c.accent : c.text} glow={paid ? 1 : 0.2} /></div>
      <div style={{ position: "absolute", left: 520, width: 150, top: 440, display: "flex", flexDirection: "column", alignItems: "center", gap: 8 }}>
        <div style={{ width: "100%", height: 0, borderTop: `5px solid ${c.amber}` }} />
        <span style={amberPlate(34)}>4 cm</span>
      </div>
      <div style={{ position: "absolute", left: 40, top: 440 }}>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 30, color: c.bg, background: c.accent, borderRadius: 12, padding: "8px 16px", boxShadow: `0 0 ${10 + 20 * pulse}px ${alpha(c.accent, 0.6)}`, whiteSpace: "nowrap" }}>ONE TAP · PAID</span>
      </div>
    </>
  );
};

/** Frame-0 real-life scenario line (replaces the old grey single word). */
export const Scenario: React.FC<{ f: number; top?: number }> = ({ f, top = 236 }) => (
  <div style={{ position: "absolute", left: 60, right: 60, top, display: "flex", alignItems: "center", gap: 16 }}>
    <div style={{ transform: `rotate(${Math.sin(f / 6) * 6}deg)` }}><Svg d={I.coffee} col={c.accent} size={52} sw={2} /></div>
    <span style={{ fontFamily: brand.font.sans, fontWeight: 700, fontSize: 40, color: c.text, letterSpacing: -0.5, whiteSpace: "nowrap" }}>You just paid for coffee with <span style={{ color: c.accent }}>one tap</span></span>
  </div>
);

export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const tN = wf("hook", "4centimeters");
  const land = f < tN ? 0 : Math.max(0, 1 - Math.abs(f - tN - 6) / 16);
  const bump = 0.06 * Math.max(0, 1 - Math.abs(f - tN - 3) / 10);
  const sweep = ((f + 12) % 75) / 75;
  return (
    <PushIn from={1.06} to={1} start={-12} dur={66}>
      <Scenario f={f} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 316 }}>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 84, letterSpacing: -2, color: c.text, lineHeight: 1 }}>
          How tap to pay<br /><span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 98, letterSpacing: -1 }}>works</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 520, height: 190, ...card(0.55), display: "flex", alignItems: "center", gap: 26, padding: "0 30px", boxSizing: "border-box", overflow: "hidden" }}>
        <div style={{ position: "absolute", top: 0, bottom: 0, width: 160, left: lerp(-200, 1000, sweep), background: `linear-gradient(90deg, transparent, ${alpha(c.accent, 0.12)}, transparent)`, transform: "skewX(-18deg)" }} />
        <div>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, letterSpacing: 3, color: c.muted, whiteSpace: "nowrap" }}>PAYS FROM</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 100, letterSpacing: -4, color: c.accent, lineHeight: 1, transform: `scale(${1 + bump})`, transformOrigin: "left center", whiteSpace: "nowrap" }}>4 cm</div>
        </div>
        <div style={{ marginLeft: "auto", textAlign: "right" }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, letterSpacing: 3, color: c.muted, whiteSpace: "nowrap" }}>SHOP NEVER SEES</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: c.text, letterSpacing: -1, lineHeight: 1.05, whiteSpace: "nowrap" }}>your card number</div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 520, height: 190, borderRadius: 26, pointerEvents: "none", border: `3px solid ${alpha(c.accent, 0.9 * land)}`, boxShadow: `0 0 ${50 * land}px ${alpha(c.accent, 0.55 * land)}` }} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 740, height: 520, ...card(0.25), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 30, right: 30, top: 22, zIndex: 2 }}>
          <Mono size={24} color={c.muted} weight={700} spacing={3}>PHONE WALLET · CARD READER</Mono>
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
  const tHold = t("problem", "hold");
  const tBeep = t("problem", "beep");
  const tStr = t("problem", "stranger");
  const tCard = t("problem", "card");
  const tCopy = t("problem", "copied");
  const tSafe = t("problem", "safe");
  const tBuild = t("question", "build");
  const h1 = Math.min(prog(f, -1, 6), 1 - prog(f, qS - 6, 5));
  const h2 = prog(f, qS - 1, 6);
  const out = 1 - prog(f, qS - 6, 8);
  const near = m1((f - tHold) / 18);
  const cards = ["01", "02", "03", "04"];
  const status = f >= tSafe ? "" : f >= tCopy ? "copy risk" : f >= tCard ? "what if it saw this?" : f >= tStr ? "stranger's reader" : f >= tBeep ? "paid ✓" : "phone near reader";
  return (
    <>
      <Headline kicker="THE PROBLEM" title="A stranger's" accent="reader" p={h1} />
      <Headline kicker="THE PUZZLE" title="Pay without" accent="sharing it?" p={h2} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 800, ...card(0.2), overflow: "hidden", padding: "24px 30px", boxSizing: "border-box", opacity: Math.max(out, 0) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", height: 50 }}>
          <Mono size={24} color={c.muted} weight={700} spacing={3}>AT THE SHOP · ONE TAP</Mono>
          {f >= tSafe ? <span style={{ ...amberPlate(24), opacity: P(f, tSafe) }}>SAFE?</span> : f >= tCopy ? <RedTag text="COPY RISK" p={P(f, tCopy)} size={22} /> : <Chip text={status} p={1} size={22} />}
        </div>
        <div style={{ position: "absolute", left: lerp(30, 190, near), top: 100 }}><Phone w={230} /></div>
        <Waves f={f} x={600} y={300} col={c.alt} on={P(f, tHold + 6)} />
        <div style={{ position: "absolute", right: 30, top: 90 }}>
          <Reader w={290} screen={f >= tBeep ? "PAID ✓" : AMOUNT} screenCol={f >= tBeep ? c.accent : c.text} glow={f >= tBeep && f < tBeep + 20 ? 1 : 0.2} label={f >= tStr ? "NOT YOURS" : "READER"} />
        </div>
        {f >= tStr ? <div style={{ position: "absolute", right: 40, top: 500, opacity: P(f, tStr) }}><span style={amberPlate(22)}>STRANGER'S MACHINE</span></div> : null}
        <div style={{ position: "absolute", left: 30, right: 30, top: 570, height: 200, ...card(0.1, f >= tCopy ? c.red : c.accent), opacity: Math.max(0.6, P(f, tHold + 10)), padding: "18px 24px", boxSizing: "border-box" }}>
          <Mono size={20} color={c.muted} weight={700} spacing={2}>{f >= tCard ? "IF IT GOT YOUR REAL CARD NUMBER" : "YOUR CARD NUMBER"}</Mono>
          <div style={{ display: "flex", alignItems: "center", gap: 20, marginTop: 22 }}>
            <Num t={f >= tCard ? REAL : "•••• •••• •••• ••••"} size={36} col={f >= tCopy ? c.red : f >= tCard ? c.amber : ink(0.3)} />
            {f >= tCopy ? <div style={{ opacity: P(f, tCopy), transform: `translateX(${m1((f - tCopy) / 12) * 20}px)` }}><Num t="COPY" size={30} col={c.red} /></div> : null}
          </div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 560, display: "grid", gridTemplateColumns: "1fr 1fr", gap: 20, opacity: h2 }}>
        {cards.map((n, k) => {
          const p = P(f, qS + 8 + k * 6);
          return (
            <div key={n} style={{ height: 240, ...card(0.25 * p), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 12, opacity: p, transform: `translateY(${(1 - p) * 20}px) scale(${1 + 0.02 * Math.sin(f / 7 + k)})` }}>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 70, color: c.accent }}>{n}</span>
              <Svg d={[I.wave, I.card, I.key, I.bank][k]} col={c.text} size={60} />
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
    { at: w("step1", "reader") - 6, x: 540, y: ROW.s1 + 14, zoom: 1.01 },
    { at: w("step1", "battery") - 6, x: 546, y: ROW.s1 + 24, zoom: 1.02 },
    { at: cam("step2", "step"), x: 540, y: ROW.s2 },
    { at: w("step2", "token") - 6, x: 534, y: ROW.s2 + 10, zoom: 1.01 },
    { at: w("step2", "bank") - 6, x: 540, y: ROW.s2, zoom: 1.0 },
    { at: cam("twist", "but"), x: 540, y: ROW.tw },
    { at: w("twist", "pay") - 6, x: 540, y: ROW.tw - 10, zoom: 1.01 },
    { at: cam("step3", "step"), x: 540, y: ROW.s3 },
    { at: w("step3", "amount") - 6, x: 546, y: ROW.s3 - 10, zoom: 1.01 },
    { at: w("step3", "payment") - 6, x: 540, y: ROW.s3 + 10, zoom: 1.0 },
    { at: cam("step4", "step"), x: 540, y: ROW.s4 },
    { at: w("step4", "swaps") - 8, x: 540, y: ROW.s4 - 8, zoom: 1.01 },
    { at: w("step4", "approved") - 10, x: 540, y: ROW.s4 + 14, zoom: 1.0 },
  ];
  const vis = (from: number, to: number) => Math.min(prog(f, from - 1, 6), 1 - prog(f, to - 5, 4));
  const H = [vis(-6, S("step2")), vis(S("step2"), S("twist")), vis(S("twist"), S("step3")), vis(S("step3"), S("step4")), prog(f, S("step4") - 1, 6)];
  const tUse = w("step3", "useless");
  return (
    <>
      <Headline kicker="01 · STEP 1" title="A tiny" accent="radio" p={H[0]} />
      <Headline kicker="02 · STEP 2" title="A stand-in" accent="number" p={H[1]} />
      <Headline kicker="THE CATCH" title="Token" accent="copied?" p={H[2]} />
      <Headline kicker="03 · STEP 3" title="A one-time" accent="code" p={H[3]} />
      <Headline kicker="04 · STEP 4" title="The bank" accent="says yes" p={H[4]} />
      <Camera keys={keys}>
        <Step1 f={f} w={w} />
        <Step2 f={f} w={w} />
        <Twist f={f} w={w} />
        <Step3 f={f} w={w} />
        <Step4 f={f} w={w} />
      </Camera>
      {f >= tUse - 4 && f < S("step4") - 4 ? <StampSlam text="USELESS" at={tUse - 2} top={1110} align="right" rotate={-8} /> : null}
    </>
  );
};

const Step1: React.FC<BP> = ({ f, w }) => {
  const tReader = w("step1", "reader");
  const tNfc = w("step1", "nfc");
  const t4 = w("step1", "4centimeters");
  const tBat = w("step1", "battery");
  const tPow = w("step1", "powers");
  const near = m1((f - tNfc) / 24);
  const chip = f >= tPow ? "field powers the card" : f >= tBat ? "card: no battery" : f >= t4 ? "within 4 cm" : f >= tNfc ? "NFC field" : "weak radio field";
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s1 - 445, width: 1080, height: 890 }}>
      <AnalogyCard paths={[I.whisper]} count={1} label="REAL-LIFE ANALOGY: A WHISPER" real="Two people *whisper* across a small table" tech="Phone and reader talk by weak radio: *NFC*" at={0} techAt={tNfc - 4} top={20} />
      <div style={{ position: "absolute", left: 60, top: 360, width: 960, height: 490, ...card(0.15 + 0.3 * P(f, tNfc)), overflow: "hidden", opacity: Math.max(0.5, P(f, tReader)) }}>
        <div style={{ position: "absolute", left: 24, top: 18 }}><Mono size={22} color={c.muted} weight={700} spacing={2}>NFC · NEAR-FIELD RADIO</Mono></div>
        <div style={{ position: "absolute", right: 24, top: 12 }}><Chip text={chip} p={1} solid={f >= t4} size={22} /></div>
        <div style={{ position: "absolute", left: lerp(40, 250, near), top: 90 }}><Phone w={150} /></div>
        <Waves f={f} x={640} y={240} col={c.alt} on={P(f, tReader)} />
        <div style={{ position: "absolute", right: 40, top: 80 }}><Reader w={210} glow={0.3 + 0.3 * Math.sin(f / 6)} /></div>
        {f >= t4 ? <div style={{ position: "absolute", left: 440, width: 200, top: 360, display: "flex", flexDirection: "column", alignItems: "center", gap: 8, opacity: P(f, t4) }}>
          <div style={{ width: "100%", height: 0, borderTop: `5px solid ${c.amber}` }} />
          <span style={amberPlate(36)}>4 cm</span>
        </div> : null}
        {f >= tBat ? <div style={{ position: "absolute", left: 30, top: 370, display: "flex", alignItems: "center", gap: 14, opacity: P(f, tBat) }}>
          <Svg d={I.card} col={f >= tPow ? c.accent : c.text} size={70} style={{ filter: f >= tPow ? `drop-shadow(0 0 ${10 + 8 * Math.sin(f / 4)}px ${c.accent})` : "none" }} />
          {f >= tPow ? <Svg d={I.bolt} col={c.accent} size={54} sw={2.2} /> : <Svg d={I.battery} col={c.muted} size={54} sw={2} />}
          <Mono size={20} color={c.text} weight={800} spacing={1}>{f >= tPow ? "POWERED" : "NO BATTERY"}</Mono>
        </div> : null}
      </div>
    </div>
  );
};

const Step2: React.FC<BP> = ({ f, w }) => {
  const tWal = w("step2", "wallet");
  const tNot = w("step2", "not");
  const tTok = w("step2", "token");
  const tShop = w("step2", "shop");
  const tBank = w("step2", "bank");
  const chip = f >= tBank ? "real number at bank" : f >= tShop ? "shop sees token" : f >= tTok ? "token sent" : "phone wallet";
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s2 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 820, ...card(0.25), padding: "24px 30px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>WHAT THE PHONE SENDS</Mono>
          <Chip text={chip} p={1} solid={f >= tTok} size={22} />
        </div>
        <div style={{ position: "absolute", left: 30, top: 100, opacity: P(f, tWal - 10) }}><Phone w={150} /></div>
        <div style={{ position: "absolute", left: 220, right: 30, top: 100, height: 260, ...card(0.1, c.amber), padding: "18px 22px", boxSizing: "border-box" }}>
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
            <Mono size={20} color={c.muted} weight={700} spacing={2}>REAL CARD NUMBER</Mono>
            {f >= tNot ? <RedTag text="✗ NOT SENT" p={P(f, tNot)} size={20} /> : null}
          </div>
          <div style={{ marginTop: 26 }}><Num t={REAL} size={40} col={c.amber} /></div>
          <div style={{ display: "flex", alignItems: "center", gap: 12, marginTop: 22, opacity: P(f, tBank) }}>
            <Svg d={I.lock} col={c.accent} size={40} />
            <Svg d={I.bank} col={c.accent} size={40} />
            <Mono size={22} color={c.text} weight={800} spacing={1}>STAYS WITH THE BANK</Mono>
          </div>
        </div>
        <div style={{ position: "absolute", left: 30, right: 30, top: 400, height: 380, ...card(0.1 + 0.35 * P(f, tTok)), padding: "18px 22px", boxSizing: "border-box", opacity: Math.max(0.35, P(f, tTok)) }}>
          <Mono size={20} color={c.muted} weight={700} spacing={2}>TOKEN · A STAND-IN NUMBER</Mono>
          <div style={{ display: "flex", alignItems: "center", gap: 18, marginTop: 30 }}>
            <Num t={TOKEN} size={44} col={c.accent} p={P(f, tTok)} />
            <Svg d={ARROW} col={c.accent} size={56} sw={2.6} style={{ opacity: P(f, tShop), transform: `translateX(${Math.sin(f / 6) * 5}px)` }} />
            <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 6, opacity: P(f, tShop) }}>
              <Svg d={I.store} col={c.alt} size={70} />
              <Mono size={20} color={c.text} weight={800} spacing={2}>SHOP</Mono>
            </div>
          </div>
          <div style={{ marginTop: 40, display: "flex", alignItems: "center", gap: 14, opacity: P(f, tShop) }}>
            <Svg d={I.eye} col={c.alt} size={44} />
            <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 38, color: c.text, whiteSpace: "nowrap" }}>The shop only sees <span style={{ color: c.accent }}>the token</span></span>
          </div>
        </div>
      </div>
    </div>
  );
};

const Twist: React.FC<BP> = ({ f, w }) => {
  const tBut = w("twist", "but");
  const tCopy = w("twist", "copies");
  const tPay = w("twist", "pay");
  const copied = m1((f - tCopy) / 14);
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.tw - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 820, ...card(0.1 + 0.3 * P(f, tCopy), f >= tCopy ? c.red : c.accent), padding: "24px 30px", boxSizing: "border-box", opacity: Math.max(0.6, P(f, tBut)) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", height: 50 }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>WHAT IF A THIEF COPIES IT?</Mono>
          {f >= tPay ? <span style={{ ...amberPlate(22), opacity: P(f, tPay) }}>PAY WITH IT?</span> : f >= tCopy ? <RedTag text="TOKEN COPIED" p={P(f, tCopy)} size={22} /> : null}
        </div>
        <div style={{ position: "absolute", left: 40, top: 150, display: "flex", flexDirection: "column", gap: 20 }}>
          <Mono size={20} color={c.muted} weight={700} spacing={2}>YOUR TOKEN</Mono>
          <Num t={TOKEN} size={44} col={c.accent} />
        </div>
        <div style={{ position: "absolute", left: 40, top: 330, opacity: P(f, tCopy), transform: `translate(${copied * 60}px, ${copied * 120}px)` }}>
          <Num t={TOKEN} size={44} col={c.red} />
        </div>
        <div style={{ position: "absolute", right: 60, top: 470, opacity: P(f, tCopy), transform: `translateY(${Math.sin(f / 5) * 5}px)` }}><Svg d={I.thief} col={c.red} size={150} /></div>
        {f >= tPay ? <div style={{ position: "absolute", left: 40, top: 640, display: "flex", alignItems: "center", gap: 16, opacity: P(f, tPay) }}>
          <Svg d={I.reader} col={c.amber} size={70} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: c.text, whiteSpace: "nowrap" }}>Tap it again <span style={{ color: c.amber }}>somewhere else?</span></span>
        </div> : null}
      </div>
    </div>
  );
};

const Step3: React.FC<BP> = ({ f, w }) => {
  const tKey = w("step3", "secret");
  const tAmt = w("step3", "amount");
  const tCtr = w("step3", "counter");
  const tRnd = w("step3", "random");
  const tCode = w("step3", "code", 1);
  const tPay = w("step3", "payment");
  const tCopy = w("step3", "copied");
  const chip = f >= tCopy ? "copy rejected" : f >= tPay ? "one payment only" : f >= tCode ? "code made" : f >= tKey ? "mixing" : "every tap";
  const ins: [string, string, string, number][] = [["AMOUNT", AMOUNT, I.money, tAmt], ["COUNTER", CTR, I.counter, tCtr], ["RANDOM", RAND, I.dice, tRnd]];
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s3 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 820, ...card(0.25), padding: "24px 30px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>NEW CODE ON EVERY TAP</Mono>
          {f >= tCopy ? <RedTag text="✗ COPY REJECTED" p={P(f, tCopy)} size={22} /> : <Chip text={chip} p={1} solid={f >= tCode} size={22} />}
        </div>
        <div style={{ display: "flex", gap: 18, marginTop: 34 }}>
          {ins.map(([l, v, d, at]) => (
            <div key={l} style={{ flex: 1, height: 170, ...card(0.2 * P(f, at)), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 8, opacity: Math.max(0.25, P(f, at)), transform: `translateY(${Math.sin(f / 8 + at) * 3}px)` }}>
              <Svg d={d} col={c.accent} size={46} />
              <Mono size={19} color={c.muted} weight={700} spacing={2}>{l}</Mono>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 32, color: c.text, whiteSpace: "nowrap" }}>{v}</span>
            </div>
          ))}
        </div>
        <div style={{ display: "flex", alignItems: "center", justifyContent: "center", gap: 20, marginTop: 26, opacity: Math.max(0.3, P(f, tKey)) }}>
          <Svg d={I.arrowDown} col={c.accent} size={50} sw={2.4} />
          <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 28, color: c.bg, background: c.accent, borderRadius: 12, padding: "10px 18px", whiteSpace: "nowrap", transform: `rotate(${f >= tKey && f < tCode ? Math.sin(f / 2) * 3 : 0}deg)`, display: "inline-block" }}>🔑 SECRET KEY MIXES</span>
          <Svg d={I.arrowDown} col={c.accent} size={50} sw={2.4} />
        </div>
        <div style={{ marginTop: 26, height: 200, ...card(0.1 + 0.4 * P(f, tCode)), padding: "18px 24px", boxSizing: "border-box", opacity: Math.max(0.3, P(f, tCode)) }}>
          <Mono size={20} color={c.muted} weight={700} spacing={2}>ONE-TIME CODE (CRYPTOGRAM)</Mono>
          <div style={{ display: "flex", alignItems: "center", gap: 20, marginTop: 22 }}>
            <Num t={CRYPTO} size={46} col={c.accent} p={P(f, tCode)} />
            {f >= tPay ? <Chip text={`TAP ${CTR} ONLY`} p={P(f, tPay)} size={24} /> : null}
          </div>
        </div>
      </div>
    </div>
  );
};

const Step4: React.FC<BP> = ({ f, w }) => {
  const tBank = w("step4", "bank");
  const tSend = w("step4", "sends");
  const tNet = w("step4", "network");
  const tSwap = w("step4", "swaps");
  const tChk = w("step4", "checks");
  const tOk = w("step4", "approved");
  const tSec = w("step4", "second");
  const nodes: [string, string, number][] = [["READER", I.reader, tSend], ["CARD NETWORK", I.network, tNet], ["YOUR BANK", I.bank, tChk]];
  const lit = f >= tChk ? 2 : f >= tNet ? 1 : f >= tSend ? 0 : -1;
  const dotX = f < tSend ? 0 : f < tNet ? m1((f - tSend) / (tNet - tSend)) * 0.5 : f < tChk ? 0.5 + m1((f - tSwap) / 20) * 0.5 : f < tOk ? 1 : 1 - m1((f - tOk) / 24);
  const chip = f >= tSec ? "1–2 seconds" : f >= tOk ? "approved" : f >= tChk ? "bank checks code" : f >= tSwap ? "token → real card" : f >= tNet ? "at card network" : f >= tSend ? "token + code" : "reader → bank";
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s4 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 400, ...card(0.25), padding: "24px 30px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>THE TRIP · IN SECONDS</Mono>
          <Chip text={chip} p={P(f, tBank)} solid={f >= tOk} size={22} />
        </div>
        <div style={{ position: "relative", height: 300, marginTop: 10 }}>
          <div style={{ position: "absolute", left: 120, right: 120, top: 80, height: 0, borderTop: `4px dashed ${ink(0.3)}` }} />
          {nodes.map(([l, d, at], k) => (
            <div key={l} style={{ position: "absolute", left: 20 + k * 300, top: 0, width: 200, display: "flex", flexDirection: "column", alignItems: "center", gap: 10, opacity: Math.max(0.35, P(f, at)) }}>
              <div style={{ width: 150, height: 150, borderRadius: 75, background: brand.t.code, border: `3px solid ${k === lit ? c.accent : ink(0.3)}`, display: "flex", alignItems: "center", justifyContent: "center", boxShadow: k === lit ? `0 0 30px ${alpha(c.accent, 0.5)}` : "none" }}>
                <Svg d={d} col={k === lit ? c.accent : c.text} size={80} />
              </div>
              <Mono size={22} color={c.text} weight={800} spacing={2}>{l}</Mono>
            </div>
          ))}
          {f >= tSend ? <div style={{ position: "absolute", left: lerp(100, 680, dotX), top: 62, width: 36, height: 36, borderRadius: 18, background: f >= tOk ? c.accent : c.amber, boxShadow: `0 0 18px ${f >= tOk ? c.accent : c.amber}` }} /> : null}
          <div style={{ position: "absolute", left: 0, right: 0, top: 230, display: "flex", justifyContent: "center", opacity: P(f, tSend) }}>
            {f >= tSwap ? <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 28, color: c.text, whiteSpace: "nowrap", opacity: P(f, tSwap) }}>4895…8821 <span style={{ color: c.accent }}>→</span> 4000…9010</span>
              : <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 28, color: c.text, whiteSpace: "nowrap" }}>TOKEN 4895…8821 + CODE 9C4E…</span>}
          </div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 460, width: 960, height: 380, ...card(0.1 + 0.45 * P(f, tOk)), padding: "24px 30px", boxSizing: "border-box", opacity: Math.max(0.6, P(f, tChk)) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>YOUR BANK DECIDES</Mono>
          {f >= tChk ? <Chip text="code ✓ valid" p={P(f, tChk)} size={22} /> : null}
        </div>
        {f < tOk ? <div style={{ display: "flex", justifyContent: "center", alignItems: "center", gap: 18, marginTop: 70 }}>
          <Svg d={I.bank} col={c.muted} size={80} style={{ transform: `translateY(${Math.sin(f / 6) * 4}px)` }} />
          <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 44, color: c.muted, whiteSpace: "nowrap" }}>{f >= tChk ? "CHECKING" : "WAITING"}{".".repeat(1 + (Math.floor(f / 8) % 3))}</span>
        </div> : null}
        <div style={{ display: f >= tOk ? "flex" : "none", justifyContent: "center", alignItems: "center", gap: 24, marginTop: 50, opacity: P(f, tOk) }}>
          <Svg d={I.check} col={c.accent} size={90} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 96, color: c.accent, letterSpacing: -3, whiteSpace: "nowrap", transform: `scale(${1 + 0.03 * Math.sin(f / 7)})` }}>APPROVED</span>
        </div>
        {f >= tSec ? <div style={{ display: "flex", justifyContent: "center", marginTop: 24, opacity: P(f, tSec) }}><Mono size={26} color={c.text} weight={800} spacing={2}>ALL IN 1–2 SECONDS</Mono></div> : null}
      </div>
    </div>
  );
};

/* -------------------------------------------------------------- save */
export const Save: React.FC = () => {
  const s0 = sceneOf("save").startFrame - 16;
  const f = useCurrentFrame();
  const at = wf("save", "save") - s0 - 8;
  const steps = ["01 TINY RADIO", "02 A TOKEN", "03 ONE-TIME CODE", "04 BANK SAYS YES"];
  return (
    <>
      <SaveForInterview at={at} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1010, display: "grid", gridTemplateColumns: "1fr 1fr", gap: 18 }}>
        {steps.map((t, k) => {
          const p = P(f, Math.min(at + 4 + k * 4, 6 + k * 3));
          return (
            <div key={t} style={{ height: 100, ...card(0.25 * p), display: "flex", alignItems: "center", gap: 14, padding: "0 20px", boxSizing: "border-box", opacity: p, transform: `translateY(${(1 - p) * 18}px) scale(${1 + 0.02 * Math.sin(f / 6 + k)})` }}>
              <Svg d={[I.wave, I.card, I.key, I.bank][k]} col={c.accent} size={40} />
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
  const marks: [string, number][] = [["radio", 0], ["token", 0], ["onetime", 0], ["bank", 0]];
  return (
    <>
      <InterviewSayThis
        items={[
          { title: "1. Tiny radio (NFC)", sub: "works within about 4 cm", at: 2 },
          { title: "2. A token", sub: "a stand-in for your card number", at: 6 },
          { title: "3. One-time code", sub: "new code on every tap", at: 10 },
          { title: "4. Bank says yes", sub: "checks the code, approves", at: 14 },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1030, height: 190, ...card(0.1 + m1(ok) * 0.5), padding: "20px 28px", boxSizing: "border-box", opacity: m1(bar), transform: `scale(${lerp(0.94, 1, m1(bar))})`, display: "flex", alignItems: "center", gap: 20 }}>
        <div style={{ transform: `scale(${1 + 0.12 * pulse})`, filter: `drop-shadow(0 0 ${8 + 18 * pulse}px ${c.accent})` }}><Svg d={I.wave} col={c.accent} size={80} sw={2} /></div>
        <div style={{ display: "flex", alignItems: "center", gap: 12, opacity: lerp(0.45, 1, m1(ok)) }}>
          <Svg d={I.check} col={c.accent} size={40} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 34, color: c.text, lineHeight: 1.12, whiteSpace: "nowrap" }}>Four steps,<br /><span style={{ color: c.accent }}>that's tap to pay</span></span>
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
  const tThief = wf("edge", "thief") - s0, tCharge = wf("edge", "charge") - s0, tC = wf("edge", "comment") - s0;
  const vis = pop(f, 10, 200, 13);
  const thief = f >= tThief;
  const near = m1((f - tThief) / 30);
  return (
    <>
      <CliffhangerCard question="A thief stands *close* to you with a reader. Can they charge your card?" at={0} promptAt={tC - 2} prompt="Comment your answer" />
      <div style={{ position: "absolute", left: 60, right: 60, top: lerp(760, 900, m1(pop(f, tC - 2, 200, 13))), height: 230, ...card(0.1 + 0.35 * (thief ? 1 : 0), thief ? c.red : c.accent), overflow: "hidden", opacity: Math.max(0.35, m1(vis)), padding: "22px 28px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={20} color={c.muted} weight={700} spacing={2}>IN A CROWD · CARD IN YOUR POCKET</Mono>
          {f >= tCharge ? <RedTag text="CHARGE IT?" p={P(f, tCharge)} size={20} /> : null}
        </div>
        <div style={{ display: "flex", gap: 24, marginTop: 30, alignItems: "center" }}>
          <Svg d={I.card} col={c.accent} size={80} />
          <Waves f={f} x={330} y={120} col={c.red} n={2} r0={20} step={30} on={thief ? 1 : 0} />
          <div style={{ marginLeft: "auto", opacity: P(f, tThief), transform: `translateX(${(1 - near) * 120}px) translateY(${Math.sin(f / 5) * 4}px)`, display: "flex", alignItems: "center", gap: 10 }}>
            <Svg d={I.reader} col={c.red} size={70} />
            <Svg d={I.thief} col={c.red} size={90} />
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
      <CtaScene kicker="YOUR TURN" line1="Guess how many" accent="taps this month?" typedText="my guess: 20 taps" tComment={tC} tFollow={tF} />
    </>
  );
};
