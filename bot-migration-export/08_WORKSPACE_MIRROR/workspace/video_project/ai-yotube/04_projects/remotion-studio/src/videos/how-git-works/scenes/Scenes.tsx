import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { CtaScene, Headline } from "../../../shared/Kit";
import { AnalogyCard, Camera, CliffhangerCard, HookStage, SaveForInterview } from "../../../shared/ReelUpgrades";
import { InterviewSayThis, StampSlam } from "../../../shared/styles";
import { sceneOf, wf } from "../timeline";
import { ArrowL, CAMERA, Chip, CommitBox, FileTile, H, Hash, I, plate, Ptr, RedTag, short, Svg } from "./Parts";

const c = brand.color;
const m1 = (x: number) => Math.min(1, x);

/* ---------------------------------------------------------------- hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const t40 = wf("hook", "40");
  const tGit = wf("hook", "git");
  const tEvery = wf("hook", "every");
  const land = f < t40 ? 0 : Math.max(0, 1 - Math.abs(f - t40 - 6) / 16);
  const scan = (f * 0.9 + 6) % 44 - 2; // highlight already mid-scan on frame 0
  const gitP = pop(f, tGit - 3, 220, 12);
  const ev = pop(f, tEvery - 3, 220, 12);
  const pulse = ((f + 10) % 40) / 40; // dot travelling along the chain, moving on frame 0
  const commits = [H.c1, H.c2, H.c3];
  return (
    <HookStage title="How Git" accent="works" number="40" label="CHARACTERS = ONE COMMIT ID" sub="a SHA-1 hash">
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 190, borderRadius: 26, pointerEvents: "none", border: `3px solid ${alpha(c.accent, 0.9 * land)}`, boxShadow: `0 0 ${50 * land}px ${alpha(c.accent, 0.55 * land)}, inset 0 0 ${40 * land}px ${alpha(c.accent, 0.25 * land)}` }} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 660, height: 560, ...card(0.25), overflow: "hidden" }}>
        <div style={{ position: "absolute", left: 40, top: 34 }}><Mono size={22} color={c.muted} weight={700} spacing={3}>COMMIT ID · 40 CHARACTERS</Mono></div>
        <div style={{ position: "absolute", left: 40, top: 80, padding: "14px 22px", borderRadius: 16, background: brand.t.code, border: `2px solid ${alpha(c.accent, 0.5)}` }}>
          <Hash h={H.hook} size={44} hi={scan} />
        </div>
        {/* commit chain with a pointer */}
        <div style={{ position: "absolute", left: 40, top: 300, width: 880, height: 220 }}>
          {commits.map((h, k) => {
            const x = 20 + k * 300;
            const lit = ev > 0.5 && f >= tEvery - 3 + k * 4;
            return (
              <React.Fragment key={k}>
                {k > 0 ? <div style={{ position: "absolute", left: x - 210, top: 118, width: 200, height: 5, background: alpha(c.accent, 0.5) }} /> : null}
                <div style={{ position: "absolute", left: x, top: 80, width: 90, height: 90, borderRadius: 45, background: lit ? c.accent : c.bg, border: `4px solid ${c.accent}`, boxShadow: `0 0 ${lit ? 30 : 10}px ${alpha(c.accent, lit ? 0.7 : 0.3)}` }} />
                <div style={{ position: "absolute", left: x - 10, top: 182, width: 110, textAlign: "center" }}><Mono size={20} color={c.text} weight={700} spacing={1}>{short(h)}</Mono></div>
              </React.Fragment>
            );
          })}
          <div style={{ position: "absolute", left: lerp(110, 620, pulse), top: 111, width: 18, height: 18, borderRadius: 9, background: c.text, boxShadow: `0 0 16px ${c.accent}`, opacity: Math.min(1, pulse * 5, (1 - pulse) * 5) }} />
          <div style={{ position: "absolute", left: 600, top: -4, transform: `translateY(${Math.sin(f / 7) * 4}px)` }}><Ptr text="main" /></div>
          <div style={{ position: "absolute", left: 0, top: 0, opacity: Math.max(0.3, m1(gitP)) }}>
            <Chip text={ev > 0.5 ? "EVERY VERSION ✓" : "GIT"} p={Math.max(0.3, gitP)} solid={ev > 0.5} size={24} />
          </div>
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
  const tBreaks = w("problem", "breaks"), tWant = w("problem", "want"), tYest = w("problem", "yesterdays");
  const tSaving = w("problem", "saving"), tF1 = w("problem", "final"), tF2 = w("problem", "2"), tF3 = w("problem", "really"), tMessy = w("problem", "messy");
  const tEvery = w("question", "every"), tWhere = w("question", "where"), tLets = w("question", "lets");
  const h1 = Math.min(prog(f, -4, 8), 1 - prog(f, qS - 5, 4));
  const h2 = prog(f, qS - 1, 6);
  const base = pop(f, -2, 200, 14);
  const brk = pop(f, tBreaks - 3, 220, 12);
  const want = pop(f, tWant - 3, 220, 12);
  const yest = pop(f, tYest - 3, 220, 12);
  const sav = prog(f, tSaving - 4, 8);
  const files = [
    { n: "app.js", t: tSaving },
    { n: "app final.js", t: tF1 },
    { n: "app final 2.js", t: tF2 },
    { n: "app really final.js", t: tF3 },
  ];
  const messy = pop(f, tMessy - 3, 220, 12);
  const shake = messy > 0.5 && f < tMessy + 14 ? Math.sin(f * 2.2) * 5 : 0;
  const every = pop(f, tEvery - 3, 200, 13);
  const where = pop(f, tWhere - 3, 220, 12);
  const tiles = (k: number) => pop(f, tLets - 4 + k * 4, 220, 13);
  const typing = Math.floor(f / 6) % 2 === 0;
  return (
    <>
      <Headline kicker="THE PROBLEM" title="Your code" accent="broke" p={h1} />
      <Headline kicker="THE PUZZLE" title="Every" accent="version?" p={h2} />
      <Camera keys={[{ at: 0, x: 540, y: 445 }, { at: tSaving - 8, x: 540, y: 455, zoom: 1.02 }, { at: qS - 8, x: 540, y: 1345 }]}>
        {/* problem board */}
        <div style={{ position: "absolute", left: 60, top: 30, width: 820, height: 330, ...card(0.1 + 0.35 * m1(brk), brk > 0.5 ? c.red : c.accent), padding: "22px 30px", boxSizing: "border-box", opacity: m1(base), transform: `scale(${lerp(0.95, 1, m1(base))})` }}>
          <Mono size={20} color={c.muted} weight={700} spacing={3}>APP.JS · TODAY</Mono>
          <div style={{ marginTop: 14, padding: "14px 20px", borderRadius: 14, background: brand.t.code, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28, lineHeight: 1.5, color: c.text }}>
            <div><span style={{ color: c.muted }}>1 </span>login(user)</div>
            <div style={{ background: brk > 0.5 ? alpha(c.red, 0.22) : "transparent", borderRadius: 6 }}><span style={{ color: c.muted }}>2 </span>check(password)<span style={{ display: "inline-block", width: 3, height: 28, marginLeft: 3, background: typing && brk < 0.5 ? c.accent : "transparent" }} /><span style={{ color: c.red, marginLeft: 14, opacity: m1(brk) }}>← ERROR</span></div>
            <div><span style={{ color: c.muted }}>3 </span>openHome()</div>
          </div>
          <div style={{ position: "absolute", right: 30, top: 18, opacity: m1(brk) }}><RedTag text="BROKEN ✗" p={brk} size={24} /></div>
          <div style={{ position: "absolute", left: 30, bottom: 20, display: "flex", gap: 12, alignItems: "center", opacity: Math.max(0.3, m1(want)) }}>
            <Svg d={I.undo} col={c.accent} size={34} sw={2.4} />
            <Chip text={yest > 0.5 ? "WANT: YESTERDAY'S VERSION" : "GO BACK?"} p={Math.max(0.3, want)} size={24} solid={yest > 0.5} />
          </div>
        </div>
        <div style={{ position: "absolute", left: 60, top: 390, width: 820, height: 470, ...card(0.1 + 0.3 * m1(messy), messy > 0.5 ? c.red : c.accent), padding: "22px 30px", boxSizing: "border-box", opacity: Math.max(0.6, sav), transform: `translateX(${shake}px)` }}>
          <Mono size={20} color={c.muted} weight={700} spacing={3}>SAVING COPIES BY HAND</Mono>
          <div style={{ position: "relative", marginTop: 16, height: 330 }}>
            {files.map((fl, k) => {
              const p = pop(f, fl.t - 3, 220, 12);
              const rot = messy > 0.5 ? [-4, 3, -2, 5][k] : 0;
              return (
                <div key={fl.n} style={{ position: "absolute", left: k * 36 + (messy > 0.5 ? [0, 40, -10, 60][k] : 0), top: k * 78 }}>
                  <FileTile name={fl.n} p={Math.max(0.3, p)} rot={rot} w={460} col={k === 0 ? c.accent : messy > 0.5 ? c.amber : c.accent} />
                </div>
              );
            })}
            <div style={{ position: "absolute", right: 0, bottom: 10, opacity: m1(messy) }}><RedTag text="MESSY FAST ✗" p={messy} size={26} col={c.amber} /></div>
          </div>
        </div>

        {/* puzzle board */}
        <div style={{ position: "absolute", left: 60, top: 930, width: 820, height: 560, ...card(0.2 + 0.3 * m1(where)), padding: "30px 34px", boxSizing: "border-box" }}>
          <Mono size={20} color={c.muted} weight={700} spacing={3}>EVERY VERSION · WHERE ARE YOU?</Mono>
          <div style={{ position: "relative", marginTop: 40, height: 300 }}>
            <div style={{ position: "absolute", left: 40, right: 40, top: 98, height: 5, background: alpha(c.accent, 0.4) }} />
            {["MON", "TUE", "WED", "TODAY"].map((d, k) => {
              const p = Math.max(0.3, pop(f, tEvery - 3 + k * 4, 220, 12));
              return (
                <div key={d} style={{ position: "absolute", left: 20 + k * 220, top: 40, display: "flex", flexDirection: "column", alignItems: "center", gap: 12, opacity: m1(p) }}>
                  <div style={{ width: 120, height: 120, borderRadius: 18, background: brand.t.code, border: `3px solid ${c.accent}`, display: "flex", alignItems: "center", justifyContent: "center", boxShadow: every > 0.5 ? `0 0 20px ${alpha(c.accent, 0.5)}` : "none" }}>
                    <Svg d={I.folder} col={c.accent} size={60} />
                  </div>
                  <Mono size={22} color={c.text} weight={700} spacing={2}>{d}</Mono>
                </div>
              );
            })}
            <div style={{ position: "absolute", left: 20 + 3 * 220 - 8, top: -26 + Math.sin(f / 6) * 5, opacity: Math.max(0.25, m1(where)) }}>
              <Chip text="YOU ARE HERE?" p={Math.max(0.3, where)} solid={where > 0.5} size={22} />
            </div>
          </div>
          <div style={{ position: "absolute", left: 34, bottom: 30, fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 110, color: c.accent, lineHeight: 0.8, transform: `scale(${1 + 0.05 * Math.sin(f / 6)})`, opacity: Math.max(0.3, m1(every)) }}>?</div>
        </div>
        <div style={{ position: "absolute", left: 60, top: 1530, width: 820, display: "flex", gap: 14 }}>
          {["SNAPSHOT", "HASH", "CHAIN", "POINTER"].map((tx, k) => {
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

/* --------------------------------------------- one board: steps 1-4 + twist */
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
    { at: w("step1", "files") - 6, x: 540, y: ROW.s1 + 20, zoom: 1.02 },
    { at: cam("step2", "step"), x: 540, y: ROW.s2 },
    { at: w("step2", "out") - 6, x: 540, y: ROW.s2 + 10, zoom: 1.03 },
    { at: w("step2", "change") - 6, x: 540, y: ROW.s2 + 20, zoom: 1.0 },
    { at: cam("step3", "step"), x: 540, y: ROW.s3 },
    { at: w("step3", "change") - 6, x: 540, y: ROW.s3 + 20, zoom: 1.03 },
    { at: cam("twist", "but"), x: 540, y: ROW.tw },
    { at: w("twist", "not") - 6, x: 540, y: ROW.tw - 10, zoom: 1.03 },
    { at: cam("step4", "step"), x: 540, y: ROW.s4 },
    { at: w("step4", "tiny") - 6, x: 540, y: ROW.s4 + 20, zoom: 1.02 },
    { at: w("step4", "head") - 6, x: 540, y: ROW.s4 - 10, zoom: 1.03 },
    { at: w("step4", "thats") - 6, x: 540, y: ROW.s4, zoom: 1.0 },
  ];
  const vis = (from: number, to: number) => Math.min(prog(f, from - 1, 6), 1 - prog(f, to - 5, 4));
  const Hd = [vis(-6, S("step2")), vis(S("step2"), S("step3")), vis(S("step3"), S("twist")), vis(S("twist"), S("step4")), prog(f, S("step4") - 1, 6)];
  return (
    <>
      <Headline kicker="STEP 1" title="Take a" accent="snapshot" p={Hd[0]} />
      <Headline kicker="STEP 2" title="Name it with a" accent="hash" p={Hd[1]} />
      <Headline kicker="STEP 3" title="Link a" accent="chain" p={Hd[2]} />
      <Headline kicker="BUT WAIT" title="A branch is" accent="free?" p={Hd[3]} />
      <Headline kicker="STEP 4" title="Branch =" accent="pointer" p={Hd[4]} />
      <Camera keys={keys}>
        <Step1 f={f} w={w} />
        <Step2 f={f} w={w} />
        <Step3 f={f} w={w} />
        <Twist f={f} w={w} />
        <Step4 f={f} w={w} />
      </Camera>
      <StampSlam text="EVERY VERSION ✓" at={w("step4", "version") - 2} rotate={-6} top={1190} />
    </>
  );
};

const Step1: React.FC<BP> = ({ f, w }) => {
  const at = w("step1", "step") + 2;
  const tCommit = w("step1", "commit"), tSnap = w("step1", "snapshot"), tWhole = w("step1", "whole");
  const tFiles = w("step1", "files"), tCopied = w("step1", "copied"), tPoints = w("step1", "points");
  const ghost = prog(f, 0, 10);
  const c1 = pop(f, tCommit - 3, 200, 13);
  const flash = f >= tSnap - 2 ? Math.max(0, 1 - (f - tSnap + 2) / 10) : 0;
  const whole = pop(f, tWhole - 3, 220, 12);
  const c2 = pop(f, tFiles - 3, 200, 13);
  const cop = pop(f, tCopied - 3, 220, 12);
  const pts = prog(f, tPoints - 3, 14);
  const names = ["index.html", "style.css", "app.js"];
  return (
    <div style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 890 }}>
      <AnalogyCard paths={CAMERA} label="REAL-LIFE ANALOGY: PHOTO ALBUM" real="A *photo* saves how a moment looked" tech="A *commit* saves how your project looked" at={Math.min(at, 0)} techAt={tCommit - 2} top={40} />
      <div style={{ position: "absolute", left: 60, top: 378, width: 820, height: 490, ...card(0.1 + 0.35 * m1(c2)), opacity: Math.max(0.35 * ghost, m1(c1)) }}>
        <div style={{ position: "absolute", inset: 0, borderRadius: 26, background: `rgba(255,255,255,${0.35 * flash})`, pointerEvents: "none" }} />
        {[0, 1].map((col) => {
          const p = col === 0 ? c1 : c2;
          return (
            <div key={col} style={{ position: "absolute", left: 30 + col * 400, top: 26, width: 360, opacity: col === 0 ? 1 : Math.max(0.3 * ghost, m1(p)) }}>
              <div style={{ display: "flex", alignItems: "center", gap: 10 }}>
                <Chip text={`COMMIT ${col + 1}`} p={Math.max(0.4, p)} solid={p > 0.5} size={24} />
                {col === 0 && whole > 0.5 ? <Mono size={18} color={c.muted} weight={700} spacing={2}>WHOLE PROJECT</Mono> : null}
              </div>
              <div style={{ marginTop: 18, display: "flex", flexDirection: "column", gap: 12 }}>
                {names.map((n, k) => {
                  const changed = col === 1 && k === 2;
                  const same = col === 1 && !changed;
                  return (
                    <FileTile
                      key={n}
                      name={n}
                      w={340}
                      dashed={same && cop > 0.5}
                      col={same && cop > 0.5 ? c.muted : c.accent}
                      note={changed ? "CHANGED · NEW COPY" : same && cop > 0.5 ? "NOT COPIED AGAIN" : undefined}
                      p={col === 0 ? Math.max(0.3, pop(f, tSnap - 3 + k * 3, 220, 12)) : Math.max(0.3, p)}
                    />
                  );
                })}
              </div>
            </div>
          );
        })}
        {/* "points to the old copy" arrows: from commit 2's unchanged files back to commit 1 */}
        <svg width={820} height={490} style={{ position: "absolute", left: 0, top: 0, overflow: "visible", pointerEvents: "none", opacity: pts }}>
          {[0, 1].map((k) => {
            const y = 26 + 62 + 18 + k * 84 + 32;
            return <path key={k} d={`M430 ${y} L${lerp(430, 378, pts)} ${y}`} stroke={c.accent} strokeWidth={5} strokeLinecap="round" markerEnd="url(#ah)" />;
          })}
          <defs><marker id="ah" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8z" fill={c.accent} /></marker></defs>
        </svg>
        <div style={{ position: "absolute", left: 30, bottom: 24, opacity: m1(pts) }}><Chip text="← JUST POINTS TO THE OLD COPY" p={pts} size={24} /></div>
      </div>
    </div>
  );
};

const Step2: React.FC<BP> = ({ f, w }) => {
  const tSnap = w("step2", "snapshot", 1), tMsg = w("step2", "message"), tTime = w("step2", "time"), tSha = w("step2", "sha1");
  const tOut = w("step2", "out"), tChars = w("step2", "characters"), tChange = w("step2", "change"), tLetter = w("step2", "letter"), tComp = w("step2", "completely");
  const tId = w("step2", "id"), tHash = w("step2", "hash");
  const ghost = prog(f, w("step2", "step") - 12, 10);
  const idP = pop(f, tId - 3, 220, 12);
  const inP = [tSnap, tMsg, tTime].map((t) => pop(f, t - 3, 220, 12));
  const sha = pop(f, tSha - 3, 200, 13);
  const spin = f >= tSha - 3 ? (f - tSha) * 6 : 0;
  // counter starts on the first real value (1 char) and lands on 40 when "characters" is spoken
  const n = f < tOut - 2 ? 0 : Math.min(40, 1 + Math.floor(((f - tOut + 2) / Math.max(6, tChars + 6 - tOut + 2)) * 39));
  const ch = pop(f, tChange - 3, 220, 12);
  const let1 = f >= tLetter - 2;
  const flip = f < tComp - 3 ? 0 : Math.min(40, Math.floor((f - tComp + 3) * 4));
  const comp = pop(f, tComp - 3, 220, 12);
  const inputs = [
    { l: "SNAPSHOT", v: "3 files", d: I.folder },
    { l: "MESSAGE", v: "“fix login”", d: I.msg },
    { l: "TIME", v: "10:42", d: I.clock },
  ];
  return (
    <div style={{ position: "absolute", left: 0, top: 900, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 820, height: 330, ...card(0.1 + 0.35 * m1(sha)), padding: "22px 28px", boxSizing: "border-box", opacity: Math.max(0.35 * ghost, 1) }}>
        <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
          <Mono size={20} color={c.muted} weight={700} spacing={3}>EACH SNAPSHOT GETS AN ID</Mono>
          <span style={{ opacity: m1(idP) }}><Chip text="= HASH" p={Math.max(0.3, pop(f, tHash - 3, 220, 12))} size={20} solid={f >= tHash} /></span>
        </div>
        <div style={{ marginTop: 22, display: "flex", alignItems: "center", gap: 22 }}>
          <div style={{ display: "flex", flexDirection: "column", gap: 12 }}>
            {inputs.map((it, k) => (
              <div key={it.l} style={{ display: "flex", alignItems: "center", gap: 12, padding: "8px 14px", borderRadius: 12, background: brand.t.code, border: `2px solid ${inP[k] > 0.5 ? c.accent : ink(0.15)}`, opacity: Math.max(0.3, m1(inP[k])), transform: `translateX(${(1 - m1(inP[k])) * -20}px)` }}>
                <Svg d={it.d} col={c.accent} size={30} sw={2} />
                <Mono size={18} color={c.muted} weight={700} spacing={2}>{it.l}</Mono>
                <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, color: c.text, whiteSpace: "nowrap" }}>{it.v}</span>
              </div>
            ))}
          </div>
          <svg width={70} height={40} style={{ opacity: Math.max(0.3, m1(sha)) }}><path d="M4 20 H60 M46 6 L62 20 L46 34" stroke={c.accent} strokeWidth={5} fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg>
          <div style={{ width: 200, height: 200, borderRadius: 100, background: brand.t.code, border: `4px solid ${c.accent}`, display: "flex", alignItems: "center", justifyContent: "center", position: "relative", opacity: Math.max(0.35, m1(sha)), boxShadow: `0 0 ${20 + 30 * m1(sha)}px ${alpha(c.accent, 0.5)}` }}>
            <div style={{ position: "absolute", inset: 10, borderRadius: 100, border: `4px dashed ${alpha(c.accent, 0.6)}`, transform: `rotate(${spin}deg)` }} />
            <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: c.text }}>SHA-1</span>
          </div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 390, width: 820, height: 250, ...card(0.1 + 0.4 * (n >= 40 ? 1 : 0)), padding: "20px 28px", boxSizing: "border-box", opacity: Math.max(0.35 * ghost, n > 0 ? 1 : 0) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={20} color={c.muted} weight={700} spacing={3}>OUT COMES THE HASH</Mono>
          <span style={{ opacity: n > 0 ? 1 : 0 }}><Chip text={`${Math.max(1, n)} / 40 characters`} p={1} solid={n >= 40} size={22} /></span>
        </div>
        <div style={{ marginTop: 16 }}><Hash h={H.m1} n={n} size={44} ghost /></div>
        <div style={{ marginTop: 8, opacity: n >= 40 ? 1 : 0 }}><Mono size={18} color={c.muted} weight={700} spacing={1}>0-9 and a-f · newer Git can also use SHA-256</Mono></div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 670, width: 820, height: 200, ...card(0.1 + 0.35 * m1(comp), c.red), padding: "18px 28px", boxSizing: "border-box", opacity: Math.max(0.35 * ghost, m1(ch)) }}>
        <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
          <Mono size={20} color={c.muted} weight={700} spacing={3}>CHANGE ONE LETTER</Mono>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28, color: c.text, whiteSpace: "nowrap" }}>“fix login”</span>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28, color: c.muted, opacity: let1 ? 1 : 0.3 }}>→</span>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28, color: c.text, whiteSpace: "nowrap", opacity: let1 ? 1 : 0.3 }}>“fix log<span style={{ color: c.red, borderBottom: `4px solid ${c.red}` }}>o</span>n”</span>
        </div>
        <div style={{ marginTop: 12, display: "flex", alignItems: "center", gap: 16 }}>
          <div style={{ ...plate(flip > 0 ? c.red : ink(0.2)), padding: "6px 14px" }}><Hash h={flip > 0 ? H.m2 : H.m1} size={26} perLine={40} col={c.accent} flip={flip} /></div>
        </div>
        <div style={{ marginTop: 10, opacity: m1(comp) }}><RedTag text="WHOLE HASH CHANGES ✗" p={comp} size={22} /></div>
      </div>
    </div>
  );
};

const Step3: React.FC<BP> = ({ f, w }) => {
  const tEach = w("step3", "each"), tParent = w("step3", "parent"), tLink = w("step3", "link"), tChain = w("step3", "chain"), tNew = w("step3", "newest"), tFirst = w("step3", "first");
  const tChange = w("step3", "change"), tOld = w("step3", "old"), tEvery = w("step3", "every"), tToo = w("step3", "too");
  const ghost = prog(f, w("step3", "step") - 12, 10);
  const boxes = [
    { t: "COMMIT 1", h: H.c1, p: "" },
    { t: "COMMIT 2", h: H.c2, p: H.c1 },
    { t: "COMMIT 3", h: H.c3, p: H.c2 },
  ];
  const each = pop(f, tEach - 3, 200, 13);
  const par = pop(f, tParent - 3, 220, 12);
  const link = prog(f, tLink - 3, 14);
  const chain = pop(f, tChain - 3, 220, 12);
  const nw = pop(f, tNew - 3, 220, 12);
  const first = pop(f, tFirst - 3, 220, 12);
  const ch = pop(f, tChange - 3, 220, 12);
  const old = f >= tOld - 2;
  const fl = (k: number) => f >= tEvery - 2 + (k - 1) * 8;
  const too = pop(f, tToo - 3, 220, 12);
  const glowRun = (k: number) => (chain > 0.5 ? Math.max(0, 1 - Math.abs(((f - tChain) / 6) % 6 - (2 - k)) / 1.2) : 0);
  return (
    <div style={{ position: "absolute", left: 0, top: 1800, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 820, height: 440, ...card(0.1 + 0.35 * m1(chain)), padding: "24px 26px", boxSizing: "border-box", opacity: Math.max(0.35 * ghost, m1(each)) }}>
        <Mono size={20} color={c.muted} weight={700} spacing={3}>EACH COMMIT SAVES ITS PARENT'S HASH</Mono>
        <div style={{ position: "relative", marginTop: 30, height: 200 }}>
          {boxes.map((b, k) => (
            <div key={b.t} style={{ position: "absolute", left: k * 270, top: 0 }}>
              <CommitBox title={b.t} h={b.h} parent={b.p} w={230} p={Math.max(0.35, pop(f, tEach - 3 + k * 4, 220, 12))} parentP={Math.max(0.25, m1(par))} glow={glowRun(k)} />
            </div>
          ))}
          {[0, 1].map((k) => (
            <div key={k} style={{ position: "absolute", left: 228 + k * 270, top: 62 }}><ArrowL w={44} p={link} /></div>
          ))}
        </div>
        <div style={{ position: "absolute", left: 26, bottom: 26, right: 26, display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <span style={{ opacity: Math.max(0.3, m1(first)) }}><Chip text="FIRST" p={Math.max(0.3, first)} size={22} solid={first > 0.5} /></span>
          <span style={{ opacity: Math.max(0.3, m1(chain)) }}><Chip text="← A CHAIN ←" p={Math.max(0.3, chain)} size={24} /></span>
          <span style={{ opacity: Math.max(0.3, m1(nw)) }}><Chip text="NEWEST" p={Math.max(0.3, nw)} size={22} solid={nw > 0.5} /></span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 500, width: 820, height: 360, ...card(0.1 + 0.35 * m1(too), c.red), padding: "22px 26px", boxSizing: "border-box", opacity: Math.max(0.35 * ghost, m1(ch)) }}>
        <Mono size={20} color={c.muted} weight={700} spacing={3}>CHANGE AN OLD COMMIT</Mono>
        <div style={{ position: "relative", marginTop: 22, height: 170 }}>
          {boxes.map((b, k) => {
            const changed = k === 0 ? old : fl(k);
            return (
              <div key={b.t} style={{ position: "absolute", left: k * 270, top: 0 }}>
                <CommitBox title={k === 0 && old ? "EDITED" : b.t} h={changed ? [H.n1, H.n2, H.c4][k] : b.h} w={230} col={changed ? c.red : c.accent} flipped={changed} glow={changed ? 0.6 : 0} />
              </div>
            );
          })}
          {[0, 1].map((k) => (
            <div key={k} style={{ position: "absolute", left: 228 + k * 270, top: 40 }}><ArrowL w={44} col={fl(k + 1) ? c.red : c.accent} /></div>
          ))}
        </div>
        <div style={{ marginTop: 4, opacity: m1(too) }}><RedTag text="EVERY HASH AFTER IT CHANGES" p={too} size={24} /></div>
      </div>
    </div>
  );
};

const Twist: React.FC<BP> = ({ f, w }) => {
  const tBranch = w("twist", "branch"), tFull = w("twist", "full"), tCopy = w("twist", "copy"), tNot = w("twist", "not"), tFree = w("twist", "free");
  const ghost = prog(f, w("twist", "but") - 12, 10);
  const br = pop(f, tBranch - 3, 220, 12);
  const full = pop(f, tFull - 3, 200, 13);
  const copy = prog(f, tCopy - 3, 16);
  const no = pop(f, tNot - 3, 220, 11);
  const free = pop(f, tFree - 3, 220, 12);
  const grid = (op: number, col: string) => (
    <div style={{ display: "grid", gridTemplateColumns: "repeat(5, 40px)", gap: 8, opacity: op }}>
      {Array.from({ length: 20 }).map((_, k) => <div key={k} style={{ width: 40, height: 48, borderRadius: 6, border: `2px solid ${col}`, background: alpha(col, 0.12) }} />)}
    </div>
  );
  return (
    <div style={{ position: "absolute", left: 0, top: 2700, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 820, height: 470, ...card(0.1 + 0.35 * m1(no), c.red), padding: "22px 30px", boxSizing: "border-box", opacity: Math.max(0.35 * ghost, 1), overflow: "hidden" }}>
        <div style={{ display: "flex", alignItems: "center", gap: 12 }}>
          <span style={{ transform: `scale(${lerp(0.8, 1.15, m1(br))})`, display: "inline-flex" }}><Svg d={I.branch} col={c.accent} size={34} sw={2.2} /></span>
          <Mono size={20} color={br > 0.5 ? c.text : c.muted} weight={700} spacing={3}>NEW BRANCH = FULL COPY?</Mono>
        </div>
        <div style={{ position: "absolute", left: 30, top: 100 }}>
          <Mono size={20} color={c.text} weight={700} spacing={2}>YOUR PROJECT</Mono>
          <div style={{ marginTop: 12 }}>{grid(1, c.accent)}</div>
        </div>
        <svg width={120} height={40} style={{ position: "absolute", left: 340, top: 230, opacity: Math.max(0.25, m1(full)) }}><path d="M4 20 H104 M90 6 L106 20 L90 34" stroke={c.amber} strokeWidth={5} fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg>
        <div style={{ position: "absolute", left: 490, top: 100, opacity: Math.max(0.2, m1(full)) }}>
          <Mono size={20} color={c.amber} weight={700} spacing={2}>COPY OF EVERYTHING?</Mono>
          <div style={{ marginTop: 12, clipPath: `inset(0 ${100 - 100 * copy}% 0 0)` }}>{grid(1, c.amber)}</div>
        </div>
        <div style={{ position: "absolute", left: 470, top: 120, width: 300, height: 290, opacity: m1(no), transform: `scale(${lerp(1.4, 1, m1(no))})` }}>
          <svg width={300} height={290}><path d="M20 20 L280 270 M280 20 L20 270" stroke={c.red} strokeWidth={14} strokeLinecap="round" /></svg>
        </div>
        <div style={{ position: "absolute", left: 30, bottom: 22, opacity: m1(no) }}><RedTag text="NOT A COPY ✗" p={no} size={26} /></div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 530, width: 820, height: 300, ...card(0.1 + 0.45 * m1(free)), padding: "26px 30px", boxSizing: "border-box", opacity: Math.max(0.35 * ghost, m1(free) > 0 ? 1 : 0.35), display: "flex", alignItems: "center", gap: 30 }}>
        <div style={{ width: 150, height: 150, borderRadius: 24, border: `3px dashed ${c.accent}`, display: "flex", alignItems: "center", justifyContent: "center", transform: `rotate(${Math.sin(f / 8) * 4}deg)` }}>
          <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 110, color: c.accent, lineHeight: 0.8 }}>?</span>
        </div>
        <div>
          <Mono size={20} color={c.muted} weight={700} spacing={3}>SO WHAT IS A BRANCH?</Mono>
          <div style={{ marginTop: 14, fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: free > 0.5 ? c.accent : ink(0.35), letterSpacing: -2, lineHeight: 1, transform: `scale(${lerp(0.9, 1, m1(free))})`, transformOrigin: "left center" }}>{free > 0.05 ? "Almost free ✓" : "? ? ?"}</div>
        </div>
      </div>
    </div>
  );
};

const Step4: React.FC<BP> = ({ f, w }) => {
  const tPtr = w("step4", "pointer"), tTiny = w("step4", "tiny"), tHolds = w("step4", "holds");
  const tWhen = w("step4", "when"), tMoves = w("step4", "moves"), tHead = w("step4", "head"), tOn = w("step4", "youre"), tKnows = w("step4", "knows");
  const t40 = w("step4", "40");
  const ghost = prog(f, w("step4", "step") - 12, 10);
  const ptr = pop(f, tPtr - 3, 220, 12);
  const c4 = pop(f, tWhen - 3, 200, 13);
  const mv = prog(f, tMoves - 4, 16);
  const head = pop(f, tHead - 3, 220, 12);
  const on = pop(f, tOn - 3, 220, 12);
  const knows = pop(f, tKnows - 3, 220, 12);
  const file = pop(f, tTiny - 3, 200, 13);
  const holds = pop(f, tHolds - 3, 220, 12);
  const fin = pop(f, t40 - 3, 220, 12);
  const commits = [H.c1, H.c2, H.c3, H.c4];
  const X = (k: number) => 20 + k * 200;
  const mainX = lerp(X(2), X(3), mv);
  return (
    <div style={{ position: "absolute", left: 0, top: 3600, width: 1080, height: 890 }}>
      <div style={{ position: "absolute", left: 60, top: 30, width: 820, height: 470, ...card(0.1 + 0.35 * m1(ptr)), padding: "22px 26px", boxSizing: "border-box", opacity: Math.max(0.35 * ghost, 1) }}>
        <Mono size={20} color={c.muted} weight={700} spacing={3}>A BRANCH POINTS AT ONE COMMIT</Mono>
        <div style={{ position: "relative", marginTop: 20, height: 380 }}>
          <div style={{ position: "absolute", left: X(0) + 40, top: 236, width: lerp(X(2), X(3), m1(c4)) - X(0), height: 5, background: alpha(c.accent, 0.5) }} />
          {commits.map((h, k) => {
            const p = k < 3 ? 1 : c4;
            const isTip = (k === 2 && mv < 0.5) || (k === 3 && mv >= 0.5);
            return (
              <div key={h} style={{ position: "absolute", left: X(k), top: 198, display: "flex", flexDirection: "column", alignItems: "center", gap: 10, width: 84, opacity: k < 3 ? 1 : m1(p), transform: `scale(${lerp(0.6, 1, m1(p))})` }}>
                <div style={{ width: 80, height: 80, borderRadius: 40, background: isTip ? c.accent : c.bg, border: `4px solid ${c.accent}`, boxShadow: `0 0 ${isTip ? 30 : 8}px ${alpha(c.accent, isTip ? 0.7 : 0.3)}` }} />
                <Mono size={19} color={c.text} weight={700} spacing={1}>{short(h)}</Mono>
              </div>
            );
          })}
          <div style={{ position: "absolute", left: mainX - 26, top: 108, opacity: Math.max(0.3, m1(ptr)), transform: `scale(${lerp(0.8, 1, m1(ptr))})` }}><Ptr text="main" /></div>
          <div style={{ position: "absolute", left: mainX - 30, top: 10, opacity: m1(head), transform: `translateY(${(1 - m1(head)) * -20}px)` }}><Ptr text="HEAD" solid={false} /></div>
          <div style={{ position: "absolute", left: X(0), top: 20, opacity: m1(on) * (1 - m1(fin) * 0) }}>
            <Chip text={knows > 0.5 ? "GIT KNOWS WHERE YOU ARE ✓" : "HEAD → YOUR BRANCH"} p={on} size={22} solid={knows > 0.5} />
          </div>
          <div style={{ position: "absolute", left: X(3) - 60, top: 320, opacity: m1(c4) * (1 - m1(head)) }}><Mono size={18} color={c.accent} weight={700} spacing={1}>new commit → main moves</Mono></div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 530, width: 820, height: 300, ...card(0.1 + 0.35 * m1(holds)), padding: "22px 28px", boxSizing: "border-box", opacity: Math.max(0.35 * ghost, m1(file)) }}>
        <div style={{ display: "flex", alignItems: "center", gap: 12 }}>
          <Svg d={I.file} col={c.accent} size={34} sw={2} />
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, color: c.text }}>.git/refs/heads/main</span>
          <span style={{ marginLeft: "auto" }}><Chip text="TINY FILE" p={Math.max(0.3, file)} size={20} /></span>
        </div>
        <div style={{ marginTop: 18, padding: "12px 18px", borderRadius: 14, background: brand.t.code, border: `2px solid ${alpha(c.accent, 0.4)}`, opacity: Math.max(0.3, m1(holds)) }}>
          <Hash h={mv >= 0.5 ? H.c4 : H.c3} size={40} n={holds > 0.2 ? 40 : 0} />
        </div>
        <div style={{ marginTop: 12, opacity: m1(holds) }}><Mono size={20} color={c.muted} weight={700} spacing={2}>{mv >= 0.5 ? "UPDATED: NOW HOLDS THE NEW COMMIT'S HASH" : "JUST ONE COMMIT'S HASH. NO FILES COPIED"}</Mono></div>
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
  const pulse = Math.max(0, 1 - Math.abs(f - t("thats") - 4) / 10);
  const marks = ["snapshots", "hash", "chain", "pointers"];
  return (
    <>
      <InterviewSayThis
        items={[
          { title: "1. Commits are snapshots", sub: "unchanged files are not copied", at: Math.min(t("snapshots") - 6, 2) },
          { title: "2. Each one gets a hash", sub: "SHA-1 = 40 characters", at: Math.min(t("hash") - 6, 8) },
          { title: "3. Hashes link a chain", sub: "each commit saves its parent", at: Math.min(t("chain") - 6, 14) },
          { title: "4. Branches are pointers", sub: "HEAD points to your branch", at: Math.min(t("pointers") - 6, 20) },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1010, height: 190, ...card(0.1 + m1(ok) * 0.5), padding: "20px 32px", boxSizing: "border-box", opacity: m1(bar), transform: `scale(${lerp(0.94, 1, m1(bar))})`, display: "flex", alignItems: "center", gap: 26 }}>
        <div style={{ transform: `scale(${1 + 0.12 * pulse})`, filter: `drop-shadow(0 0 ${8 + 18 * pulse}px ${c.accent})` }}><Svg d={I.branch} col={c.accent} size={100} sw={2} /></div>
        <div style={{ display: "flex", alignItems: "center", gap: 14, opacity: lerp(0.45, 1, m1(ok)) }}>
          <Svg d={I.check} col={c.accent} size={44} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 46, color: c.text, lineHeight: 1.1 }}>Four steps,<br /><span style={{ color: c.accent }}>and that's Git</span></span>
        </div>
        <div style={{ display: "flex", gap: 10 }}>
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
  const tWhat = wf("edge", "what") - s0, tSame = wf("edge", "same") - s0, tC = wf("edge", "comment") - s0, tTwo = wf("edge", "two") - s0;
  const vis = pop(f, tWhat - 4, 200, 13);
  const two = pop(f, tTwo - 3, 220, 12);
  const clash = pop(f, tSame - 3, 220, 12);
  const on = clash > 0.5;
  const shake = on && f < tSame + 14 ? Math.sin(f * 2.2) * 5 : 0;
  const lane = (label: string, line: string, k: number, p: number) => (
    <div style={{ display: "flex", alignItems: "center", gap: 18, opacity: Math.max(0.3, m1(p)) }}>
      <div style={{ width: 150 }}><Ptr text={label} solid={k === 0} size={24} /></div>
      <div style={{ padding: "8px 16px", borderRadius: 12, background: brand.t.code, border: `2px solid ${on ? c.amber : c.accent}`, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, color: c.text, whiteSpace: "nowrap" }}>
        <span style={{ color: c.muted }}>line 12: </span>{line}
      </div>
    </div>
  );
  return (
    <>
      <CliffhangerCard question="What if two branches change the *same line*?" at={0} promptAt={tC - 2} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 960, height: 290, ...card(0.1 + 0.35 * (on ? 1 : 0), c.amber), padding: "24px 30px", boxSizing: "border-box", overflow: "hidden", opacity: Math.max(0.3, m1(vis)), transform: `translateX(${shake}px)`, display: "flex", flexDirection: "column", gap: 18 }}>
        {lane("main", "color = \"blue\"", 0, vis)}
        {lane("feature", "color = \"red\"", 1, two)}
        <div style={{ display: "flex", gap: 12, opacity: on ? 1 : 0.3 }}>
          <RedTag text="SAME LINE ⚠" p={1} size={22} col={c.amber} />
          <RedTag text="WHICH ONE WINS?" p={1} size={22} col={c.amber} />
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
      <CtaScene kicker="YOUR TURN" line1="Could you explain" accent="Git?" typedText="snapshot, hash, pointer" tComment={tC} tFollow={tF} />
    </>
  );
};
