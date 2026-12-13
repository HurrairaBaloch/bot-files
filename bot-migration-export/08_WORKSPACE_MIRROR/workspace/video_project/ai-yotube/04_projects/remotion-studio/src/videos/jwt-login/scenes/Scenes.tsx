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
const P = (f: number, at: number) => m1(pop(f, at - 2, 200, 13));

/** Server / user tile (icon + name + optional status line). Red / amber status sits on a dark plate. */
const Tile: React.FC<{ d: string; name: string; col?: string; on?: number; status?: string; statusCol?: string; w?: number; h?: number; dim?: number }> = ({
  d, name, col = c.accent, on = 0, status, statusCol, w = 190, h = 170, dim = 1,
}) => (
  <div style={{
    width: w, height: h, borderRadius: 22, boxSizing: "border-box", display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 6,
    border: `3px solid ${on > 0.5 ? col : alpha(col, 0.45)}`, background: on > 0.5 ? (col === c.accent ? alpha(col, 0.16) : "rgba(0,0,0,0.78)") : brand.t.cardTop,
    boxShadow: on > 0 ? `0 0 ${10 + 24 * on}px ${alpha(col, 0.2 + 0.35 * on)}` : undefined, opacity: dim, transform: `scale(${1 + 0.04 * on})`,
  }}>
    <Svg d={d} col={col} size={Math.round(h * 0.3)} />
    <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 24, color: c.text, whiteSpace: "nowrap" }}>{name}</span>
    {status ? (
      <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 18, letterSpacing: 1, color: statusCol ?? c.muted, background: statusCol && statusCol !== c.accent ? "rgba(0,0,0,0.78)" : undefined, borderRadius: 8, padding: statusCol && statusCol !== c.accent ? "2px 8px" : 0, whiteSpace: "nowrap" }}>{status}</span>
    ) : null}
  </div>
);

const Dot: React.FC<{ x1: number; y1: number; x2: number; y2: number; t: number; col?: string; r?: number }> = ({ x1, y1, x2, y2, t, col = c.accent, r = 10 }) =>
  t <= 0 || t >= 1 ? null : (
    <div style={{ position: "absolute", left: lerp(x1, x2, t) - r, top: lerp(y1, y2, t) - r, width: r * 2, height: r * 2, borderRadius: r, background: col, boxShadow: `0 0 14px ${alpha(col, 0.8)}` }} />
  );

const SEG = { h: "#5EE7FF", p: c.accent, s: "#FFC857" };
/** The token string: header . payload . signature, each part its own colour. */
export const TokenBar: React.FC<{ lit?: [number, number, number]; size?: number; bad?: boolean; payloadText?: string; sigText?: string }> = ({ lit = [1, 1, 1], size = 30, bad, payloadText = "eyJzdWIiOiJ1c2VyXzQyIn0", sigText = "9f3a…c1" }) => {
  const seg = (txt: string, col: string, l: number) => (
    <span style={{ color: col, opacity: lerp(0.3, 1, l), textShadow: l > 0.5 ? `0 0 14px ${alpha(col, 0.6)}` : undefined }}>{txt}</span>
  );
  return (
    <div style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: size, whiteSpace: "nowrap", letterSpacing: 0.5 }}>
      {seg("eyJhbGciOiJIUzI1NiJ9", SEG.h, lit[0])}
      <span style={{ color: c.text }}>.</span>
      {seg(payloadText, bad ? c.red : SEG.p, lit[1])}
      <span style={{ color: c.text }}>.</span>
      {seg(sigText, SEG.s, lit[2])}
    </div>
  );
};

/* -------------------------------------------------------------- hook */
export const HookBoard: React.FC<{ f: number; tFake: number; still?: boolean }> = ({ f, tFake, still }) => {
  const scan = still ? 0.6 : ((f + 30) % 60) / 60;
  const fakeOn = still ? 1 : f >= tFake ? 1 : 0;
  const fakeT = still ? 1 : m1(prog(f, tFake - 10, 10));
  return (
    <>
      <div style={{ position: "absolute", left: 30, right: 30, top: 80, height: 110, borderRadius: 16, background: "rgba(0,0,0,0.5)", border: `2px solid ${ink(0.12)}`, overflow: "hidden", display: "flex", alignItems: "center", padding: "0 20px", boxSizing: "border-box" }}>
        <TokenBar size={25} />
        <div style={{ position: "absolute", top: 0, bottom: 0, width: 6, left: `${scan * 100}%`, background: c.accent, boxShadow: `0 0 18px ${c.accent}`, opacity: 0.8 }} />
      </div>
      <div style={{ position: "absolute", left: 30, right: 30, top: 220, display: "flex", alignItems: "center", gap: 20 }}>
        <Tile d={I.user} name="REAL TOKEN" w={250} h={150} on={1} />
        <div style={{ flex: 1, height: 4, background: alpha(c.accent, 0.6), position: "relative" }}>
          <Dot x1={0} y1={2} x2={300} y2={2} t={still ? 0.5 : 0.02 + 0.96 * ((f % 30) / 30)} />
        </div>
        <Tile d={I.server} name="SERVER" w={190} h={150} on={1} status="SEAL MATCHES" statusCol={c.accent} />
      </div>
      <div style={{ position: "absolute", left: 30, right: 30, top: 400, display: "flex", alignItems: "center", gap: 20, opacity: lerp(0.45, 1, fakeT) }}>
        <Tile d={I.x} name="FAKE TOKEN" w={250} h={150} col={c.red} on={fakeOn} />
        <div style={{ flex: 1, height: 4, background: alpha(c.red, 0.5), position: "relative", display: "flex", justifyContent: "center" }}>
          <div style={{ position: "absolute", top: -26 }}><RedTag text="REJECTED" p={fakeOn} size={26} /></div>
        </div>
        <Tile d={I.shield} name="SERVER" w={190} h={150} on={1} status={fakeOn ? "SEAL WRONG" : "CHECKING"} statusCol={fakeOn ? c.red : c.muted} />
      </div>
    </>
  );
};

export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const tN = wf("hook", "256bit");
  const tFake = wf("hook", "fake");
  const land = f < tN ? 0 : Math.max(0, 1 - Math.abs(f - tN - 6) / 16);
  const bump = 0.06 * Math.max(0, 1 - Math.abs(f - tN - 3) / 10);
  const sweep = ((f + 12) % 75) / 75;
  return (
    <PushIn from={1.06} to={1} start={-12} dur={66}>
      <div style={{ position: "absolute", left: 60, right: 60, top: 252 }}>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 84, letterSpacing: -2, color: c.text, lineHeight: 1 }}>
          How JWT login <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 98, letterSpacing: -1 }}>works</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 390, height: 200, ...card(0.55), display: "flex", alignItems: "center", gap: 28, padding: "0 34px", boxSizing: "border-box", overflow: "hidden" }}>
        <div style={{ position: "absolute", top: 0, bottom: 0, width: 160, left: lerp(-200, 1000, sweep), background: `linear-gradient(90deg, transparent, ${alpha(c.accent, 0.12)}, transparent)`, transform: "skewX(-18deg)" }} />
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 124, letterSpacing: -5, color: c.accent, lineHeight: 1, transform: `scale(${1 + bump})`, transformOrigin: "left center", whiteSpace: "nowrap" }}>256-bit</div>
        <div>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, letterSpacing: 3, color: c.muted, whiteSpace: "nowrap" }}>SEAL THAT STOPS</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 60, color: c.text, letterSpacing: -2, lineHeight: 1.05, whiteSpace: "nowrap" }}>fake logins</div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 390, height: 200, borderRadius: 26, pointerEvents: "none", border: `3px solid ${alpha(c.accent, 0.9 * land)}`, boxShadow: `0 0 ${50 * land}px ${alpha(c.accent, 0.55 * land)}` }} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 630, height: 610, ...card(0.25), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 30, right: 30, top: 22, display: "flex", justifyContent: "space-between", alignItems: "center", zIndex: 2 }}>
          <Mono size={24} color={c.muted} weight={700} spacing={3}>YOUR LOGIN TOKEN</Mono>
          <Chip text="HS256 SEAL" p={1} solid size={24} />
        </div>
        <HookBoard f={f} tFake={tFake} />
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
  const tSite = t("problem", "website");
  const t50 = t("problem", "50pages");
  const tPw = t("problem", "password");
  const t50x = t("problem", "50times");
  const tNo = t("problem", "no");
  const tDb = t("problem", "database");
  const tClick = t("problem", "click");
  const tMil = t("problem", "millions");
  const tSlow = t("problem", "slow");
  const tTrust = t("question", "trust");
  const tBuild = t("question", "build");
  const h1 = Math.min(prog(f, 0, 8), 1 - prog(f, qS - 5, 4));
  const h2 = prog(f, qS - 1, 6);
  // pages counter: starts on its first real value (1 page) when "50 pages" is said, reaches 50 in ~1 s.
  const pages = f < t50 ? 0 : Math.min(50, 1 + Math.floor((f - t50) * 1.7));
  const clickT = f >= tClick - 4 ? ((f - (tClick - 4)) % 24) / 24 : -1;
  const slow = f >= tSlow;
  return (
    <>
      <Headline kicker="THE PROBLEM" title="Log in once," accent="click a lot" p={h1} />
      <Headline kicker="THE PUZZLE" title="Trust you" accent="every click?" p={h2} />
      <Camera keys={[{ at: 0, x: 540, y: 445 }, { at: tPw - 8, x: 540, y: 455, zoom: 1.015 }, { at: tDb - 6, x: 540, y: 450, zoom: 1.0 }, { at: qS - 8, x: 540, y: 1345 }]}>
        <div style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 890 }}>
          <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 820, ...card(0.2, slow ? c.red : c.accent), overflow: "hidden", padding: "24px 30px", boxSizing: "border-box" }}>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
              <Mono size={24} color={c.muted} weight={700} spacing={3}>ONE WEBSITE · MANY CLICKS</Mono>
              <Chip text={pages > 0 ? `${pages} ${pages === 1 ? "page" : "pages"} opened` : "logged in"} p={Math.max(0.5, P(f, tSite))} solid={pages > 0} size={24} />
            </div>
            <div style={{ position: "absolute", left: 30, right: 30, top: 90, height: 200 }}>
              <div style={{ position: "absolute", left: 0, top: 20 }}><Tile d={I.browser} name="YOU" w={190} h={160} on={1} /></div>
              <div style={{ position: "absolute", left: 360, top: 20 }}><Tile d={I.server} name="SERVER" w={190} h={160} on={f >= tPw ? 1 : 0} /></div>
              <div style={{ position: "absolute", right: 0, top: 20 }}><Tile d={I.db} name="DATABASE" w={190} h={160} col={slow ? c.red : c.accent} on={f >= tDb ? 1 : 0} status={slow ? "SLOW" : f >= tDb ? "LOOKUP" : undefined} statusCol={slow ? c.red : c.accent} /></div>
              <div style={{ position: "absolute", left: 200, width: 150, top: 98, height: 4, background: `repeating-linear-gradient(90deg, ${alpha(c.accent, 0.6)} 0 14px, transparent 14px 26px)`, backgroundPositionX: -f * 2 }} />
              <div style={{ position: "absolute", left: 560, width: 150, top: 98, height: 4, background: `repeating-linear-gradient(90deg, ${alpha(f >= tDb ? c.accent : c.muted, 0.6)} 0 14px, transparent 14px 26px)`, backgroundPositionX: -f * 2, opacity: f >= tDb ? 1 : 0.3 }} />
              <Dot x1={200} y1={100} x2={350} y2={100} t={0.02 + 0.96 * ((f % 20) / 20)} />
              {clickT >= 0 ? <Dot x1={560} y1={100} x2={710} y2={100} t={0.02 + 0.96 * clickT} col={slow ? c.red : c.accent} /> : null}
            </div>
            {/* password ask row */}
            <div style={{ position: "absolute", left: 30, right: 30, top: 320, height: 150, borderRadius: 18, display: "flex", alignItems: "center", gap: 22, padding: "0 26px", boxSizing: "border-box",
              background: "rgba(0,0,0,0.6)", border: `2px solid ${f >= tNo ? c.red : ink(0.16)}`, opacity: Math.max(0.4, P(f, tPw)) }}>
              <Svg d={I.lock} col={f >= tNo ? c.red : c.accent} size={60} />
              <div>
                <Mono size={20} color={c.muted} weight={700} spacing={2}>ASK FOR YOUR PASSWORD</Mono>
                <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 60, color: f >= tNo ? c.red : c.text, letterSpacing: -2, lineHeight: 1.05, whiteSpace: "nowrap", opacity: f >= t50x - 2 ? 1 : 0 }}>50 times?</div>
              </div>
              <div style={{ marginLeft: "auto" }}><RedTag text="NO" p={P(f, tNo)} size={34} /></div>
            </div>
            {/* database row */}
            <div style={{ position: "absolute", left: 30, right: 30, top: 500, height: 150, borderRadius: 18, display: "flex", alignItems: "center", gap: 22, padding: "0 26px", boxSizing: "border-box",
              background: "rgba(0,0,0,0.6)", border: `2px solid ${slow ? c.red : ink(0.16)}`, opacity: Math.max(0.4, P(f, tDb)) }}>
              <Svg d={I.db} col={slow ? c.red : c.accent} size={60} />
              <div>
                <Mono size={20} color={c.muted} weight={700} spacing={2}>LOOK YOU UP ON EVERY CLICK</Mono>
                <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 52, color: slow ? c.red : c.text, letterSpacing: -2, lineHeight: 1.05, whiteSpace: "nowrap", opacity: Math.max(0.3, P(f, tMil)) }}>millions of users</div>
              </div>
              <div style={{ marginLeft: "auto" }}><RedTag text="SLOW" p={P(f, tSlow)} size={30} /></div>
            </div>
            <div style={{ position: "absolute", left: 30, right: 30, top: 680, display: "flex", gap: 10, justifyContent: "center" }}>
              {Array.from({ length: 12 }).map((_, k) => {
                const on = f >= tClick + k * 2;
                return <div key={k} style={{ width: 56, height: 56, borderRadius: 12, border: `2px solid ${on ? (slow ? c.red : c.accent) : ink(0.15)}`, background: on ? alpha(slow ? c.red : c.accent, 0.15) : "transparent", display: "flex", alignItems: "center", justifyContent: "center" }}>
                  <Svg d={I.db} col={on ? (slow ? c.red : c.accent) : c.muted} size={30} />
                </div>;
              })}
            </div>
          </div>
        </div>
        <div style={{ position: "absolute", left: 0, top: 900, width: 1080, height: 890 }}>
          <div style={{ position: "absolute", left: 60, top: 40, width: 960, height: 780, ...card(0.25), padding: "36px 40px", boxSizing: "border-box" }}>
            <Mono size={24} color={c.accent} weight={700} spacing={3}>THE PUZZLE</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 62, color: c.text, letterSpacing: -2, lineHeight: 1.1, marginTop: 16 }}>
              How does the server <span style={{ color: c.accent, fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400 }}>trust</span> you on every click?
            </div>
            <div style={{ display: "flex", gap: 20, marginTop: 40 }}>
              {[
                { n: "01", t: "LOG IN ONCE", on: tTrust },
                { n: "02", t: "3 PARTS", on: tTrust + 8 },
                { n: "03", t: "CHECK THE SEAL", on: tTrust + 16 },
                { n: "04", t: "TOKENS EXPIRE", on: tTrust + 24 },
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
              <Chip text="NO PASSWORD EACH CLICK" p={1} size={26} />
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
    { at: w("step1", "key") - 6, x: 540, y: ROW.s1 + 8, zoom: 1.01 },
    { at: w("step1", "send") - 6, x: 540, y: ROW.s1 + 14, zoom: 1.015 },
    { at: cam("step2", "step"), x: 540, y: ROW.s2 },
    { at: w("step2", "payload") - 6, x: 540, y: ROW.s2 + 10, zoom: 1.015 },
    { at: w("step2", "signature") - 6, x: 540, y: ROW.s2, zoom: 1.0 },
    { at: cam("step3", "step"), x: 540, y: ROW.s3 },
    { at: w("step3", "match") - 6, x: 540, y: ROW.s3 + 10, zoom: 1.01 },
    { at: w("step3", "change") - 6, x: 540, y: ROW.s3 - 4, zoom: 1.0 },
    { at: cam("twist", "but"), x: 540, y: ROW.tw },
    { at: w("twist", "read") - 6, x: 540, y: ROW.tw + 8, zoom: 1.015 },
    { at: cam("step4", "step"), x: 540, y: ROW.s4 },
    { at: w("step4", "refresh") - 6, x: 540, y: ROW.s4 + 10, zoom: 1.01 },
    { at: w("step4", "256bit") - 6, x: 540, y: ROW.s4, zoom: 1.0 },
  ];
  const vis = (from: number, to: number) => Math.min(prog(f, from - 1, 6), 1 - prog(f, to - 5, 4));
  const H = [vis(-6, S("step2")), vis(S("step2"), S("step3")), vis(S("step3"), S("twist")), vis(S("twist"), S("step4")), prog(f, S("step4") - 1, 6)];
  return (
    <>
      <Headline kicker="STEP 1" title="Log in" accent="once" p={H[0]} />
      <Headline kicker="STEP 2" title="Three" accent="parts" p={H[1]} />
      <Headline kicker="STEP 3" title="Check the" accent="seal" p={H[2]} />
      <Headline kicker="THE CATCH" title="Anyone can" accent="read it" p={H[3]} />
      <Headline kicker="STEP 4" title="Tokens" accent="expire" p={H[4]} />
      <Camera keys={keys}>
        <Step1 f={f} w={w} />
        <Step2 f={f} w={w} />
        <Step3 f={f} w={w} />
        <Twist f={f} w={w} />
        <Step4 f={f} w={w} />
      </Camera>
      {f < S("twist") - 2 ? <StampSlam text="REJECTED" at={w("step3", "rejected") - 2} top={1090} rotate={-8} inverse /> : null}
    </>
  );
};

const Step1: React.FC<BP> = ({ f, w }) => {
  const tSend = w("step1", "send");
  const tEmail = w("step1", "email");
  const tPw = w("step1", "password");
  const tChecks = w("step1", "checks", 1);
  const tToken = w("step1", "token");
  const tJwt = w("step1", "jwt");
  const typedE = Math.max(0, Math.min(14, Math.floor((f - tEmail + 4) / 1.5)));
  const typedP = Math.max(0, Math.min(8, Math.floor((f - tPw + 4) / 2)));
  const sendT = f >= tSend + 30 && f < tChecks ? ((f - tSend - 30) % 24) / 24 : -1;
  const checked = f >= tChecks;
  const backT = m1(prog(f, tToken - 6, 18));
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s1 - 445, width: 1080, height: 890 }}>
      <AnalogyCard preset="key" label="REAL-LIFE ANALOGY: HOTEL KEY CARD" real="Front desk checks your *ID* once, gives a *key card*" tech="Server checks your *password* once, gives a *JWT*" at={0} techAt={w("step1", "login") - 6} top={20} />
      <div style={{ position: "absolute", left: 60, top: 440, width: 960, height: 420, ...card(0.15 + 0.3 * P(f, tSend)), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 24, top: 18 }}><Mono size={22} color={c.muted} weight={700} spacing={2}>LOG IN ONCE → GET A TOKEN</Mono></div>
        {/* login form */}
        <div style={{ position: "absolute", left: 24, top: 60, width: 400, height: 340, borderRadius: 18, background: "rgba(0,0,0,0.5)", border: `2px solid ${ink(0.14)}`, padding: 22, boxSizing: "border-box", display: "flex", flexDirection: "column", gap: 12 }}>
          <Mono size={20} color={c.muted} weight={700}>EMAIL</Mono>
          <div style={{ height: 54, borderRadius: 10, border: `2px solid ${f >= tEmail - 4 ? c.accent : ink(0.15)}`, display: "flex", alignItems: "center", padding: "0 14px", fontFamily: brand.font.mono, fontSize: 24, color: c.text }}>{"sara@mail.com".slice(0, typedE)}</div>
          <Mono size={20} color={c.muted} weight={700}>PASSWORD</Mono>
          <div style={{ height: 54, borderRadius: 10, border: `2px solid ${f >= tPw - 4 ? c.accent : ink(0.15)}`, display: "flex", alignItems: "center", padding: "0 14px", fontFamily: brand.font.mono, fontSize: 28, color: c.text, letterSpacing: 4 }}>{"••••••••".slice(0, typedP)}</div>
          <div style={{ height: 54, borderRadius: 12, background: f >= tSend ? c.accent : alpha(c.accent, 0.2), display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 800, fontSize: 24, color: f >= tSend ? c.bg : c.accent, transform: `scale(${f >= tSend + 26 && f < tSend + 32 ? 0.94 : 1})` }}>LOG IN</div>
        </div>
        <div style={{ position: "absolute", left: 440, top: 230, width: 230, height: 4, background: `repeating-linear-gradient(90deg, ${alpha(c.accent, 0.6)} 0 14px, transparent 14px 26px)`, backgroundPositionX: -f * 2 }} />
        {sendT >= 0 ? <Dot x1={440} y1={232} x2={670} y2={232} t={0.02 + 0.96 * sendT} /> : null}
        <div style={{ position: "absolute", left: 690, top: 120 }}><Tile d={I.server} name="SERVER" w={240} h={190} on={checked ? 1 : 0} status={checked ? "CHECKED ONCE" : f >= tSend ? "WAITING" : undefined} statusCol={checked ? c.accent : c.muted} /></div>
        {/* token travelling back */}
        <div style={{ position: "absolute", left: lerp(690, 450, backT), top: 330, opacity: f >= tToken - 6 ? 1 : 0, display: "flex", alignItems: "center", gap: 12 }}>
          <div style={{ padding: "10px 18px", borderRadius: 12, background: alpha(c.accent, 0.16), border: `2.5px solid ${c.accent}`, boxShadow: `0 0 20px ${alpha(c.accent, 0.5)}`, display: "flex", alignItems: "center", gap: 10 }}>
            <Svg d={I.key} col={c.accent} size={34} />
            <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 26, color: c.text }}>TOKEN</span>
          </div>
          <Chip text="JWT" p={P(f, tJwt)} solid size={26} />
        </div>
      </div>
    </div>
  );
};

const Step2: React.FC<BP> = ({ f, w }) => {
  const t3 = w("step2", "3parts");
  const tDots = w("step2", "dots");
  const tH = w("step2", "header");
  const tP = w("step2", "payload");
  const tId = w("step2", "id");
  const tS = w("step2", "signature");
  const tKey = w("step2", "secret");
  const tOnly = w("step2", "only");
  const lit: [number, number, number] = [f >= t3 ? 1 : 0.3, f >= t3 + 6 ? 1 : 0.3, f >= t3 + 12 ? 1 : 0.3];
  const dotPulse = f >= tDots ? 0.5 + 0.5 * Math.sin((f - tDots) / 3) : 0;
  const cards = [
    { k: "HEADER", col: SEG.h, at: tH, lines: ['"alg": "HS256"', '"typ": "JWT"'], note: "how it was signed" },
    { k: "PAYLOAD", col: SEG.p, at: tP, lines: ['"sub": "user_42"', '"exp": 15 min'], note: "who you are" },
    { k: "SIGNATURE", col: SEG.s, at: tS, lines: ["9f3a…c1", "256 bits"], note: "the seal" },
  ];
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s2 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 40, width: 960, height: 180, ...card(0.3), padding: "20px 26px", boxSizing: "border-box", overflow: "hidden" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>A REAL JWT LOOKS LIKE THIS</Mono>
          <Chip text="3 parts" p={Math.max(0.4, P(f, t3))} solid={f >= t3} size={24} />
        </div>
        <div style={{ marginTop: 26 }}><TokenBar lit={lit} size={27} /></div>
        <div style={{ marginTop: 10 }}><Mono size={20} color={alpha(c.accent, 0.4 + 0.6 * dotPulse)} weight={700}>{f >= tDots ? "SPLIT BY DOTS  ·  HEADER . PAYLOAD . SIGNATURE" : " "}</Mono></div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 250, width: 960, display: "flex", gap: 18 }}>
        {cards.map((it) => {
          const p = P(f, it.at);
          return (
            <div key={it.k} style={{ flex: 1, height: 380, ...card(0.3 * p, it.col), padding: 20, boxSizing: "border-box", opacity: Math.max(0.35, p), transform: `translateY(${(1 - p) * 18}px)`, display: "flex", flexDirection: "column", gap: 14 }}>
              <Mono size={24} color={it.col} weight={800} spacing={2}>{it.k}</Mono>
              {it.k === "SIGNATURE" ? <Svg d={I.seal} col={it.col} size={80} /> : null}
              {it.lines.map((l) => <div key={l} style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, color: c.text, whiteSpace: "nowrap" }}>{l}</div>)}
              <div style={{ marginTop: "auto" }}><Mono size={20} color={c.muted} weight={700}>{it.note.toUpperCase()}</Mono></div>
            </div>
          );
        })}
      </div>
      <div style={{ position: "absolute", left: 60, top: 660, width: 960, height: 150, ...card(0.1 + 0.4 * P(f, tKey), SEG.s), display: "flex", alignItems: "center", gap: 22, padding: "0 26px", boxSizing: "border-box", opacity: Math.max(0.35, P(f, tKey)) }}>
        <Svg d={I.key} col={SEG.s} size={64} />
        <div>
          <Mono size={20} color={c.muted} weight={700} spacing={2}>SEAL = MADE WITH</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 48, color: c.text, letterSpacing: -1 }}>a secret key</div>
        </div>
        <div style={{ marginLeft: "auto" }}><Chip text="ONLY THE SERVER KNOWS" p={P(f, tOnly)} size={20} solid={f >= tOnly} /></div>
      </div>
      {f >= tId - 2 && f < tId + 20 ? <div style={{ position: "absolute", left: 400, top: 360, width: 300, height: 40, borderRadius: 10, border: `3px solid ${c.accent}`, opacity: 1 - (f - tId) / 22 }} /> : null}
    </div>
  );
};

const Step3: React.FC<BP> = ({ f, w }) => {
  const tSends = w("step3", "sends");
  const tMakes = w("step3", "makes");
  const tMatch = w("step3", "match");
  const tIn = w("step3", "youre");
  const tNoDb = w("step3", "no");
  const tChange = w("step3", "change");
  const t1 = w("step3", "1letter");
  const tDont = w("step3", "dont");
  const reqT = f >= tSends - 4 && f < tMakes ? ((f - tSends + 4) % 26) / 26 : -1;
  const remade = f >= tMakes + 6;
  const matched = f >= tMatch && f < tChange;
  const changed = f >= t1;
  const mism = f >= tDont;
  const okBanner = f >= tIn && f < tChange;
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s3 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 820, ...card(0.2, mism ? c.red : c.accent), overflow: "hidden", padding: "22px 28px", boxSizing: "border-box" }}>
        <Mono size={22} color={c.muted} weight={700} spacing={2}>EVERY CLICK: CHECK THE SEAL</Mono>
        <div style={{ position: "absolute", left: 28, right: 28, top: 70, height: 180 }}>
          <div style={{ position: "absolute", left: 0, top: 10 }}><Tile d={I.browser} name="BROWSER" w={190} h={160} on={1} /></div>
          <div style={{ position: "absolute", right: 0, top: 10 }}><Tile d={I.server} name="SERVER" w={190} h={160} on={f >= tMakes ? 1 : 0} col={mism ? c.red : c.accent} /></div>
          <div style={{ position: "absolute", left: 200, right: 200, top: 88, height: 4, background: `repeating-linear-gradient(90deg, ${alpha(c.accent, 0.6)} 0 14px, transparent 14px 26px)`, backgroundPositionX: -f * 2 }} />
          {reqT >= 0 ? <Dot x1={200} y1={90} x2={704} y2={90} t={0.02 + 0.96 * reqT} /> : null}
          <div style={{ position: "absolute", left: 200, right: 200, top: 30, display: "flex", justifyContent: "center" }}><Chip text="TOKEN SENT WITH THE CLICK" p={Math.max(0.35, P(f, tSends))} size={18} /></div>
        </div>
        {/* token as received */}
        <div style={{ position: "absolute", left: 28, right: 28, top: 270, height: 90, borderRadius: 14, background: "rgba(0,0,0,0.6)", border: `2px solid ${changed ? c.red : ink(0.14)}`, display: "flex", alignItems: "center", padding: "0 18px", overflow: "hidden" }}>
          <TokenBar size={24} bad={changed} payloadText={changed ? "eyJzdWIiOiJ1c2VyXzQzIn0" : "eyJzdWIiOiJ1c2VyXzQyIn0"} />
        </div>
        <div style={{ position: "absolute", left: 28, top: 372, display: "flex", gap: 12, alignItems: "center", opacity: Math.max(0.3, P(f, tChange)) }}>
          <Mono size={20} color={c.muted} weight={700}>PAYLOAD SAYS</Mono>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 24, color: c.text }}>user_4</span>
          <span style={{ ...(changed ? { background: "rgba(0,0,0,0.85)", border: `2px solid ${c.red}`, borderRadius: 8, padding: "0 6px", color: c.red } : { color: c.text }), fontFamily: brand.font.mono, fontWeight: 800, fontSize: 24 }}>{changed ? "3" : "2"}</span>
          {changed ? <RedTag text="1 LETTER CHANGED" p={P(f, t1)} size={18} /> : null}
        </div>
        {/* seal compare */}
        <div style={{ position: "absolute", left: 28, right: 28, top: 430, display: "flex", gap: 18 }}>
          {[
            { k: "SEAL ON THE TOKEN", v: "9f3a…c1", on: true },
            { k: "SEAL MADE AGAIN", v: mism ? "77b0…e4" : changed ? "· · ·" : remade ? "9f3a…c1" : "· · ·", on: remade && !(changed && !mism) },
          ].map((s, i) => {
            const bad = mism && i === 1;
            const col = bad ? c.red : matched || (i === 0) ? c.accent : c.muted;
            return (
              <div key={s.k} style={{ flex: 1, height: 160, borderRadius: 18, border: `3px solid ${bad ? c.red : s.on ? col : ink(0.15)}`, background: bad ? "rgba(0,0,0,0.8)" : alpha(c.accent, s.on ? 0.08 : 0.02), padding: 18, boxSizing: "border-box", display: "flex", flexDirection: "column", gap: 10 }}>
                <Mono size={18} color={c.muted} weight={700} spacing={1}>{s.k}</Mono>
                <div style={{ display: "flex", alignItems: "center", gap: 12 }}>
                  <Svg d={I.seal} col={bad ? c.red : "#FFC857"} size={50} />
                  <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 34, color: bad ? c.red : c.text }}>{s.v}</span>
                </div>
              </div>
            );
          })}
        </div>
        {/* result banner: matches the board at every moment */}
        <div style={{ position: "absolute", left: 28, right: 28, top: 620, height: 90, display: "flex", alignItems: "center", justifyContent: "center", gap: 16 }}>
          {okBanner ? <Chip text="✓ SEALS MATCH · YOU'RE IN" p={P(f, tIn)} solid size={28} /> : null}
          {f >= tMatch && f < tIn ? <Chip text="✓ SEALS MATCH" p={P(f, tMatch)} solid size={28} /> : null}
          {mism ? <RedTag text="✗ SEALS DON'T MATCH" p={P(f, tDont)} size={28} /> : null}
          {!okBanner && !mism && !(f >= tMatch && f < tIn) ? <Mono size={22} color={c.muted} weight={700}>{remade ? "COMPARING…" : f >= tMakes ? "MAKING THE SEAL AGAIN…" : " "}</Mono> : null}
        </div>
        <div style={{ position: "absolute", left: 28, right: 28, top: 720, display: "flex", justifyContent: "center", gap: 14, alignItems: "center", opacity: f >= tNoDb - 2 && f < tChange ? 1 : 0.25 }}>
          <div style={{ position: "relative" }}>
            <Svg d={I.db} col={c.muted} size={44} />
            {f >= tNoDb ? <div style={{ position: "absolute", left: -4, top: 20, width: 52, height: 4, background: c.text, transform: "rotate(-35deg)" }} /> : null}
          </div>
          <Mono size={24} color={f >= tNoDb ? c.text : c.muted} weight={800}>NO DATABASE LOOKUP</Mono>
        </div>
      </div>
    </div>
  );
};

const Twist: React.FC<BP> = ({ f, w }) => {
  const tNot = w("twist", "not");
  const tB64 = w("twist", "base64");
  const tDecode = w("twist", "decode");
  const tRead = w("twist", "read");
  const tNever = w("twist", "never");
  const dec = m1(prog(f, tDecode - 4, 14));
  const eyeOn = f >= tRead;
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.tw - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 820, ...card(0.2, f >= tNever ? c.red : c.accent), overflow: "hidden", padding: "22px 28px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>THE PAYLOAD PART</Mono>
          <RedTag text="NOT SECRET" p={Math.max(0.0, P(f, tNot))} size={22} />
        </div>
        <div style={{ marginTop: 24, height: 90, borderRadius: 14, background: "rgba(0,0,0,0.6)", border: `2px solid ${ink(0.14)}`, display: "flex", alignItems: "center", padding: "0 20px" }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 30, color: SEG.p }}>eyJzdWIiOiJ1c2VyXzQyIn0</span>
        </div>
        <div style={{ marginTop: 18, display: "flex", alignItems: "center", gap: 16, justifyContent: "center" }}>
          <Svg d={I.arrowDown} col={c.accent} size={50} style={{ transform: `translateY(${f >= tB64 ? Math.sin(f / 4) * 6 : 0}px)` }} />
          <Chip text="BASE64 DECODE · NO KEY NEEDED" p={Math.max(0.35, P(f, tB64))} solid={f >= tDecode} size={22} />
        </div>
        <div style={{ marginTop: 18, height: 200, borderRadius: 18, border: `2.5px solid ${dec > 0.5 ? c.accent : ink(0.14)}`, background: alpha(c.accent, 0.06 * dec), padding: "22px 26px", boxSizing: "border-box", display: "flex", alignItems: "center", gap: 26 }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 32, color: c.text, lineHeight: 1.4, opacity: Math.max(0.15, dec) }}>
            {"{ \"sub\": \"user_42\","}<br />{"  \"exp\": 15 min }"}
          </div>
          <div style={{ marginLeft: "auto", display: "flex", flexDirection: "column", alignItems: "center", gap: 8, transform: `scale(${eyeOn ? 1 + 0.06 * Math.sin(f / 5) : 0.9})`, opacity: eyeOn ? 1 : 0.3 }}>
            <Svg d={I.eye} col={c.accent} size={80} />
            <Mono size={18} color={c.accent} weight={800}>{eyeOn ? "ANYONE CAN READ" : " "}</Mono>
          </div>
        </div>
        <div style={{ marginTop: 24, height: 150, borderRadius: 18, border: `3px solid ${f >= tNever ? c.red : ink(0.12)}`, background: "rgba(0,0,0,0.8)", padding: "0 26px", boxSizing: "border-box", display: "flex", alignItems: "center", gap: 22, opacity: Math.max(0.3, P(f, tNever)) }}>
          <Svg d={I.x} col={c.red} size={60} sw={2.6} />
          <div>
            <Mono size={20} color={c.muted} weight={700} spacing={2}>NEVER PUT INSIDE A JWT</Mono>
            <div style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 40, color: c.red }}>"password": "••••"</div>
          </div>
        </div>
      </div>
    </div>
  );
};

const Step4: React.FC<BP> = ({ f, w }) => {
  const tExp = w("step4", "expiry");
  const t15 = w("step4", "15minutes");
  const tAfter = w("step4", "after");
  const tNo = w("step4", "no");
  const tRef = w("step4", "refresh");
  const tNew = w("step4", "new");
  const tWithout = w("step4", "without");
  const tN = w("step4", "256bit");
  const tFake = w("step4", "fake");
  // countdown from the first real value 15:00 (shown when "15 minutes" is said) to 0:00 exactly at "after".
  const span = Math.max(1, tAfter - t15);
  const left = f < t15 ? 15 * 60 : Math.max(0, Math.round(15 * 60 * (1 - (f - t15) / span)));
  const mm = Math.floor(left / 60), ss = left % 60;
  const expired = f >= tAfter && f < tNew;
  const fresh = f >= tNew;
  const ring = f < t15 ? 1 : left / 900;
  return (
    <div style={{ position: "absolute", left: 0, top: ROW.s4 - 445, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 960, height: 820, ...card(0.2), overflow: "hidden", padding: "22px 28px", boxSizing: "border-box" }}>
        <Mono size={22} color={c.muted} weight={700} spacing={2}>EVERY TOKEN HAS AN EXPIRY TIME</Mono>
        <div style={{ marginTop: 20, display: "flex", alignItems: "center", gap: 30 }}>
          <svg width={200} height={200} viewBox="0 0 200 200" style={{ opacity: Math.max(0.4, P(f, tExp)) }}>
            <circle cx={100} cy={100} r={84} stroke={ink(0.12)} strokeWidth={14} fill="none" />
            <circle cx={100} cy={100} r={84} stroke={expired ? c.red : c.accent} strokeWidth={14} fill="none" strokeDasharray={2 * Math.PI * 84} strokeDashoffset={2 * Math.PI * 84 * (1 - ring)} transform="rotate(-90 100 100)" strokeLinecap="round" />
            <text x={100} y={112} textAnchor="middle" fontFamily={brand.font.mono} fontWeight={800} fontSize={40} fill={expired ? c.red : c.text}>{f < t15 ? "exp" : `${mm}:${String(ss).padStart(2, "0")}`}</text>
          </svg>
          <div style={{ display: "flex", flexDirection: "column", gap: 14 }}>
            <Chip text="exp: 15 minutes" p={Math.max(0.35, P(f, t15))} solid={f >= t15} size={28} />
            <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
              <Tile d={I.key} name={fresh ? "NEW TOKEN" : "TOKEN"} w={210} h={130} col={expired ? c.red : c.accent} on={1} status={expired ? "EXPIRED" : fresh ? "VALID 15 MIN" : f >= t15 ? "VALID" : undefined} statusCol={expired ? c.red : c.accent} />
              {f >= tNo && f < tNew ? <RedTag text="SERVER SAYS NO" p={P(f, tNo)} size={22} /> : null}
            </div>
          </div>
        </div>
        <div style={{ marginTop: 26, height: 170, ...card(0.1 + 0.3 * P(f, tRef)), padding: "0 24px", boxSizing: "border-box", display: "flex", alignItems: "center", gap: 18, opacity: Math.max(0.35, P(f, tRef)) }}>
          <Svg d={I.refresh} col={c.accent} size={60} style={{ transform: `rotate(${f >= tRef ? (f - tRef) * 6 : 0}deg)` }} />
          <div>
            <Mono size={20} color={c.muted} weight={700} spacing={2}>REFRESH TOKEN</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: c.text, letterSpacing: -1 }}>{fresh ? "→ a new JWT" : "asks for a new JWT"}</div>
          </div>
          <div style={{ marginLeft: "auto" }}><Chip text="NO PASSWORD ASKED" p={P(f, tWithout)} solid={f >= tWithout} size={20} /></div>
        </div>
        <div style={{ position: "absolute", left: 26, right: 26, bottom: 30, height: 140, borderRadius: 20, ...card(m1(P(f, tN)) * 0.6), display: "flex", alignItems: "center", justifyContent: "center", gap: 22, opacity: Math.max(0.3, P(f, tN)) }}>
          <Svg d={I.seal} col="#FFC857" size={64} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 60, color: c.accent, letterSpacing: -2 }}>256-bit seal</span>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 52, color: c.text }}>→</span>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 800, fontSize: 30, color: c.text, opacity: Math.max(0.3, P(f, tFake)) }}>FAKES STOPPED</span>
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
  const pulse = Math.max(0, 1 - Math.abs(f - t("login") - 4) / 10, 0.35 + 0.15 * Math.sin(f / 9));
  const marks: [string, number][] = [["password", 0], ["3parts", 0], ["seal", 0], ["expire", 0]];
  return (
    <>
      <InterviewSayThis
        items={[
          { title: "1. Log in once", sub: "password checked one time", at: 2 },
          { title: "2. Three parts", sub: "header . payload . signature", at: 6 },
          { title: "3. Check the seal", sub: "remade with the secret key", at: 10 },
          { title: "4. Tokens expire", sub: "refresh token gets a new one", at: 14 },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1030, height: 190, ...card(0.1 + m1(ok) * 0.5), padding: "20px 32px", boxSizing: "border-box", opacity: m1(bar), transform: `scale(${lerp(0.94, 1, m1(bar))})`, display: "flex", alignItems: "center", gap: 26 }}>
        <div style={{ transform: `scale(${1 + 0.12 * pulse})`, filter: `drop-shadow(0 0 ${8 + 18 * pulse}px ${c.accent})` }}><Svg d={I.seal} col={c.accent} size={90} sw={2} /></div>
        <div style={{ display: "flex", alignItems: "center", gap: 14, opacity: lerp(0.45, 1, m1(ok)) }}>
          <Svg d={I.check} col={c.accent} size={44} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 38, color: c.text, lineHeight: 1.12, whiteSpace: "nowrap" }}>Four steps,<br /><span style={{ color: c.accent }}>and that's JWT login</span></span>
        </div>
        <div style={{ display: "flex", gap: 10, marginLeft: "auto" }}>
          {marks.map(([wd, n], k) => {
            const p = pop(f, t(wd, n) - 2, 220, 12);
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
  const tYou = wf("edge", "you") - s0, tOut = wf("edge", "out") - s0, tStill = wf("edge", "still") - s0, t15 = wf("edge", "15minutes") - s0, tC = wf("edge", "comment") - s0;
  const vis = pop(f, Math.min(tYou - 4, 10), 200, 13);
  const out = f >= tOut;
  const clash = f >= tStill;
  const q = 1 + 0.08 * Math.sin(f / 5);
  const dotT = (f % 40) / 40;
  return (
    <>
      <CliffhangerCard question="You log out, but your token still works for *15 minutes*." at={0} promptAt={tC - 2} prompt="Comment how you'd stop it" />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1000, height: 250, ...card(0.1 + 0.35 * (clash ? 1 : 0), clash ? c.red : c.accent), overflow: "hidden", opacity: Math.max(0.35, m1(vis)), padding: "22px 28px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", gap: 18, alignItems: "center" }}>
          <Tile d={I.logout} name="YOU" w={190} h={150} on={1} status={out ? "LOGGED OUT" : "LOGGED IN"} statusCol={c.accent} />
          <div style={{ flex: 1, position: "relative", height: 150 }}>
            <Mono size={20} color={c.muted} weight={700} spacing={2}>OLD TOKEN STILL SENT?</Mono>
            <div style={{ position: "absolute", left: 0, right: 0, top: 70, height: 4, background: alpha(c.accent, 0.3), borderRadius: 2 }} />
            <div style={{ position: "absolute", left: `${dotT * 90}%`, top: 61, width: 22, height: 22, borderRadius: 11, background: clash ? c.red : c.accent, boxShadow: `0 0 14px ${clash ? c.red : c.accent}` }} />
            <div style={{ position: "absolute", left: 0, top: 100 }}>{clash ? <RedTag text="STILL WORKS: 15 minutes" p={Math.max(0.3, pop(f, Math.max(tStill, t15 - 30), 220, 12))} size={20} /> : null}</div>
          </div>
          <div style={{ transform: `scale(${q})` }}>
            <Tile d={I.server} name="SERVER" w={170} h={150} col={clash ? c.red : c.accent} on={1} status={clash ? "SAYS YES?" : "?"} statusCol={clash ? c.red : c.accent} />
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
      <CtaScene kicker="YOUR TURN" line1="Could you explain" accent="JWT login?" typedText="login once, 3 parts, seal, expiry" tComment={tC} tFollow={tF} />
    </>
  );
};
