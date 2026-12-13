import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { CtaScene, Headline } from "../../../shared/Kit";
import { AnalogyCard, Camera, CliffhangerCard, HookStage, SaveForInterview } from "../../../shared/ReelUpgrades";
import { InterviewSayThis, StampSlam } from "../../../shared/styles";
import { sceneOf, wf } from "../timeline";
import { Bit, Chip, FLASHLIGHT, I, Node, plate, RedTag, Svg, Wave } from "./Parts";

const c = brand.color;
const m1 = (x: number) => Math.min(1, x);
const ghostOp = (g: number, p: number, lo = 0.35) => Math.max(lo * g, m1(p));

/* ---------------------------------------------------------------- hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const tWifi = wf("hook", "wifi");
  const tBil = wf("hook", "billion");
  const ok = pop(f, tWifi - 3, 220, 12);
  const cnt = pop(f, tBil - 3, 220, 12);
  const bits = ["1", "0", "1", "1", "0"];
  const t24 = wf("hook", "24");
  const land = f < t24 ? 0 : Math.max(0, 1 - Math.abs(f - t24 - 6) / 16);
  return (
    <HookStage title="How WiFi" accent="works" number={"2.4\u202FGHz"} label="= WIGGLES A SECOND" sub="2.4 billion">
      {/* number-land flash (own overlay instead of HookStage's scale bump, so "2.4 GHz" never touches its label) */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 190, borderRadius: 26, pointerEvents: "none", border: `3px solid ${alpha(c.accent, 0.9 * land)}`, boxShadow: `0 0 ${50 * land}px ${alpha(c.accent, 0.55 * land)}, inset 0 0 ${40 * land}px ${alpha(c.accent, 0.25 * land)}` }} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 660, height: 560, ...card(0.25), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 30, top: 60 }}><Node d={I.router} label="ROUTER" glow={0.5 + 0.4 * Math.sin(f / 5)} /></div>
        <div style={{ position: "absolute", left: 610, top: 60 }}><Node d={I.phone} label="PHONE" glow={0.3 + 0.5 * ok} /></div>
        <div style={{ position: "absolute", left: 225, top: 75 }}>
          <Wave w={385} h={120} cycles={5} phase={f * 0.55} sw={5} />
        </div>
        {bits.map((b, k) => {
          const u = ((f * 4 + k * 78) % 390) / 390;
          return (
            <div key={k} style={{ position: "absolute", left: 225 + u * 340, top: 205, opacity: Math.min(1, u * 6, (1 - u) * 6) }}>
              <Bit v={b} size={26} />
            </div>
          );
        })}
        <div style={{ position: "absolute", left: 40, top: 320, display: "flex", gap: 14, alignItems: "center" }}>
          <span style={{ ...plate(c.accent), padding: "6px 14px", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, color: c.accent, opacity: Math.max(0.45, m1(cnt)) }}>↕ 2.4 BILLION / SECOND</span>
          <Mono size={24} color={c.muted} weight={700} spacing={2}>up and down</Mono>
        </div>
        <div style={{ position: "absolute", left: 40, top: 420, opacity: Math.max(0.3, m1(ok)) }}>
          <Chip text="✓ CONNECTED · NO CABLE" p={Math.max(0.3, ok)} solid={ok > 0.5} size={30} />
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
  const tCable = w("problem", "cable"), tVideo = w("problem", "video"), tStreams = w("problem", "streams");
  const tAir = w("problem", "air"), tRadio = w("problem", "radio"), tLight = w("problem", "light"), tCant = w("problem", "cant");
  const tOnes = w("question", "ones"), tWave = w("question", "wave"), tOnly = w("question", "only"), tLets = w("question", "lets");
  const h1 = Math.min(prog(f, -4, 8), 1 - prog(f, qS - 5, 4));
  const h2 = prog(f, qS - 1, 6);
  const base = pop(f, -2, 200, 14);
  const noCable = pop(f, tCable - 3, 220, 12);
  const vid = pop(f, tVideo - 3, 220, 12);
  const play = prog(f, tStreams - 2, 120, (x) => x);
  const air = pop(f, tAir - 3, 200, 13);
  const radio = pop(f, tRadio - 3, 220, 12);
  const light = pop(f, tLight - 3, 220, 12);
  const cant = pop(f, tCant - 3, 220, 12);
  const ones = pop(f, tOnes - 3, 200, 13);
  const wave = prog(f, tWave - 4, 16);
  const only = pop(f, tOnly - 3, 220, 12);
  const tiles = (k: number) => pop(f, tLets - 4 + k * 4, 220, 13);
  const spectrum = [
    { l: "RADIO", col: c.accent, wd: 300 },
    { l: "MICRO", col: alpha(c.accent, 0.5), wd: 160 },
    { l: "INFRA", col: ink(0.25), wd: 130 },
    { l: "LIGHT", col: "linear-gradient(90deg,#ff4d4d,#ffd84d,#4dff88,#4dc3ff,#9a6bff)", wd: 150 },
  ];
  return (
    <>
      <Headline kicker="THE PROBLEM" title="No cable," accent="just air" p={h1} />
      <Headline kicker="THE PUZZLE" title="Bits on a" accent="wave?" p={h2} />
      <Camera keys={[{ at: 0, x: 540, y: 445 }, { at: tAir - 8, x: 540, y: 435, zoom: 1.01 }, { at: qS - 8, x: 540, y: 1345 }]}>
        {/* problem board */}
        <div style={{ position: "absolute", left: 60, top: 30, width: 820, height: 300, ...card(0.15 + 0.3 * m1(vid)), opacity: m1(base), transform: `scale(${lerp(0.95, 1, m1(base))})` }}>
          <div style={{ position: "absolute", left: 24, top: 34 }}><Node d={I.phone} label="PHONE" size={130} glow={0.3} /></div>
          <div style={{ position: "absolute", left: 30, top: 230, opacity: m1(noCable) }}>
            <span style={{ display: "inline-flex", alignItems: "center", gap: 8, ...plate(c.red), padding: "4px 12px" }}>
              <Svg d={I.cable} col={c.red} size={26} sw={2.4} />
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, color: c.red }}>NO CABLE</span>
            </span>
          </div>
          <div style={{ position: "absolute", left: 250, top: 40, width: 530, height: 220, borderRadius: 18, background: brand.t.code, border: `2px solid ${vid > 0.5 ? alpha(c.accent, 0.7) : ink(0.12)}`, opacity: ghostOp(1, vid, 0.35), overflow: "hidden" }}>
            <div style={{ position: "absolute", left: 220, top: 50, transform: `scale(${1 + 0.06 * Math.sin(f / 5) * m1(vid)})` }}><Svg d={I.play} col={c.accent} size={90} fill={alpha(c.accent, 0.25)} /></div>
            <div style={{ position: "absolute", left: 24, right: 24, bottom: 24, height: 12, borderRadius: 6, background: ink(0.12) }}>
              <div style={{ width: `${8 + 90 * play}%`, height: "100%", borderRadius: 6, background: c.accent, boxShadow: `0 0 10px ${alpha(c.accent, 0.7)}` }} />
            </div>
            <div style={{ position: "absolute", left: 24, top: 16 }}><Mono size={20} color={play > 0 ? c.accent : c.muted} weight={700} spacing={2}>{play > 0 ? "● STREAMING" : "VIDEO"}</Mono></div>
          </div>
        </div>
        <div style={{ position: "absolute", left: 60, top: 360, width: 820, height: 250, ...card(0.1 + 0.4 * m1(radio)), padding: "24px 32px", boxSizing: "border-box", opacity: Math.max(0.35, m1(air)) }}>
          <div style={{ display: "flex", alignItems: "center", gap: 26 }}>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 92, color: air > 0.5 ? c.accent : ink(0.35), letterSpacing: -3, lineHeight: 1 }}>AIR</div>
            <span style={{ opacity: m1(radio) }}><Chip text="RADIO WAVES" p={radio} size={28} /></span>
          </div>
          <div style={{ position: "absolute", left: 32, top: 140 }}>
            <Wave w={756} h={80} cycles={8} phase={f * 0.45} reveal={prog(f, tAir - 4, 20)} sw={4} />
          </div>
        </div>
        <div style={{ position: "absolute", left: 60, top: 640, width: 820, height: 200, ...card(0.1 + 0.3 * m1(cant)), padding: "22px 30px", boxSizing: "border-box", opacity: Math.max(0.35, m1(light)) }}>
          <Mono size={20} color={c.muted} weight={700} spacing={3}>SAME KIND OF WAVE</Mono>
          <div style={{ display: "flex", gap: 6, marginTop: 16 }}>
            {spectrum.map((s, k) => {
              const hi = k === 0 ? cant > 0.5 : k === 3 ? light > 0.5 : false;
              return (
                <div key={s.l} style={{ width: s.wd, height: 58, borderRadius: 12, background: s.col, opacity: hi ? 1 : 0.45, display: "flex", alignItems: "center", justifyContent: "center", boxShadow: hi ? `0 0 18px ${alpha(c.accent, 0.6)}` : "none" }}>
                  <Mono size={20} color={k === 0 ? c.bg : "#0B0B0B"} weight={700} spacing={2}>{s.l}</Mono>
                </div>
              );
            })}
          </div>
          <div style={{ position: "absolute", left: 30, bottom: 16, display: "flex", alignItems: "center", gap: 12, opacity: m1(cant) }}>
            <Svg d={I.eyeOff} col={c.red} size={32} sw={2.2} />
            <RedTag text="YOUR EYES CAN'T SEE RADIO" p={cant} size={20} />
          </div>
          <div style={{ position: "absolute", right: 34, bottom: 22, opacity: m1(light) }}><Mono size={20} color={c.text} weight={700} spacing={2}>← like light</Mono></div>
        </div>

        {/* puzzle board */}
        <div style={{ position: "absolute", left: 60, top: 930, width: 820, height: 560, ...card(0.2 + 0.3 * m1(only)), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 30 }}>
          <div style={{ display: "flex", gap: 12 }}>
            {["0", "1", "1", "0", "1"].map((b, k) => <Bit key={k} v={b} p={Math.max(0.3, pop(f, tOnes - 3 + k * 3, 220, 12))} size={36} />)}
          </div>
          <div style={{ display: "flex", alignItems: "center", gap: 30 }}>
            <div style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 150, color: c.accent, lineHeight: 0.8, opacity: Math.max(0.3, m1(ones)), transform: `scale(${1 + 0.05 * Math.sin(f / 6)})` }}>?</div>
            <Wave w={420} h={100} cycles={4} phase={f * 0.5} reveal={Math.max(0.15, wave)} sw={5} />
          </div>
          <div style={{ display: "flex", gap: 40, alignItems: "flex-end" }}>
            <Node d={I.phone} label="NOT ME" size={100} col={only > 0.5 ? c.muted : c.accent} dim={only > 0.5 ? 0.45 : 1} />
            <Node d={I.phone} label="YOUR PHONE" size={130} glow={m1(only)} />
            <Node d={I.phone} label="NOT ME" size={100} col={only > 0.5 ? c.muted : c.accent} dim={only > 0.5 ? 0.45 : 1} />
          </div>
        </div>
        <div style={{ position: "absolute", left: 60, top: 1530, width: 820, display: "flex", gap: 14 }}>
          {["WAVES", "CHANNEL", "TURNS", "KEY"].map((tx, k) => {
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
    { at: w("step1", "changes") - 6, x: 540, y: ROW.s1 + 10, zoom: 1.02 },
    { at: cam("step2", "step"), x: 540, y: ROW.s2 },
    { at: w("step2", "24") - 6, x: 540, y: ROW.s2 - 10, zoom: 1.03 },
    { at: cam("step3", "step"), x: 540, y: ROW.s3 },
    { at: w("step3", "every") - 6, x: 540, y: ROW.s3, zoom: 1.02 },
    { at: cam("twist", "but"), x: 540, y: ROW.tw },
    { at: w("twist", "neighbors") - 6, x: 540, y: ROW.tw - 10, zoom: 1.03 },
    { at: cam("step4", "step"), x: 540, y: ROW.s4 },
    { at: w("step4", "and", 1) - 6, x: 540, y: ROW.s4, zoom: 1.02 },
  ];
  const vis = (from: number, to: number) => Math.min(prog(f, from - 1, 6), 1 - prog(f, to - 5, 4));
  const H = [vis(-6, S("step2")), vis(S("step2"), S("step3")), vis(S("step3"), S("twist")), vis(S("twist"), S("step4")), prog(f, S("step4") - 1, 6)];
  return (
    <>
      <Headline kicker="STEP 1" title="Shape the" accent="wave" p={H[0]} />
      <Headline kicker="STEP 2" title="Pick a" accent="channel" p={H[1]} />
      <Headline kicker="STEP 3" title="Take" accent="turns" p={H[2]} />
      <Headline kicker="THE CATCH" title="Walls don't" accent="stop it" p={H[3]} />
      <Headline kicker="STEP 4" title="Lock it with a" accent="key" p={H[4]} />
      <Camera keys={keys}>
        <Step1 f={f} w={w} />
        <Step2 f={f} w={w} />
        <Step3 f={f} w={w} />
        <Twist f={f} w={w} />
        <Step4 f={f} w={w} />
      </Camera>
      <StampSlam text="YOUR WIFI ✓" at={w("step4", "wifi", 1) - 2} rotate={-6} top={1205} />
    </>
  );
};

const Step1: React.FC<BP> = ({ f, w }) => {
  const at = w("step1", "step") + 2;
  const tBlink = w("step1", "blink"), tOff = w("step1", "off"), tRead = w("step1", "read"), tRouter = w("step1", "router");
  const tChanges = w("step1", "changes"), tHeight = w("step1", "height"), tTiming = w("step1", "timing"), tPattern = w("step1", "pattern"), tOnes = w("step1", "ones");
  const ghost = prog(f, 0, 10);
  const blinkOn = f >= tBlink - 2;
  const seq = [1, 0, 1, 1];
  const slot = blinkOn ? Math.floor((f - tBlink + 2) / 9) % 6 : -1;
  const lit = slot >= 0 && slot < 4 ? seq[slot] === 1 : false;
  const msg = pop(f, tRead - 3, 220, 12);
  const router = pop(f, tRouter - 3, 200, 13);
  const morph = prog(f, tChanges - 2, 18);
  const hP = pop(f, tHeight - 3, 220, 12), tP = pop(f, tTiming - 3, 220, 12);
  const segAmp = [1, 0.45, 1, 0.45];
  const segShift = [0, 0, Math.PI, Math.PI];
  const ampFn = (u: number) => 52 * lerp(0.75, segAmp[Math.min(3, Math.floor(u * 4))], morph * m1(hP > 0 ? 1 : 0.5));
  const shiftFn = (u: number) => segShift[Math.min(3, Math.floor(u * 4))] * (tP > 0 ? m1(tP) : 0);
  const codes = ["11", "01", "10", "00"];
  return (
    <div style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 890 }}>
      <AnalogyCard paths={FLASHLIGHT} label="REAL-LIFE ANALOGY: FLASHLIGHT" real="Blink a *flashlight* to send a message" tech="The *router* does it with radio waves" at={Math.min(at, 0)} techAt={tRouter - 2} top={40} />
      <div style={{ position: "absolute", left: 60, top: 378, width: 820, height: 150, ...card(0.1 + 0.4 * (lit ? 1 : 0)), padding: "0 30px", boxSizing: "border-box", display: "flex", alignItems: "center", gap: 26, opacity: Math.max(0.35 * ghost, blinkOn ? 1 : 0) }}>
        <div style={{ position: "relative", width: 170, height: 110 }}>
          <Svg d={FLASHLIGHT.slice(0, 2).join("")} col={c.accent} size={110} />
          <div style={{ position: "absolute", left: 80, top: 15, width: 90, height: 80, background: `radial-gradient(ellipse at left, ${alpha(c.accent, lit ? 0.85 : 0)}, transparent 70%)` }} />
        </div>
        <div style={{ display: "flex", gap: 12 }}>
          {seq.map((b, k) => {
            const shown = slot >= k || (blinkOn && f > tBlink + 40);
            return (
              <div key={k} style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 6, opacity: shown ? 1 : 0.3 }}>
                <Mono size={20} color={b ? c.accent : c.muted} weight={700} spacing={2}>{b ? "ON" : "OFF"}</Mono>
                <Bit v={String(b)} size={28} col={b ? c.accent : ink(0.4)} p={shown ? 1 : 0.6} />
              </div>
            );
          })}
        </div>
        <div style={{ marginLeft: "auto", opacity: m1(msg) }}><Chip text={f > tOff ? "MESSAGE ✓" : "…"} p={msg} size={24} /></div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 545, width: 820, height: 315, ...card(0.1 + 0.35 * m1(router)), opacity: Math.max(0.35 * ghost, m1(router)) }}>
        <div style={{ position: "absolute", left: 20, top: 26 }}><Node d={I.router} label="ROUTER" size={110} glow={0.4 + 0.3 * Math.sin(f / 6)} /></div>
        <div style={{ position: "absolute", left: 190, top: 40 }}>
          <Wave w={590} h={130} cycles={8} phase={f * 0.35} amp={ampFn} shift={shiftFn} sw={5} />
        </div>
        <div style={{ position: "absolute", left: 190, top: 190, width: 590, display: "flex" }}>
          {codes.map((cd, k) => (
            <div key={cd} style={{ flex: 1, display: "flex", justifyContent: "center", borderLeft: k ? `2px dashed ${ink(0.15)}` : "none" }}>
              <Bit v={cd} size={26} p={Math.max(0.25, pop(f, tPattern - 3 + k * 4, 220, 12))} />
            </div>
          ))}
        </div>
        <div style={{ position: "absolute", left: 24, bottom: 18, display: "flex", gap: 14 }}>
          <span style={{ opacity: Math.max(0.3, m1(hP)) }}><Chip text="↕ HEIGHT" p={Math.max(0.3, hP)} size={22} solid={hP > 0.5} /></span>
          <span style={{ opacity: Math.max(0.3, m1(tP)) }}><Chip text="↔ TIMING" p={Math.max(0.3, tP)} size={22} solid={tP > 0.5} /></span>
          <span style={{ opacity: m1(pop(f, tOnes - 3, 220, 12)) }}><Mono size={22} color={c.text} weight={700} spacing={1}>= ONES AND ZEROS</Mono></span>
        </div>
      </div>
    </div>
  );
};

const Step2: React.FC<BP> = ({ f, w }) => {
  const tChan = w("step2", "channel"), tLane = w("step2", "lane"), t24 = w("step2", "24"), tWalls = w("step2", "walls"), tCrowd = w("step2", "crowded");
  const t5 = w("step2", "5"), tFast = w("step2", "faster"), tReach = w("step2", "reach");
  const ghost = prog(f, w("step2", "step") - 12, 10);
  const road = pop(f, tChan - 3, 200, 13);
  const lane = pop(f, tLane - 3, 220, 12);
  const b24 = pop(f, t24 - 3, 200, 13), walls = pop(f, tWalls - 3, 220, 12), crowd = pop(f, tCrowd - 3, 220, 12);
  const b5 = pop(f, t5 - 3, 200, 13), fast = prog(f, tFast - 3, 14), reach = prog(f, tReach - 3, 14);
  const lanes = ["CH 1", "CH 6", "CH 11"];
  const Bar: React.FC<{ label: string; v: number; col?: string }> = ({ label, v, col = c.accent }) => (
    <div style={{ display: "flex", alignItems: "center", gap: 12, marginTop: 14 }}>
      <Mono size={20} color={c.muted} weight={700} spacing={2} style={{ width: 90 }}>{label}</Mono>
      <div style={{ flex: 1, height: 18, borderRadius: 9, background: ink(0.1) }}>
        <div style={{ width: `${v * 100}%`, height: "100%", borderRadius: 9, background: col, boxShadow: `0 0 10px ${alpha(col, 0.6)}` }} />
      </div>
    </div>
  );
  return (
    <div style={{ position: "absolute", left: 0, top: 900, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 820, height: 270, ...card(0.1 + 0.35 * m1(road)), padding: "20px 26px", boxSizing: "border-box", opacity: Math.max(0.35 * ghost, m1(road)) }}>
        <Mono size={20} color={c.muted} weight={700} spacing={3}>CHANNELS = LANES</Mono>
        {lanes.map((l, k) => {
          const y = 52 + k * 66;
          const hi = k === 1 && lane > 0.5;
          return (
            <div key={l} style={{ position: "absolute", left: 26, right: 26, top: y, height: 54, borderRadius: 12, background: hi ? alpha(c.accent, 0.12) : brand.t.code, border: `2px solid ${hi ? c.accent : ink(0.1)}`, overflow: "hidden", opacity: Math.max(0.4, m1(pop(f, tChan - 3 + k * 4, 220, 12))) }}>
              <div style={{ position: "absolute", left: 14, top: 12 }}><Mono size={22} color={hi ? c.accent : c.muted} weight={700} spacing={1}>{l}</Mono></div>
              <div style={{ position: "absolute", left: 120, top: 4 }}>
                <Wave w={600} h={46} cycles={6 + k * 2} phase={f * (0.3 + k * 0.08)} amp={14} sw={3} glow={hi ? 1 : 0} col={hi ? c.accent : ink(0.35)} />
              </div>
            </div>
          );
        })}
      </div>
      <div style={{ position: "absolute", left: 60, top: 330, width: 400, height: 400, ...card(0.1 + 0.4 * m1(b24)), padding: "24px 26px", boxSizing: "border-box", opacity: Math.max(0.35 * ghost, m1(b24)) }}>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 76, color: b24 > 0.5 ? c.accent : ink(0.35), letterSpacing: -3, lineHeight: 1, whiteSpace: "nowrap" }}>2.4 GHz</div>
        <Bar label="RANGE" v={0.9 * m1(b24)} />
        <Bar label="SPEED" v={0.45 * m1(b24)} />
        <div style={{ marginTop: 22, display: "flex", alignItems: "center", gap: 10, opacity: Math.max(0.3, m1(walls)) }}>
          <Svg d={I.wall} col={c.accent} size={40} />
          <Mono size={22} color={c.text} weight={700} spacing={1}>THROUGH WALLS ✓</Mono>
        </div>
        <div style={{ marginTop: 18, opacity: m1(crowd), transform: `translateX(${crowd > 0.2 && f < tCrowd + 12 ? Math.sin(f * 2.2) * 5 : 0}px)` }}><RedTag text="⚠ CROWDED" p={crowd} size={24} col={c.amber} /></div>
      </div>
      <div style={{ position: "absolute", left: 480, top: 330, width: 400, height: 400, ...card(0.1 + 0.4 * m1(b5)), padding: "24px 26px", boxSizing: "border-box", opacity: Math.max(0.35 * ghost, m1(b5)) }}>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 76, color: b5 > 0.5 ? c.alt : ink(0.35), letterSpacing: -3, lineHeight: 1, whiteSpace: "nowrap" }}>5 GHz</div>
        <Bar label="RANGE" v={lerp(0.9, 0.4, reach) * m1(b5)} col={c.alt} />
        <Bar label="SPEED" v={lerp(0.45, 0.95, fast) * m1(b5)} col={c.alt} />
        <div style={{ marginTop: 22, opacity: Math.max(0.3, fast) }}><Mono size={22} color={c.text} weight={700} spacing={1}>FASTER ✓</Mono></div>
        <div style={{ marginTop: 18, opacity: m1(reach) }}><RedTag text="SHORTER REACH" p={reach} size={24} col={c.amber} /></div>
      </div>
    </div>
  );
};

const Step3: React.FC<BP> = ({ f, w }) => {
  const tTurns = w("step3", "turns"), tListen = w("step3", "listens"), tQuiet = w("step3", "quiet"), tTalks = w("step3", "talks");
  const tNot = w("step3", "not"), tWaits = w("step3", "waits"), tAddr = w("step3", "address"), tKeeps = w("step3", "keeps");
  const ghost = prog(f, w("step3", "step") - 12, 10);
  const share = pop(f, w("step3", "devices") - 3, 200, 13);
  const turns = pop(f, tTurns - 3, 220, 12);
  const listen = pop(f, tListen - 3, 220, 12);
  const quiet = f >= tQuiet - 2 && f < tNot - 2;
  const busy = f >= tNot - 2;
  const talk = prog(f, tTalks - 2, 18);
  const wait = pop(f, tWaits - 3, 220, 12);
  const waitMs = busy ? Math.max(1, 9 - Math.floor((f - tWaits) / 5)) : 9;
  const env = pop(f, tAddr - 3, 200, 13);
  const keep = pop(f, tKeeps - 3, 220, 12);
  const devs = [
    { d: I.phone, l: "PHONE", mac: "3C:22" },
    { d: I.laptop, l: "LAPTOP", mac: "A1:07" },
    { d: I.tv, l: "TV", mac: "5E:9B" },
  ];
  const turn = turns > 0.3 && !quiet && !busy ? Math.floor((f - tTurns) / 10) % 3 : busy ? 1 : 0;
  const status = busy ? { t: "AIR: BUSY ✗", col: c.red } : quiet ? { t: "AIR: QUIET ✓", col: c.accent } : { t: "LISTEN FIRST…", col: c.muted };
  return (
    <div style={{ position: "absolute", left: 0, top: 1800, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 820, height: 465, ...card(0.1 + 0.35 * m1(share)), opacity: Math.max(0.35 * ghost, m1(share)), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 330, top: 20 }}><Node d={I.router} label="ROUTER" size={110} glow={0.4} /></div>
        {talk > 0 && !busy ? (
          <div style={{ position: "absolute", left: 160, top: 175, transform: "rotate(-35deg)", transformOrigin: "left center" }}>
            <Wave w={230} h={50} cycles={4} phase={f * 0.6} reveal={talk} amp={16} sw={4} />
          </div>
        ) : null}
        {busy ? (
          <div style={{ position: "absolute", left: 400, top: 175, transform: "rotate(90deg)", transformOrigin: "left center" }}>
            <Wave w={120} h={50} cycles={3} phase={f * 0.6} amp={16} sw={4} col={c.alt} />
          </div>
        ) : null}
        <div style={{ position: "absolute", left: 40, right: 40, top: 250, display: "flex", justifyContent: "space-between" }}>
          {devs.map((d, k) => (
            <Node key={d.l} d={d.d} label={d.l} size={100} glow={turn === k && turns > 0.3 ? 0.9 : 0.1} col={keep > 0.5 && k > 0 ? c.muted : k === 1 && busy ? c.alt : c.accent} dim={keep > 0.5 && k > 0 ? 0.5 : 1} />
          ))}
        </div>
        <div style={{ position: "absolute", left: 24, top: 28, display: "flex", flexDirection: "column", gap: 10, alignItems: "flex-start" }}>
          <span style={{ opacity: Math.max(0.3, m1(turns)) }}><Chip text="TAKE TURNS" p={Math.max(0.3, turns)} size={22} /></span>
          <span style={{ display: "inline-flex", alignItems: "center", gap: 8, ...plate(status.col), padding: "4px 10px", opacity: Math.max(0.3, m1(listen)) }}>
            <Svg d={I.ear} col={status.col} size={24} sw={2.2} />
            <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 18, color: status.col, whiteSpace: "nowrap" }}>{status.t}</span>
          </span>
        </div>
        <div style={{ position: "absolute", left: 24, top: 190, display: "flex", alignItems: "center", gap: 8, ...plate(c.amber), padding: "4px 10px", opacity: m1(wait) }}>
          <Svg d={I.clock} col={c.amber} size={24} sw={2.2} />
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 18, color: c.amber, whiteSpace: "nowrap" }}>PHONE WAITS {waitMs} ms</span>
        </div>
        <div style={{ position: "absolute", right: 24, top: 40, opacity: talk > 0 && !busy ? 1 : 0 }}><Chip text="PHONE TALKS" p={1} size={20} solid /></div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 515, width: 820, height: 340, ...card(0.1 + 0.35 * m1(env)), padding: "22px 28px", boxSizing: "border-box", opacity: Math.max(0.35 * ghost, m1(env)) }}>
        <Mono size={20} color={c.muted} weight={700} spacing={3}>EVERY MESSAGE HAS AN ADDRESS</Mono>
        <div style={{ marginTop: 16, display: "flex", alignItems: "center", gap: 16, transform: `translateX(${lerp(-30, 0, m1(env))}px)` }}>
          <Svg d={I.mail} col={c.accent} size={70} />
          <div style={{ padding: "10px 16px", borderRadius: 12, background: brand.t.code, border: `2px solid ${env > 0.5 ? alpha(c.accent, 0.7) : ink(0.1)}`, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28, color: c.text, whiteSpace: "nowrap" }}>
            <span style={{ color: c.accent }}>TO:</span> PHONE 3C:22
          </div>
        </div>
        <div style={{ marginTop: 22, display: "flex", gap: 14 }}>
          {devs.map((d, k) => {
            const p = pop(f, tKeeps - 3 + k * 4, 220, 12);
            const ok = k === 0;
            return (
              <div key={d.l} style={{ flex: 1, height: 110, borderRadius: 16, background: ok && p > 0.5 ? alpha(c.accent, 0.14) : brand.t.code, border: `2px solid ${ok && p > 0.5 ? c.accent : ink(0.12)}`, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 6, opacity: Math.max(0.35, m1(p)) }}>
                <Mono size={20} color={c.text} weight={700} spacing={2}>{d.l} {d.mac}</Mono>
                <Mono size={22} color={ok ? c.accent : c.muted} weight={700} spacing={2}>{p > 0.5 ? (ok ? "✓ KEEP" : "IGNORE") : "…"}</Mono>
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
};

const Twist: React.FC<BP> = ({ f, w }) => {
  const tWalls = w("twist", "walls"), tNb = w("twist", "neighbors"), tHear = w("twist", "hear"), tEvery = w("twist", "every");
  const ghost = prog(f, w("twist", "but") - 12, 10);
  const wallP = pop(f, tWalls - 3, 200, 13);
  const nb = pop(f, tNb - 3, 220, 12);
  const hear = pop(f, tHear - 3, 220, 12);
  const msg = pop(f, tEvery - 3, 220, 12);
  return (
    <div style={{ position: "absolute", left: 0, top: 2700, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 40, width: 820, height: 430, ...card(0.1 + 0.35 * m1(hear), c.red), opacity: Math.max(0.35 * ghost, 1), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 24, top: 20 }}><Mono size={20} color={c.muted} weight={700} spacing={3}>YOUR HOME</Mono></div>
        <div style={{ position: "absolute", right: 24, top: 20, opacity: Math.max(0.3, m1(nb)) }}><Mono size={20} color={c.muted} weight={700} spacing={3}>NEXT DOOR</Mono></div>
        <div style={{ position: "absolute", left: 30, top: 110 }}><Node d={I.router} label="YOUR ROUTER" size={130} glow={0.5} /></div>
        <div style={{ position: "absolute", left: 375, top: 60, width: 70, height: 330, borderRadius: 10, background: `repeating-linear-gradient(0deg, ${ink(0.22)} 0 26px, ${ink(0.08)} 26px 30px)`, border: `3px solid ${wallP > 0.5 ? c.accent : ink(0.2)}`, boxShadow: wallP > 0.5 ? `0 0 24px ${alpha(c.accent, 0.4)}` : "none" }} />
        <div style={{ position: "absolute", left: 200, top: 150 }}>
          <Wave w={400} h={80} cycles={6} phase={f * 0.5} amp={26} sw={5} reveal={Math.max(0.35, prog(f, tWalls - 6, 18))} />
        </div>
        <div style={{ position: "absolute", left: 590, top: 110, opacity: Math.max(0.3, m1(nb)) }}><Node d={I.laptop} label="NEIGHBOR" size={130} col={hear > 0.5 ? c.red : c.muted} glow={hear > 0.5 ? 0.6 : 0} /></div>
        <div style={{ position: "absolute", left: 470, top: 350, display: "flex", alignItems: "center", gap: 8, ...plate(c.red), padding: "4px 12px", opacity: m1(hear) }}>
          <Svg d={I.ear} col={c.red} size={28} sw={2.2} />
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, color: c.red, whiteSpace: "nowrap" }}>HEARS IT ALL ✗</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 500, width: 820, height: 300, ...card(0.1 + 0.3 * m1(msg), c.red), padding: "24px 30px", boxSizing: "border-box", opacity: Math.max(0.35 * ghost, m1(msg)) }}>
        <Mono size={20} color={c.muted} weight={700} spacing={3}>WHAT THE NEIGHBOR SEES</Mono>
        <div style={{ marginTop: 18, padding: "16px 20px", borderRadius: 14, background: brand.t.code, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: c.text, whiteSpace: "nowrap" }}>“see you at 7 pm”</div>
        <div style={{ marginTop: 22, display: "flex", alignItems: "center", gap: 14 }}>
          <RedTag text="READABLE ✗" p={Math.max(0.3, msg)} size={26} />
          <Mono size={22} color={c.muted} weight={700} spacing={2}>every message, in plain text</Mono>
        </div>
      </div>
    </div>
  );
};

const Step4: React.FC<BP> = ({ f, w }) => {
  const tLock = w("step4", "lock"), tPass = w("step4", "password"), tKey = w("step4", "key"), tScr = w("step4", "scrambled");
  const tNoise = w("step4", "noise"), tAnd = w("step4", "and", 1), tWifi = w("step4", "wifi", 1);
  const ghost = prog(f, w("step4", "step") - 12, 10);
  const lock = pop(f, tLock - 3, 200, 13);
  const pass = pop(f, tPass - 3, 220, 12);
  const key = pop(f, tKey - 3, 220, 12);
  const scr = prog(f, tScr - 3, 16);
  const noise = pop(f, tNoise - 3, 220, 12);
  const pay = pop(f, tAnd - 3, 200, 13);
  const done = pop(f, tWifi - 3, 220, 12);
  const plain = "see you at 7 pm";
  const glyphs = "x9#Qk2!vL@7%zR&";
  const n = Math.floor(scr * plain.length);
  const shown = glyphs.slice(0, n) + plain.slice(n);
  const noiseTxt = Array.from({ length: 14 }).map((_, k) => glyphs[(k * 7 + Math.floor(f / 3)) % glyphs.length]).join("");
  return (
    <div style={{ position: "absolute", left: 0, top: 3600, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 40, width: 820, height: 190, ...card(0.1 + 0.4 * m1(key)), padding: "22px 28px", boxSizing: "border-box", opacity: Math.max(0.35 * ghost, m1(lock)), display: "flex", alignItems: "center", gap: 20 }}>
        <div>
          <Mono size={20} color={c.muted} weight={700} spacing={3}>WIFI PASSWORD</Mono>
          <div style={{ marginTop: 10, height: 64, width: 290, borderRadius: 12, background: brand.t.code, border: `2px solid ${pass > 0.5 ? alpha(c.accent, 0.7) : ink(0.14)}`, display: "flex", alignItems: "center", padding: "0 16px", boxSizing: "border-box" }}>
            <Mono size={30} color={c.text} weight={700} spacing={5}>{"••••••••".slice(0, Math.max(1, Math.floor(8 * prog(f, tPass - 4, 12))))}</Mono>
          </div>
          <div style={{ marginTop: 8, opacity: Math.max(0.3, m1(pass)) }}><Mono size={18} color={c.muted} weight={700} spacing={2}>WPA2 / WPA3</Mono></div>
        </div>
        <Svg d="M5 12h14M13 6l6 6-6 6" col={key > 0.5 ? c.accent : ink(0.3)} size={60} sw={2.4} />
        <div style={{ display: "flex", alignItems: "center", gap: 14, opacity: Math.max(0.3, m1(key)), transform: `scale(${lerp(0.85, 1, m1(key))}) rotate(${(1 - m1(key)) * -20}deg)` }}>
          <Svg d={I.key} col={c.accent} size={96} sw={2} style={{ filter: `drop-shadow(0 0 ${12 * m1(key)}px ${c.accent})` }} />
          <Mono size={24} color={c.text} weight={700} spacing={2}>SECRET KEY</Mono>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 250, width: 820, height: 200, ...card(0.1 + 0.35 * scr), padding: "22px 28px", boxSizing: "border-box", opacity: Math.max(0.35 * ghost, scr > 0 ? 1 : 0) }}>
        <div style={{ display: "flex", alignItems: "center", gap: 12 }}>
          <Svg d={I.lock} col={c.accent} size={36} sw={2.2} />
          <Mono size={20} color={c.muted} weight={700} spacing={3}>EVERY MESSAGE, SCRAMBLED</Mono>
        </div>
        <div style={{ marginTop: 16, padding: "14px 20px", borderRadius: 14, background: brand.t.code, border: `2px solid ${scr > 0.9 ? alpha(c.accent, 0.7) : ink(0.12)}`, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: scr > 0.9 ? c.accent : c.text, whiteSpace: "pre" }}>{shown}</div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 470, width: 820, height: 160, ...card(0.1), padding: "0 28px", boxSizing: "border-box", display: "flex", alignItems: "center", gap: 22, opacity: Math.max(0.35 * ghost, m1(noise)) }}>
        <Svg d={I.laptop} col={c.muted} size={80} />
        <div>
          <Mono size={20} color={c.muted} weight={700} spacing={3}>NEIGHBOR GETS</Mono>
          <div style={{ marginTop: 6, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, color: ink(0.6), whiteSpace: "nowrap" }}>{noiseTxt}</div>
        </div>
        <div style={{ marginLeft: "auto" }}><Chip text="JUST NOISE ✓" p={Math.max(0.3, noise)} size={24} solid={noise > 0.5} /></div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 650, width: 820, height: 150, ...card(0.15 + 0.5 * m1(done)), padding: "0 28px", boxSizing: "border-box", display: "flex", alignItems: "center", gap: 24, opacity: Math.max(0.3 * ghost, m1(pay)) }}>
        <Svg d={I.wifi} col={c.accent} size={80} sw={2.2} style={{ filter: `drop-shadow(0 0 ${14 * m1(done)}px ${c.accent})` }} />
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: c.accent, letterSpacing: -2, whiteSpace: "nowrap" }}>2.4 GHz</div>
        <Mono size={22} color={c.text} weight={700} spacing={2}>2.4 BILLION WIGGLES / S</Mono>
      </div>
    </div>
  );
};

/* ------------------------------------------------------------- save */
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
  const pulse = Math.max(0, 1 - Math.abs(f - t("thats") - 4) / 10);
  return (
    <>
      <InterviewSayThis
        items={[
          { title: "1. Data becomes waves", sub: "height + timing = ones and zeros", at: Math.min(t("waves") - 6, 2) },
          { title: "2. Waves ride a channel", sub: "2.4 GHz goes far · 5 GHz is faster", at: Math.min(t("channel") - 6, 8) },
          { title: "3. Devices take turns", sub: "listen first, then talk", at: Math.min(t("turns", 1) - 6, 14) },
          { title: "4. A key scrambles it", sub: "made from your WiFi password", at: Math.min(t("key") - 6, 20) },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1010, height: 190, ...card(0.1 + m1(ok) * 0.5), padding: "20px 32px", boxSizing: "border-box", opacity: m1(bar), transform: `scale(${lerp(0.94, 1, m1(bar))})`, display: "flex", alignItems: "center", gap: 26 }}>
        <div style={{ transform: `scale(${1 + 0.12 * pulse})`, filter: `drop-shadow(0 0 ${8 + 18 * pulse}px ${c.accent})` }}><Svg d={I.wifi} col={c.accent} size={110} sw={2} /></div>
        <div style={{ display: "flex", alignItems: "center", gap: 14, opacity: lerp(0.45, 1, m1(ok)) }}>
          <Svg d={I.check} col={c.accent} size={44} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 46, color: c.text, lineHeight: 1.1 }}>Four steps,<br /><span style={{ color: c.accent }}>and that's WiFi</span></span>
        </div>
        <div style={{ display: "flex", gap: 10 }}>
          {["waves", "channel", "turns", "key"].map((wd, k) => {
            const p = pop(f, (wd === "turns" ? t(wd, 1) : t(wd)) - 2, 220, 12);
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
  const tWhat = wf("edge", "what") - s0, tSame = wf("edge", "same") - s0, tC = wf("edge", "comment") - s0;
  const vis = pop(f, tWhat - 4, 200, 13);
  const clash = pop(f, tSame - 3, 220, 12);
  const on = clash > 0.5;
  const shake = on && f < tSame + 14 ? Math.sin(f * 2.2) * 5 : 0;
  return (
    <>
      <CliffhangerCard question="What if your neighbor's WiFi uses the *same channel*?" at={0} promptAt={tC - 2} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 960, height: 290, ...card(0.1 + 0.35 * (on ? 1 : 0), c.amber), overflow: "hidden", opacity: Math.max(0.3, m1(vis)), transform: `translateX(${shake}px)` }}>
        <div style={{ position: "absolute", left: 30, top: 34 }}><Node d={I.router} label="YOU" size={110} /></div>
        <div style={{ position: "absolute", left: 640, top: 34 }}><Node d={I.router} label="NEIGHBOR" size={110} col={on ? c.amber : c.muted} glow={on ? 0.5 : 0} /></div>
        <div style={{ position: "absolute", left: 180, top: 60 }}><Wave w={230} h={60} cycles={4} phase={f * 0.5} amp={18} sw={4} /></div>
        <div style={{ position: "absolute", left: 420, top: 60, transform: "scaleX(-1)" }}><Wave w={230} h={60} cycles={4} phase={f * 0.5} amp={18} sw={4} col={on ? c.amber : ink(0.3)} glow={on ? 1 : 0} /></div>
        <div style={{ position: "absolute", left: 30, bottom: 24, display: "flex", gap: 12, opacity: on ? 1 : 0.3 }}>
          <RedTag text="BOTH ON CH 6" p={1} size={22} col={c.amber} />
          <RedTag text="WAVES CLASH · SLOW" p={1} size={22} col={c.amber} />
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
      <CtaScene kicker="YOUR TURN" line1="Could you explain" accent="WiFi?" typedText="waves, channel, key" tComment={tC} tFollow={tF} />
    </>
  );
};

