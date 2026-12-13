import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { CtaScene, Headline } from "../../../shared/Kit";
import { AnalogyCard, Camera, CliffhangerCard, HookStage, SaveForInterview } from "../../../shared/ReelUpgrades";
import { InterviewSayThis, StampSlam } from "../../../shared/styles";
import { sceneOf, wf } from "../timeline";
import { Chip, CodeLine, I, Node, plate, RedTag, Svg, Token } from "./Parts";

const c = brand.color;
const m1 = (x: number) => Math.min(1, x);
const loop = (f: number, off: number, period: number) => ((((f + off) % period) + period) % period) / period;

/* ---------------------------------------------------------------- hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const tLog = wf("hook", "logged");
  const per = 54;
  const u = loop(f, 20, per); // frame 0 = token already mid-flight
  const going = u < 0.5;
  const t = going ? u * 2 : (u - 0.5) * 2;
  const x = going ? lerp(250, 560, t) : lerp(560, 250, t);
  const n = Math.floor((f + 20) / per) + 1;
  const ok = pop(f, tLog - 3, 220, 12);
  return (
    <HookStage title="How cookies" accent="work" number="4 KB" label="ONE TINY COOKIE" sub="keeps you logged in" numberAt={wf("hook", "4")}>
      <div style={{ position: "absolute", left: 60, right: 60, top: 660, height: 560, ...card(0.25), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 40, top: 70 }}><Node d={I.browser} label="BROWSER" glow={going ? 0.2 : 0.8 * (1 - t)} /></div>
        <div style={{ position: "absolute", left: 590, top: 70 }}><Node d={I.server} label="SERVER" glow={going ? t : 0.2} /></div>
        <div style={{ position: "absolute", left: 210, right: 380, top: 150, height: 4, background: `repeating-linear-gradient(90deg, ${ink(0.28)} 0 16px, transparent 16px 28px)`, backgroundPositionX: -f * 2 }} />
        <div style={{ position: "absolute", left: x - 40, top: 118 }}><Token text="sid" scale={0.9} /></div>
        <div style={{ position: "absolute", left: 40, top: 330, display: "flex", gap: 14, alignItems: "center" }}>
          <span style={{ ...plate(c.accent), padding: "6px 14px", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, color: c.accent }}>REQUEST #{n}</span>
          <Mono size={24} color={c.muted} weight={700} spacing={2}>{going ? "cookie goes along →" : "← page comes back"}</Mono>
        </div>
        <div style={{ position: "absolute", left: 40, top: 420, opacity: Math.max(0.3, m1(ok)) }}>
          <Chip text="✓ STILL LOGGED IN AS SAM" p={Math.max(0.3, ok)} solid={ok > 0.5} size={30} />
        </div>
      </div>
    </HookStage>
  );
};

/* --------------------------------------------------- problem + puzzle */
export const Intro: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("problem").startFrame;
  const qS = sceneOf("question").startFrame - s0;
  const w = (sc: string, word: string, n = 0) => wf(sc, word, n) - s0;
  const tClick = w("problem", "click"), tReq = w("problem", "request"), tReq2 = w("problem", "request", 1);
  const tBrowser = w("problem", "browser"), tPage = w("problem", "page"), tHttp = w("problem", "http"), tLang = w("problem", "language");
  const tNo = w("problem", "no"), tServer2 = w("problem", "server", 1), tStranger = w("problem", "stranger");
  const tSite = w("question", "site"), tYou = w("question", "you"), tSingle = w("question", "single"), tLets = w("question", "lets");
  const h1 = Math.min(prog(f, -4, 8), 1 - prog(f, qS - 5, 4));
  const h2 = prog(f, qS - 1, 6);
  const base = pop(f, -2, 200, 14);
  const fly = (at: number) => prog(f, at - 4, 18);
  const r1 = fly(tClick), r2 = fly(tReq2), r3 = fly(tServer2 + 4);
  const newReq = pop(f, tReq - 3, 220, 12);
  const defn = pop(f, tBrowser - 3, 220, 12);
  const page = pop(f, tPage - 3, 220, 12);
  const http = pop(f, tHttp - 3, 200, 13);
  const lang = pop(f, tLang - 3, 220, 12);
  const noMem = pop(f, tNo - 3, 220, 12);
  const wipe = prog(f, tNo, 16);
  const who = pop(f, tStranger - 3, 220, 12);
  const shake = who > 0.2 && f < tStranger + 14 ? Math.sin(f * 2.2) * 6 : 0;
  // puzzle
  const q = pop(f, tSite - 3, 200, 13);
  const you = pop(f, tYou - 3, 220, 12);
  const clicks = f < tSingle - 3 ? 1 : Math.min(99, 1 + Math.floor((f - tSingle + 3) / 3));
  const tiles = (k: number) => pop(f, tLets - 4 + k * 4, 220, 13);
  const reqRow = (k: number, p: number) => (
    <div key={k} style={{ position: "absolute", left: lerp(230, 560, p) - 60, top: 120 + k * 0, opacity: p > 0 && p < 1 ? 1 : 0 }}>
      <span style={{ ...plate(c.accent), padding: "4px 10px", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, color: c.accent }}>GET /cart</span>
    </div>
  );
  return (
    <>
      <Headline kicker="THE PROBLEM" title="HTTP has" accent="no memory" p={h1} />
      <Headline kicker="THE PUZZLE" title="Still" accent="you?" p={h2} />
      <Camera keys={[{ at: 0, x: 540, y: 445 }, { at: tHttp - 8, x: 540, y: 435, zoom: 1.01 }, { at: qS - 8, x: 540, y: 1345 }]}>
        {/* problem board */}
        <div style={{ position: "absolute", left: 60, top: 30, width: 820, height: 300, ...card(0.15 + 0.3 * m1(newReq)), opacity: m1(base), transform: `scale(${lerp(0.95, 1, m1(base))})` }}>
          <div style={{ position: "absolute", left: 20, top: 34 }}><Node d={I.browser} label="BROWSER" size={130} glow={r1 > 0 && r1 < 1 ? 0.6 : 0.1} /></div>
          <div style={{ position: "absolute", left: 610, top: 34 }}><Node d={I.server} label="SERVER" size={130} glow={who > 0.5 ? 0 : 0.2} col={who > 0.5 ? c.red : c.accent} /></div>
          <div style={{ position: "absolute", left: 190, width: 420, top: 98, height: 4, background: `repeating-linear-gradient(90deg, ${ink(0.28)} 0 16px, transparent 16px 28px)` }} />
          {[r1, r2, r3].map((p, k) => reqRow(k, p))}
          <div style={{ position: "absolute", left: 230, top: 160, opacity: m1(newReq) }}><Chip text={`NEW REQUEST #${f < tReq2 ? 1 : f < tServer2 + 4 ? 2 : 3}`} p={newReq} size={22} /></div>
          <div style={{ position: "absolute", left: 24, right: 24, bottom: 20, opacity: Math.max(0.25, m1(defn)) }}>
            <Mono size={22} color={defn > 0.5 ? c.text : c.muted} weight={700} spacing={1}>REQUEST = BROWSER ASKS SERVER FOR A {page > 0.5 ? "PAGE ✓" : "…"}</Mono>
          </div>
        </div>
        <div style={{ position: "absolute", left: 60, top: 360, width: 820, height: 250, ...card(0.1 + 0.4 * m1(http)), padding: "26px 32px", boxSizing: "border-box", opacity: Math.max(0.35, m1(http)) }}>
          <div style={{ display: "flex", alignItems: "baseline", gap: 22 }}>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 96, color: http > 0.5 ? c.accent : ink(0.35), letterSpacing: -3, lineHeight: 1 }}>HTTP</div>
            <div style={{ opacity: m1(lang), fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 50, color: c.text }}>the language of the web</div>
          </div>
          <div style={{ marginTop: 24, display: "flex", alignItems: "center", gap: 18 }}>
            <Mono size={22} color={c.muted} weight={700} spacing={3}>MEMORY</Mono>
            <div style={{ position: "relative", width: 330, height: 30, borderRadius: 15, background: ink(0.08), overflow: "hidden" }}>
              <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: `${(1 - wipe) * 100}%`, background: alpha(c.accent, 0.6) }} />
            </div>
            <span style={{ opacity: m1(noMem) }}><RedTag text="NO MEMORY" p={noMem} size={24} /></span>
          </div>
        </div>
        <div style={{ position: "absolute", left: 60, top: 640, width: 820, height: 200, ...card(0.1), display: "flex", alignItems: "center", gap: 26, padding: "0 30px", boxSizing: "border-box", opacity: Math.max(0.35, m1(who)), transform: `translateX(${shake}px)` }}>
          <Svg d={I.server} col={who > 0.5 ? c.red : c.muted} size={90} />
          <div>
            <span style={{ ...plate(c.red), display: "inline-block", fontFamily: brand.font.sans, fontWeight: 800, fontSize: 56, color: c.red, letterSpacing: -1, opacity: m1(who), transform: `scale(${lerp(0.85, 1, m1(who))})`, transformOrigin: "left center" }}>“Who are you?”</span>
            <div style={{ marginTop: 10 }}><Mono size={22} color={c.muted} weight={700} spacing={2}>EVERY REQUEST = A STRANGER</Mono></div>
          </div>
        </div>

        {/* puzzle board */}
        <div style={{ position: "absolute", left: 60, top: 930, width: 820, height: 560, ...card(0.2 + 0.3 * m1(you)), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 26 }}>
          <div style={{ display: "flex", alignItems: "center", gap: 40 }}>
            <Node d={I.user} label="SAM" size={150} glow={m1(you)} />
            <div style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 220, color: c.accent, lineHeight: 0.8, opacity: Math.max(0.3, m1(q)), transform: `scale(${1 + 0.05 * Math.sin(f / 6)})` }}>?</div>
            <Node d={I.server} label="SERVER" size={150} />
          </div>
          <div style={{ display: "flex", gap: 16, alignItems: "center" }}>
            <span style={{ ...plate(c.accent), fontFamily: brand.font.mono, fontWeight: 700, fontSize: 30, color: c.accent }}>CLICK #{clicks}</span>
            <Mono size={26} color={c.text} weight={700} spacing={2}>still the same person?</Mono>
          </div>
        </div>
        <div style={{ position: "absolute", left: 60, top: 1530, width: 820, display: "flex", gap: 14 }}>
          {["TICKET", "SET-COOKIE", "SEND BACK", "LOCK"].map((tx, k) => {
            const p = tiles(k);
            return (
              <div key={tx} style={{ flex: 1, height: 130, ...card(m1(p) * 0.5), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 6, opacity: Math.max(0.3, m1(p)), transform: `scale(${lerp(0.85, 1, m1(p))})` }}>
                <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 36, color: p > 0.5 ? c.accent : c.muted }}>{k + 1}</div>
                <Mono size={20} color={c.text} weight={700} spacing={1}>{tx}</Mono>
              </div>
            );
          })}
        </div>
      </Camera>
    </>
  );
};

/* --------------------------------------------- one board: steps 1-4 + catch */
const ROW = { s1: 445, s2: 1345, s3: 2245, tw: 3145, s4: 4045 };
type BP = { f: number; w: (sc: string, word: string, n?: number) => number };

export const Steps: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("step1").startFrame;
  const S = (id: string) => sceneOf(id).startFrame - s0;
  const w = (sc: string, word: string, n = 0) => wf(sc, word, n) - s0;
  const cam = (sc: string, word: string) => w(sc, word) - 8;
  const keys = [
    { at: 0, x: 540, y: ROW.s1 },
    { at: w("step1", "when") - 6, x: 540, y: ROW.s1 - 10, zoom: 1.03 },
    { at: cam("step2", "step"), x: 540, y: ROW.s2 },
    { at: w("step2", "browser") - 6, x: 540, y: ROW.s2 - 10, zoom: 1.03 },
    { at: cam("step3", "step"), x: 540, y: ROW.s3 },
    { at: w("step3", "server") - 6, x: 540, y: ROW.s3 - 10, zoom: 1.03 },
    { at: cam("twist", "but"), x: 540, y: ROW.tw },
    { at: w("twist", "bad") - 6, x: 540, y: ROW.tw - 10, zoom: 1.03 },
    { at: cam("step4", "step"), x: 540, y: ROW.s4 },
    { at: w("step4", "and") - 6, x: 540, y: ROW.s4 - 10, zoom: 1.03 },
  ];
  const vis = (from: number, to: number) => Math.min(prog(f, from - 1, 6), 1 - prog(f, to - 5, 4));
  const H = [
    vis(-6, S("step2")), vis(S("step2"), S("step3")), vis(S("step3"), S("twist")), vis(S("twist"), S("step4")), prog(f, S("step4") - 1, 6),
  ];
  return (
    <>
      <Headline kicker="STEP 1" title="Get a" accent="ticket" p={H[0]} />
      <Headline kicker="STEP 2" title="Set the" accent="cookie" p={H[1]} />
      <Headline kicker="STEP 3" title="Send it" accent="back" p={H[2]} />
      <Headline kicker="THE CATCH" title="Copy it," accent="be you" p={H[3]} />
      <Headline kicker="STEP 4" title="Lock it with" accent="flags" p={H[4]} />
      <Camera keys={keys}>
        <Step1 f={f} w={w} />
        <Step2 f={f} w={w} />
        <Step3 f={f} w={w} />
        <Twist f={f} w={w} />
        <Step4 f={f} w={w} />
      </Camera>
      <StampSlam text="LOGGED IN ✓" at={w("step4", "logged") - 2} rotate={-6} top={1195} />
    </>
  );
};

const Step1: React.FC<BP> = ({ f, w }) => {
  const at = w("step1", "step") + 2;
  const tLog = w("step1", "log"), tSaves = w("step1", "saves"), tDetails = w("step1", "details"), tGives = w("step1", "gives"), tSess = w("step1", "session");
  const ghost = prog(f, 0, 10);
  const login = pop(f, tLog - 3, 200, 13);
  const click = prog(f, w("step1", "in") - 2, 8);
  const row = pop(f, tSaves - 3, 220, 12);
  const det = pop(f, tDetails - 3, 220, 12);
  const give = prog(f, tGives - 4, 16);
  const sid = pop(f, tSess - 3, 220, 12);
  return (
    <div style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 890 }}>
      <AnalogyCard preset="receipt" label="REAL-LIFE ANALOGY: COAT CHECK" real="Hand over your *coat*, get a small *ticket*" tech="Log in, get a *session ID*" at={at} techAt={w("step1", "websites") - 2} top={40} />
      <div style={{ position: "absolute", left: 60, top: 380, width: 390, height: 330, ...card(0.1 + 0.35 * m1(login)), padding: 26, boxSizing: "border-box", opacity: Math.max(0.35 * ghost, m1(login)) }}>
        <Mono size={22} color={c.muted} weight={700} spacing={3}>LOG IN</Mono>
        <div style={{ marginTop: 16, height: 54, borderRadius: 12, background: brand.t.code, border: `2px solid ${ink(0.14)}`, display: "flex", alignItems: "center", padding: "0 16px" }}><Mono size={24} color={c.text} weight={700}>sam@shop.example</Mono></div>
        <div style={{ marginTop: 12, height: 54, borderRadius: 12, background: brand.t.code, border: `2px solid ${ink(0.14)}`, display: "flex", alignItems: "center", padding: "0 16px" }}><Mono size={28} color={c.text} weight={700} spacing={4}>••••••••</Mono></div>
        <div style={{ marginTop: 18, height: 64, borderRadius: 14, background: c.accent, display: "flex", alignItems: "center", justifyContent: "center", transform: `scale(${1 - 0.06 * Math.sin(Math.PI * click)})`, boxShadow: `0 0 ${20 * click}px ${alpha(c.accent, 0.7)}` }}>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 34, color: c.bg }}>Log in</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 480, top: 380, width: 400, height: 330, ...card(0.1 + 0.4 * m1(row)), padding: 24, boxSizing: "border-box", opacity: Math.max(0.35 * ghost, m1(row)) }}>
        <div style={{ display: "flex", alignItems: "center", gap: 12 }}>
          <Svg d={I.server} col={c.accent} size={40} />
          <Mono size={22} color={c.muted} weight={700} spacing={2}>SERVER: SESSIONS</Mono>
        </div>
        <div style={{ marginTop: 16, padding: "14px 16px", borderRadius: 14, background: brand.t.code, border: `2px solid ${row > 0.5 ? alpha(c.accent, 0.6) : ink(0.1)}`, opacity: Math.max(0.3, m1(row)) }}>
          <Mono size={26} color={c.accent} weight={700}>7f3a9c →</Mono>
          <div style={{ marginTop: 8, opacity: Math.max(0.3, m1(det)) }}>
            <Mono size={24} color={c.text} weight={700}>user: Sam</Mono>
            <div><Mono size={24} color={c.text} weight={700}>cart: 2 items</Mono></div>
          </div>
        </div>
        <div style={{ marginTop: 12 }}><Mono size={19} color={c.muted} weight={700} spacing={1}>DETAILS STAY ON THE SERVER</Mono></div>
      </div>
      <div style={{ position: "absolute", left: lerp(560, 120, give), top: lerp(560, 740, give), opacity: give > 0 ? 1 : 0 }}><Token text="sid=7f3a9c" glow={give} /></div>
      <div style={{ position: "absolute", left: 400, top: 746, opacity: m1(sid) }}>
        <Chip text="TICKET = SESSION ID" p={sid} solid size={26} />
      </div>
    </div>
  );
};

const Step2: React.FC<BP> = ({ f, w }) => {
  const base = 900;
  const tSends = w("step2", "sends"), tHeader = w("step2", "header"), tSet = w("step2", "setcookie"), tNote = w("step2", "note");
  const tBrowser = w("step2", "browser"), tSaves = w("step2", "saves"), tJust = w("step2", "just"), tOne = w("step2", "one");
  const ghost = prog(f, w("step2", "step") - 10, 10);
  const resp = pop(f, tSends - 3, 200, 13);
  const hdr = pop(f, tHeader - 3, 220, 12);
  const set = pop(f, tSet - 3, 220, 12);
  const note = pop(f, tNote - 3, 220, 12);
  const flyP = prog(f, tBrowser - 6, 18);
  const saved = pop(f, tSaves - 3, 240, 12);
  const only = pop(f, tJust - 3, 220, 12);
  const onlyHi = prog(f, tOne - 2, 8);
  return (
    <div style={{ position: "absolute", left: 0, top: base, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 40, width: 820, ...card(0.1 + 0.35 * m1(set)), padding: "22px 28px", boxSizing: "border-box", opacity: Math.max(0.35 * ghost, m1(resp)), transform: `scale(${lerp(0.96, 1, m1(resp))})` }}>
        <div style={{ display: "flex", alignItems: "center", gap: 12, marginBottom: 14 }}>
          <Svg d={I.server} col={c.accent} size={40} />
          <Mono size={22} color={c.muted} weight={700} spacing={3}>SERVER REPLY</Mono>
        </div>
        <div style={{ padding: "12px 10px", borderRadius: 14, background: brand.t.code, border: `2px solid ${hdr > 0.5 ? alpha(c.accent, 0.5) : ink(0.1)}` }}>
          <CodeLine k="HTTP/1.1 " v="200 OK" on={0.3} />
          <CodeLine k="Set-Cookie: " v="sid=7f3a9c" on={set} />
          <CodeLine k="Content-Type: " v="text/html" on={0.3} />
        </div>
        <div style={{ marginTop: 12, height: 70, borderRadius: 12, background: ink(0.05), display: "flex", alignItems: "center", padding: "0 16px", gap: 8 }}>
          <Mono size={20} color={c.muted} weight={700} spacing={2}>PAGE</Mono>
          {Array.from({ length: 12 }).map((_, k) => <div key={k} style={{ width: 40, height: 16, borderRadius: 4, background: alpha(c.accent, 0.14 + 0.1 * ((k * 5) % 3)) }} />)}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 430, opacity: m1(note) }}>
        <Chip text="HEADER = SMALL NOTE ON TOP OF THE REPLY" p={note} size={24} />
      </div>
      <div style={{ position: "absolute", left: 60, top: 505, width: 820, height: 280, ...card(0.1 + 0.45 * m1(saved)), padding: "22px 28px", boxSizing: "border-box", opacity: Math.max(0.35 * ghost, m1(prog(f, tBrowser - 8, 8))) }}>
        <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
          <Svg d={I.browser} col={c.accent} size={44} />
          <Mono size={22} color={c.muted} weight={700} spacing={3}>BROWSER · COOKIE JAR</Mono>
        </div>
        <div style={{ marginTop: 18, display: "flex", alignItems: "center", gap: 20 }}>
          <div style={{ width: 120, height: 130, display: "flex", alignItems: "center", justifyContent: "center" }}>
            <Svg d={I.jar} col={saved > 0.5 ? c.accent : c.muted} size={120} sw={1.4} />
          </div>
          <div style={{ display: "flex", flexDirection: "column", gap: 12 }}>
            <div style={{ display: "flex", alignItems: "center", gap: 14, padding: "10px 16px", borderRadius: 12, background: onlyHi > 0.5 ? alpha(c.accent, 0.14) : brand.t.code, border: `2px solid ${only > 0.5 ? c.accent : ink(0.12)}`, opacity: Math.max(0.3, m1(saved)) }}>
              <Svg d={I.globe} col={c.accent} size={34} />
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28, color: c.text }}>shop.example</span>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28, color: c.accent }}>sid=7f3a9c</span>
            </div>
            <div style={{ opacity: m1(only) }}><Chip text="SAVED FOR THIS ONE SITE ONLY" p={only} solid={onlyHi > 0.5} size={22} /></div>
          </div>
        </div>
      </div>
      <div style={{ position: "absolute", left: lerp(440, 200, flyP), top: lerp(180, 600, flyP), opacity: flyP > 0 && flyP < 1 ? 1 : 0 }}><Token text="sid=7f3a9c" /></div>
    </div>
  );
};

const Step3: React.FC<BP> = ({ f, w }) => {
  const base = 1800;
  const tEvery = w("step3", "every"), tSends = w("step3", "sends"), tItself = w("step3", "itself");
  const tReads = w("step3", "reads"), tLooks = w("step3", "looks"), tKnows = w("step3", "knows"), tNo = w("step3", "no");
  const ghost = prog(f, w("step3", "step") - 10, 10);
  const nodes = pop(f, tEvery - 4, 200, 13);
  const per = 34;
  const g = Math.max(0, f - (tSends - 4));
  const u = (g % per) / per;
  const n = f < tSends - 4 ? 1 : Math.floor(g / per) + 1;
  const flying = f >= tSends - 4;
  const auto = pop(f, tItself - 3, 220, 12);
  const read = pop(f, tReads - 3, 220, 12);
  const look = prog(f, tLooks - 3, 10);
  const knows = pop(f, tKnows - 3, 220, 12);
  const pw = pop(f, tNo - 3, 220, 12);
  return (
    <div style={{ position: "absolute", left: 0, top: base, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 40, width: 820, height: 330, ...card(0.2), opacity: Math.max(0.35 * ghost, m1(nodes)) }}>
        <div style={{ position: "absolute", left: 20, top: 40 }}><Node d={I.browser} label="BROWSER" size={130} glow={flying && u < 0.3 ? 0.7 : 0.1} /></div>
        <div style={{ position: "absolute", left: 610, top: 40 }}><Node d={I.server} label="SERVER" size={130} glow={flying && u > 0.7 ? 0.8 : 0.1} /></div>
        <div style={{ position: "absolute", left: 190, width: 420, top: 104, height: 4, background: `repeating-linear-gradient(90deg, ${ink(0.28)} 0 16px, transparent 16px 28px)`, backgroundPositionX: -f * 2 }} />
        <div style={{ position: "absolute", left: lerp(170, 470, u), top: 60, opacity: flying ? 1 : 0 }}>
          <div style={{ ...plate(c.accent), padding: "4px 10px", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 20, color: c.accent, marginBottom: 6, display: "inline-block" }}>GET /cart</div>
          <div><Token text="sid" scale={0.8} /></div>
        </div>
        <div style={{ position: "absolute", left: 24, bottom: 22, display: "flex", gap: 14, alignItems: "center" }}>
          <span style={{ ...plate(c.accent), padding: "4px 12px", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, color: c.accent }}>REQUEST #{n}</span>
          <span style={{ opacity: m1(auto) }}><Chip text="SENT AUTOMATICALLY" p={auto} solid size={22} /></span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 400, width: 820, ...card(0.1 + 0.4 * m1(knows)), padding: "20px 28px", boxSizing: "border-box", opacity: Math.max(0.35 * ghost, m1(read)) }}>
        <Mono size={22} color={c.muted} weight={700} spacing={3}>REQUEST HEADER</Mono>
        <div style={{ marginTop: 10 }}><CodeLine k="Cookie: " v="sid=7f3a9c" on={read} size={34} /></div>
        <div style={{ marginTop: 16, display: "flex", alignItems: "center", gap: 18 }}>
          <Mono size={22} color={c.muted} weight={700} spacing={2}>LOOK UP</Mono>
          <div style={{ flex: 1, display: "flex", flexDirection: "column", gap: 8 }}>
            {[["1b77e0", "Ana"], ["7f3a9c", "Sam"], ["c02d41", "Lee"]].map(([id, name], k) => {
              const hit = k === 1 && look > 0.5;
              return (
                <div key={id} style={{ display: "flex", gap: 20, padding: "6px 14px", borderRadius: 10, background: hit ? alpha(c.accent, 0.18) : brand.t.code, border: `2px solid ${hit ? c.accent : "transparent"}`, opacity: Math.max(0.3, look > 0 ? 1 : 0.3) }}>
                  <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, color: hit ? c.accent : c.muted }}>{id}</span>
                  <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, color: c.text }}>→ {name}</span>
                </div>
              );
            })}
          </div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 760, display: "flex", gap: 16 }}>
        <span style={{ opacity: Math.max(0.3, m1(knows)) }}><Chip text="✓ IT'S SAM" p={Math.max(0.3, knows)} solid={knows > 0.5} size={26} /></span>
        <span style={{ opacity: m1(pw) }}><Chip text="NO PASSWORD AGAIN" p={pw} size={26} /></span>
      </div>
    </div>
  );
};

const Twist: React.FC<BP> = ({ f, w }) => {
  const base = 2700;
  const tCopies = w("twist", "copies"), tBecomes = w("twist", "becomes"), tBad = w("twist", "bad"), tRead = w("twist", "read"), tSteal = w("twist", "steal");
  const ghost = prog(f, w("twist", "but") - 10, 10);
  const copy = prog(f, tCopies - 3, 16);
  const becomes = pop(f, tBecomes - 3, 220, 12);
  const script = pop(f, tBad - 3, 220, 12);
  const read = prog(f, tRead - 3, 10);
  const steal = pop(f, tSteal - 3, 220, 12);
  const shake = steal > 0.2 && f < tSteal + 14 ? Math.sin(f * 2.3) * 6 : 0;
  return (
    <div style={{ position: "absolute", left: 0, top: base, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 40, width: 820, height: 300, ...card(0.15), opacity: Math.max(0.35, ghost) }}>
        <div style={{ position: "absolute", left: 20, top: 40 }}><Node d={I.user} label="SAM" size={130} /></div>
        <div style={{ position: "absolute", left: 610, top: 40 }}><Node d={I.user} label="STRANGER" size={130} col={becomes > 0.5 ? c.red : c.muted} glow={becomes > 0.5 ? 0.6 : 0} /></div>
        <div style={{ position: "absolute", left: 250, top: 100 }}><Token text="sid=7f3a9c" scale={0.85} /></div>
        <div style={{ position: "absolute", left: lerp(250, 470, copy), top: lerp(100, 170, copy), opacity: copy > 0 ? 1 : 0 }}><Token text="copy" scale={0.85} col={c.red} glow={0.6} /></div>
        <div style={{ position: "absolute", left: 24, bottom: 18, opacity: m1(becomes) }}><RedTag text="SERVER THINKS: “IT'S SAM”" p={becomes} size={24} /></div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 370, width: 820, ...card(0.1 + 0.3 * m1(steal), c.red), padding: "20px 28px", boxSizing: "border-box", opacity: Math.max(0.35, m1(script)), transform: `translateX(${shake}px)` }}>
        <div style={{ display: "flex", alignItems: "center", gap: 12 }}>
          <Svg d={I.code} col={c.red} size={40} />
          <Mono size={22} color={c.muted} weight={700} spacing={3}>BAD SCRIPT ON THE PAGE</Mono>
        </div>
        <div style={{ marginTop: 14, padding: "14px 16px", borderRadius: 12, ...plate(c.red) }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 30, color: c.text, whiteSpace: "nowrap" }}>
            <span style={{ color: c.red }}>send</span>(<span style={{ color: read > 0.5 ? c.amber : c.text }}>document.cookie</span>)
          </div>
          <div style={{ marginTop: 8, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, color: c.amber, opacity: read }}>→ "sid=7f3a9c"</div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 720, opacity: m1(steal) }}><RedTag text="⚠ LOGIN STOLEN" p={steal} size={36} /></div>
    </div>
  );
};

const Step4: React.FC<BP> = ({ f, w }) => {
  const base = 3600;
  const tFlags = w("step4", "flags"), tHttpOnly = w("step4", "httponly"), tSecure = w("step4", "secure"), tSame = w("step4", "samesite"), tKb = w("step4", "4");
  const ghost = prog(f, w("step4", "step") - 10, 10);
  const lock = pop(f, w("step4", "lock") - 3, 200, 13);
  const fl = (t: number) => pop(f, t - 3, 220, 12);
  const pH = fl(tHttpOnly), pS = fl(tSecure), pSS = fl(tSame);
  const kb = pop(f, tKb - 3, 220, 11);
  const flagsGlow = prog(f, tFlags - 3, 8);
  const rows = [
    { k: "HttpOnly", d: I.eyeOff, t: "scripts can't read it", p: pH },
    { k: "Secure", d: I.lock, t: "only over HTTPS (locked)", p: pS },
    { k: "SameSite", d: I.shield, t: "blocks most other sites", p: pSS },
  ];
  return (
    <div style={{ position: "absolute", left: 0, top: base, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 40, width: 820, ...card(0.1 + 0.35 * flagsGlow), padding: "20px 24px", boxSizing: "border-box", opacity: Math.max(0.35 * ghost, m1(lock)) }}>
        <Mono size={22} color={c.muted} weight={700} spacing={3}>SERVER REPLY</Mono>
        <div style={{ marginTop: 10, padding: "10px 14px", borderRadius: 12, background: brand.t.code, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 27, color: c.text, lineHeight: 1.5 }}>
          <span style={{ color: c.accent }}>Set-Cookie:</span> sid=7f3a9c
          <span style={{ color: pH > 0.5 ? c.accent : ink(0.3) }}>; HttpOnly</span>
          <br />
          <span style={{ color: pS > 0.5 ? c.accent : ink(0.3) }}>; Secure</span>
          <span style={{ color: pSS > 0.5 ? c.accent : ink(0.3) }}>; SameSite=Lax</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 250, width: 820, display: "flex", flexDirection: "column", gap: 14 }}>
        {rows.map((r) => (
          <div key={r.k} style={{ display: "flex", alignItems: "center", gap: 20, ...card(0.1 + 0.35 * m1(r.p)), padding: "14px 24px", opacity: Math.max(0.3 * ghost, m1(r.p)), transform: `translateX(${(1 - m1(r.p)) * -24}px)` }}>
            <Svg d={r.d} col={c.accent} size={52} />
            <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: c.accent, width: 230, letterSpacing: -1 }}>{r.k}</span>
            <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 32, color: c.text }}>{r.t}</span>
          </div>
        ))}
      </div>
      <div style={{ position: "absolute", left: 60, top: 640, width: 820, height: 170, ...card(0.15 + 0.5 * m1(kb)), display: "flex", alignItems: "center", gap: 28, padding: "0 30px", boxSizing: "border-box", opacity: Math.max(0.3 * ghost, m1(kb)) }}>
        <Svg d={I.cookie} col={c.accent} size={96} />
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 96, color: kb > 0.5 ? c.accent : ink(0.35), letterSpacing: -4, lineHeight: 1 }}>4 KB</div>
        <Mono size={24} color={c.text} weight={700} spacing={2}>ONE SMALL COOKIE</Mono>
      </div>
    </div>
  );
};

/* ------------------------------------------------------------- save */
export const Save: React.FC = () => {
  const s0 = sceneOf("save").startFrame - 16;
  return <SaveForInterview at={wf("save", "save") - s0} />;
};

/* ------------------------------------------------------------- recap */
export const Recap: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("recap").startFrame - 14;
  const t = (word: string) => wf("recap", word) - s0;
  const tFour = t("four");
  const bar = pop(f, 6, 180, 14);
  const ok = pop(f, tFour - 4, 220, 11);
  const kb = Math.max(0, 1 - Math.abs(f - t("4") - 4) / 10);
  return (
    <>
      <InterviewSayThis
        items={[
          { title: "1. Server makes a ticket", sub: "session ID, details stay on server", at: Math.min(t("ticket") - 6, 8) },
          { title: "2. Sends it with Set-Cookie", sub: "a header on the reply", at: Math.min(t("setcookie") - 6, 20) },
          { title: "3. Browser sends it back", sub: "on every request to that site", at: Math.min(t("back") - 6, 32) },
          { title: "4. Flags lock it", sub: "HttpOnly · Secure · SameSite", at: Math.min(t("flags") - 6, 44) },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1010, height: 190, ...card(0.1 + m1(ok) * 0.5), padding: "20px 32px", boxSizing: "border-box", opacity: m1(bar), transform: `scale(${lerp(0.94, 1, m1(bar))})`, display: "flex", alignItems: "center", gap: 26 }}>
        <div style={{ transform: `scale(${1 + 0.12 * kb}) rotate(${kb * 12}deg)`, filter: `drop-shadow(0 0 ${18 * kb}px ${c.accent})` }}><Svg d={I.cookie} col={c.accent} size={110} /></div>
        <div style={{ display: "flex", alignItems: "center", gap: 14, opacity: lerp(0.45, 1, m1(ok)) }}>
          <Svg d={I.check} col={c.accent} size={44} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 42, color: c.text, lineHeight: 1.1 }}>Four steps, 4 KB,<br /><span style={{ color: c.accent }}>you stay logged in</span></span>
        </div>
      </div>
    </>
  );
};

/* -------------------------------------------------------------- edge */
export const Edge: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("edge").startFrame;
  const tWhat = wf("edge", "what") - s0, tSteals = wf("edge", "steals") - s0, tC = wf("edge", "comment") - s0;
  const vis = pop(f, tWhat - 4, 200, 13);
  const st = prog(f, tSteals - 3, 18);
  const on = st > 0.6;
  return (
    <>
      <CliffhangerCard question="What if someone *steals* your cookie anyway?" at={8} promptAt={tC - 2} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 940, height: 300, ...card(0.1 + 0.35 * (on ? 1 : 0), c.amber), overflow: "hidden", opacity: Math.max(0.3, m1(vis)) }}>
        <div style={{ position: "absolute", left: 40, top: 50 }}><Node d={I.browser} label="SAM" size={120} /></div>
        <div style={{ position: "absolute", left: 600, top: 50 }}><Node d={I.user} label="THIEF" size={120} col={on ? c.amber : c.muted} glow={on ? 0.6 : 0} /></div>
        <div style={{ position: "absolute", left: lerp(200, 440, st), top: 90, opacity: st > 0 ? 1 : 0.4 }}><Token text="sid" scale={0.85} col={on ? c.amber : c.accent} /></div>
        <div style={{ position: "absolute", left: 28, bottom: 22, opacity: on ? 1 : 0 }}><RedTag text="SAME TICKET · NEW BROWSER" p={1} size={22} col={c.amber} /></div>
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
      <CtaScene kicker="YOUR TURN" line1="Could you explain" accent="cookies?" typedText="ticket, Set-Cookie" tComment={tC} tFollow={tF} />
    </>
  );
};
