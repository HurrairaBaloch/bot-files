import React from "react";
import { useCurrentFrame } from "remotion";
import { clamp, pop, prog } from "../../lib";
import { Arrow, at, Big, C, F, Hand, Mono, Note, Person, Pop, Server, Stamp, Title } from "./WB";

const Dots: React.FC<{ n: number; x: number; y: number; cols: number; color: string; start: number; per?: number; size?: number }> = ({ n, x, y, cols, color, start, per = 0.35, size = 18 }) => {
  const f = useCurrentFrame();
  const shown = Math.floor(clamp((f - start) / per, 0, n));
  return (
    <div style={{ position: "absolute", left: x, top: y, width: cols * (size + 6), display: "flex", flexWrap: "wrap", gap: 6 }}>
      {Array.from({ length: shown }).map((_, i) => <div key={i} style={{ width: size, height: size, borderRadius: size, background: color, border: `2px solid ${C.ink}` }} />)}
    </div>
  );
};
const count = (f: number, from: number, dur: number, to: number) => Math.round(prog(f, from, dur, (x) => x) * to);

/* 1 HOOK */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const a200 = at("hook", "200", 0, 120);
  return (
    <>
      <Title kicker="system design interview" text="Rate Limiting Explained" />
      <Note x={110} y={300} w={560} at={-12} bg={C.mint} rot={-2}>
        <Hand size={40} color={C.soft}>Your rule:</Hand>
        <Big size={110} color={C.green}>100</Big>
        <Hand size={44}>requests / minute / user</Hand>
      </Note>
      <Pop at={a200} style={{ left: 820, top: 290 }}>
        <div style={{ display: "flex", alignItems: "flex-end", gap: 20 }}>
          <Big size={230} color={C.red}>{f < a200 ? 0 : count(f, a200, 45, 200)}</Big>
          <Hand size={56} style={{ marginBottom: 30 }}>requests</Hand>
        </div>
      </Pop>
      <Pop at={at("hook", "seconds", 0, 160)} style={{ left: 840, top: 560 }}>
        <div style={{ display: "flex", alignItems: "center", gap: 18 }}>
          <svg width="110" height="110" viewBox="0 0 100 100"><circle cx="50" cy="56" r="38" fill="#fff" stroke={C.ink} strokeWidth="6" /><rect x="42" y="6" width="16" height="10" fill={C.ink} /><line x1="50" y1="56" x2="50" y2="30" stroke={C.red} strokeWidth="6" strokeLinecap="round" /></svg>
          <Big size={100}>in 2 seconds</Big>
        </div>
      </Pop>
      <Stamp at={at("hook", "every", 0, 200)} x={1240} y={740} text="ALL ALLOWED?!" />
      <Stamp at={at("hook", "interview", 0, 300)} x={160} y={720} text="INTERVIEW Q" color={C.blue} rot={4} size={52} />
    </>
  );
};

/* 2 WHAT */
export const What: React.FC = () => {
  const id = "what";
  return (
    <>
      <Title kicker="step 1" text="What is rate limiting?" />
      <Pop at={4} style={{ left: 140, top: 270 }}>
        <div style={{ width: 380, height: 380, borderRadius: 400, background: "#fff", border: `34px solid ${C.red}`, boxSizing: "border-box", display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center" }}>
          <Big size={130}>100</Big><Hand size={46}>per minute</Hand>
        </div>
      </Pop>
      <Note x={600} y={300} w={520} at={at(id, "certain", 0, 60)} bg={C.sky} rot={1}>
        <Hand size={46}>Each user gets a <span style={{ color: C.blue }}>number</span> of requests in a <span style={{ color: C.blue }}>time window</span>.</Hand>
      </Note>
      <Pop at={at(id, "ATM", 0, 140)} style={{ left: 1260, top: 250 }}>
        <svg width="400" height="460" viewBox="0 0 200 230">
          <rect x="20" y="10" width="160" height="210" rx="14" fill={C.cream} stroke={C.ink} strokeWidth="5" />
          <rect x="40" y="30" width="120" height="70" rx="6" fill="#fff" stroke={C.ink} strokeWidth="4" />
          {[0, 1, 2].map((r) => [0, 1, 2].map((c) => <rect key={`${r}${c}`} x={52 + c * 34} y={115 + r * 24} width="26" height="16" rx="3" fill="#fff" stroke={C.ink} strokeWidth="3" />))}
          <rect x="50" y="195" width="100" height="10" rx="3" fill={C.ink} />
        </svg>
        <Hand size={40} style={{ position: "absolute", left: 105, top: 92, width: 200, textAlign: "center" }}>Daily limit</Hand>
      </Pop>
      <Stamp at={at(id, "no", 0, 250)} x={1390} y={640} text="NO!" size={80} />
    </>
  );
};

/* 3 WHY */
export const Why: React.FC = () => {
  const id = "why";
  const items: [string, string, string, string][] = [
    ["bots", "1", "Bots flood your server", C.pink],
    ["thousands", "2", "Guessing 1000s of passwords", C.cream],
    ["everyone", "3", "One heavy user slows everyone", C.sky],
  ];
  return (
    <>
      <Title kicker="step 2" text="Why do we need it?" />
      {items.map(([w, n, t, bg], i) => (
        <Note key={n} x={110 + i * 590} y={300} w={520} h={330} at={i === 0 ? 4 : at(id, w, 0, 30 + i * 60)} bg={bg} rot={[-2, 1.5, -1][i]}>
          <Big size={110} color={[C.red, C.orange, C.blue][i]}>{n}</Big>
          <Hand size={52}>{t}</Hand>
        </Note>
      ))}
      <Stamp at={at(id, "fair", 0, 300)} x={760} y={690} text="KEEP IT FAIR" color={C.green} rot={-4} />
    </>
  );
};

/* 4 STATUS */
export const Status: React.FC = () => {
  const id = "status";
  return (
    <>
      <Title kicker="over the limit?" text="The server says..." />
      <Pop at={6} style={{ left: 110, top: 270 }}>
        <Big size={300} color={C.red}>429</Big>
        <Hand size={64} style={{ marginTop: 4 }}>Too Many Requests</Hand>
      </Pop>
      <Note x={1000} y={300} w={800} at={at(id, "Retry-After", 0, 160)} bg="#fff" rot={1}>
        <Mono size={38}><span style={{ color: C.red }}>HTTP/1.1 429</span> Too Many Requests</Mono>
        <Mono size={38} style={{ marginTop: 18 }}><span style={{ color: C.blue }}>Retry-After:</span> 30</Mono>
      </Note>
      <Pop at={at(id, "seconds", 0, 220)} style={{ left: 1060, top: 600 }}>
        <Hand size={54} color={C.blue}>"Wait 30 seconds, then try again."</Hand>
      </Pop>
    </>
  );
};

/* 5 FIXED WINDOW */
export const Fixed: React.FC = () => {
  const id = "fixed";
  const f = useCurrentFrame();
  const a1 = at(id, "one", 1, 120), aReset = at(id, "resets", 0, 300);
  const v = f < aReset ? (f < a1 ? 0 : count(f, a1, Math.max(30, aReset - a1 - 20), 100)) : 0;
  const over = at(id, "100", 0, 200);
  return (
    <>
      <Title kicker="way 1" text="Fixed Window Counter" />
      <div style={{ position: "absolute", left: 110, top: 300, display: "flex", gap: 0 }}>
        {["12:00", "12:01", "12:02"].map((m, i) => (
          <div key={m} style={{ width: 360, height: 120, border: `4px solid ${C.ink}`, marginLeft: i ? -4 : 0, background: i === (f >= aReset ? 1 : 0) ? C.yellow : "#fff", display: "flex", alignItems: "center", justifyContent: "center" }}>
            <Mono size={44}>{m}</Mono>
          </div>
        ))}
      </div>
      <Hand size={40} color={C.soft} style={{ position: "absolute", left: 120, top: 440 }}>one counter per user, per minute</Hand>
      <Note x={1260} y={260} w={500} at={at(id, "counter", 0, 40)} bg={C.sky}>
        <Hand size={40} color={C.soft}>counter</Hand>
        <Big size={170} color={f >= aReset ? C.green : v >= 100 ? C.red : C.blue}>{v}</Big>
      </Note>
      <Pop at={over} style={{ left: 120, top: 560 }}><Hand size={56}>over <b style={{ color: C.red }}>100</b> → reject</Hand></Pop>
      <Pop at={aReset} style={{ left: 120, top: 650 }}><Hand size={56}>new minute → back to <b style={{ color: C.green }}>0</b></Hand></Pop>
      <Stamp at={at(id, "Simple", 0, 380)} x={1290} y={680} text="SIMPLE + CHEAP" color={C.green} rot={-3} size={54} />
    </>
  );
};

/* 6 THE BUG */
export const Bug: React.FC = () => {
  const id = "bug";
  const a1 = at(id, "100", 0, 40), a2 = at(id, "100", 1, 200);
  const X0 = 140, X1 = 1780, mid = (X0 + X1) / 2;
  return (
    <>
      <Title kicker="the bug" text="The edge of the window" color={C.red} />
      <svg style={{ position: "absolute", left: 0, top: 0 }} width={1920} height={1080}>
        <line x1={X0} y1={700} x2={X1} y2={700} stroke={C.ink} strokeWidth="6" strokeLinecap="round" />
        <line x1={mid} y1={300} x2={mid} y2={760} stroke={C.ink} strokeWidth="5" strokeDasharray="14 12" />
      </svg>
      <Mono size={34} style={{ position: "absolute", left: X0 - 40, top: 720 }}>12:00:00</Mono>
      <Mono size={34} style={{ position: "absolute", left: mid - 80, top: 770 }}>12:01:00</Mono>
      <Mono size={34} style={{ position: "absolute", left: X1 - 130, top: 720 }}>12:02:00</Mono>
      <Hand size={36} color={C.soft} style={{ position: "absolute", left: mid - 330, top: 270 }}>minute 1</Hand>
      <Hand size={36} color={C.soft} style={{ position: "absolute", left: mid + 40, top: 270 }}>minute 2</Hand>
      <Dots n={100} x={mid - 300} y={420} cols={10} color={C.red} start={a1} per={0.25} />
      <Dots n={100} x={mid + 30} y={420} cols={10} color={C.orange} start={a2} per={0.25} />
      <Pop at={a1 + 10} style={{ left: mid - 520, top: 480 }}><Hand size={40} color={C.red}>100 at<br />:59</Hand></Pop>
      <Pop at={a2 + 10} style={{ left: mid + 300, top: 480 }}><Hand size={40} color={C.orange}>100 at<br />:00</Hand></Pop>
      <Pop at={at(id, "200", 0, 300)} style={{ left: 120, top: 260 }}><Big size={110} color={C.red}>200</Big><Hand size={44}>in ~2 seconds</Hand></Pop>
      <Stamp at={at(id, "Double", 0, 360)} x={1380} y={300} text="2x LIMIT!" size={70} rot={6} />
    </>
  );
};

/* 7 SLIDING LOG */
export const Log: React.FC = () => {
  const id = "log";
  const f = useCurrentFrame();
  const times = ["12:00:03", "12:00:09", "12:00:21", "12:00:34", "12:00:48", "12:00:55", "12:01:02", "12:01:05"];
  const aT = at(id, "time", 0, 40);
  const aWin = at(id, "last", 0, 140);
  return (
    <>
      <Title kicker="fix 1" text="Sliding Window Log" />
      <Note x={110} y={260} w={520} at={4} bg="#fff">
        <Hand size={36} color={C.soft}>request times</Hand>
        {times.map((t, i) => (
          <Mono key={t} size={38} color={f >= aWin && i >= 4 ? C.blue : f >= aWin ? "#B8BDC8" : C.ink} style={{ opacity: clamp((f - aT - i * 5) / 6) }}>{t}</Mono>
        ))}
      </Note>
      <Pop at={aWin} style={{ left: 700, top: 420 }}><Hand size={54}>count only the <b style={{ color: C.blue }}>last 60 s</b></Hand></Pop>
      <Stamp at={at(id, "exact", 0, 220)} x={760} y={290} text="EXACT ✓" color={C.green} size={56} rot={-4} />
      <Note x={720} y={560} w={1080} at={at(id, "100", 0, 260)} bg={C.pink} rot={1}>
        <Hand size={50}>100 timestamps × <b style={{ color: C.red }}>millions</b> of users</Hand>
        <Pop at={at(id, "memory", 0, 330)} style={{ position: "relative" }}><Big size={64} color={C.red}>= lots of memory</Big></Pop>
      </Note>
    </>
  );
};

/* 8 SLIDING COUNTER */
export const Counter: React.FC = () => {
  const id = "counter";
  const f = useCurrentFrame();
  const aBars = at(id, "80", 0, 120);
  const aWin = at(id, "75", 0, 220);
  const BW = 600, L = 140, T = 330;
  const winP = prog(f, aWin, 20);
  return (
    <>
      <Title kicker="fix 2" text="Sliding Window Counter" />
      <Pop at={4} style={{ left: L, top: T }}>
        <div style={{ display: "flex" }}>
          <div style={{ width: BW, height: 150, border: `4px solid ${C.ink}`, background: "#E5E7EB", display: "flex", alignItems: "center", justifyContent: "center", flexDirection: "column" }}>
            <Hand size={34} color={C.soft}>last minute</Hand><Big size={70} style={{ opacity: f >= aBars ? 1 : 0 }}>80</Big>
          </div>
          <div style={{ width: BW, height: 150, border: `4px solid ${C.ink}`, marginLeft: -4, background: C.sky, display: "flex", alignItems: "center", justifyContent: "center", flexDirection: "column" }}>
            <Hand size={34} color={C.soft}>this minute</Hand><Big size={70} color={C.blue} style={{ opacity: f >= at(id, "30", 0, 160) ? 1 : 0 }}>30</Big>
          </div>
        </div>
      </Pop>
      <Pop at={at(id, "15", 0, 90)} style={{ left: L + BW + 150 - 70, top: T - 60 }}><Hand size={36} color={C.red}>now (15 s in) ▼</Hand></Pop>
      <div style={{ position: "absolute", left: L + 150, top: T - 18, width: BW, height: 186, border: `7px dashed ${C.red}`, borderRadius: 14, opacity: winP, transform: `translateX(${(1 - winP) * -60}px)` }} />
      <Pop at={aWin} style={{ left: L + 160, top: T + 190 }}><Hand size={38} color={C.red}>60-second window: 75% of last minute</Hand></Pop>
      <div style={{ position: "absolute", left: L, top: 640, display: "flex", gap: 30, alignItems: "center" }}>
        <Pop at={at(id, "60", 0, 280)} style={{ position: "relative" }}><Big size={80}>80 × 0.75 = 60</Big></Pop>
        <Pop at={at(id, "90", 0, 320)} style={{ position: "relative" }}><Big size={80} color={C.blue}>+ 30 = 90</Big></Pop>
      </div>
      <Stamp at={at(id, "allowed", 0, 360)} x={1400} y={600} text="90 < 100 ✓" color={C.green} size={60} />
    </>
  );
};

/* bucket drawing */
const Bucket: React.FC<{ x: number; y: number; tokens: number; hole?: boolean; fillColor?: string; label?: string }> = ({ x, y, tokens, hole, label }) => (
  <div style={{ position: "absolute", left: x, top: y, width: 380, height: 420 }}>
    <svg width="380" height="420" viewBox="0 0 380 420" style={{ position: "absolute" }}>
      <path d="M30 60 L70 400 L310 400 L350 60" fill="#fff" stroke={C.ink} strokeWidth="8" strokeLinejoin="round" />
      <ellipse cx="190" cy="60" rx="160" ry="22" fill="none" stroke={C.ink} strokeWidth="8" />
      {hole && <rect x="172" y="394" width="36" height="14" fill={C.paper} />}
    </svg>
    <div style={{ position: "absolute", left: 90, bottom: 30, width: 210, display: "flex", flexWrap: "wrap-reverse", gap: 8, justifyContent: "center" }}>
      {Array.from({ length: tokens }).map((_, i) => (
        <div key={i} style={{ width: 58, height: 58, borderRadius: 58, background: C.yellow, border: `4px solid ${C.ink}`, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: F.sans, fontWeight: 800, fontSize: 26 }}>T</div>
      ))}
    </div>
    {label && <Hand size={40} style={{ position: "absolute", top: 424, width: 380, textAlign: "center" }}>{label}</Hand>}
  </div>
);

/* 9 TOKEN BUCKET */
export const BucketScene: React.FC = () => {
  const id = "bucket";
  const f = useCurrentFrame();
  const a10 = at(id, "10", 0, 60), aDrop = at(id, "drops", 0, 140), aTake = at(id, "take", 0, 200), aEmpty = at(id, "empty", 0, 260);
  let tokens = f < a10 ? 0 : Math.min(9, Math.floor((f - a10) / 3));
  if (f >= aDrop) tokens = 10;
  if (f >= aTake) tokens = 9;
  if (f >= aEmpty) tokens = Math.max(0, 9 - Math.floor((f - aEmpty) / 2));
  const dropY = prog(f, aDrop - 14, 14) * 240;
  return (
    <>
      <Title kicker="the famous one" text="Token Bucket" />
      <Bucket x={720} y={300} tokens={tokens} label={`${tokens} / 10 tokens`} />
      {f >= aDrop - 14 && f < aDrop + 2 && <div style={{ position: "absolute", left: 880, top: 160 + dropY, width: 58, height: 58, borderRadius: 58, background: C.yellow, border: `4px solid ${C.ink}` }} />}
      <Note x={110} y={300} w={500} at={aDrop - 10} bg={C.mint} rot={-2}><Hand size={46}>+1 token<br />every second</Hand></Note>
      <Note x={1260} y={300} w={540} at={aTake - 4} bg={C.sky} rot={2}><Hand size={46}>each request<br />takes 1 token</Hand></Note>
      <Arrow x1={1250} y1={460} x2={1080} y2={540} at={aTake} color={C.blue} />
      <Stamp at={aEmpty + 20} x={1300} y={620} text="EMPTY → 429" size={60} />
    </>
  );
};

/* 10 BURST */
export const Burst: React.FC = () => {
  const id = "burst";
  const f = useCurrentFrame();
  const a10 = at(id, "10", 0, 90);
  const go = prog(f, a10, 24);
  return (
    <>
      <Title kicker="why people love it" text="Bursts are OK" />
      <Bucket x={110} y={280} tokens={go > 0.5 ? 0 : 10} label="quiet user = full bucket" />
      {Array.from({ length: 10 }).map((_, i) => (
        <div key={i} style={{ position: "absolute", left: 520 + go * (280 + (i % 5) * 70), top: 330 + Math.floor(i / 5) * 90 + i * 2, opacity: go > 0 && go < 1 ? 1 : go >= 1 ? 1 : 0, padding: "6px 14px", background: C.blue, color: "#fff", fontFamily: F.mono, fontWeight: 700, fontSize: 26, borderRadius: 10, border: `3px solid ${C.ink}` }}>REQ</div>
      ))}
      <Pop at={a10 + 10} style={{ left: 560, top: 540 }}><Hand size={46}>10 at once ✓</Hand></Pop>
      <Pop at={at(id, "refill", 0, 200)} style={{ left: 560, top: 620 }}><Hand size={46}>but average ≤ <b style={{ color: C.green }}>refill rate</b></Hand></Pop>
      <Note x={1300} y={280} w={520} at={at(id, "two", 0, 260)} bg="#fff" rot={1}>
        <Hand size={36} color={C.soft}>store per user</Hand>
        <Mono size={34}>tokens_left: <span style={{ color: C.blue }}>7</span></Mono>
        <Mono size={34}>last_refill: <span style={{ color: C.blue }}>12:00:05</span></Mono>
      </Note>
      <Note x={1300} y={590} w={520} at={at(id, "Stripe", 0, 380)} bg={C.cream} rot={-1.5}>
        <Hand size={40}>Used by Stripe and Amazon API Gateway</Hand>
      </Note>
    </>
  );
};

/* 11 LEAKY */
export const Leaky: React.FC = () => {
  const id = "leaky";
  const f = useCurrentFrame();
  const aLeak = at(id, "leak", 0, 120);
  const aOver = at(id, "overflows", 0, 220);
  return (
    <>
      <Title kicker="its cousin" text="Leaky Bucket" />
      <Bucket x={760} y={280} tokens={f >= aOver ? 6 : 4} hole />
      {f >= aLeak && [0, 1, 2].map((k) => {
        const ph = ((f - aLeak + k * 15) % 45) / 45;
        return <div key={k} style={{ position: "absolute", left: 936, top: 700 + ph * 160, width: 26, height: 34, borderRadius: "50% 50% 50% 50% / 60% 60% 40% 40%", background: C.blue, opacity: 1 - ph * 0.6 }} />;
      })}
      <Note x={110} y={300} w={540} at={at(id, "hole", 0, 60)} bg={C.sky} rot={-2}><Hand size={44}>requests leak out at a <b style={{ color: C.blue }}>steady speed</b></Hand></Note>
      <Pop at={aOver} style={{ left: 1200, top: 280 }}><Hand size={50} color={C.red}>overflow → dropped ✕</Hand></Pop>
      <Note x={1240} y={420} w={560} at={at(id, "smooth", 0, 300)} bg={C.mint} rot={2}><Hand size={44}>smooth, even flow</Hand>
        <svg width="480" height="80"><path d="M0 40 L480 40" stroke={C.green} strokeWidth="8" /></svg>
      </Note>
      <Note x={110} y={600} w={540} at={at(id, "NGINX's", 0, 380)} bg="#fff" rot={1}><Hand size={40}>NGINX request limiter (limit_req) works this way</Hand></Note>
    </>
  );
};

/* 12 SERVERS */
export const Servers: React.FC = () => {
  const id = "servers";
  const f = useCurrentFrame();
  const aR = at(id, "Redis", 0, 400);
  const a300 = at(id, "300", 0, 300);
  const ys = [250, 470, 690];
  return (
    <>
      <Title kicker="real-world mistake 1" text="Many servers, many counters" size={70} />
      <Person x={100} y={420} at={4} label="user" />
      <Pop at={at(id, "load", 0, 120)} style={{ left: 380, top: 440 }}>
        <div style={{ padding: "18px 24px", border: `4px solid ${C.ink}`, borderRadius: 16, background: C.cream, fontFamily: F.hand, fontWeight: 700, fontSize: 36 }}>load<br />balancer</div>
      </Pop>
      {ys.map((y, i) => (
        <React.Fragment key={i}>
          <Arrow x1={590} y1={520} x2={850} y2={y + 70} at={at(id, "spreads", 0, 150) + i * 4} />
          <Server x={860} y={y - 20} at={4 + i * 4} scale={0.8} />
          <Pop at={at(id, "memory", 0, 60) + i * 4} style={{ left: 1030, top: y + 20 }}>
            <div style={{ padding: "8px 18px", border: `4px solid ${C.ink}`, borderRadius: 12, background: f >= aR ? "#E5E7EB" : "#fff", fontFamily: F.mono, fontWeight: 700, fontSize: 34, textDecoration: f >= aR ? "line-through" : "none" }}>count: 100 ✓</div>
          </Pop>
        </React.Fragment>
      ))}
      <Pop at={a300} style={{ left: 1360, top: 260 }}><Big size={150} color={C.red}>= 300</Big><Hand size={40}>not 100!</Hand></Pop>
      <Pop at={aR} style={{ left: 1400, top: 520 }}>
        <div style={{ padding: "22px 30px", border: `5px solid ${C.green}`, borderRadius: 20, background: C.mint, boxShadow: `8px 8px 0 ${C.green}` }}>
          <Hand size={36} color={C.soft}>one shared store</Hand><Big size={70} color={C.green}>Redis</Big>
        </div>
      </Pop>
    </>
  );
};

/* 13 RACE */
export const Race: React.FC = () => {
  const id = "race";
  const f = useCurrentFrame();
  const aRead = at(id, "read", 0, 80), aWrite = at(id, "100", 0, 180);
  const Card: React.FC<{ x: number; name: string; col: string }> = ({ x, name, col }) => (
    <Note x={x} y={300} w={460} at={at(id, "Two", 0, 10)} bg="#fff" border={col}>
      <Hand size={40} color={col}>{name}</Hand>
      <Mono size={38} style={{ opacity: f >= aRead ? 1 : 0 }}>read → 99</Mono>
      <Mono size={38} style={{ opacity: f >= aWrite ? 1 : 0 }}>write → 100</Mono>
    </Note>
  );
  return (
    <>
      <Title kicker="real-world mistake 2" text="The race condition" />
      <Card x={110} name="Request A" col={C.blue} />
      <Card x={640} name="Request B" col={C.orange} />
      <Pop at={at(id, "two", 2, 260)} style={{ left: 1200, top: 300 }}>
        <Hand size={48} color={C.red}>2 requests got in…<br />counter went up by 1</Hand>
      </Pop>
      <Note x={110} y={620} w={1000} at={at(id, "atomic", 0, 330)} bg={C.mint} border={C.green} rot={-1}>
        <Hand size={44}>Fix: atomic <Mono size={44} color={C.green} style={{ display: "inline" }}>INCR</Mono> = read + add in one step</Hand>
      </Note>
    </>
  );
};

/* 14 WHERE */
export const Where: React.FC = () => {
  const id = "where";
  const aEarly = at(id, "early", 0, 300);
  return (
    <>
      <Title kicker="limit by what?" text="Not just the IP address" />
      <Pop at={4} style={{ left: 110, top: 270 }}>
        <div style={{ display: "flex", gap: 6 }}>{[C.orange, C.blue, C.green, C.purple, C.red].map((c, i) => (
          <svg key={i} width="80" height="80" viewBox="0 0 100 100"><circle cx="50" cy="30" r="20" fill={c} stroke={C.ink} strokeWidth="5" /><path d="M15 95 Q15 58 50 58 Q85 58 85 95 Z" fill={c} stroke={C.ink} strokeWidth="5" /></svg>
        ))}</div>
        <Hand size={40}>whole office → <b>one IP</b></Hand>
        <Mono size={34} color={C.soft}>203.0.113.7</Mono>
      </Pop>
      <Stamp at={at(id, "IP", 1, 140)} x={170} y={520} text="IP only ✕" size={50} />
      <Note x={720} y={270} w={520} at={at(id, "user", 0, 200)} bg={C.mint} border={C.green} rot={1.5}>
        <Hand size={46}>limit by <b style={{ color: C.green }}>user ID</b> or <b style={{ color: C.green }}>API key</b> ✓</Hand>
      </Note>
      <div style={{ position: "absolute", left: 110, top: 650, display: "flex", alignItems: "center", gap: 24 }}>
        {[["client", "#fff", C.ink], ["gateway + limiter", C.yellow, C.ink], ["your app ($$$ work)", C.sky, C.ink]].map(([t, bg, b], i) => (
          <React.Fragment key={t}>
            {i > 0 && <Pop at={aEarly + i * 6} style={{ position: "relative" }}><Big size={60}>→</Big></Pop>}
            <Pop at={aEarly + i * 6} style={{ position: "relative" }}>
              <div style={{ padding: "16px 26px", border: `4px solid ${b}`, borderRadius: 16, background: bg, fontFamily: F.hand, fontWeight: 700, fontSize: 42 }}>{t}</div>
            </Pop>
          </React.Fragment>
        ))}
      </div>
    </>
  );
};

/* 15 INTERVIEW */
export const Interview: React.FC = () => {
  const id = "interview";
  const rows: [string, string, string][] = [["One", "Limit by?", "user ID / API key"], ["Two", "Algorithm?", "token bucket"], ["Three", "Counters?", "shared store, atomic"], ["Four", "Return?", "429 + Retry-After"]];
  return (
    <>
      <Title kicker="interview answer" text="4 steps to say" />
      {rows.map(([w, q, a], i) => (
        <Pop key={w} at={at(id, w, w === "Four" ? 1 : 0, 40 + i * 70)} style={{ left: 120, top: 260 + i * 150 }}>
          <div style={{ display: "flex", alignItems: "center", gap: 26 }}>
            <div style={{ width: 90, height: 90, borderRadius: 90, background: [C.blue, C.orange, C.purple, C.green][i], color: "#fff", fontFamily: F.marker, fontSize: 54, display: "flex", alignItems: "center", justifyContent: "center", border: `4px solid ${C.ink}` }}>{i + 1}</div>
            <Hand size={54} style={{ width: 380 }}>{q}</Hand>
            <div style={{ padding: "8px 24px", background: "#fff", border: `4px solid ${C.ink}`, borderRadius: 14, boxShadow: `6px 6px 0 ${C.ink}` }}><Big size={56}>{a}</Big></div>
          </div>
        </Pop>
      ))}
    </>
  );
};

/* 16 RECAP (kept in the upper-left area: part of it falls in the end-screen window) */
export const Recap: React.FC = () => {
  const id = "recap";
  const rows: [string, string][] = [["speed", "Rate limit = speed limit for requests"], ["Fixed", "Fixed window: double at the edges"], ["Sliding", "Sliding windows fix it"], ["Token", "Token bucket: bursts + steady average"], ["shared", "Many servers: shared + atomic counter"]];
  return (
    <>
      <Title kicker="quick recap" text="Remember this" />
      {rows.map(([w, t], i) => (
        <Pop key={w} at={at(id, w, 0, 30 + i * 60)} style={{ left: 120, top: 245 + i * 82 }}>
          <Hand size={52}><span style={{ color: C.green }}>✓</span> {t}</Hand>
        </Pop>
      ))}
    </>
  );
};

/* 17 CTA (top area only: end-screen cards go in the bottom band) */
export const Cta: React.FC = () => {
  const id = "cta";
  const f = useCurrentFrame();
  const p = pop(f, at(id, "subscribe", 0, 20));
  return (
    <>
      <Title kicker="thanks for watching" text="Want more like this?" />
      <div style={{ position: "absolute", left: 120, top: 270, opacity: clamp(p * 3), transform: `scale(${0.6 + 0.4 * p})`, transformOrigin: "left center" }}>
        <div style={{ display: "inline-block", padding: "18px 44px", background: C.red, color: "#fff", fontFamily: F.sans, fontWeight: 800, fontSize: 64, borderRadius: 18, border: `5px solid ${C.ink}`, boxShadow: `8px 8px 0 ${C.ink}` }}>SUBSCRIBE</div>
      </div>
      <Pop at={at(id, "Next", 0, 120)} style={{ left: 120, top: 440 }}><Hand size={50}>Watch next: load balancers + consistent hashing ↓</Hand></Pop>
    </>
  );
};
