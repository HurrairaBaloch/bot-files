import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { CtaScene, Headline } from "../../../shared/Kit";
import { AnalogyCard, Camera, CliffhangerCard, HookStage, SaveForInterview } from "../../../shared/ReelUpgrades";
import { InterviewSayThis, StampSlam } from "../../../shared/styles";
import { sceneOf, wf } from "../timeline";
import {
  Chip, EDGES, hopU, I, Network, NODES, PATH_A, PATH_AROUND, PATH_B, PATH_C, pathEdges, Photo, plate, RedTag, Svg,
} from "./Net";

const c = brand.color;
const loopU = (f: number, off: number, period: number) => (((f + off) % period) + period) % period / period;

/* ---------------------------------------------------------------- 01 hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const tNo = wf("hook", "no");
  const noMap = pop(f, tNo - 2, 220, 12);
  return (
    <HookStage title="How routing" number="2,000" label="PACKETS · ONE PHOTO" sub="no map" numberAt={wf("hook", "2000")}>
      <div style={{ position: "absolute", left: 60, right: 60, top: 660, height: 590, ...card(0.25), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 10, top: 36, width: 880, height: 560, transform: "scale(0.95)", transformOrigin: "0 0" }}>
          <Network w={880} h={560} f={f} nodes={NODES} edges={EDGES} hot={[...pathEdges(PATH_A), ...pathEdges(PATH_B)]}
            packets={[
              { path: PATH_A, u: loopU(f, 40, 84) },
              { path: PATH_B, u: loopU(f, 10, 96), col: c.alt },
              { path: PATH_C, u: loopU(f, 70, 90) },
              { path: PATH_A, u: loopU(f, 0, 84) },
            ]} />
        </div>
        <div style={{ position: "absolute", left: 26, bottom: 22, display: "flex", alignItems: "center", gap: 12, ...plate(c.red), opacity: Math.min(1, noMap), transform: `scale(${lerp(0.8, 1, Math.min(1, noMap))})`, transformOrigin: "left center" }}>
          <div style={{ position: "relative", width: 40, height: 40 }}>
            <Svg d={I.map} col={c.text} size={40} />
            <div style={{ position: "absolute", left: 0, top: 0 }}><Svg d={I.x} col={c.red} size={40} sw={3} /></div>
          </div>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, color: c.red, letterSpacing: 2 }}>NO ROUTER HAS THE FULL MAP</span>
        </div>
      </div>
    </HookStage>
  );
};

/* --------------------------------------------------- 02-03 problem + puzzle */
export const Intro: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("problem").startFrame;
  const qS = sceneOf("question").startFrame - s0;
  const w = (sc: string, word: string, n = 0) => wf(sc, word, n) - s0;
  const t3 = w("problem", "3"), tNet = w("problem", "networks"), t1500 = w("problem", "1500");
  const tCut = w("problem", "cut"), t2000 = w("problem", "2000"), tPk = w("problem", "packets");
  const tMachine = w("question", "machine"), tWhole = w("question", "whole"), tArrive = w("question", "arrive"), tLets = w("question", "lets");
  const h1 = Math.min(prog(f, -4, 8), 1 - prog(f, qS - 5, 4));
  const h2 = prog(f, qS - 1, 6);
  const ph = pop(f, -2, 200, 14);
  const phGlow = prog(f, w("problem", "photo", 1) - 3, 8);
  const mb = pop(f, t3 - 3, 220, 12);
  const net = pop(f, tNet - 3, 200, 13);
  const n15 = pop(f, t1500 - 3, 220, 12);
  const cut = prog(f, tCut - 2, 14);
  const tiles = (k: number) => prog(f, tCut + 6 + k * 2, 14);
  const n2k = pop(f, t2000 - 3, 220, 11);
  const pk = pop(f, tPk - 3, 220, 12);
  const slide = ((f % 40) / 40);
  const q = prog(f, tMachine - 3, 10);
  const whole = prog(f, tWhole - 3, 8);
  const arrive = prog(f, tArrive - 10, 26);
  const steps = (k: number) => pop(f, tLets - 4 + k * 4, 220, 13);
  return (
    <>
      <Headline kicker="02 / THE PROBLEM" title="One photo," accent="2,000 pieces" p={h1} />
      <Headline kicker="03 / THE PUZZLE" title="Nobody has a" accent="map" p={h2} />
      <Camera keys={[{ at: 0, x: 540, y: 445 }, { at: qS - 8, x: 540, y: 1345 }]}>
        {/* ---- problem board */}
        <div style={{ position: "absolute", left: 60, top: 30, width: 440, height: 380, ...card(0.3 + 0.5 * phGlow), padding: 26, boxSizing: "border-box", opacity: Math.min(1, ph), transform: `scale(${lerp(0.94, 1, Math.min(1, ph))})` }}>
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 16 }}>
            <Mono size={22} color={c.muted} weight={700} spacing={3}>YOUR PHOTO</Mono>
            <Chip text="3 MB" p={Math.max(0.35, mb)} solid={mb > 0.5} size={24} />
          </div>
          <Photo w={388} cut={cut} />
        </div>
        <div style={{ position: "absolute", left: 530, top: 30, width: 350, height: 380, ...card(0.15 + 0.4 * Math.min(1, n15)), padding: 26, boxSizing: "border-box", opacity: Math.max(0.3, Math.min(1, net)), transform: `scale(${lerp(0.94, 1, Math.min(1, net))})` }}>
          <Mono size={22} color={c.muted} weight={700} spacing={3}>THE NETWORK</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 62, color: n15 > 0.5 ? c.accent : ink(0.4), letterSpacing: -2, lineHeight: 1, marginTop: 22, whiteSpace: "nowrap" }}>1,500 bytes</div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 36, color: c.text, marginTop: 6 }}>at a time</div>
          <div style={{ position: "relative", height: 50, marginTop: 30, borderRadius: 25, background: brand.t.code, border: `2px solid ${ink(0.15)}`, overflow: "hidden" }}>
            <div style={{ position: "absolute", top: 9, left: lerp(-50, 300, slide), width: 44, height: 30, borderRadius: 6, background: c.accent, boxShadow: `0 0 12px ${alpha(c.accent, 0.8)}` }} />
          </div>
          <div style={{ marginTop: 18 }}><Mono size={17} color={c.muted} weight={700} spacing={1}>WIKIPEDIA: ETHERNET MTU 1500</Mono></div>
        </div>
        <div style={{ position: "absolute", left: 60, top: 440, width: 820, height: 400, ...card(0.1 + 0.45 * Math.min(1, pk)), padding: 28, boxSizing: "border-box", opacity: Math.max(0.7, Math.min(1, cut * 2)) }}>
          <div style={{ display: "flex", flexWrap: "wrap", gap: 12, width: 520 }}>
            {Array.from({ length: 12 }).map((_, k) => {
              const t = tiles(k);
              return (
                <div key={k} style={{ width: 118, height: 62, borderRadius: 10, background: t > 0.5 ? alpha(c.accent, 0.9) : ink(0.06), border: `2px solid ${t > 0.5 ? c.accent : ink(0.12)}`, transform: `translate(${(1 - t) * -40}px, ${(1 - t) * -60}px) scale(${lerp(0.6, 1, t)})`, opacity: lerp(0.5, 1, t), boxShadow: t > 0.5 ? `0 0 12px ${alpha(c.accent, 0.5)}` : "none", position: "relative" }}>
                  <svg width={118} height={62} viewBox="0 0 118 62" style={{ position: "absolute", left: 0, top: 0 }}><path d="M2 4 L59 34 L116 4" fill="none" stroke={brand.t.code} strokeWidth={3} opacity={t} /></svg>
                </div>
              );
            })}
          </div>
          <div style={{ position: "absolute", right: 30, top: 28, width: 230, textAlign: "right" }}>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 92, color: n2k > 0.5 ? c.accent : ink(0.25), letterSpacing: -4, lineHeight: 1, transform: `scale(${lerp(0.8, 1, Math.min(1, n2k))})`, transformOrigin: "right center" }}>{n2k > 0.05 ? "2,000" : "?"}</div>
            <div style={{ marginTop: 10, opacity: Math.max(0.3, Math.min(1, pk)) }}><Chip text="PACKETS" p={Math.max(0.3, pk)} solid={pk > 0.5} size={26} /></div>
          </div>
          <div style={{ position: "absolute", left: 28, right: 28, bottom: 24, opacity: Math.min(1, n15) }}>
            <Mono size={26} color={c.text} weight={700} spacing={1}>3,000,000 bytes ÷ 1,500 ≈ {n2k > 0.05 ? "2,000" : "?"}</Mono>
          </div>
        </div>

        {/* ---- puzzle board */}
        <div style={{ position: "absolute", left: 60, top: 930, width: 820, height: 590, ...card(0.2) }}>
          <div style={{ position: "absolute", left: 0, top: 10, width: 880, height: 560, transform: "scale(0.92)", transformOrigin: "0 0" }}>
            <Network w={880} h={600} f={f} nodes={NODES} edges={EDGES} q={q}
              hot={whole > 0.5 ? pathEdges(PATH_C) : []} hotCol={c.amber}
              packets={[{ path: PATH_C, u: arrive, show: f > tArrive - 12 ? 1 : 0 }]} />
          </div>
          <div style={{ position: "absolute", left: 24, top: 20, opacity: Math.min(1, whole) }}>
            <RedTag text="NO ONE SEES THE WHOLE ROAD" p={whole} size={22} />
          </div>
        </div>
        <div style={{ position: "absolute", left: 60, top: 1560, width: 820, display: "flex", gap: 16 }}>
          {["LABEL", "HOP", "ROADS", "ORDER"].map((t, k) => {
            const p = steps(k);
            return (
              <div key={t} style={{ flex: 1, height: 120, ...card(Math.min(1, p) * 0.5), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 6, opacity: Math.max(0.3, Math.min(1, p)), transform: `scale(${lerp(0.85, 1, Math.min(1, p))})` }}>
                <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, color: p > 0.5 ? c.accent : c.muted }}>{k + 1}</div>
                <Mono size={22} color={c.text} weight={700} spacing={2}>{t}</Mono>
              </div>
            );
          })}
        </div>
      </Camera>
    </>
  );
};

/* --------------------------------------------------- 04-08 one board: steps */
const ROW = { s1: 445, s2: 1345, s3: 2245, tw: 3145, s4: 4045 };
export const Steps: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("step1").startFrame;
  const S = (id: string) => sceneOf(id).startFrame - s0;
  const w = (sc: string, word: string, n = 0) => wf(sc, word, n) - s0;
  const cam = (sc: string, word: string) => w(sc, word) - 8;
  const keys = [
    { at: 0, x: 540, y: ROW.s1 },
    { at: w("step1", "ip") - 6, x: 540, y: ROW.s1 + 10, zoom: 1.03 },
    { at: cam("step2", "step"), x: 540, y: ROW.s2 },
    { at: w("step2", "table") - 6, x: 540, y: ROW.s2 + 10, zoom: 1.03 },
    { at: cam("step3", "step"), x: 540, y: ROW.s3 },
    { at: cam("twist", "but"), x: 540, y: ROW.tw },
    { at: cam("step4", "step"), x: 540, y: ROW.s4 },
    { at: w("step4", "tcp") - 6, x: 540, y: ROW.s4 + 10, zoom: 1.03 },
  ];
  const vis = (from: number, to: number) => Math.min(prog(f, from - 1, 6), 1 - prog(f, to - 5, 4));
  const H = [
    vis(-6, S("step2")), vis(S("step2"), S("step3")), vis(S("step3"), S("twist")), vis(S("twist"), S("step4")), prog(f, S("step4") - 1, 6),
  ];
  return (
    <>
      <Headline kicker="04 / STEP 1" title="Label every" accent="packet" p={H[0]} />
      <Headline kicker="05 / STEP 2" title="Hop to the" accent="next router" p={H[1]} />
      <Headline kicker="06 / STEP 3" title="Take any open" accent="road" p={H[2]} />
      <Headline kicker="07 / THE CATCH" title="Out of" accent="order" p={H[3]} />
      <Headline kicker="08 / STEP 4" title="Number and" accent="rebuild" p={H[4]} />
      <Camera keys={keys}>
        <Step1 f={f} w={w} />
        <Step2 f={f} w={w} />
        <Step3 f={f} w={w} />
        <TwistBoard f={f} w={w} />
        <Step4 f={f} w={w} />
      </Camera>
      <StampSlam text="ONE PHOTO ✓" at={w("step4", "one") - 2} rotate={-6} top={1150} />
    </>
  );
};
type BP = { f: number; w: (sc: string, word: string, n?: number) => number };

const Step1: React.FC<BP> = ({ f, w }) => {
  const at = w("step1", "step") + 2;
  const env = pop(f, w("step1", "envelope") - 3, 200, 13);
  const lbl = pop(f, w("step1", "label") - 3, 220, 12);
  const each = prog(f, w("step1", "each") - 3, 8);
  const to = pop(f, w("step1", "going") - 3, 220, 12);
  const from = pop(f, w("step1", "came") - 3, 220, 12);
  const home = pop(f, w("step1", "home") - 3, 220, 12);
  const ghost = prog(f, 0, 10);
  const row = (k: string, v: string, p: number) => (
    <div style={{ display: "flex", alignItems: "center", gap: 18, opacity: Math.max(0.3, Math.min(1, p)), transform: `translateX(${(1 - Math.min(1, p)) * -20}px)` }}>
      <span style={{ width: 120, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, color: p > 0.5 ? c.accent : c.muted, letterSpacing: 3 }}>{k}</span>
      <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: p > 0.5 ? c.text : ink(0.35) }}>{v}</span>
    </div>
  );
  return (
    <div style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 890 }}>
      <AnalogyCard preset="mail" real="You write the *address* on the envelope" tech="Each packet gets an *IP address* label" at={at} techAt={w("step1", "packets") - 2} top={50} />
      <div style={{ position: "absolute", left: 60, top: 390, width: 820, height: 360, ...card(0.1 + 0.25 * each + 0.3 * Math.min(1, lbl)), padding: "26px 32px", boxSizing: "border-box", opacity: Math.max(0.35 * ghost, Math.min(1, env)), transform: `scale(${lerp(0.96, 1, Math.min(1, env)) * (1 + 0.025 * Math.sin(Math.PI * each))})` }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
            <Svg d={I.mail} col={c.accent} size={44} />
            <Mono size={24} color={c.muted} weight={700} spacing={3}>PACKET 17 OF 2,000</Mono>
          </div>
          <Chip text="LABEL" p={Math.max(0.3, lbl)} solid={lbl > 0.5} size={22} />
        </div>
        <div style={{ marginTop: 26, display: "flex", flexDirection: "column", gap: 16, padding: "18px 22px", borderRadius: 16, background: brand.t.code, border: `2px solid ${lbl > 0.5 ? alpha(c.accent, 0.6) : ink(0.1)}` }}>
          {row("TO", "203.0.113.7", to)}
          {row("FROM", "192.168.1.5", from)}
        </div>
        <div style={{ marginTop: 18, height: 54, borderRadius: 12, background: ink(0.05), display: "flex", alignItems: "center", padding: "0 18px", gap: 8, overflow: "hidden" }}>
          <Mono size={20} color={c.muted} weight={700} spacing={2}>DATA</Mono>
          {Array.from({ length: 14 }).map((_, k) => <div key={k} style={{ width: 36, height: 18, borderRadius: 4, background: alpha(c.accent, 0.18 + 0.12 * ((k * 7) % 4)) }} />)}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 772, opacity: Math.min(1, home) }}>
        <Chip text="IP ADDRESS = HOME ADDRESS FOR A DEVICE" p={home} size={24} solid />
      </div>
    </div>
  );
};

const Step2: React.FC<BP> = ({ f, w }) => {
  const tPk = w("step2", "packet"), tRouter = w("step2", "router"), tBox = w("step2", "box");
  const tTable = w("step2", "table"), tSends = w("step2", "sends"), tHop = w("step2", "hop"), tNo = w("step2", "no"), tNext = w("step2", "next");
  const base = 900;
  const rt = pop(f, tRouter - 3, 200, 13);
  const box = pop(f, tBox - 3, 220, 12);
  const ring = prog(f, w("step2", "along") - 3, 24);
  const inP = prog(f, tPk - 10, 18);
  const outP = prog(f, tSends - 2, 22);
  const tab = (k: number) => pop(f, tTable - 3 + k * 4, 220, 13);
  const hi = prog(f, tSends - 6, 6);
  const hop = pop(f, tHop - 3, 220, 12);
  const no = prog(f, tNo - 3, 8);
  const nx = pop(f, tNext - 3, 220, 12);
  const rows: [string, string][] = [["203.0.113.x", "R2"], ["198.51.100.x", "R5"], ["anything else", "ISP"]];
  const px = outP > 0 ? lerp(470, 800, outP) : lerp(80, 400, inP);
  return (
    <div style={{ position: "absolute", left: 0, top: base, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 50, width: 820, height: 190, ...card(0.1 + 0.4 * Math.min(1, rt)), display: "flex", alignItems: "center", gap: 28, padding: "0 32px", boxSizing: "border-box", opacity: Math.max(0.35, Math.min(1, rt)) }}>
        <div style={{ position: "relative", width: 140, height: 140, borderRadius: 70, background: brand.t.code, border: `3px solid ${c.accent}`, display: "flex", alignItems: "center", justifyContent: "center", boxShadow: `0 0 ${20 + 10 * Math.sin(f / 8)}px ${alpha(c.accent, 0.45)}`, flexShrink: 0 }}>
          <Svg d={I.router} col={c.accent} size={90} />
          {ring > 0 && ring < 1 && <div style={{ position: "absolute", width: 140, height: 140, borderRadius: 70, border: `4px solid ${c.accent}`, transform: `scale(${1 + ring * 0.6})`, opacity: 1 - ring }} />}
        </div>
        <div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: c.text, letterSpacing: -2, lineHeight: 1 }}>Router</div>
          <div style={{ marginTop: 10, opacity: Math.max(0.3, Math.min(1, box)) }}><Mono size={26} color={box > 0.5 ? c.accent : c.muted} weight={700} spacing={1}>a box that passes packets along</Mono></div>
        </div>
      </div>
      {/* moving packet */}
      <div style={{ position: "absolute", left: px, top: 262, width: 70, height: 48, borderRadius: 8, background: c.accent, boxShadow: `0 0 18px ${alpha(c.accent, 0.9)}`, opacity: inP > 0 ? 1 : 0 }}>
        <svg width={70} height={48} viewBox="0 0 70 48"><path d="M2 3 L35 26 L68 3" fill="none" stroke={brand.t.code} strokeWidth={3.5} /></svg>
      </div>
      <div style={{ position: "absolute", left: 60, top: 252, width: 820, height: 68, display: "flex", alignItems: "center" }}>
        <div style={{ width: "100%", height: 4, background: `repeating-linear-gradient(90deg, ${ink(0.25)} 0 16px, transparent 16px 28px)` }} />
      </div>
      <div style={{ position: "absolute", left: 250, top: 258, opacity: Math.min(1, hop) }}><Chip text="1 HOP →" p={hop} solid size={26} /></div>
      {/* routing table */}
      <div style={{ position: "absolute", left: 60, top: 335, width: 820, ...card(0.1 + 0.4 * hi), padding: "18px 30px", boxSizing: "border-box", opacity: Math.max(0.35, Math.min(1, tab(0))) }}>
        <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 12 }}>
          <Mono size={22} color={c.accent} weight={700} spacing={3}>ROUTING TABLE</Mono>
          <Mono size={22} color={c.muted} weight={700} spacing={3}>SEND TO</Mono>
        </div>
        {rows.map(([a, b], k) => {
          const p = tab(k);
          const on = k === 0 && hi > 0.5;
          return (
            <div key={a} style={{ display: "flex", justifyContent: "space-between", alignItems: "center", height: 64, padding: "0 18px", marginTop: 8, borderRadius: 14, background: on ? alpha(c.accent, 0.2) : brand.t.code, border: `2px solid ${on ? c.accent : ink(0.08)}`, opacity: Math.max(0.3, Math.min(1, p)), transform: `translateX(${(1 - Math.min(1, p)) * -24}px)` }}>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 32, color: on ? c.text : ink(0.75) }}>{a}</span>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 32, color: on ? c.accent : c.muted }}>→ {b}</span>
            </div>
          );
        })}
      </div>
      {/* knows only the next hop */}
      <div style={{ position: "absolute", left: 60, top: 680, width: 820, height: 110, display: "flex", gap: 16 }}>
        <div style={{ flex: 1, ...card(Math.min(1, nx) * 0.5), display: "flex", alignItems: "center", justifyContent: "center", gap: 12, opacity: Math.max(0.3, Math.min(1, nx)) }}>
          <Svg d={I.check} col={c.accent} size={40} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 38, color: c.text }}>next hop</span>
        </div>
        <div style={{ flex: 1, display: "flex", alignItems: "center", justifyContent: "center", gap: 12, opacity: Math.max(0.3, no), ...plate(c.red), borderRadius: 26 }}>
          <Svg d={I.x} col={c.red} size={40} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 38, color: c.red }}>whole road</span>
        </div>
      </div>
    </div>
  );
};

const Step3: React.FC<BP> = ({ f, w }) => {
  const base = 1800;
  const tHop = w("step3", "hop"), tWorld = w("step3", "world"), tDiff = w("step3", "different"), tBreak = w("step3", "breaks"), tUpd = w("step3", "update"), tAround = w("step3", "around");
  const u1 = hopU(f, tHop - 4, 4, 12, 6);
  const hopsDone = Math.min(4, Math.max(0, Math.floor((f - (tHop - 4)) / 18) + (f >= tHop - 4 ? 1 : 0)));
  const world = pop(f, tWorld - 3, 220, 12);
  const diff = prog(f, tDiff - 4, 36);
  const diffP = pop(f, tDiff - 3, 220, 12);
  const brk = pop(f, tBreak - 3, 240, 10);
  const upd = prog(f, tUpd - 3, 8);
  const ar = prog(f, tAround - 4, 30);
  const arP = pop(f, tAround - 3, 220, 12);
  const hot = ar > 0 || upd > 0.5 ? pathEdges(PATH_AROUND) : f > tDiff - 4 ? [...pathEdges(PATH_A), ...pathEdges(PATH_B)] : pathEdges(PATH_A);
  return (
    <div style={{ position: "absolute", left: 0, top: base, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 820, height: 600, ...card(0.2), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 0, top: 20, width: 880, height: 560, transform: "scale(0.92)", transformOrigin: "0 0" }}>
          <Network w={880} h={600} f={f} nodes={NODES} edges={EDGES} hot={hot}
            broken={[["R3", "R6"]]} brokenP={Math.min(1.1, brk)}
            packets={[
              { path: PATH_A, u: u1, show: f < tDiff + 30 ? 1 : 0, tag: "#17" },
              { path: PATH_B, u: diff, col: c.alt, show: f > tDiff - 4 ? 1 : 0, tag: "#18" },
              { path: PATH_A, u: Math.min(0.48, prog(f, tBreak - 24, 22) * 0.48), show: f > tBreak - 24 && ar <= 0 ? 1 : 0, tag: "#19" },
              { path: PATH_AROUND, u: ar, show: ar > 0 ? 1 : 0, tag: "#19" },
            ]} />
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 660, width: 820, display: "flex", flexWrap: "wrap", gap: 14 }}>
        <Chip text={`HOP ${Math.max(1, hopsDone)} OF 4`} p={f > tHop - 6 ? 1 : 0.35} solid={world > 0.5} size={24} />
        <span style={{ opacity: Math.max(0.3, Math.min(1, diffP)) }}><Chip text="DIFFERENT ROADS" col={c.alt} p={Math.max(0.3, diffP)} size={24} /></span>
        <span style={{ opacity: Math.min(1, brk) }}><RedTag text="ROAD BROKEN ✗" p={brk} size={24} /></span>
        <span style={{ opacity: Math.max(0.3, Math.min(1, arP)) }}><Chip text="GO AROUND ✓" p={Math.max(0.3, arP)} solid={arP > 0.5} size={24} /></span>
      </div>
    </div>
  );
};

const TwistBoard: React.FC<BP> = ({ f, w }) => {
  const base = 2700;
  const tBut = w("twist", "but"), tOut = w("twist", "out"), tLost = w("twist", "lost"), tScr = w("twist", "scrambled");
  const arrivals = [{ n: 3 }, { n: 1 }, { n: 4 }];
  const arr = (k: number) => prog(f, tBut + 8 + k * 12, 14);
  const out = pop(f, tOut - 3, 220, 12);
  const lost = pop(f, tLost - 3, 220, 12);
  const scr = prog(f, tScr - 4, 14);
  const scrP = pop(f, tScr - 3, 220, 12);
  return (
    <div style={{ position: "absolute", left: 0, top: base, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 820, height: 250, ...card(0.1 + 0.4 * Math.min(1, out), c.red), padding: "22px 30px", boxSizing: "border-box" }}>
        <Mono size={22} color={c.muted} weight={700} spacing={3}>FRIEND'S PHONE RECEIVES</Mono>
        <div style={{ display: "flex", gap: 18, marginTop: 24, alignItems: "center" }}>
          {arrivals.map((a, k) => {
            const p = arr(k);
            return (
              <div key={k} style={{ width: 150, height: 110, borderRadius: 14, background: k === 0 ? c.alt : c.accent, opacity: p, transform: `translateX(${(1 - p) * 300}px)`, boxShadow: `0 0 14px ${alpha(c.accent, 0.6)}`, position: "relative" }}>
                <svg width={150} height={110} viewBox="0 0 150 110" style={{ position: "absolute" }}><path d="M3 4 L75 56 L147 4" fill="none" stroke={brand.t.code} strokeWidth={4} /></svg>
                <div style={{ position: "absolute", left: 0, right: 0, bottom: 6, textAlign: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 30, color: brand.t.code }}>piece {a.n}</div>
              </div>
            );
          })}
          <div style={{ width: 150, height: 110, borderRadius: 14, border: `3px dashed ${lost > 0.5 ? c.red : ink(0.2)}`, display: "flex", alignItems: "center", justifyContent: "center", opacity: Math.max(0.3, Math.min(1, lost)) }}>
            <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28, color: lost > 0.5 ? c.red : c.muted }}>piece 2?</span>
          </div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 310, width: 820, height: 420, ...card(0.1 + 0.45 * Math.min(1, scrP), c.red), display: "flex", alignItems: "center", gap: 30, padding: "0 32px", boxSizing: "border-box" }}>
        <div style={{ transform: `rotate(${Math.sin(f / 3) * 1.2 * Math.min(1, scrP)}deg)` }}>
          <Photo w={430} scramble={scr} missing={lost > 0.5 ? [6] : []} />
        </div>
        <div style={{ display: "flex", flexDirection: "column", gap: 16 }}>
          <span style={{ opacity: Math.max(0.3, Math.min(1, out)) }}><RedTag text="OUT OF ORDER" p={Math.max(0.3, out)} size={24} /></span>
          <span style={{ opacity: Math.max(0.3, Math.min(1, lost)) }}><RedTag text="1 LOST" p={Math.max(0.3, lost)} size={24} /></span>
          <span style={{ opacity: Math.max(0.3, Math.min(1, scrP)) }}><RedTag text="SCRAMBLED ✗" p={Math.max(0.3, scrP)} size={24} /></span>
        </div>
      </div>
    </div>
  );
};

const Step4: React.FC<BP> = ({ f, w }) => {
  const base = 3600;
  const tNum = w("step4", "number"), tIn = w("step4", "in"), tSent = w("step4", "sent"), tTcp = w("step4", "tcp"), t2k = w("step4", "2000"), tOne = w("step4", "one");
  const num = (k: number) => pop(f, tNum - 3 + k * 3, 220, 12);
  const sort = prog(f, tIn - 4, 18);
  const resend = prog(f, tSent - 6, 14);
  const resP = pop(f, tSent - 3, 220, 12);
  const tcp = pop(f, tTcp - 3, 220, 12);
  const c2k = pop(f, t2k - 3, 220, 12);
  const one = prog(f, tOne - 4, 12);
  const inArr = prog(f, w("step4", "each") - 3, 12);
  // arrival order 3,1,4 -> sorted slots 1,_,3,4 ; #2 drops in on "sent again"
  const SL = (slot: number) => 60 + 30 + slot * 196;
  const items = [{ n: 3, from: 0, to: 2 }, { n: 1, from: 1, to: 0 }, { n: 4, from: 2, to: 3 }];
  return (
    <div style={{ position: "absolute", left: 0, top: base, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 60, width: 820, height: 240, ...card(0.2) }} />
      {[0, 1, 2, 3].map((s) => (
        <div key={s} style={{ position: "absolute", left: SL(s), top: 100, width: 170, height: 120, borderRadius: 14, border: `2px dashed ${ink(0.18)}` }} />
      ))}
      {items.map((it) => {
        const x = lerp(SL(it.from), SL(it.to), sort);
        const p = num(it.n);
        return (
          <div key={it.n} style={{ position: "absolute", left: x + (1 - inArr) * 260, top: 100, width: 170, height: 120, borderRadius: 14, background: c.accent, opacity: inArr, boxShadow: `0 0 14px ${alpha(c.accent, 0.6)}` }}>
            <svg width={170} height={120} viewBox="0 0 170 120" style={{ position: "absolute" }}><path d="M3 4 L85 60 L167 4" fill="none" stroke={brand.t.code} strokeWidth={4} /></svg>
            <div style={{ position: "absolute", left: -10, top: -18, opacity: Math.min(1, p), transform: `scale(${lerp(0.6, 1, Math.min(1, p))})`, background: brand.t.code, border: `2px solid ${c.accent}`, borderRadius: 12, padding: "2px 12px", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, color: c.accent }}>#{it.n}</div>
          </div>
        );
      })}
      <div style={{ position: "absolute", left: SL(1), top: lerp(-110, 100, resend), width: 170, height: 120, borderRadius: 14, background: c.accent, opacity: resend, boxShadow: `0 0 24px ${alpha(c.accent, 0.9)}` }}>
        <svg width={170} height={120} viewBox="0 0 170 120" style={{ position: "absolute" }}><path d="M3 4 L85 60 L167 4" fill="none" stroke={brand.t.code} strokeWidth={4} /></svg>
        <div style={{ position: "absolute", left: -10, top: -18, background: brand.t.code, border: `2px solid ${c.accent}`, borderRadius: 12, padding: "2px 12px", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, color: c.accent }}>#2</div>
      </div>
      <div style={{ position: "absolute", left: 90, top: 236, display: "flex", gap: 12 }}>
        <span style={{ opacity: Math.max(0.3, sort) }}><Chip text="IN ORDER ✓" p={Math.max(0.3, sort)} solid={sort > 0.5} size={22} /></span>
        <span style={{ opacity: Math.max(0.3, Math.min(1, resP)) }}><Chip text="LOST ONE SENT AGAIN ✓" p={Math.max(0.3, resP)} solid={resP > 0.5} size={22} /></span>
      </div>
      {/* TCP card + photo + counter */}
      <div style={{ position: "absolute", left: 60, top: 320, width: 820, height: 140, ...card(Math.min(1, tcp) * 0.5), display: "flex", alignItems: "center", gap: 26, padding: "0 30px", boxSizing: "border-box", opacity: Math.max(0.3, Math.min(1, tcp)), transform: `scale(${lerp(0.95, 1, Math.min(1, tcp))})` }}>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 78, color: c.accent, letterSpacing: -2 }}>TCP</div>
        <div style={{ display: "flex", flexDirection: "column", gap: 6 }}>
          <Mono size={24} color={c.text} weight={700} spacing={1}>puts packets back in order</Mono>
          <Mono size={24} color={c.text} weight={700} spacing={1}>+ asks for lost ones again</Mono>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 480, width: 820, height: 240, ...card(0.15 + 0.5 * one), display: "flex", alignItems: "center", gap: 30, padding: "0 30px", boxSizing: "border-box" }}>
        <div style={{ boxShadow: one > 0.5 ? `0 0 30px ${alpha(c.accent, 0.6)}` : "none", borderRadius: 14 }}>
          <Photo w={290} scramble={1 - one} missing={[]} />
        </div>
        <div style={{ opacity: Math.max(0.3, Math.min(1, c2k)) }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 70, color: c2k > 0.5 ? c.accent : ink(0.4), letterSpacing: -3, lineHeight: 1 }}>2,000</div>
          <Mono size={24} color={c.text} weight={700} spacing={2}>OF 2,000 PACKETS ✓</Mono>
        </div>
      </div>
    </div>
  );
};

/* ------------------------------------------------------------- 09 save */
export const Save: React.FC = () => {
  const s0 = sceneOf("save").startFrame;
  return <SaveForInterview at={wf("save", "save") - s0} />;
};

/* ------------------------------------------------------------- 10 recap */
export const Recap: React.FC = () => {
  const f = useCurrentFrame();
  // rendered 14 frames ahead so the card + first row are in on the first recap frame; rows follow every 12 frames
  const s0 = sceneOf("recap").startFrame - 14;
  const t = (word: string) => wf("recap", word) - s0;
  const tFour = t("four");
  const bar = pop(f, 6, 180, 14);
  const ok = pop(f, tFour - 4, 220, 11);
  return (
    <>
      <InterviewSayThis
        items={[
          { title: "1. Label each packet", sub: "IP address: to + from", at: Math.min(t("label") - 6, 8) },
          { title: "2. Hop router to router", sub: "table says: next hop only", at: Math.min(t("hop") - 6, 20) },
          { title: "3. Take any open road", sub: "road broken? go around", at: Math.min(t("any") - 6, 32) },
          { title: "4. Number them, rebuild", sub: "TCP: reorder + resend lost", at: Math.min(t("number") - 6, 44) },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1010, height: 190, ...card(0.1 + Math.min(1, ok) * 0.5), padding: "20px 32px", boxSizing: "border-box", opacity: Math.min(1, bar), transform: `scale(${lerp(0.94, 1, Math.min(1, bar))})`, display: "flex", alignItems: "center", gap: 26 }}>
        <div style={{ borderRadius: 14, overflow: "hidden", flexShrink: 0 }}><Photo w={190} /></div>
        <div style={{ display: "flex", alignItems: "center", gap: 14, opacity: lerp(0.45, 1, Math.min(1, ok)) }}>
          <Svg d={I.check} col={c.accent} size={44} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 42, color: c.text, lineHeight: 1.1 }}>Four steps,<br /><span style={{ color: c.accent }}>2,000 packets, one photo</span></span>
        </div>
      </div>
    </>
  );
};

/* -------------------------------------------------------------- 11 edge */
export const Edge: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("edge").startFrame;
  const tLoop = wf("edge", "loop") - s0, tC = wf("edge", "comment") - s0;
  const loopOn = prog(f, tLoop - 4, 10);
  const nodes = [{ x: 200, y: 70 }, { x: 420, y: 230 }, { x: 640, y: 70 }];
  const tGo = wf("edge", "what") - s0 - 4;
  const per = 36;
  const g = Math.max(0, f - tGo);
  const u = ((g % per) / per) * 3;
  const i = Math.floor(u) % 3, t = u - Math.floor(u);
  const a = nodes[i], b = nodes[(i + 1) % 3];
  const px = lerp(a.x, b.x, t), py = lerp(a.y, b.y, t);
  const laps = Math.floor(g / 12) + 1;
  const cnt = pop(f, tGo, 220, 12);
  return (
    <>
      <CliffhangerCard question="What if a packet gets stuck in a *loop* forever?" at={8} promptAt={tC - 2} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 920, height: 320, ...card(0.1 + 0.4 * loopOn, c.amber), overflow: "hidden" }}>
        <svg width={840} height={320} viewBox="0 0 840 320" style={{ position: "absolute", left: 60, top: 20 }}>
          {nodes.map((n, k) => {
            const m = nodes[(k + 1) % 3];
            return <line key={k} x1={n.x} y1={n.y} x2={m.x} y2={m.y} stroke={loopOn > 0.5 ? c.amber : ink(0.25)} strokeWidth={5} strokeDasharray="14 10" strokeDashoffset={-f * 2} />;
          })}
          {nodes.map((n, k) => <circle key={k} cx={n.x} cy={n.y} r={34} fill={brand.t.code} stroke={alpha(c.text, 0.55)} strokeWidth={3} />)}
          <rect x={px - 22} y={py - 15} width={44} height={30} rx={6} fill={c.accent} style={{ filter: `drop-shadow(0 0 10px ${c.accent})` }} />
        </svg>
        <div style={{ position: "absolute", left: 28, top: 22, opacity: Math.min(1, cnt) }}><span style={{ ...plate(c.amber), padding: "6px 12px", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, color: c.amber }}>HOPS: {laps}</span></div>
      </div>
    </>
  );
};

/* --------------------------------------------------------------- 12 cta */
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
      <CtaScene kicker="12 / YOUR TURN" line1="Could you explain" accent="packet routing?" typedText="label, hop, TCP" tComment={tC} tFollow={tF} />
    </>
  );
};
