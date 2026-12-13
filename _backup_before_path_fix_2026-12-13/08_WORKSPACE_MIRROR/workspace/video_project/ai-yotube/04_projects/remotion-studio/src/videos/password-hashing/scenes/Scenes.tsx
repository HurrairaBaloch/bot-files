import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { CtaScene, Headline } from "../../../shared/Kit";
import { InterviewSayThis, StampSlam } from "../../../shared/styles";
import { sceneOf, wf } from "../timeline";

const c = brand.color;

/* Real values (python hashlib, 2026-11-25):
   sha256("sunflower7")                      = 81580afc7bfca6f3...
   sha256("x7Kq9P" + "sunflower7")           = 4546319f88c63458...
   sha256("R2mZ4w" + "sunflower7")           = ca10f1a6761a1844...
   pbkdf2_hmac(sha256, "sunflower7", "x7Kq9P", 600000) = 40b4d4bd12f9c2d2...
   sha256("123456") = 8d969eef6ecad3c2..., sha256("password") = 5e884898da280471... */
export const PW = "sunflower7";
const SALT_A = "x7Kq9P";
const SALT_B = "R2mZ4w";
const H_PLAIN = "81580afc7bfc";
const H_SALT_A = "4546319f88c6";
const H_SALT_B = "ca10f1a6761a";
const H_FINAL = "40b4d4bd12f9";

/* ------------------------------------------------------------------ icons */
export const Svg: React.FC<{ d: string; col: string; size?: number; sw?: number }> = ({ d, col, size = 64, sw = 1.8 }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={col} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>
);
export const I = {
  lock: "M6 11h12v10H6zM8 11V7a4 4 0 0 1 8 0v4",
  key: "M15 7a4 4 0 1 1-3.9 5H3v3h3v3h3v-3h2.1A4 4 0 0 1 15 7z",
  db: "M4 6c0-1.7 3.6-3 8-3s8 1.3 8 3-3.6 3-8 3-8-1.3-8-3zM4 6v12c0 1.7 3.6 3 8 3s8-1.3 8-3V6M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3",
  user: "M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2M12 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8z",
  salt: "M8 3h8l-1 4H9zM9 7h6l2 14H7z",
  blender: "M6 3h12l-2 11H8zM8 14h8v3H8zM9 17h6l1 4H8z",
  repeat: "M17 2l4 4-4 4M3 11V9a3 3 0 0 1 3-3h15M7 22l-4-4 4-4M21 13v2a3 3 0 0 1-3 3H3",
  check: "M5 12l5 5L20 7",
  x: "M6 6l12 12M18 6L6 18",
  arrow: "M5 12h14M13 6l6 6-6 6",
  back: "M19 12H5M11 6l-6 6 6 6",
  hacker: "M12 2a7 7 0 0 0-7 7v4l-2 3h18l-2-3V9a7 7 0 0 0-7-7zM9 11h.01M15 11h.01M9 20h6",
  list: "M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01",
};

/** Dark plate so red type always has contrast. */
const plate = (col: string): React.CSSProperties => ({ background: alpha("#000000", 0.72), border: `2px solid ${col}`, borderRadius: 14, padding: "8px 18px" });

const Chip: React.FC<{ text: string; col: string; p: number; solid?: boolean; dark?: boolean; size?: number }> = ({ text, col, p, solid, dark, size = 26 }) => (
  <span
    style={{
      fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, letterSpacing: 1, whiteSpace: "nowrap",
      color: solid ? c.bg : col, background: solid ? col : dark ? alpha("#000000", 0.72) : alpha(col, 0.12),
      border: `2px solid ${col}`, borderRadius: 12, padding: "8px 14px", opacity: Math.min(1, p),
      transform: `scale(${lerp(0.8, 1, Math.min(1, p))})`, display: "inline-block",
    }}
  >
    {text}
  </span>
);

/** A mono "code" box (password, salt, hash). */
const Code: React.FC<{ text: React.ReactNode; on?: number; col?: string; size?: number; w?: number | string; style?: React.CSSProperties }> = ({ text, on = 1, col, size = 34, w, style }) => (
  <div style={{ height: 76, minWidth: 0, width: w, borderRadius: 16, background: brand.t.code, border: `2px solid ${on > 0.5 ? col ?? c.accent : ink(0.15)}`, display: "flex", alignItems: "center", justifyContent: "center", padding: "0 16px", boxSizing: "border-box", fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, color: on > 0.5 ? c.text : ink(0.35), whiteSpace: "nowrap", ...style }}>
    {text}
  </div>
);

const typedOf = (s: string, f: number, at: number, speed = 1.6) => s.slice(0, Math.max(0, Math.min(s.length, Math.floor((f - at) * speed))));

/* ---------------------------------------------------------------- 01 hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("hook").startFrame;
  const tHash = wf("hook", "hash") - s0;
  const tNum = wf("hook", "600000") - s0;
  const tTimes = wf("hook", "times") - s0;
  const big = 1 + 0.07 * Math.max(0, 1 - Math.abs(f - tNum - 3) / 10);
  const hs = prog(f, tHash - 3, 8);
  const done = prog(f, tTimes, 8);
  const spin = (f * 9) % 360;
  return (
    <>
      <div style={{ position: "absolute", left: 60, right: 60, top: 262 }}>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28, letterSpacing: 5, color: c.accent, marginBottom: 12 }}>01 / ONE PASSWORD</div>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 76, letterSpacing: -2, color: c.text, lineHeight: 1.02 }}>
          How password
          <br />
          hashing<span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 88, marginLeft: 18, letterSpacing: -1 }}>works</span>
        </div>
      </div>
      {/* the big number, on screen from frame 0 */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 500, height: 190, ...card(0.55), display: "flex", alignItems: "center", gap: 28, padding: "0 36px", boxSizing: "border-box" }}>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 124, letterSpacing: -5, color: c.accent, lineHeight: 1, transform: `scale(${big})`, transformOrigin: "left center" }}>600,000×</div>
        <div>
          <Mono size={24} color={c.muted} weight={700} spacing={4}>HASHED</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: c.text, letterSpacing: -1, lineHeight: 1.1 }}>before it's saved</div>
        </div>
      </div>
      {/* password -> blender -> hash */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 720, height: 250, ...card(0.15 + 0.4 * hs), padding: "22px 30px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
          <Svg d={I.lock} col={c.accent} size={36} />
          <Mono size={22} color={c.accent} weight={700} spacing={4}>YOUR PASSWORD</Mono>
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 18, marginTop: 18 }}>
          <Code text={PW} w={300} />
          <div style={{ transform: `rotate(${hs > 0.5 && done < 0.5 ? spin : 0}deg)` }}><Svg d={I.repeat} col={hs > 0.5 ? c.accent : ink(0.3)} size={56} sw={2.2} /></div>
          <Code text={done > 0.5 ? `${H_FINAL}…` : hs > 0.5 ? "hashing…" : "· · ·"} on={Math.max(hs, done)} w={420} />
        </div>
        <div style={{ marginTop: 18, display: "flex", alignItems: "center", gap: 12 }}>
          <Chip text="OWASP: PBKDF2-SHA256 · 600,000 ROUNDS" col={c.accent} p={1} size={22} />
        </div>
      </div>
      {/* keeps the lower half busy from frame 0 */}
      <div style={{ position: "absolute", left: 60, right: 140, top: 1000, height: 110, ...card(0.1), display: "flex", alignItems: "center", gap: 18, padding: "0 28px", boxSizing: "border-box" }}>
        <Svg d={I.db} col={done > 0.5 ? c.accent : c.muted} size={44} />
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 30, color: done > 0.5 ? c.text : ink(0.45), whiteSpace: "nowrap" }}>saved: {done > 0.5 ? `${H_FINAL}…` : "?"}</span>
      </div>
      <StampSlam text="HASHED ✓" at={tTimes - 2} rotate={-7} top={1135} />
    </>
  );
};

/* ------------------------------------------------------------- 02 problem */
const USERS = [
  { u: "ali", p: PW },
  { u: "sara", p: "mango#2024" },
  { u: "omar", p: "qwerty123" },
];
export const Problem: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("problem").startFrame;
  const tPw = wf("problem", "password") - s0;
  const tDb = wf("problem", "database") - s0;
  const tSteal = wf("problem", "steal") - s0;
  const tOnce = wf("problem", "once") - s0;
  const box = pop(f, -4, 200, 14);
  const plain = pop(f, tPw - 3, 220, 13);
  const st = prog(f, tSteal - 3, 8);
  const db = prog(f, tDb - 3, 8);
  const once = prog(f, tOnce - 3, 8);
  return (
    <>
      <Headline kicker="02 / THE DANGER" title="Never save the" accent="password" p={prog(f, -4, 10)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 430, height: 520, ...card(0.1 + 0.4 * db, once > 0.5 ? c.red : c.accent), padding: "24px 30px", boxSizing: "border-box", opacity: Math.min(1, box), transform: `scale(${lerp(0.95, 1, Math.min(1, box))})` }}>
        <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
          <Svg d={I.db} col={c.accent} size={40} />
          <Mono size={24} color={c.accent} weight={700} spacing={4}>THE DATABASE</Mono>
          <span style={{ marginLeft: "auto", ...plate(c.red), fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, color: c.red, opacity: Math.min(1, plain), transform: `scale(${lerp(0.85, 1, Math.min(1, plain))})`, display: "inline-block", whiteSpace: "nowrap" }}>PLAIN TEXT ✗</span>
        </div>
        <div style={{ marginTop: 22, display: "flex", flexDirection: "column", gap: 14 }}>
          {USERS.map((r, i) => {
            const leak = i === 0 ? st : once;
            return (
              <div key={r.u} style={{ height: 100, borderRadius: 18, background: brand.t.code, border: `2px solid ${leak > 0.5 ? c.red : ink(0.12)}`, display: "flex", alignItems: "center", gap: 20, padding: "0 24px" }}>
                <Svg d={I.user} col={c.muted} size={36} />
                <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, color: c.muted, width: 110 }}>{r.u}</span>
                <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 38, color: c.text }}>{r.p}</span>
                {leak > 0.5 ? <span style={{ marginLeft: "auto", ...plate(c.red), fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, color: c.red }}>LEAKED</span> : null}
              </div>
            );
          })}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 140, top: 980, height: 220, ...card(once * 0.6, c.red), padding: "24px 30px", boxSizing: "border-box", opacity: Math.min(1, box), display: "flex", alignItems: "center", gap: 26 }}>
        <Svg d={I.hacker} col={st > 0.5 ? c.red : c.muted} size={90} />
        <div>
          <Mono size={24} color={st > 0.5 ? c.red : c.muted} weight={700} spacing={4}>{st > 0.5 ? "HACKERS STEAL IT" : "IF HACKERS GET IN…"}</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 48, color: once > 0.5 ? c.text : ink(0.45), letterSpacing: -1, marginTop: 8 }}>
            every password, <span style={{ color: once > 0.5 ? c.red : ink(0.45) }}>at once</span>
          </div>
        </div>
      </div>
    </>
  );
};

/* ------------------------------------------------------------ 03 question */
export const Question: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("question").startFrame;
  const tCheck = wf("question", "check") - s0;
  const tKnow = wf("question", "knowing") - s0;
  const tLets = wf("question", "lets") - s0;
  const box = pop(f, -4, 200, 14);
  const q1 = prog(f, tCheck - 3, 8);
  const q2 = prog(f, tKnow - 3, 8);
  const go = prog(f, tLets - 3, 10);
  return (
    <>
      <Headline kicker="03 / THE PUZZLE" title="Check without" accent="knowing?" p={prog(f, -4, 10)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 430, height: 330, ...card(0.15), display: "flex", alignItems: "center", gap: 30, padding: "0 34px", boxSizing: "border-box", opacity: Math.min(1, box) }}>
        <div style={{ width: 200, height: 200, borderRadius: 40, background: brand.t.code, border: `3px solid ${c.accent}`, display: "flex", alignItems: "center", justifyContent: "center" }}>
          <Svg d={I.lock} col={c.accent} size={120} sw={1.6} />
        </div>
        <div style={{ flex: 1, display: "flex", flexDirection: "column", gap: 26 }}>
          {[
            { t: "Check your login?", p: q1 },
            { t: "Without knowing it?", p: q2 },
          ].map((r) => (
            <div key={r.t} style={{ display: "flex", alignItems: "center", gap: 16, opacity: lerp(0.4, 1, r.p) }}>
              <div style={{ width: 52, height: 52, borderRadius: 14, background: r.p > 0.5 ? c.accent : brand.t.code, color: r.p > 0.5 ? c.bg : c.muted, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28 }}>?</div>
              <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 42, color: r.p > 0.5 ? c.text : ink(0.5), letterSpacing: -1, whiteSpace: "nowrap" }}>{r.t}</span>
            </div>
          ))}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 790, height: 410, ...card(go * 0.5), padding: "30px 34px", boxSizing: "border-box", opacity: Math.min(1, box) * lerp(0.6, 1, go) }}>
        <Mono size={24} color={go > 0.5 ? c.accent : c.muted} weight={700} spacing={4}>LET'S BUILD IT</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 60, color: c.text, letterSpacing: -1.5, lineHeight: 1.05, marginTop: 12 }}>
          in <span style={{ color: c.accent }}>4</span> steps
        </div>
        <div style={{ display: "flex", gap: 16, marginTop: 34 }}>
          {["SALT", "HASH", "REPEAT", "COMPARE"].map((s, i) => {
            const p = prog(f, tLets - 3 + i * 4, 8);
            return (
              <div key={s} style={{ flex: 1, height: 110, borderRadius: 18, background: p > 0.5 ? alpha(c.accent, 0.14) : brand.t.code, border: `2px solid ${p > 0.5 ? c.accent : ink(0.12)}`, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 6 }}>
                <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, color: p > 0.5 ? c.accent : ink(0.35) }}>{i + 1}</span>
                <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 20, color: p > 0.5 ? c.text : ink(0.3), letterSpacing: 2 }}>{s}</span>
              </div>
            );
          })}
        </div>
      </div>
    </>
  );
};

/* ------------------------------------------------- 04-06 steps one to three */
const ROW = [430, 682, 934];
const ROW_H = 240;
export const Steps: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("salt").startFrame;
  const hS = sceneOf("hash").startFrame - s0;
  const rS = sceneOf("repeat").startFrame - s0;
  const w = (sc: string, word: string, n = 0) => wf(sc, word, n) - s0;
  const tSalt = w("salt", "salt");
  const tRandom = w("salt", "random");
  const tEvery = w("salt", "every");
  const tMixed = w("salt", "mixed");
  const tHash = w("hash", "hash");
  const tOneway = w("hash", "oneway");
  const tSame = w("hash", "same");
  const tBack = w("hash", "back");
  const tAgain = w("repeat", "again");
  const tNum = w("repeat", "600000");
  const tMoment = w("repeat", "moment");
  const tBillions = w("repeat", "billions");
  const tStuck = w("repeat", "stuck");
  const h1 = Math.min(prog(f, -4, 10), 1 - prog(f, hS - 8, 6));
  const h2 = Math.min(prog(f, hS, 8), 1 - prog(f, rS - 8, 6));
  const h3 = prog(f, rS, 8);
  const ghost = (i: number) => pop(f, -4 + i * 2, 200, 15);
  const act = [prog(f, -2, 8), prog(f, hS - 2, 8), prog(f, rS - 2, 8)];
  const dim = [1 - 0.35 * prog(f, hS, 10), 1 - 0.35 * prog(f, rS, 10), 1];
  const rowStyle = (i: number): React.CSSProperties => ({
    position: "absolute", left: 60, right: 60, top: ROW[i], height: ROW_H, boxSizing: "border-box",
    ...card(act[i] * 0.45 * dim[i]), border: `2px solid ${act[i] > 0.5 ? alpha(c.accent, 0.4 + 0.5 * dim[i]) : ink(0.1)}`,
    padding: "18px 26px", opacity: Math.min(1, ghost(i)) * lerp(0.42, 1, act[i]) * (act[i] > 0.5 ? lerp(0.62, 1, dim[i]) : 1),
    transform: `scale(${lerp(0.97, 1, Math.min(1, ghost(i)))})`,
  });
  const label = (i: number, text: string, d: string) => (
    <div style={{ display: "flex", alignItems: "center", gap: 12, marginBottom: 14 }}>
      <div style={{ width: 40, height: 40, borderRadius: 12, background: act[i] > 0.5 ? c.accent : brand.t.code, color: act[i] > 0.5 ? c.bg : c.muted, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24 }}>{i + 1}</div>
      <Svg d={d} col={act[i] > 0.5 ? c.accent : c.muted} size={32} />
      <Mono size={22} color={act[i] > 0.5 ? c.accent : c.muted} weight={700} spacing={4}>{text}</Mono>
    </div>
  );
  // row 1
  const saltP = pop(f, tSalt - 3, 220, 12);
  const rndP = prog(f, tRandom - 3, 8);
  const evP = prog(f, tEvery - 3, 8);
  const mixP = prog(f, tMixed - 3, 10);
  // row 2
  const hashP = prog(f, tHash - 3, 8);
  const owP = prog(f, tOneway - 3, 8);
  const sameP = prog(f, tSame - 3, 8);
  const backP = pop(f, tBack - 3, 220, 12);
  // row 3: counter starts on the first real value (1) at "again"
  const cStart = tAgain - 3;
  const cEnd = tNum + 18;
  const count = f < cStart ? 0 : f >= cEnd ? 600000 : Math.max(1, Math.round(600000 * Math.pow((f - cStart) / (cEnd - cStart), 3)));
  const momP = prog(f, tMoment - 3, 8);
  const bilP = prog(f, tBillions - 3, 8);
  const stuckP = pop(f, tStuck - 3, 220, 12);
  return (
    <>
      <Headline kicker="04 / STEP 1" title="Add a" accent="salt" p={h1} />
      <Headline kicker="05 / STEP 2" title="Run a" accent="hash" p={h2} />
      <Headline kicker="06 / STEP 3" title="Hash it" accent="again" p={h3} />

      {/* STEP 1: salt */}
      <div style={rowStyle(0)}>
        {label(0, "SALT = RANDOM STRING", I.salt)}
        <div style={{ position: "absolute", right: 26, top: 18, display: "flex", gap: 10 }}>
          <span style={{ opacity: Math.min(1, rndP) }}><Chip text="RANDOM" col={c.accent} p={rndP} solid size={20} /></span>
          <span style={{ opacity: Math.min(1, evP) }}><Chip text="NEW PER USER" col={c.accent} p={evP} solid size={20} /></span>
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
          <Code text={SALT_A} on={saltP} w={210} style={{ opacity: Math.max(0.35, Math.min(1, saltP)), transform: `scale(${lerp(0.9, 1, Math.min(1, saltP))})` }} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 52, color: mixP > 0.5 ? c.accent : ink(0.3) }}>+</span>
          <Code text={PW} on={1} w={270} />
          <Svg d={I.arrow} col={mixP > 0.5 ? c.accent : ink(0.3)} size={40} sw={2.4} />
        </div>
        <div style={{ position: "absolute", left: 26, right: 26, bottom: 16, height: 52, borderRadius: 14, background: brand.t.code, border: `2px solid ${mixP > 0.5 ? c.accent : ink(0.1)}`, display: "flex", alignItems: "center", padding: "0 18px", gap: 14, opacity: Math.max(0.35, mixP) }}>
          <Mono size={20} color={mixP > 0.5 ? c.accent : c.muted} weight={700} spacing={3}>MIXED</Mono>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 30, color: mixP > 0.5 ? c.text : ink(0.3) }}>
            {mixP > 0.5 ? <><span style={{ color: c.accent }}>{SALT_A}</span>{PW}</> : "· · ·"}
          </span>
        </div>
      </div>

      {/* STEP 2: hash = one-way blender */}
      <div style={rowStyle(1)}>
        {label(1, "ONE-WAY HASH (SHA-256)", I.blender)}
        <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
          <Code text={`${SALT_A}${PW}`} on={hashP} size={26} w={330} />
          <div style={{ width: 70, height: 70, borderRadius: 18, background: hashP > 0.5 ? alpha(c.accent, 0.18) : brand.t.code, border: `2px solid ${hashP > 0.5 ? c.accent : ink(0.15)}`, display: "flex", alignItems: "center", justifyContent: "center", transform: `rotate(${hashP > 0.5 && sameP < 0.5 ? Math.sin(f / 2) * 8 : 0}deg)` }}>
            <Svg d={I.blender} col={hashP > 0.5 ? c.accent : ink(0.3)} size={44} />
          </div>
          <Code text={hashP > 0.5 ? typedOf(`${H_SALT_A}…`, f, tHash - 3) || " " : "· · ·"} on={hashP} size={30} w={300} />
        </div>
        <div style={{ position: "absolute", left: 26, bottom: 16, display: "flex", gap: 10 }}>
          <span style={{ opacity: Math.min(1, owP) }}><Chip text="ONE-WAY" col={c.accent} p={owP} solid size={20} /></span>
          <span style={{ opacity: Math.min(1, sameP) }}><Chip text="SAME IN → SAME OUT" col={c.accent} p={sameP} size={20} /></span>
          <span style={{ opacity: Math.min(1, backP), transform: `scale(${lerp(0.85, 1, Math.min(1, backP))})`, display: "inline-block", ...plate(c.red), padding: "6px 12px", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 20, color: c.red, whiteSpace: "nowrap" }}>CAN'T TURN BACK ✗</span>
        </div>
      </div>

      {/* STEP 3: repeat 600,000 times */}
      <div style={rowStyle(2)}>
        {label(2, "REPEAT · SLOW ON PURPOSE", I.repeat)}
        <div style={{ display: "flex", alignItems: "center", gap: 22 }}>
          <div style={{ width: 380 }}>
            <Mono size={20} color={c.muted} weight={700} spacing={3}>ROUNDS</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 76, letterSpacing: -3, lineHeight: 1, color: count >= 600000 ? c.accent : count > 0 ? c.text : ink(0.3) }}>
              {count > 0 ? `×${count.toLocaleString("en-US")}` : "×?"}
            </div>
          </div>
          <div style={{ flex: 1, display: "flex", flexDirection: "column", gap: 10 }}>
            <div style={{ display: "flex", alignItems: "center", gap: 10, opacity: Math.max(0.3, momP) }}>
              <Svg d={I.user} col={momP > 0.5 ? c.accent : c.muted} size={30} />
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, color: momP > 0.5 ? c.text : ink(0.4), whiteSpace: "nowrap" }}>you: a moment ✓</span>
            </div>
            <div style={{ display: "flex", alignItems: "center", gap: 10, opacity: Math.max(0.3, bilP) }}>
              <Svg d={I.hacker} col={bilP > 0.5 ? c.red : c.muted} size={30} />
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, color: bilP > 0.5 ? c.text : ink(0.4), whiteSpace: "nowrap" }}>hacker: billions of guesses</span>
            </div>
          </div>
        </div>
        <div style={{ position: "absolute", right: 26, bottom: 16 }}>
          <span style={{ opacity: Math.min(1, stuckP), transform: `scale(${lerp(0.85, 1, Math.min(1, stuckP))})`, display: "inline-block", ...plate(c.red), padding: "6px 12px", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, color: c.red, whiteSpace: "nowrap" }}>HACKER STUCK ✗</span>
        </div>
      </div>
    </>
  );
};

/* -------------------------------------------------------------- 07 twist */
export const Twist: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("twist").startFrame;
  const tWithout = wf("twist", "without") - s0;
  const tSame = wf("twist", "same", 1) - s0;
  const tLists = wf("twist", "lists") - s0;
  const tUnique = wf("twist", "unique") - s0;
  const tSaltW = wf("twist", "salt", 1) - s0;
  const box = pop(f, -4, 200, 14);
  const noS = prog(f, tWithout - 3, 8);
  const same = pop(f, tSame - 3, 220, 12);
  const lst = prog(f, tLists - 3, 10);
  const withS = prog(f, tSaltW - 3, 10);
  const uniq = pop(f, tUnique - 3, 220, 12);
  const row = (name: string, salt: string | null, hash: string, hot: number, col: string) => (
    <div style={{ height: 70, borderRadius: 14, background: brand.t.code, border: `2px solid ${hot > 0.5 ? col : ink(0.1)}`, display: "flex", alignItems: "center", gap: 14, padding: "0 18px" }}>
      <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, color: c.muted, width: 70 }}>{name}</span>
      <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, color: c.text, width: 300, whiteSpace: "nowrap" }}>{salt ? <span style={{ color: c.accent }}>{salt}+</span> : null}{PW}</span>
      <Svg d={I.arrow} col={ink(0.4)} size={26} sw={2.4} />
      <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, color: hot > 0.5 ? col : c.text, whiteSpace: "nowrap" }}>{hash}…</span>
    </div>
  );
  return (
    <>
      <Headline kicker="07 / THE TWIST" title="Why the" accent="salt?" p={prog(f, -4, 10)} />
      {/* no salt */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 430, height: 270, ...card(same * 0.5, c.red), padding: "20px 26px", boxSizing: "border-box", opacity: Math.min(1, box) * lerp(0.55, 1, noS) }}>
        <div style={{ display: "flex", alignItems: "center", gap: 14, marginBottom: 14 }}>
          <Mono size={22} color={noS > 0.5 ? c.text : c.muted} weight={700} spacing={4}>NO SALT</Mono>
          <span style={{ marginLeft: "auto", ...plate(c.red), padding: "6px 14px", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 22, color: c.red, opacity: Math.min(1, same), transform: `scale(${lerp(0.85, 1, Math.min(1, same))})`, display: "inline-block" }}>SAME HASH ✗</span>
        </div>
        <div style={{ display: "flex", flexDirection: "column", gap: 12 }}>
          {row("ali", null, H_PLAIN, same, c.red)}
          {row("sara", null, H_PLAIN, same, c.red)}
        </div>
      </div>
      {/* hacker's list */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 720, height: 210, ...card(lst * 0.4, c.red), padding: "20px 26px", boxSizing: "border-box", opacity: Math.min(1, box) * lerp(0.45, 1, lst) }}>
        <div style={{ display: "flex", alignItems: "center", gap: 12, marginBottom: 12 }}>
          <Svg d={I.list} col={lst > 0.5 ? c.red : c.muted} size={30} />
          <Mono size={22} color={lst > 0.5 ? c.text : c.muted} weight={700} spacing={4}>HACKERS' LIST OF COMMON HASHES</Mono>
        </div>
        {[
          ["8d969eef6eca…", "123456"],
          ["5e884898da28…", "password"],
        ].map(([h, p]) => (
          <div key={p} style={{ display: "flex", gap: 18, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28, color: lst > 0.5 ? c.text : ink(0.35), marginTop: 6 }}>
            <span>{h}</span><span style={{ color: c.muted }}>=</span><span style={{ color: lst > 0.5 ? c.red : ink(0.35) }}>{p}</span>
          </div>
        ))}
      </div>
      {/* with salt */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 950, height: 270, ...card(uniq * 0.6), padding: "20px 26px", boxSizing: "border-box", opacity: Math.min(1, box) * lerp(0.45, 1, withS) }}>
        <div style={{ display: "flex", alignItems: "center", gap: 14, marginBottom: 14 }}>
          <Mono size={22} color={withS > 0.5 ? c.accent : c.muted} weight={700} spacing={4}>WITH SALT</Mono>
          <span style={{ marginLeft: "auto", opacity: Math.min(1, uniq) }}><Chip text="UNIQUE ✓" col={c.accent} p={uniq} solid size={22} /></span>
        </div>
        <div style={{ display: "flex", flexDirection: "column", gap: 12 }}>
          {row("ali", SALT_A, H_SALT_A, uniq, c.accent)}
          {row("sara", SALT_B, H_SALT_B, uniq, c.accent)}
        </div>
      </div>
    </>
  );
};

/* ------------------------------------------------------- 08 step 4 check */
export const Check: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("check").startFrame;
  const tSalt = wf("check", "salt") - s0;
  const tHash = wf("check", "hash") - s0;
  const tLog = wf("check", "log") - s0;
  const tSteps = wf("check", "steps") - s0;
  const tMatch = wf("check", "match") - s0;
  const tIn = wf("check", "youre") - s0;
  const box = pop(f, -4, 200, 14);
  const sP = prog(f, tSalt - 3, 8);
  const hP = prog(f, tHash - 3, 8);
  const lg = prog(f, tLog - 3, 8);
  const run = prog(f, tSteps - 3, 8);
  const mt = pop(f, tMatch - 3, 220, 12);
  const inP = prog(f, tIn - 3, 8);
  return (
    <>
      <Headline kicker="08 / STEP 4" title="Store and" accent="compare" p={prog(f, -4, 10)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 430, height: 250, ...card(0.12 + 0.4 * hP), padding: "22px 28px", boxSizing: "border-box", opacity: Math.min(1, box) }}>
        <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
          <Svg d={I.db} col={c.accent} size={36} />
          <Mono size={22} color={c.accent} weight={700} spacing={4}>THE DATABASE SAVES</Mono>
          <span style={{ marginLeft: "auto", opacity: Math.min(1, hP) }}><Chip text="NO PASSWORD ✓" col={c.accent} p={hP} solid size={20} /></span>
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 16, marginTop: 22 }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 30, color: c.muted }}>ali</span>
          <div style={{ opacity: Math.max(0.35, sP) }}>
            <Mono size={18} color={c.muted} weight={700} spacing={3}>SALT</Mono>
            <Code text={SALT_A} on={sP} w={200} size={30} />
          </div>
          <div style={{ opacity: Math.max(0.35, hP) }}>
            <Mono size={18} color={c.muted} weight={700} spacing={3}>HASH</Mono>
            <Code text={`${H_FINAL}…`} on={hP} w={400} size={30} />
          </div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 710, height: 510, ...card(mt * 0.6), padding: "22px 28px", boxSizing: "border-box", opacity: Math.min(1, box) * lerp(0.55, 1, lg) }}>
        <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
          <Svg d={I.key} col={lg > 0.5 ? c.accent : c.muted} size={36} />
          <Mono size={22} color={lg > 0.5 ? c.accent : c.muted} weight={700} spacing={4}>YOU LOG IN</Mono>
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 14, marginTop: 18 }}>
          <Code text={lg > 0.5 ? typedOf(PW, f, tLog - 3, 1) || " " : "· · ·"} on={lg} w={280} />
          <Svg d={I.arrow} col={run > 0.5 ? c.accent : ink(0.3)} size={36} sw={2.4} />
          <Code text={<><span style={{ color: c.accent }}>+{SALT_A}</span>&nbsp;×600,000</>} on={run} size={26} w={400} style={{ opacity: Math.max(0.35, run) }} />
        </div>
        <div style={{ marginTop: 22, display: "flex", flexDirection: "column", gap: 12 }}>
          {[
            { l: "NEW", v: run > 0.5 ? `${H_FINAL}…` : "· · ·", p: run },
            { l: "SAVED", v: `${H_FINAL}…`, p: 1 },
          ].map((r) => (
            <div key={r.l} style={{ display: "flex", alignItems: "center", gap: 18 }}>
              <div style={{ width: 120 }}><Mono size={20} color={c.muted} weight={700} spacing={3}>{r.l}</Mono></div>
              <Code text={r.v} on={Math.max(r.p, mt)} w={400} size={32} />
              {mt > 0.5 ? <Svg d={I.check} col={c.accent} size={40} sw={3} /> : null}
            </div>
          ))}
        </div>
        <div style={{ position: "absolute", left: 28, bottom: 22, display: "flex", gap: 14, alignItems: "center" }}>
          <span style={{ opacity: Math.min(1, mt) }}><Chip text="MATCH ✓" col={c.accent} p={mt} solid size={24} /></span>
          <span style={{ opacity: Math.min(1, inP), fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: c.text }}>you're in</span>
        </div>
      </div>
    </>
  );
};

/* -------------------------------------------------------------- 09 recap */
export const Recap: React.FC = () => {
  const f = useCurrentFrame();
  // rendered 14 frames ahead (Video.tsx) so the say-this card + first row are already in on the first recap frame
  const s0 = sceneOf("recap").startFrame - 14;
  const tSalt = wf("recap", "salt") - s0;
  const tHash = wf("recap", "hash") - s0;
  const tRepeat = wf("recap", "repeat") - s0;
  const tStore = wf("recap", "store") - s0;
  const tOne = wf("recap", "one") - s0;
  const bar = pop(f, 4, 180, 14);
  const ok = pop(f, tOne - 4, 220, 11);
  return (
    <>
      <InterviewSayThis
        items={[
          { title: "1. Add a salt", sub: "random, new for every user", at: Math.min(tSalt - 6, 8) },
          { title: "2. Hash it", sub: "one-way: can't turn it back", at: tHash - 6 },
          { title: "3. Repeat it", sub: "600,000 rounds slow down guessing", at: tRepeat - 6 },
          { title: "4. Store and compare", sub: "save salt + hash, never the password", at: tStore - 6 },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1010, height: 190, ...card(0.1 + Math.min(1, ok) * 0.5), padding: "20px 32px", boxSizing: "border-box", opacity: Math.min(1, bar), transform: `scale(${lerp(0.94, 1, Math.min(1, bar))})`, display: "flex", alignItems: "center", gap: 26 }}>
        <div style={{ width: 130, height: 130, borderRadius: 30, background: brand.t.code, border: `3px solid ${c.accent}`, display: "flex", alignItems: "center", justifyContent: "center" }}>
          <Svg d={I.lock} col={c.accent} size={80} />
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 14, opacity: lerp(0.45, 1, Math.min(1, ok)) }}>
          <Svg d={I.check} col={c.accent} size={44} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: c.text, lineHeight: 1.1 }}>Four steps,<br /><span style={{ color: c.accent }}>one safe password</span></span>
        </div>
      </div>
    </>
  );
};

/* ---------------------------------------------------------------- 10 cta */
export const Cta: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("cta").startFrame - 20;
  const tC = wf("cta", "comment") - s0;
  const tF = wf("cta", "follow") - s0;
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
      <CtaScene kicker="10 / YOUR TURN" line1="Could you explain" accent="password hashing?" typedText="salt, hash, repeat" tComment={tC} tFollow={tF} />
    </>
  );
};

export { SALT_A, H_FINAL };
