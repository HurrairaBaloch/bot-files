import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { clamp, lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { Badge, CtaScene, Headline } from "../../../shared/Kit";
import { InterviewSayThis, StampSlam } from "../../../shared/styles";
import { sceneOf, wf } from "../timeline";

const c = brand.color;

/** Dark plate so red / amber type always has contrast. */
const plate = (col: string): React.CSSProperties => ({ background: alpha("#000000", 0.6), border: `2px solid ${col}`, borderRadius: 14, padding: "6px 16px" });

/* ------------------------------------------------------------------ icons */
const Svg: React.FC<{ d: string; col: string; size?: number; sw?: number }> = ({ d, col, size = 64, sw = 1.8 }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={col} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>
);
const I = {
  lock: "M6 11h12v10H6zM8.5 11V7.5a3.5 3.5 0 0 1 7 0V11M12 15v2.5",
  open: "M6 11h12v10H6zM8.5 11V7.5a3.5 3.5 0 0 1 6.8-1.2M12 15v2.5",
  eye: "M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12zM12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6z",
  laptop: "M4 5h16v11H4zM2 19h20",
  wifi: "M2 8.5a15 15 0 0 1 20 0M5 12a10 10 0 0 1 14 0M8.5 15.5a5 5 0 0 1 7 0M12 19h.01",
  router: "M3 14h18v6H3zM7 17h.01M11 17h.01M8 14l-2-6M16 14l2-6",
  server: "M4 3h16v7H4zM4 14h16v7H4zM8 6.5h.01M8 17.5h.01",
  key: "M15 7a4 4 0 1 1-3.3 6.3L4 21H2v-2l1-1h2v-2h2l2.7-2.7A4 4 0 0 1 15 7zM16 9h.01",
  check: "M5 12l5 5L20 7",
  msg: "M3 5h18v12H8l-5 4z",
};

/** Real-looking ciphertext that keeps shuffling (deterministic per frame). */
const CHARS = "ABCDEF0123456789abcdef+/=#%";
const cipher = (n: number, seed: number) => {
  let s = "";
  let x = (seed * 9301 + 49297) % 233280;
  for (let i = 0; i < n; i++) {
    x = (x * 9301 + 49297) % 233280;
    s += CHARS[x % CHARS.length];
  }
  return s;
};

/* paint colours (the paint demo is its own palette, not UI semantics) */
const P = { shared: "#FFE36E", you: "#B07CFF", srv: "#FF8A3D" };
const mixHex = (...hs: string[]) => {
  const rgb = hs.map((h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16)));
  const avg = [0, 1, 2].map((k) => Math.round(rgb.reduce((a, v) => a + v[k], 0) / rgb.length));
  return "#" + avg.map((v) => v.toString(16).padStart(2, "0")).join("");
};
const MIX_YOU = mixHex(P.shared, P.you);
const MIX_SRV = mixHex(P.shared, P.srv);
const KEY = mixHex(P.shared, P.you, P.srv);

const Blob: React.FC<{ col: string; size?: number; p?: number; label?: string; dashed?: boolean; glow?: number }> = ({ col, size = 110, p = 1, label, dashed, glow = 0 }) => (
  <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 10 }}>
    <div style={{ position: "relative", width: size, height: size }}>
      <div style={{ position: "absolute", inset: 0, borderRadius: size, border: `3px dashed ${ink(0.18)}`, opacity: dashed ? 1 - p : 0 }} />
      <div
        style={{
          position: "absolute", inset: 0, borderRadius: size, background: `radial-gradient(circle at 35% 30%, ${alpha(col, 1)}, ${alpha(col, 0.78)})`,
          opacity: p, transform: `scale(${lerp(0.6, 1, Math.min(1, p))})`, boxShadow: glow > 0 ? `0 0 ${50 * glow}px ${alpha(col, 0.7)}` : "none",
        }}
      />
    </div>
    {label ? <Mono size={20} color={p > 0.5 ? c.text : c.muted} weight={700} spacing={2}>{label}</Mono> : null}
  </div>
);

/* ---------------------------------------------------------------- 01 hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("hook").startFrame;
  const tPw = wf("hook", "password") - s0;
  const tWifi = wf("hook", "wi-fi") - s0;
  const pw = pop(f, tPw - 2, 220, 10);
  const eye = pop(f, tWifi - 4, 210, 11);
  const q = pop(f, tWifi + 6, 220, 10);
  const lockGlow = 0.5 + Math.sin(f / 6) * 0.2;
  return (
    <>
      <Headline kicker="01 / SAME CAFE WI-FI" title="How HTTPS" accent="works" p={1} />
      {/* HTTP: readable */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 390, ...card(0.1, c.red), border: `2px solid ${alpha(c.red, 0.55)}`, padding: "26px 34px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
            <Svg d={I.open} col={c.red} size={46} />
            <span style={{ ...plate(c.red) }}><Mono size={26} color={c.red} weight={700} spacing={3}>HTTP</Mono></span>
          </div>
          <div style={{ display: "flex", alignItems: "center", gap: 10, opacity: 0.55 + 0.45 * Math.min(1, eye), transform: `scale(${lerp(1, 1.08, Math.min(1, eye))})` }}>
            <Svg d={I.eye} col={c.red} size={44} />
            <Mono size={22} color={c.text} weight={700} spacing={2}>WI-FI CAN READ</Mono>
          </div>
        </div>
        <div style={{ marginTop: 26, background: brand.t.code, borderRadius: 16, padding: "18px 26px", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, lineHeight: 1.5, color: ink(0.85) }}>
          <div>POST /login</div>
          <div><span style={{ color: c.muted }}>user:</span> ali</div>
          <div>
            <span style={{ color: c.muted }}>password:</span>{" "}
            <span style={{ ...plate(c.red), padding: "0 12px", color: c.red, display: "inline-block", transform: `scale(${lerp(1, 1.08, Math.min(1, pw))})`, transformOrigin: "left center" }}>sunny123</span>
          </div>
        </div>
      </div>
      {/* HTTPS: scrambled */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 860, height: 390, ...card(0.35), padding: "26px 34px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
            <div style={{ filter: `drop-shadow(0 0 ${14 * lockGlow}px ${c.accent})` }}><Svg d={I.lock} col={c.accent} size={46} /></div>
            <Badge text="HTTPS" solid size={26} />
          </div>
          <Mono size={22} color={c.text} weight={700} spacing={2}>WI-FI SEES NOISE</Mono>
        </div>
        <div style={{ marginTop: 26, background: brand.t.code, borderRadius: 16, padding: "18px 26px", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, lineHeight: 1.5, color: alpha(c.accent, 0.85), letterSpacing: 1, overflow: "hidden", whiteSpace: "nowrap" }}>
          <div>{cipher(30, Math.floor(f / 3))}</div>
          <div>{cipher(30, Math.floor(f / 3) + 77)}</div>
          <div>{cipher(30, Math.floor(f / 3) + 151)}</div>
        </div>
        <div style={{ position: "absolute", right: 34, bottom: 30, width: 92, height: 92, borderRadius: 92, background: c.accent, color: c.bg, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, opacity: q, transform: `scale(${lerp(0.6, 1, Math.min(1, q))})`, boxShadow: `0 0 40px ${alpha(c.accent, 0.6)}` }}>?</div>
      </div>
    </>
  );
};

/* ------------------------------------------------------------- 02 problem */
const HOPS = [
  { n: "YOU", d: I.laptop },
  { n: "WI-FI", d: I.wifi },
  { n: "ROUTER", d: I.router },
  { n: "SERVER", d: I.server },
];
export const Problem: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("problem").startFrame;
  const tPlain = wf("problem", "plain", 1) - s0;
  const tEvery = wf("problem", "every") - s0;
  const tRead = wf("problem", "read") - s0;
  const tChange = wf("problem", "change") - s0;
  const travel = prog(f, 4, Math.max(20, tEvery), (t) => t);
  const readP = pop(f, tRead - 3, 220, 11);
  const chg = prog(f, tChange - 3, 8);
  const chgPop = pop(f, tChange - 3, 220, 10);
  const W = 960;
  const step = (W - 150) / 3;
  return (
    <>
      <Headline kicker="02 / PLAIN HTTP" title="Plain" accent="text" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, width: W, top: 450, height: 230 }}>
        <div style={{ position: "absolute", left: 75, right: 75, top: 74, height: 4, background: ink(0.14), borderRadius: 2 }} />
        <div style={{ position: "absolute", left: 75, width: (W - 150) * travel, top: 74, height: 4, background: c.red, borderRadius: 2 }} />
        {HOPS.map((h, i) => {
          const p = pop(f, 2 + i * 3, 200, 14);
          const spy = i > 0 && i < 3 ? prog(f, tEvery - 2 + (i - 1) * 4, 8) : 0;
          const tone = spy > 0.5 ? c.red : i === 0 || i === 3 ? c.accent : ink(0.6);
          return (
            <div key={h.n} style={{ position: "absolute", left: i * step, top: 0, width: 150, display: "flex", flexDirection: "column", alignItems: "center", gap: 14, opacity: p, transform: `scale(${lerp(0.8, 1, Math.min(1, p))})` }}>
              <div style={{ width: 150, height: 150, ...card(0.15, tone), border: `2px solid ${alpha(tone, 0.6)}`, borderRadius: 34, display: "flex", alignItems: "center", justifyContent: "center", position: "relative" }}>
                <Svg d={h.d} col={tone} size={70} />
                {i > 0 && i < 3 ? (
                  <div style={{ position: "absolute", top: -22, right: -14, width: 56, height: 56, borderRadius: 56, background: c.bg, border: `2px solid ${c.red}`, display: "flex", alignItems: "center", justifyContent: "center", opacity: spy, transform: `scale(${lerp(0.5, 1, spy)})` }}>
                    <Svg d={I.eye} col={c.red} size={34} />
                  </div>
                ) : null}
              </div>
              <Mono size={22} color={c.text} weight={700} spacing={3}>{h.n}</Mono>
            </div>
          );
        })}
        <div style={{ position: "absolute", left: 75 + (W - 150) * travel - 22, top: 54, width: 44, height: 44, borderRadius: 12, background: c.red, boxShadow: `0 0 24px ${alpha(c.red, 0.7)}`, opacity: travel > 0.98 ? 0 : 1 }} />
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 730, height: 520, ...card(0.12), padding: "28px 36px", boxSizing: "border-box", opacity: pop(f, 5, 180, 14) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={24} color={c.muted} weight={700} spacing={4}>THE PACKET</Mono>
          <span style={{ ...plate(c.red), opacity: prog(f, tPlain - 2, 8) }}><Mono size={22} color={c.red} weight={700} spacing={3}>NO LOCK</Mono></span>
        </div>
        <div style={{ marginTop: 22, background: brand.t.code, borderRadius: 16, padding: "20px 28px", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 44, lineHeight: 1.6, color: ink(0.88) }}>
          <div><span style={{ color: c.muted }}>to:</span> bank.com</div>
          <div><span style={{ color: c.muted }}>password:</span> sunny123</div>
          <div style={{ display: "flex", alignItems: "center", gap: 18 }}>
            <span style={{ color: c.muted }}>send:</span>
            <span style={{ position: "relative", opacity: lerp(1, 0.45, chg) }}>
              $10
              <span style={{ position: "absolute", left: -4, right: -4, top: "52%", height: 5, background: c.red, borderRadius: 3, transform: `scaleX(${chg})`, transformOrigin: "left" }} />
            </span>
            <span style={{ ...plate(c.red), padding: "0 14px", color: c.red, opacity: Math.min(1, chgPop), transform: `scale(${lerp(0.7, 1, Math.min(1, chgPop))})` }}>$900</span>
          </div>
        </div>
        <div style={{ display: "flex", gap: 18, marginTop: 26 }}>
          <span style={{ ...plate(c.red), opacity: Math.min(1, readP), transform: `scale(${lerp(0.8, 1, Math.min(1, readP))})` }}><Mono size={24} color={c.red} weight={700} spacing={3}>READ ✓</Mono></span>
          <span style={{ ...plate(c.red), opacity: Math.min(1, chgPop), transform: `scale(${lerp(0.8, 1, Math.min(1, chgPop))})` }}><Mono size={24} color={c.red} weight={700} spacing={3}>CHANGED ✓</Mono></span>
        </div>
      </div>
    </>
  );
};

/* ------------------------------------------------------------ 03 question */
export const Question: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("question").startFrame;
  const tKey = wf("question", "secret") - s0;
  const tNever = wf("question", "never") - s0;
  const tListen = wf("question", "listening") - s0;
  const keyP = pop(f, tKey - 3, 200, 11);
  const never = pop(f, tNever - 3, 210, 11);
  const ears = (i: number) => prog(f, tListen - 6 + i * 4, 8);
  const side = (label: string, d: string, x: number, delay: number) => {
    const p = pop(f, delay, 200, 14);
    return (
      <div style={{ position: "absolute", left: x, top: 450, width: 300, height: 260, ...card(0.25), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 18, opacity: p, transform: `scale(${lerp(0.85, 1, Math.min(1, p))})` }}>
        <Svg d={d} col={c.accent} size={96} />
        <Mono size={26} color={c.text} weight={700} spacing={4}>{label}</Mono>
      </div>
    );
  };
  return (
    <>
      <Headline kicker="03 / THE REAL PROBLEM" title="Share a" accent="secret?" p={prog(f, 0, 12)} />
      {side("BROWSER", I.laptop, 60, 2)}
      {side("SERVER", I.server, 720, 5)}
      <div style={{ position: "absolute", left: 360, right: 360, top: 578, height: 0, borderTop: `4px dashed ${ink(0.25)}` }} />
      <div style={{ position: "absolute", left: 470, top: 520, width: 140, height: 120, display: "flex", alignItems: "center", justifyContent: "center", opacity: Math.min(1, keyP), transform: `scale(${lerp(0.6, 1, Math.min(1, keyP))})` }}>
        <div style={{ width: 116, height: 116, borderRadius: 30, background: c.bg, border: `3px solid ${c.amber}`, display: "flex", alignItems: "center", justifyContent: "center", position: "relative" }}>
          <Svg d={I.key} col={c.amber} size={62} />
          <div style={{ position: "absolute", top: -18, right: -18, width: 46, height: 46, borderRadius: 46, background: c.amber, color: "#1a1200", fontFamily: brand.font.sans, fontWeight: 800, fontSize: 34, display: "flex", alignItems: "center", justifyContent: "center" }}>?</div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 735, textAlign: "center", opacity: Math.min(1, never), transform: `scale(${lerp(0.8, 1, Math.min(1, never))})` }}>
        <span style={{ ...plate(c.amber) }}><Mono size={28} color={c.amber} weight={700} spacing={4}>NEVER MET · NO SHARED SECRET</Mono></span>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 830, height: 420, ...card(0.1 + ears(2) * 0.3, c.red), padding: "30px 36px", boxSizing: "border-box", opacity: pop(f, 6, 180, 14) }}>
        <Mono size={24} color={c.muted} weight={700} spacing={4}>ON THE WIRE</Mono>
        <div style={{ display: "flex", justifyContent: "space-around", marginTop: 34 }}>
          {["WI-FI", "ROUTER", "ISP"].map((n, i) => (
            <div key={n} style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 14 }}>
              <div style={{ width: 130, height: 130, borderRadius: 130, border: `3px solid ${ears(i) > 0.5 ? c.red : ink(0.2)}`, background: ears(i) > 0.5 ? alpha(c.red, 0.14) : "transparent", display: "flex", alignItems: "center", justifyContent: "center", transform: `scale(${lerp(1, 1.08, ears(i))})` }}>
                <Svg d={I.eye} col={ears(i) > 0.5 ? c.red : ink(0.45)} size={64} />
              </div>
              <Mono size={22} color={c.text} weight={700} spacing={3}>{n}</Mono>
            </div>
          ))}
        </div>
        <div style={{ textAlign: "center", marginTop: 30, opacity: prog(f, tListen, 10) }}>
          <span style={{ ...plate(c.red) }}><Mono size={26} color={c.red} weight={700} spacing={3}>EVERYONE SEES EVERY MESSAGE</Mono></span>
        </div>
      </div>
    </>
  );
};

/* --------------------------------------------------------------- 04 cert */
export const Cert: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("cert").startFrame;
  const tHello = wf("cert", "hello") - s0;
  const tCert = wf("cert", "certificate") - s0;
  const tId = wf("cert", "id") - s0;
  const tTrust = wf("cert", "trusts") - s0;
  const b1 = pop(f, Math.min(tHello - 4, 10), 200, 13);
  const b2 = pop(f, tCert - 6, 200, 13);
  const cardP = pop(f, 6, 170, 14);
  const lit = prog(f, tCert - 2, 10);
  const idP = prog(f, tId - 2, 10);
  const trust = pop(f, tTrust - 2, 220, 10);
  const row = (k: string, v: string, at: number, col = c.text) => (
    <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", padding: "12px 0", borderBottom: `1px solid ${ink(0.08)}`, opacity: lerp(0.35, 1, prog(f, at, 10)) }}>
      <Mono size={22} color={c.muted} weight={700} spacing={3}>{k}</Mono>
      <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, color: col }}>{v}</span>
    </div>
  );
  return (
    <>
      <Headline kicker="04 / STEP 1" title="Show your" accent="ID" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, top: 440, ...card(0.2), borderRadius: "28px 28px 28px 8px", padding: "18px 30px", opacity: b1, transform: `translateX(${(1 - Math.min(1, b1)) * -40}px)`, display: "flex", alignItems: "center", gap: 16 }}>
        <Svg d={I.laptop} col={c.accent} size={40} />
        <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: c.text }}>hello 👋</span>
      </div>
      <div style={{ position: "absolute", right: 60, top: 560, ...card(0.35), borderRadius: "28px 28px 8px 28px", padding: "18px 30px", opacity: b2, transform: `translateX(${(1 - Math.min(1, b2)) * 40}px)`, display: "flex", alignItems: "center", gap: 16 }}>
        <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: c.text }}>here's my certificate</span>
        <Svg d={I.server} col={c.accent} size={40} />
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 690, height: 560, ...card(0.15 + lit * 0.45), padding: "28px 36px", boxSizing: "border-box", opacity: cardP, transform: `scale(${lerp(0.94, 1, Math.min(1, cardP))})` }}>
        <div style={{ display: "flex", alignItems: "center", gap: 24 }}>
          <div style={{ width: 120, height: 140, borderRadius: 20, background: alpha(c.accent, 0.1 + idP * 0.15), border: `2px solid ${alpha(c.accent, 0.4 + idP * 0.6)}`, display: "flex", alignItems: "center", justifyContent: "center" }}>
            <Svg d={I.lock} col={c.accent} size={70} />
          </div>
          <div>
            <Mono size={22} color={c.accent} weight={700} spacing={4}>CERTIFICATE · ID CARD</Mono>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 60, color: c.text, letterSpacing: -1.5, marginTop: 6 }}>bank.com</div>
          </div>
        </div>
        <div style={{ marginTop: 18 }}>
          {row("SITE", "bank.com", tCert)}
          {row("SIGNED BY", "Let's Encrypt", tCert + 8, c.accent)}
          {row("PUBLIC KEY", "04:9f:2a:7c…", tCert + 16)}
        </div>
        <div style={{ marginTop: 24, display: "flex", alignItems: "center", gap: 16, opacity: Math.min(1, trust), transform: `scale(${lerp(0.85, 1, Math.min(1, trust))})`, transformOrigin: "left center" }}>
          <div style={{ width: 54, height: 54, borderRadius: 54, background: c.accent, display: "flex", alignItems: "center", justifyContent: "center" }}><Svg d={I.check} col={c.bg} size={34} sw={3} /></div>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: c.text }}>Your browser <span style={{ color: c.accent }}>trusts</span> the signer</span>
        </div>
      </div>
    </>
  );
};

/* ---------------------------------------------------------------- 05 mix */
export const Mix: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("mix").startFrame;
  const tPaint = wf("mix", "paint") - s0;
  const tSecret = wf("mix", "secret") - s0;
  const tMix = wf("mix", "mix") - s0;
  const tAgain = wf("mix", "again") - s0;
  const tSame = wf("mix", "same") - s0;
  const tKey = wf("mix", "key") - s0;
  const shared = pop(f, Math.min(tPaint - 4, 8), 200, 13);
  const secret = pop(f, tSecret - 3, 200, 12);
  const mixed = pop(f, tMix - 10, 200, 12);
  const fly = prog(f, tMix - 2, 22);
  const again = pop(f, tAgain - 4, 200, 12);
  const same = pop(f, tSame - 3, 200, 11);
  const keyP = prog(f, tKey - 2, 10);
  const colX = [60, 600];
  const W = 420;
  const lane = (y: number, h: number, i: number, children: React.ReactNode, glow = 0) => (
    <div style={{ position: "absolute", left: colX[i], top: y, width: W, height: h, ...card(glow), display: "flex", alignItems: "center", justifyContent: "center", gap: 18, opacity: pop(f, 2 + i * 3, 180, 14) }}>{children}</div>
  );
  const plus = (p: number) => <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 54, color: c.muted, opacity: p }}>+</span>;
  return (
    <>
      <Headline kicker="05 / STEP 2 · THE TRICK" title="Mix the" accent="key" p={prog(f, 0, 12)} />
      {["YOU", "SERVER"].map((n, i) => (
        <div key={n} style={{ position: "absolute", left: colX[i], width: W, top: 430, textAlign: "center", opacity: prog(f, 2, 10) }}>
          <Mono size={26} color={c.accent} weight={700} spacing={5}>{n}</Mono>
        </div>
      ))}
      {/* row 1: shared + secret */}
      {[0, 1].map((i) => lane(480, 210, i, (
        <>
          <Blob col={P.shared} size={96} p={shared} label="SHARED" dashed />
          {plus(Math.min(1, secret))}
          <Blob col={i === 0 ? P.you : P.srv} size={96} p={secret} label="SECRET" dashed />
        </>
      ), 0.1))}
      {/* row 2: the mixes, swapped across the wire */}
      {[0, 1].map((i) => lane(720, 210, i, (
        <>
          <Mono size={22} color={c.muted} weight={700} spacing={3}>{fly > 0.5 ? "GOT" : "SEND"}</Mono>
          <div style={{ width: 96 }} />
        </>
      ), 0.06))}
      {[0, 1].map((i) => {
        const from = colX[i] + W / 2 + 40;
        const to = colX[1 - i] + W / 2 + 40;
        const x = lerp(from, to, fly);
        const arc = Math.sin(fly * Math.PI) * -60;
        return (
          <div key={i} style={{ position: "absolute", left: x - 48, top: 752 + arc, opacity: Math.min(1, mixed), zIndex: 2 }}>
            <Blob col={i === 0 ? MIX_YOU : MIX_SRV} size={96} p={mixed} label="MIX" />
          </div>
        );
      })}
      <div style={{ position: "absolute", left: 480, width: 120, top: 700, textAlign: "center", opacity: prog(f, tMix, 10) }}>
        <Mono size={20} color={c.muted} weight={700} spacing={2}>PUBLIC</Mono>
      </div>
      {/* row 3: add own secret again -> same colour */}
      {[0, 1].map((i) => lane(960, 290, i, (
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 14 }}>
          <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
            <Blob col={i === 0 ? MIX_SRV : MIX_YOU} size={62} p={again} dashed />
            {plus(Math.min(1, again))}
            <Blob col={i === 0 ? P.you : P.srv} size={62} p={again} dashed />
            <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: c.muted, opacity: Math.min(1, same) }}>=</span>
            <Blob col={KEY} size={96} p={same} dashed glow={keyP} />
          </div>
          <div style={{ opacity: keyP, display: "flex", alignItems: "center", gap: 10 }}>
            <Svg d={I.key} col={c.accent} size={34} />
            <Mono size={24} color={c.accent} weight={700} spacing={3}>SAME KEY</Mono>
          </div>
        </div>
      ), 0.08 + keyP * 0.5))}
    </>
  );
};

/* ----------------------------------------------------------- 06 listener */
export const Listener: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("listener").startFrame;
  const tSees = wf("listener", "sees") - s0;
  const tUnmix = wf("listener", "unmix") - s0;
  const tDh = wf("listener", "diffie-hellman") - s0;
  const box = pop(f, 3, 180, 14);
  const seen = (i: number) => pop(f, Math.min(tSees, 12) + i * 4, 200, 12);
  const no = pop(f, tUnmix - 3, 220, 10);
  return (
    <>
      <Headline kicker="06 / THE LISTENER" title="Can't" accent="unmix" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 330, ...card(0.15, c.red), border: `2px solid ${alpha(c.red, 0.45)}`, padding: "26px 34px", boxSizing: "border-box", opacity: box }}>
        <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
          <Svg d={I.eye} col={c.red} size={42} />
          <Mono size={24} color={c.text} weight={700} spacing={4}>WHAT THE LISTENER SEES</Mono>
        </div>
        <div style={{ display: "flex", justifyContent: "space-around", marginTop: 26 }}>
          <Blob col={P.shared} size={120} p={seen(0)} label="SHARED" />
          <Blob col={MIX_YOU} size={120} p={seen(1)} label="YOUR MIX" />
          <Blob col={MIX_SRV} size={120} p={seen(2)} label="SERVER MIX" />
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 800, height: 250, ...card(0.1), padding: "26px 34px", boxSizing: "border-box", display: "flex", alignItems: "center", gap: 30, opacity: pop(f, 6, 180, 14) }}>
        <div style={{ position: "relative", width: 150, height: 150, flexShrink: 0 }}>
          <div style={{ position: "absolute", inset: 0, borderRadius: 150, border: `3px dashed ${ink(0.3)}`, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.sans, fontWeight: 800, fontSize: 80, color: c.muted }}>?</div>
        </div>
        <div>
          <Mono size={24} color={c.muted} weight={700} spacing={4}>THE KEY</Mono>
          <div style={{ marginTop: 14, opacity: Math.min(1, no), transform: `scale(${lerp(0.8, 1, Math.min(1, no))})`, transformOrigin: "left center" }}>
            <span style={{ ...plate(c.red), display: "inline-block" }}><Mono size={30} color={c.red} weight={700} spacing={3}>CAN'T UNMIX PAINT</Mono></span>
          </div>
        </div>
      </div>
      <StampSlam text="DIFFIE-HELLMAN" at={tDh - 4} rotate={-5} top={1100} />
    </>
  );
};

/* -------------------------------------------------------------- 07 catch */
export const Catch: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("catch").startFrame;
  const tCatch = wf("catch", "catch") - s0;
  const tSlow = wf("catch", "slow") - s0;
  const tOnce = wf("catch", "once") - s0;
  const tAfter = wf("catch", "after") - s0;
  const tAes = wf("catch", "aes") - s0;
  const head = pop(f, Math.min(tCatch, 6), 180, 14);
  const slowFill = prog(f, tSlow - 4, 40, (t) => t);
  const once = pop(f, tOnce - 3, 220, 10);
  const aes = pop(f, tAes - 4, 220, 11);
  const msgs = 6;
  return (
    <>
      <Headline kicker="07 / THE CATCH" title="Slow math," accent="once" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 330, ...card(0.12, c.amber), border: `2px solid ${alpha(c.amber, 0.45)}`, padding: "28px 36px", boxSizing: "border-box", opacity: head }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
            <Svg d={I.key} col={c.amber} size={42} />
            <Mono size={26} color={c.text} weight={700} spacing={4}>KEY MIXING</Mono>
          </div>
          <span style={{ ...plate(c.amber), opacity: prog(f, tSlow - 2, 8) }}><Mono size={24} color={c.amber} weight={700} spacing={3}>SLOW</Mono></span>
        </div>
        <div style={{ marginTop: 34, height: 44, borderRadius: 12, background: ink(0.06), overflow: "hidden" }}>
          <div style={{ width: `${slowFill * 100}%`, height: "100%", background: `repeating-linear-gradient(45deg, ${alpha(c.amber, 0.8)} 0 18px, ${alpha(c.amber, 0.55)} 18px 36px)` }} />
        </div>
        <div style={{ marginTop: 34, display: "flex", alignItems: "center", gap: 20, opacity: Math.min(1, once), transform: `scale(${lerp(0.8, 1, Math.min(1, once))})`, transformOrigin: "left center" }}>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: c.text, letterSpacing: -1.5 }}>Done just</span>
          <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 76, color: c.accent }}>once</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 800, height: 450, ...card(0.1 + aes * 0.4), padding: "28px 36px", boxSizing: "border-box", opacity: pop(f, 8, 180, 14) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
            <Svg d={I.lock} col={c.accent} size={42} />
            <Mono size={26} color={c.text} weight={700} spacing={4}>EVERY MESSAGE AFTER</Mono>
          </div>
          <Badge text="AES · FAST" solid size={24} p={Math.min(1, aes)} />
        </div>
        <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr 1fr", gap: 18, marginTop: 30 }}>
          {Array.from({ length: msgs }).map((_, i) => {
            const p = 0.35 + 0.65 * Math.min(1, pop(f, tAfter + i * 4, 200, 13));
            const locked = prog(f, tAes - 4 + i * 2, 6);
            return (
              <div key={i} style={{ height: 120, borderRadius: 20, background: alpha(c.accent, 0.06 + locked * 0.12), border: `2px solid ${alpha(c.accent, 0.25 + locked * 0.6)}`, display: "flex", alignItems: "center", justifyContent: "center", gap: 12, opacity: Math.min(1, p), transform: `scale(${lerp(0.9, 1, Math.min(1, p))})` }}>
                <Svg d={locked > 0.5 ? I.lock : I.msg} col={locked > 0.5 ? c.accent : ink(0.55)} size={44} />
                <Mono size={24} color={locked > 0.5 ? c.accent : c.muted} weight={700} spacing={2}>{locked > 0.5 ? cipher(4, i * 13) : `MSG ${i + 1}`}</Mono>
              </div>
            );
          })}
        </div>
      </div>
    </>
  );
};

/* ------------------------------------------------------------- 08 strong */
const BIG = "340,282,366,920,938,463,463,374,607,431,768,211,456"; // 2^128
export const Strong: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("strong").startFrame;
  const tOpt = wf("strong", "options") - s0;
  const tUni = wf("strong", "universe") - s0;
  const tGuess = wf("strong", "guessing") - s0;
  const groups = BIG.split(",");
  // reveal starts on the first real group ("340") and completes as "options" is spoken
  const shown = 1 + Math.floor(clamp(f / Math.max(10, tOpt)) * (groups.length - 1));
  const bars = prog(f, tGuess - 4, 16);
  const uni = prog(f, tUni - 4, 10);
  return (
    <>
      <Headline kicker="08 / HOW STRONG?" title="128-bit" accent="key" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 340, ...card(0.3), padding: "28px 36px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={24} color={c.text} weight={700} spacing={4}>POSSIBLE KEYS</Mono>
          <Badge text="2^128" size={24} />
        </div>
        <div style={{ marginTop: 24, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 46, lineHeight: 1.3, color: c.accent, letterSpacing: -1, textShadow: `0 0 30px ${alpha(c.accent, 0.35)}` }}>
          {[groups.slice(0, 7), groups.slice(7)].map((line, li) => (
            <div key={li}>
              {line.map((g, k) => {
                const i = li * 7 + k;
                return <span key={i} style={{ opacity: i < shown ? 1 : 0.12 }}>{g}{i < groups.length - 1 ? "," : ""}</span>;
              })}
            </div>
          ))}
        </div>
        <div style={{ marginTop: 18, opacity: prog(f, tOpt - 4, 10) }}>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 38, color: c.text }}>≈ 340 trillion trillion trillion</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 810, height: 440, ...card(0.12), padding: "28px 36px", boxSizing: "border-box", opacity: pop(f, 6, 180, 14) }}>
        <Mono size={22} color={c.muted} weight={700} spacing={3}>TRY EVERY KEY · 1 BILLION BILLION / SEC</Mono>
        <div style={{ marginTop: 30 }}>
          <div style={{ display: "flex", justifyContent: "space-between" }}>
            <Mono size={24} color={c.text} weight={700} spacing={2}>GUESSING</Mono>
            <Mono size={24} color={c.accent} weight={700} spacing={2}>~10 TRILLION YEARS</Mono>
          </div>
          <div style={{ marginTop: 10, height: 40, borderRadius: 10, background: ink(0.06), overflow: "hidden" }}>
            <div style={{ width: `${bars * 100}%`, height: "100%", background: c.accent }} />
          </div>
        </div>
        <div style={{ marginTop: 30, opacity: lerp(0.35, 1, uni) }}>
          <div style={{ display: "flex", justifyContent: "space-between" }}>
            <Mono size={24} color={c.text} weight={700} spacing={2}>UNIVERSE SO FAR</Mono>
            <Mono size={24} color={c.alt} weight={700} spacing={2}>13.8 BILLION YEARS</Mono>
          </div>
          <div style={{ marginTop: 10, height: 40, borderRadius: 10, background: ink(0.06), overflow: "hidden" }}>
            {/* 13.8e9 / 1.08e13 is ~0.13% - drawn at a visible 1.5% minimum */}
            <div style={{ width: `${uni * 1.5}%`, minWidth: uni > 0 ? 10 : 0, height: "100%", background: c.alt }} />
          </div>
        </div>
        <div style={{ marginTop: 30, opacity: prog(f, tUni + 4, 10), fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: c.text }}>
          Guessing is <span style={{ color: c.accent }}>hopeless</span>
        </div>
      </div>
    </>
  );
};

/* -------------------------------------------------------------- 09 recap */
export const Recap: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("recap").startFrame;
  const tCheck = wf("recap", "check") - s0;
  const tMix = wf("recap", "mix") - s0;
  const tLock = wf("recap", "lock") - s0;
  const tPad = wf("recap", "padlock") - s0;
  const pad = pop(f, tPad - 4, 220, 10);
  const bar = pop(f, 6, 180, 14);
  return (
    <>
      <InterviewSayThis
        items={[
          { title: "1. Check the ID", sub: "certificate, signed by someone trusted", at: Math.min(tCheck - 4, 8) },
          { title: "2. Mix a shared key", sub: "Diffie-Hellman · listeners can't unmix", at: tMix - 4 },
          { title: "3. Lock everything", sub: "fast AES, with that one key", at: tLock - 4 },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 850, height: 330, ...card(0.1 + Math.min(1, pad) * 0.5), padding: "26px 32px", boxSizing: "border-box", opacity: bar, transform: `scale(${lerp(0.94, 1, Math.min(1, bar))})` }}>
        <div style={{ display: "flex", gap: 10 }}>
          {[c.red, c.amber, c.alt].map((col, i) => <div key={i} style={{ width: 18, height: 18, borderRadius: 18, background: alpha(col, 0.7) }} />)}
        </div>
        <div style={{ marginTop: 22, height: 96, borderRadius: 48, background: brand.t.code, border: `2px solid ${alpha(c.accent, 0.25 + Math.min(1, pad) * 0.6)}`, display: "flex", alignItems: "center", gap: 20, padding: "0 30px" }}>
          <div style={{ transform: `scale(${lerp(1, 1.25, Math.min(1, pad))})`, filter: `drop-shadow(0 0 ${16 * Math.min(1, pad)}px ${c.accent})` }}>
            <Svg d={I.lock} col={c.accent} size={52} sw={2.2} />
          </div>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 44, color: c.text }}><span style={{ color: c.accent }}>https://</span>bank.com</span>
        </div>
        <div style={{ marginTop: 24, opacity: lerp(0.3, 1, Math.min(1, pad)), display: "flex", alignItems: "center", gap: 14 }}>
          <Svg d={I.check} col={c.accent} size={36} sw={3} />
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 38, color: c.text }}>Connection is secure</span>
        </div>
      </div>
    </>
  );
};

export const Cta: React.FC = () => {
  const s0 = sceneOf("cta").startFrame;
  return <CtaScene kicker="10 / YOUR TURN" line1="Could you explain" accent="this?" typedText="ID, mix, lock" tComment={wf("cta", "comment") - s0} tFollow={wf("cta", "follow") - s0} />;
};
