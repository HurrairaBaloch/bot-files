import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../brand";
import { lerp, pop, prog } from "../../lib";
import { card, Mono } from "../../ui";
import { at, Dot, Laptop, LB, len, Pill, Server, Strike, Wire } from "./Parts";
import { c, Head } from "./Shell16";

/* ------------------------------------------------------------------ 10 passive health checks */
export const Passive: React.FC = () => {
  const f = useCurrentFrame();
  const id = "passive";
  const tDead = at(id, "dead");
  const tPas = at(id, "passive");
  const tOne = at(id, "one");
  const tTen = at(id, "ten");
  // live requests to S2: ok, ok, FAIL (at "one") -> marked unavailable, 10 s countdown
  const reqs = [tPas - 4, tPas + 14, tOne - 6];
  const failed = f >= tOne + 4;
  const cd = prog(f, tTen - 4, len(id) - tTen + 4, (v) => v);
  return (
    <>
      <Head kicker="09 / HEALTH CHECKS" title="Passive:" accent="watch real traffic" p={prog(f, 0, 12)} />
      <svg width={1920} height={1080} style={{ position: "absolute", left: 0, top: 0 }}>
        <Wire x1={540} y1={540} x2={1100} y2={420} col={ink(0.2)} />
        <Wire x1={540} y1={540} x2={1100} y2={660} col={failed ? alpha(c.red, 0.6) : ink(0.2)} dash={failed} />
      </svg>
      <LB x={200} y={480} sub="nginx" glow={0.3} />
      <Server x={1100} y={350} w={400} h={140} name="S1" />
      <Server x={1100} y={590} w={400} h={140} name="S2" health={failed ? "down" : "up"} sub={failed ? "UNAVAILABLE" : undefined} />
      {reqs.map((t, k) => (
        <Dot key={k} f={f} from={t} dur={14} x1={540} y1={540} x2={1100} y2={660} col={k === 2 ? c.red : c.accent} size={22} />
      ))}
      {reqs.map((t, k) => (
        <div key={`m${k}`} style={{ position: "absolute", left: 1530 + k * 70, top: 630, opacity: prog(f, t + 14, 6) }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 44, color: k === 2 ? c.red : c.accent }}>{k === 2 ? "✗" : "✓"}</span>
        </div>
      ))}
      <div style={{ position: "absolute", left: 1530, top: 560, opacity: prog(f, tPas, 10) }}>
        <Mono size={18} color={c.muted} weight={700} spacing={2}>REAL REQUESTS</Mono>
      </div>
      {/* countdown ring */}
      <div style={{ position: "absolute", left: 1560, top: 300, width: 220, height: 220, opacity: prog(f, tTen - 4, 10) }}>
        <svg width={220} height={220}>
          <circle cx={110} cy={110} r={92} stroke={ink(0.1)} strokeWidth={12} fill="none" />
          <circle cx={110} cy={110} r={92} stroke={c.red} strokeWidth={12} fill="none" strokeDasharray={2 * Math.PI * 92} strokeDashoffset={2 * Math.PI * 92 * cd} transform="rotate(-90 110 110)" strokeLinecap="round" />
        </svg>
        <div style={{ position: "absolute", inset: 0, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center" }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 58, color: c.text }}>10s</div>
          <Mono size={16} color={c.muted} weight={700} spacing={2}>OUT OF ROTATION</Mono>
        </div>
      </div>
      <div style={{ position: "absolute", left: 200, top: 680, ...card(0), padding: "16px 22px", fontFamily: brand.font.mono, fontSize: 22, color: c.text, opacity: prog(f, tOne - 4, 10), lineHeight: 1.5 }}>
        <div style={{ color: c.muted }}># nginx defaults</div>
        <div>max_fails=<span style={{ color: c.accent }}>1</span> fail_timeout=<span style={{ color: c.accent }}>10s</span></div>
      </div>
      <div style={{ position: "absolute", left: 200, top: 300, opacity: prog(f, tDead - 4, 10) }}>
        <Pill text="NEVER ROUTE TO A DEAD SERVER" col={c.red} size={22} />
      </div>
    </>
  );
};

/* ------------------------------------------------------------------ 11 active health checks */
export const Active: React.FC = () => {
  const f = useCurrentFrame();
  const id = "active";
  const tTwo = at(id, "two");
  const tThree = at(id, "three");
  const tBack = at(id, "back");
  const tSix = at(id, "six");
  const x0 = 260, x1 = 1660, T = 14;
  const tx = (s: number) => x0 + (s / T) * (x1 - x0);
  const probes = [0, 2, 4, 6, 8, 10, 12, 14];
  const okAt = (s: number) => !(s >= 4 && s <= 8);
  // reveal probes progressively: first two by "two", fails by "three", recoveries by "back"
  const show = (s: number) => {
    if (s <= 2) return prog(f, 4 + s * 4, 8);
    if (s <= 8) return prog(f, tThree - 24 + (s - 4) * 8, 8);
    return prog(f, tBack - 14 + (s - 10) * 8, 8);
  };
  const outP = prog(f, tThree + 8, 10);
  const inP = prog(f, tBack + 14, 10);
  const span = prog(f, tSix - 6, 12);
  return (
    <>
      <Head kicker="10 / HEALTH CHECKS" title="Active:" accent="probe on a timer" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 80, top: 300, display: "flex", gap: 14, opacity: prog(f, tTwo - 6, 10) }}>
        <Pill text="HAPROXY DEFAULTS" solid size={22} />
        <Pill text="inter 2s" size={22} />
        <Pill text="fall 3" col={c.red} size={22} p={Math.max(0.3, prog(f, tThree - 4, 8))} />
        <Pill text="rise 2" col={c.alt} size={22} p={Math.max(0.3, prog(f, tBack - 4, 8))} />
      </div>
      {/* state band */}
      <div style={{ position: "absolute", left: x0 - 70, width: x1 - x0 + 140, top: 420, height: 130, ...card(0), boxSizing: "border-box" }} />
      <div style={{ position: "absolute", left: tx(2.3), width: tx(9) - tx(2.3), top: 420, height: 130, background: alpha(c.red, 0.12 * prog(f, tThree - 24, 10)), borderRadius: 20 }} />
      <div style={{ position: "absolute", left: tx(2.3) + 10, top: 395, opacity: prog(f, tThree - 24, 10) }}>
        <Mono size={18} color={c.red} weight={700} spacing={2}>SERVER CRASHES</Mono>
      </div>
      {probes.map((s) => {
        const p = show(s);
        const ok = okAt(s);
        return (
          <div key={s} style={{ position: "absolute", left: tx(s) - 34, top: 450, width: 68, height: 68, borderRadius: 68, background: ok ? alpha(c.accent, 0.2) : alpha(c.red, 0.25), border: `3px solid ${ok ? c.accent : c.red}`, display: "flex", alignItems: "center", justifyContent: "center", opacity: p, transform: `scale(${lerp(0.6, 1, p)})` }}>
            <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, color: ok ? c.accent : c.red }}>{ok ? "✓" : "✗"}</span>
          </div>
        );
      })}
      {probes.map((s) => <div key={s} style={{ position: "absolute", left: tx(s) - 30, width: 60, top: 565, textAlign: "center" }}><Mono size={18} color={c.muted}>{s}s</Mono></div>)}
      {/* pool membership */}
      <div style={{ position: "absolute", left: tx(8) - 140, top: 640, width: 280, textAlign: "center", opacity: outP, transform: `translateY(${(1 - outP) * 16}px)` }}>
        <Pill text="REMOVED FROM POOL" col={c.red} solid size={22} />
      </div>
      <div style={{ position: "absolute", left: tx(12) - 140, top: 640, width: 280, textAlign: "center", opacity: inP, transform: `translateY(${(1 - inP) * 16}px)` }}>
        <Pill text="BACK IN POOL" col={c.alt} solid size={22} />
      </div>
      {/* ~6 s bracket */}
      <div style={{ position: "absolute", left: tx(2.3), width: (tx(8) - tx(2.3)) * span, top: 740, height: 4, background: c.amber, borderRadius: 2 }} />
      <div style={{ position: "absolute", left: tx(2.3), width: tx(8) - tx(2.3), top: 760, textAlign: "center", opacity: span }}>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: c.amber }}>≈ 6 s to detect</span>
      </div>
    </>
  );
};

/* ------------------------------------------------------------------ 12 layer 4 */
export const L4: React.FC = () => {
  const f = useCurrentFrame();
  const id = "l4";
  const tFour = at(id, "four");
  const tIp = at(id, "ip");
  const tFwd = at(id, "forwards");
  const tNlb = at(id, "network");
  const tMil = at(id, "millions");
  const hops = [0, 1, 2, 3].map((k) => tFwd - 4 + k * 26);
  return (
    <>
      <Head kicker="11 / WHAT IT SEES" title="Layer 4:" accent="IP + port" p={prog(f, 0, 12)} />
      <svg width={1920} height={1080} style={{ position: "absolute", left: 0, top: 0 }}>
        <Wire x1={310} y1={560} x2={760} y2={560} col={ink(0.15)} />
        {[0, 1, 2].map((i) => <Wire key={i} x1={1120} y1={560} x2={1500} y2={390 + i * 160} col={ink(0.15)} />)}
      </svg>
      <LB x={760} y={500} w={360} label="L4 BALANCER" sub="TCP / UDP" glow={0.4 + 0.3 * prog(f, tFour - 6, 10)} p={prog(f, 2, 10)} />
      {[0, 1, 2].map((i) => <Server key={i} x={1500} y={330 + i * 160} w={320} h={120} name={`S${i + 1}`} on={f >= hops[0] + 26 && i === Math.floor((f - hops[0] - 26) / 26) % 3} />)}
      {hops.map((t, k) => <Dot key={`a${k}`} f={f} from={t} dur={13} x1={310} y1={560} x2={760} y2={560} size={22} />)}
      {hops.map((t, k) => <Dot key={`b${k}`} f={f} from={t + 13} dur={13} x1={1120} y1={560} x2={1500} y2={390 + (k % 3) * 160} size={22} />)}
      {/* sealed packet */}
      <div style={{ position: "absolute", left: 100, top: 330, width: 420, ...card(0.4), padding: "18px 22px", boxSizing: "border-box", opacity: Math.max(prog(f, 6, 10) * 0.6, prog(f, tIp - 6, 10)) }}>
        <Mono size={18} color={c.muted} weight={700} spacing={3}>PACKET HEADER</Mono>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, color: c.accent, marginTop: 8 }}>198.51.100.7:51544</div>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, color: c.text }}>→ 203.0.113.10:443</div>
        <div style={{ marginTop: 12, height: 44, borderRadius: 10, background: ink(0.08), border: `2px dashed ${ink(0.25)}`, display: "flex", alignItems: "center", justifyContent: "center", gap: 10 }}>
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke={c.muted} strokeWidth="2"><rect x="5" y="11" width="14" height="10" rx="2" /><path d="M8 11V7a4 4 0 0 1 8 0v4" /></svg>
          <Mono size={18} color={c.muted} weight={700}>payload: not read</Mono>
        </div>
      </div>
      <div style={{ position: "absolute", left: 80, top: 760, display: "flex", gap: 16, opacity: prog(f, tNlb - 4, 10) }}>
        <Pill text="AWS NETWORK LOAD BALANCER" solid size={22} />
        <Pill text="MILLIONS OF REQ/S" col={c.alt} size={22} p={prog(f, tMil - 4, 8)} />
      </div>
    </>
  );
};

/* ------------------------------------------------------------------ 13 layer 7 */
export const L7: React.FC = () => {
  const f = useCurrentFrame();
  const id = "l7";
  const tSeven = at(id, "seven");
  const tHttp = at(id, "http");
  const tPath = at(id, "path");
  const tApi = at(id, "api");
  const tImg = at(id, "images");
  const tAlb = at(id, "application");
  const groups = [
    { y: 300, name: "API servers", col: c.accent, t: tApi, req: "GET /api/users" },
    { y: 590, name: "Image servers", col: c.alt, t: tImg, req: "GET /images/logo.png" },
  ];
  return (
    <>
      <Head kicker="12 / WHAT IT SEES" title="Layer 7:" accent="the HTTP request" p={prog(f, 0, 12)} />
      <svg width={1920} height={1080} style={{ position: "absolute", left: 0, top: 0 }}>
        {groups.map((g, i) => <Wire key={i} x1={1080} y1={540} x2={1360} y2={g.y + 120} col={alpha(g.col, 0.5)} w={4} p={prog(f, g.t - 6, 12)} />)}
      </svg>
      <LB x={720} y={480} w={360} label="L7 BALANCER" sub="reads HTTP" glow={0.4 + 0.3 * prog(f, tSeven - 6, 10)} p={prog(f, 2, 10)} />
      {groups.map((g, i) => (
        <div key={i}>
          <div style={{ position: "absolute", left: 1360, top: g.y, width: 460, height: 240, ...card(prog(f, g.t - 4, 10) * 0.5, g.col), borderColor: g.col, boxSizing: "border-box", padding: "20px 24px", opacity: Math.max(0.35, prog(f, g.t - 4, 10)) }}>
            <Mono size={20} color={g.col} weight={700} spacing={3}>{g.name.toUpperCase()}</Mono>
            <div style={{ display: "flex", gap: 12, marginTop: 18 }}>
              {[1, 2, 3].map((k) => (
                <div key={k} style={{ flex: 1, height: 130, borderRadius: 16, border: `2px solid ${alpha(g.col, 0.6)}`, background: alpha(g.col, 0.08), display: "flex", alignItems: "center", justifyContent: "center" }}>
                  <Mono size={22} color={c.text} weight={700}>{i === 0 ? "api" : "img"}-{k}</Mono>
                </div>
              ))}
            </div>
          </div>
          {/* request card travelling */}
          {(() => {
            const p0 = Math.max(prog(f, 4 + i * 4, 10) * 0.6, prog(f, tHttp - 6 + i * 10, 12));
            const mv = prog(f, g.t - 4, 18);
            return (
              <div style={{ position: "absolute", left: 120, top: 330 + i * 200, width: 470, ...card(0.2, g.col), borderColor: g.col, padding: "16px 22px", boxSizing: "border-box", opacity: p0 * (1 - mv * 0.6) }}>
                <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, color: c.text }}>
                  {g.req.split(" ")[0]} <span style={{ color: g.col, background: f >= tPath - 4 ? alpha(g.col, 0.18) : "transparent", borderRadius: 6, padding: "0 6px" }}>{g.req.split(" ")[1]}</span>
                </div>
                <Mono size={18} color={c.muted} weight={700}>Host: shop.example.com</Mono>
              </div>
            );
          })()}
          <Dot f={f} from={g.t - 4} dur={16} x1={1080} y1={540} x2={1360} y2={g.y + 120} col={g.col} size={24} />
        </div>
      ))}
      <div style={{ position: "absolute", left: 120, top: 760, opacity: prog(f, tAlb - 4, 10) }}>
        <Pill text="AWS APPLICATION LOAD BALANCER" solid size={22} />
      </div>
    </>
  );
};

/* ------------------------------------------------------------------ 14 the classic session bug */
const Mem: React.FC<{ has: boolean; p?: number; lost?: boolean }> = ({ has, p = 1, lost }) => (
  <div style={{ marginTop: 14, height: 56, borderRadius: 12, border: `2px dashed ${ink(0.25)}`, display: "flex", alignItems: "center", padding: "0 14px", gap: 10 }}>
    <Mono size={17} color={c.muted} weight={700}>RAM</Mono>
    {has && (
      <span style={{ opacity: p, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 20, color: lost ? c.red : c.accent, background: alpha(lost ? c.red : c.accent, 0.14), border: `2px solid ${lost ? c.red : c.accent}`, borderRadius: 8, padding: "2px 10px", textDecoration: lost ? "line-through" : "none" }}>
        session: alice
      </span>
    )}
  </div>
);

export const Sticky: React.FC = () => {
  const f = useCurrentFrame();
  const id = "sticky";
  const tOne = at(id, "one");
  const tMem = at(id, "memory");
  const tTwo = at(id, "two");
  const tOut = at(id, "logged");
  return (
    <>
      <Head kicker="13 / THE CLASSIC BUG" title="Logged in," accent="then logged out" p={prog(f, 0, 12)} />
      <svg width={1920} height={1080} style={{ position: "absolute", left: 0, top: 0 }}>
        <Wire x1={620} y1={560} x2={1120} y2={400} col={f >= tOne - 6 ? alpha(c.accent, 0.5) : ink(0.15)} w={4} />
        <Wire x1={620} y1={560} x2={1120} y2={700} col={f >= tTwo - 6 ? alpha(c.red, 0.6) : ink(0.15)} w={4} />
      </svg>
      <Laptop x={120} y={500} label="alice" />
      <LB x={280} y={500} w={340} glow={0.3} />
      <Server x={1120} y={300} w={460} h={200} name="S1" on={f >= tOne - 4 && f < tTwo - 4}>
        <Mem has={f >= tMem - 6} p={prog(f, tMem - 6, 10)} />
      </Server>
      <Server x={1120} y={600} w={460} h={200} name="S2" health={f >= tOut - 4 ? "down" : "up"} sub={f >= tOut - 4 ? "WHO ARE YOU?" : undefined}>
        <Mem has={false} />
      </Server>
      <div style={{ position: "absolute", left: 650, top: 380, opacity: prog(f, tOne - 8, 8) }}><Pill text="POST /login" size={22} /></div>
      <div style={{ position: "absolute", left: 650, top: 700, opacity: prog(f, tTwo - 8, 8) }}><Pill text="GET /cart" col={c.red} size={22} /></div>
      <Dot f={f} from={tOne - 8} dur={14} x1={620} y1={560} x2={1120} y2={400} size={22} />
      <Dot f={f} from={tTwo - 8} dur={14} x1={620} y1={560} x2={1120} y2={700} col={c.red} size={22} />
      <div style={{ position: "absolute", left: 1620, top: 660, opacity: prog(f, tOut - 4, 8), transform: `scale(${lerp(0.8, 1, pop(f, tOut - 4))})` }}>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 64, color: c.red }}>401</div>
        <Mono size={18} color={c.red} weight={700} spacing={2}>LOGGED OUT</Mono>
      </div>
    </>
  );
};

/* ------------------------------------------------------------------ 15 sticky sessions vs shared store */
export const StickyFix: React.FC = () => {
  const f = useCurrentFrame();
  const id = "stickyfix";
  const tSticky = at(id, "sticky");
  const tHash = at(id, "hash");
  const tDies = at(id, "dies");
  const tState = at(id, "stateless");
  const tRedis = at(id, "redis");
  const tShared = at(id, "shared");
  const phase2 = f >= tState - 6;
  const dead = f >= tDies - 2 && !phase2;
  const xs = [520, 960, 1400];
  return (
    <>
      <Head kicker="14 / THE FIX" title={phase2 ? "Stateless" : "Sticky"} accent={phase2 ? "servers" : "sessions?"} p={prog(f, 0, 12)} />
      <svg width={1920} height={1080} style={{ position: "absolute", left: 0, top: 0 }}>
        {!phase2 && <Wire x1={960} y1={400} x2={xs[0]} y2={500} col={dead ? alpha(c.red, 0.6) : c.accent} w={5} dash={dead} p={prog(f, tSticky - 4, 10)} />}
        {phase2 && xs.map((x, i) => <Wire key={i} x1={960} y1={400} x2={x} y2={500} col={alpha(c.accent, 0.4)} w={3} />)}
        {phase2 && xs.map((x, i) => <Wire key={`r${i}`} x1={x} y1={650} x2={960} y2={760} col={alpha(c.alt, 0.6)} w={3} p={prog(f, tShared - 4 + i * 3, 10)} />)}
      </svg>
      <LB x={790} y={290} w={340} h={110} sub={phase2 ? "any server" : f >= tHash - 4 ? "ip_hash" : " "} glow={0.3} />
      {xs.map((x, i) => (
        <Server key={i} x={x - 180} y={500} w={360} h={150} name={`S${i + 1}`} health={i === 0 && dead ? "down" : "up"} on={!phase2 && i === 0 && !dead} sub={phase2 ? "STATELESS" : i === 0 ? (dead ? "DOWN" : "ALICE PINNED HERE") : undefined}>
          {!phase2 && i === 0 && <Mono size={18} color={dead ? c.red : c.accent} weight={700}>{dead ? "" : "session: alice"}</Mono>}
        </Server>
      ))}
      {!phase2 && <Strike x={330} y={620} w={380} label="SESSIONS LOST" p={prog(f, tDies + 2, 12)} />}
      {phase2 && (
        <div style={{ position: "absolute", left: 760, top: 760, width: 400, height: 110, ...card(0.5, c.alt), borderColor: c.alt, boxSizing: "border-box", display: "flex", alignItems: "center", gap: 16, padding: "0 24px", opacity: prog(f, tShared - 6, 10) }}>
          <svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke={c.alt} strokeWidth="2"><ellipse cx="12" cy="5" rx="8" ry="3" /><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5" /><path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3" /></svg>
          <div>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 32, color: c.text }}>{f >= tRedis - 4 ? "Redis" : "shared store"}</div>
            <Mono size={18} color={c.alt} weight={700}>session: alice</Mono>
          </div>
        </div>
      )}
      <div style={{ position: "absolute", left: 80, top: 300, opacity: prog(f, tHash - 4, 10) * (phase2 ? 0 : 1) }}>
        <Pill text="SAME CLIENT IP → SAME SERVER" size={20} />
      </div>
    </>
  );
};

/* ------------------------------------------------------------------ 16 drain */
export const Drain: React.FC = () => {
  const f = useCurrentFrame();
  const id = "drain";
  const tDrain = at(id, "drain");
  const tNew = at(id, "new");
  const tFlight = at(id, "in-flight");
  const t300 = at(id, "300");
  const draining = f >= tDrain - 4;
  const xs = [560, 960, 1360];
  const spawns: number[] = [];
  for (let t = 0; t < len(id); t += 10) spawns.push(t);
  const jobs = [0.2, 0.45, 0.7];
  const finish = (k: number) => prog(f, tFlight - 6 + k * 14, 26 + k * 10, (v) => v);
  const timer = Math.round(lerp(300, 252, prog(f, t300 - 4, len(id) - t300, (v) => v)));
  return (
    <>
      <Head kicker="15 / DEPLOYS" title="Drain," accent="don't kill" p={prog(f, 0, 12)} />
      <svg width={1920} height={1080} style={{ position: "absolute", left: 0, top: 0 }}>
        {xs.map((x, i) => <Wire key={i} x1={960} y1={400} x2={x} y2={500} col={i === 1 && draining ? alpha(c.amber, 0.5) : alpha(c.accent, 0.35)} dash={i === 1 && draining} w={3} />)}
      </svg>
      <LB x={790} y={290} w={340} h={110} glow={0.3} />
      {spawns.map((t, k) => {
        const pool = draining && t >= tNew - 10 ? [0, 2] : [0, 1, 2];
        const tgt = pool[k % pool.length];
        return <Dot key={k} f={f} from={t} dur={14} x1={960} y1={400} x2={xs[tgt]} y2={500} col={c.accent} />;
      })}
      {xs.map((x, i) => (
        <Server key={i} x={x - 180} y={500} w={360} h={270} name={`S${i + 1}`} health={i === 1 && draining ? "drain" : "up"} sub={i === 1 && draining && f >= tNew ? "NO NEW REQUESTS" : undefined}>
          {i === 1 && (
            <div style={{ marginTop: 14, display: "flex", flexDirection: "column", gap: 10 }}>
              {jobs.map((j, k) => {
                const done = draining ? lerp(j, 1, finish(k)) : j + 0.05 * Math.sin(f / 10 + k);
                return (
                  <div key={k} style={{ height: 22, borderRadius: 6, background: ink(0.08), overflow: "hidden" }}>
                    <div style={{ width: `${done * 100}%`, height: "100%", background: done >= 0.999 ? c.alt : c.amber }} />
                  </div>
                );
              })}
            </div>
          )}
        </Server>
      ))}
      <div style={{ position: "absolute", left: 80, top: 300, opacity: prog(f, tFlight - 4, 10) }}>
        <Pill text="IN-FLIGHT REQUESTS FINISH" col={c.alt} size={20} />
      </div>
      <div style={{ position: "absolute", left: 1440, top: 290, ...card(0.3, c.amber), borderColor: c.amber, padding: "14px 22px", opacity: prog(f, t300 - 6, 10) }}>
        <Mono size={18} color={c.muted} weight={700} spacing={2}>AWS DEREGISTRATION DELAY</Mono>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 44, color: c.amber }}>{timer}s <span style={{ fontSize: 20, color: c.muted }}>default 300</span></div>
      </div>
    </>
  );
};

/* ------------------------------------------------------------------ 17 the balancer as a SPOF */
export const Spof: React.FC = () => {
  const f = useCurrentFrame();
  const id = "spof";
  const tSingle = at(id, "single");
  const tTwo = at(id, "two");
  const tVrrp = at(id, "vrrp");
  const tVip = at(id, "virtual");
  const tDies = at(id, "dies");
  const tBackup = at(id, "backup");
  const pair = f >= tTwo - 6;
  const aDead = f >= tDies - 2;
  const move = prog(f, tBackup - 4, 16);
  const ax = pair ? 560 : 790, bx = 1020;
  const vipX = lerp(ax + 170, bx + 170, move);
  const beat = Math.floor(f / 14);
  return (
    <>
      <Head kicker="16 / LAST TRAP" title="Who balances" accent="the balancer?" p={prog(f, 0, 12)} />
      <svg width={1920} height={1080} style={{ position: "absolute", left: 0, top: 0 }}>
        {[0, 1, 2, 3].map((i) => <Wire key={i} x1={360 + i * 400} y1={760} x2={vipX} y2={610} col={ink(0.14)} />)}
      </svg>
      <div style={{ position: "absolute", left: vipX - 170, top: 330, width: 340, textAlign: "center", opacity: prog(f, tVip - 6, 10) }}>
        <Pill text="VIP 10.0.0.100" col={c.alt} solid size={26} />
      </div>
      <LB x={ax} y={400} w={340} h={130} label={pair ? "LB-A" : "LOAD BALANCER"} sub={aDead ? "DOWN" : pair ? "ACTIVE" : "single point of failure"} col={aDead ? c.red : !pair && f >= tSingle - 4 ? c.amber : c.accent} glow={0.4} />
      {pair && <LB x={bx} y={400} w={340} h={130} label="LB-B" sub={move > 0.5 ? "ACTIVE" : "BACKUP"} p={pop(f, tTwo - 6)} glow={0.3} col={move > 0.5 ? c.accent : c.muted} />}
      {pair && !aDead && f >= tVrrp - 6 && (
        <div style={{ position: "absolute", left: lerp(ax + 340, bx, (f % 14) / 14) - 8, top: 457, width: 16, height: 16, borderRadius: 16, background: c.alt, opacity: beat % 2 ? 0.9 : 0.5 }} />
      )}
      {pair && (
        <div style={{ position: "absolute", left: ax + 300, width: 440, top: 545, textAlign: "center", opacity: prog(f, tVrrp - 6, 10) }}>
          <Mono size={18} color={c.alt} weight={700} spacing={2}>VRRP ADVERTS · keepalived</Mono>
        </div>
      )}
      {[0, 1, 2, 3].map((i) => <Laptop key={i} x={300 + i * 400} y={760} label={`client ${i + 1}`} />)}
      {aDead && <Strike x={ax - 20} y={465} w={380} label="LB-A DIES" p={prog(f, tDies, 10)} />}
    </>
  );
};

/* ------------------------------------------------------------------ 18 interview answer */
export const Interview: React.FC = () => {
  const f = useCurrentFrame();
  const id = "interview";
  const rows = [
    { n: "1", t: "One address, a pool behind it", at: at(id, "one") },
    { n: "2", t: "Round robin · least connections · two random choices", at: at(id, "round") },
    { n: "3", t: "Health checks drop dead servers", at: at(id, "health") },
    { n: "4", t: "Stateless servers, sessions in a shared store", at: at(id, "stateless") },
    { n: "5", t: "Run the balancer as a pair", at: at(id, "pair") },
  ];
  return (
    <>
      <Head kicker="17 / INTERVIEW" title="Say" accent="this" p={prog(f, 0, 12)} />
      {rows.map((r, i) => {
        const p = pop(f, r.at - 6, 180, 14);
        return (
          <div key={i} style={{ position: "absolute", left: 160, right: 160, top: 290 + i * 116, height: 98, ...card(prog(f, r.at, 10) * 0.4), boxSizing: "border-box", display: "flex", alignItems: "center", gap: 26, padding: "0 30px", opacity: Math.max(0.3, p), transform: `translateX(${(1 - p) * -60}px)` }}>
            <div style={{ width: 58, height: 58, borderRadius: 16, background: c.accent, color: "#0C0816", display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 30 }}>{r.n}</div>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: c.text, letterSpacing: -1 }}>{r.t}</div>
          </div>
        );
      })}
    </>
  );
};

/* ------------------------------------------------------------------ 19 cta */
export const Cta: React.FC = () => {
  const f = useCurrentFrame();
  const id = "cta";
  const tCom = at(id, "comments");
  const tSub = at(id, "subscribe");
  const opts = ["round robin", "least_conn", "random two", "ip_hash"];
  const sub = pop(f, tSub - 4, 200, 12);
  return (
    <>
      <Head kicker="YOUR TURN" title="Which one does" accent="your app use?" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 160, right: 160, top: 340, display: "flex", gap: 24, justifyContent: "center" }}>
        {opts.map((o, i) => {
          const p = pop(f, 6 + i * 6, 180, 14);
          return (
            <div key={o} style={{ ...card(0.2), padding: "26px 34px", opacity: p, transform: `scale(${lerp(0.9, 1, p)})` }}>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, color: c.text }}>{o}</span>
            </div>
          );
        })}
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 560, display: "flex", justifyContent: "center", gap: 40, alignItems: "center" }}>
        <div style={{ display: "flex", alignItems: "center", gap: 14, ...card(0.3), padding: "18px 30px", opacity: prog(f, tCom - 4, 10) }}>
          <svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke={c.accent} strokeWidth="2" strokeLinejoin="round"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z" /></svg>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 38, color: c.text }}>Comment</span>
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 14, background: c.accent, borderRadius: 999, padding: "20px 40px", opacity: Math.min(1, sub), transform: `scale(${lerp(0.85, 1, Math.min(1, sub))})`, boxShadow: `0 0 40px ${alpha(c.accent, 0.5)}` }}>
          <svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#0C0816" strokeWidth="2.2" strokeLinecap="round"><path d="M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9" /><path d="M13.7 21a2 2 0 0 1-3.4 0" /></svg>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: "#0C0816" }}>Subscribe</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 720, textAlign: "center", opacity: prog(f, tSub, 10) }}>
        <Mono size={26} color={c.muted} weight={700} spacing={3}>{brand.handle} · SYSTEM DESIGN, EXPLAINED</Mono>
      </div>
    </>
  );
};
