import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../brand";
import { clamp, eInOut, lerp, pop, prog } from "../../lib";
import { card, Mono } from "../../ui";
import { at, Dot, Laptop, LB, len, Pill, Server, Strike, Wire } from "./Parts";
import { c, Head } from "./Shell16";

/* ------------------------------------------------------------------ 01 hook: one server falls over */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const id = "hook";
  const tTri = at(id, "triples");
  const tFall = at(id, "falls");
  const tDown = at(id, "down");
  const tLb = at(id, "load");
  const load = f < tTri ? 0.38 + 0.04 * Math.sin(f / 6) : lerp(0.42, 1, prog(f, tTri - 4, tFall - tTri));
  const dead = f >= tFall + 4;
  const spawns: number[] = [];
  for (let t = -30; t < tTri - 30; t += 18) spawns.push(t);
  for (let t = tTri - 30; t < len(id); t += 5) spawns.push(t);
  const dots = spawns.map((t, k) => (
    <Dot key={k} f={f} from={t} dur={34} x1={1720} y1={330 + (k % 5) * 115} x2={1160} y2={540} col={t + 34 > tFall ? c.red : c.accent} />
  ));
  const users = Array.from({ length: 5 }, (_, i) => <Laptop key={i} x={1680} y={292 + i * 115} col={dead ? c.red : c.text} />);
  return (
    <>
      <Head kicker="SYSTEM DESIGN / LOAD BALANCERS" title="One server." accent="One outage." />
      {users}
      {dots}
      <Server x={600} y={340} w={560} h={430} name="app-01" health={dead ? "down" : load > 0.8 ? "slow" : "up"} load={dead ? 1 : load} on={!dead}>
        <div style={{ marginTop: 26, display: "flex", alignItems: "baseline", gap: 14 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 150, letterSpacing: -5, lineHeight: 1, color: dead ? c.red : load > 0.8 ? c.amber : c.accent }}>
            {dead ? "503" : `${Math.round(load * 100)}%`}
          </div>
          <Mono size={22} color={c.muted} weight={700} spacing={3}>{dead ? "SERVICE UNAVAILABLE" : "CPU"}</Mono>
        </div>
      </Server>
      <div style={{ position: "absolute", left: 1260, top: 290, opacity: prog(f, tTri - 4, 10) }}>
        <Pill text="TRAFFIC x3" col={c.amber} size={26} />
      </div>
      <Strike x={540} y={700} w={680} rot={-4} label="SITE DOWN" p={prog(f, tDown - 6, 12)} />
      <div style={{ position: "absolute", left: 100, top: 420, width: 460, opacity: prog(f, tLb - 6, 12), transform: `translateY(${(1 - prog(f, tLb - 6, 12)) * 20}px)` }}>
        <Mono size={22} color={c.muted} weight={700} spacing={4}>THE FIX</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: c.text, letterSpacing: -2, lineHeight: 1.02, marginTop: 8 }}>
          a load <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent, fontSize: 76 }}>balancer</span>
        </div>
      </div>
    </>
  );
};

/* ------------------------------------------------------------------ 02 what: one front door */
export const What: React.FC = () => {
  const f = useCurrentFrame();
  const id = "what";
  const tAddr = at(id, "address");
  const tPool = at(id, "pool");
  const tAdd = at(id, "add");
  const tDie = at(id, "dies");
  const n = f >= tAdd ? 4 : 3;
  const sx = 1340, sy = (i: number) => 280 + i * 150;
  const lbx = 720, lby = 470;
  const alive = (i: number) => !(i === 1 && f >= tDie);
  const dots = [];
  for (let k = 0; k < 60; k++) {
    const st = 10 + k * 9;
    if (st > f) break;
    const cl = k % 3;
    const pool = Array.from({ length: f >= tAdd ? 4 : 3 }, (_, i) => i).filter((i) => !(i === 1 && st + 26 >= tDie));
    const tgt = pool[k % pool.length];
    dots.push(<Dot key={`a${k}`} f={f} from={st} dur={26} x1={260} y1={380 + cl * 160} x2={lbx} y2={lby + 60} />);
    if (st + 26 >= tPool - 10) dots.push(<Dot key={`b${k}`} f={f} from={st + 26} dur={26} x1={lbx + 340} y1={lby + 60} x2={sx} y2={sy(tgt) + 60} />);
  }
  return (
    <>
      <Head kicker="01 / WHAT IT IS" title="One" accent="front door" p={prog(f, 0, 12)} />
      <svg width={1920} height={1080} style={{ position: "absolute", left: 0, top: 0 }}>
        {[0, 1, 2].map((i) => <Wire key={i} x1={250} y1={380 + i * 160} x2={lbx} y2={lby + 60} />)}
        {Array.from({ length: n }, (_, i) => (
          <Wire key={i} x1={lbx + 340} y1={lby + 60} x2={sx} y2={sy(i) + 60} col={alive(i) ? alpha(c.accent, 0.3) : alpha(c.red, 0.5)} dash={!alive(i)} p={prog(f, tPool - 6 + i * 3, 12)} />
        ))}
      </svg>
      {[0, 1, 2].map((i) => <Laptop key={i} x={130} y={348 + i * 160} label={`client ${i + 1}`} />)}
      <LB x={lbx} y={lby} sub={f >= tAddr - 4 ? "203.0.113.10" : " "} glow={0.4 + 0.3 * pop(f, tAddr - 4)} />
      <div style={{ position: "absolute", left: lbx, top: lby + 140, width: 340, textAlign: "center", opacity: prog(f, tAddr - 2, 10) }}>
        <Mono size={20} color={c.muted} weight={700} spacing={3}>THE ONLY ADDRESS CLIENTS SEE</Mono>
      </div>
      {Array.from({ length: n }, (_, i) => (
        <Server key={i} x={sx} y={sy(i)} w={330} h={120} name={`app-0${i + 1}`} health={alive(i) ? "up" : "down"} p={i === 3 ? pop(f, tAdd - 4) : prog(f, tPool - 6 + i * 3, 12)} />
      ))}
      <div style={{ position: "absolute", left: 1700, top: 290, opacity: prog(f, tPool - 4, 10) }}>
        <Mono size={22} color={c.accent} weight={700} spacing={4} style={{ writingMode: "vertical-rl" }}>POOL</Mono>
      </div>
    </>
  );
};

/* ------------------------------------------------------------------ board used by round robin / least connections */
const Board: React.FC<{ f: number; servers: { name: string; n: number | string; health?: "up" | "slow" | "down" }[]; ptr: number; algo: string; algoP?: number; flash: number; dotTo?: number }> = ({
  f, servers, ptr, algo, algoP = 1, flash, dotTo,
}) => {
  const cx = (i: number) => 960 + (i - (servers.length - 1) / 2) * 400;
  return (
    <>
      <svg width={1920} height={1080} style={{ position: "absolute", left: 0, top: 0 }}>
        {servers.map((_, i) => (
          <Wire key={i} x1={960} y1={400} x2={cx(i)} y2={560} col={i === ptr ? c.accent : ink(0.16)} w={i === ptr ? 5 : 3} />
        ))}
      </svg>
      <LB x={790} y={290} sub={algo} glow={0.35} />
      <div style={{ position: "absolute", left: 790, top: 290, width: 340, height: 120, opacity: 0 * algoP }} />
      {servers.map((s, i) => (
        <Server key={s.name} x={cx(i) - 160} y={560} w={320} h={210} name={s.name} health={s.health} count={s.n} on={i === ptr} sub={i === ptr ? "NEXT REQUEST" : undefined}>
          <div style={{ display: "flex", flexWrap: "wrap", gap: 7, marginTop: 14 }}>
            {Array.from({ length: Math.min(14, typeof s.n === "number" ? s.n : 0) }, (_, k) => (
              <div key={k} style={{ width: 22, height: 22, borderRadius: 6, background: s.health === "slow" ? c.amber : c.accent, opacity: 0.85 }} />
            ))}
          </div>
        </Server>
      ))}
      {(dotTo ?? ptr) >= 0 && <Dot f={f} from={flash} dur={10} x1={960} y1={410} x2={cx(dotTo ?? ptr)} y2={560} size={22} />}
    </>
  );
};

/* ------------------------------------------------------------------ 03 round robin */
export const RoundRobin: React.FC = () => {
  const f = useCurrentFrame();
  const id = "rr";
  const beats = [at(id, "one"), at(id, "two"), at(id, "three"), at(id, "one", 1)];
  const tAuto = beats[3] + 18;
  const ticks: number[] = [...beats];
  for (let t = tAuto; t < len(id); t += 16) ticks.push(t);
  const sent = ticks.filter((t) => f >= t - 6).length;
  const ptr = Math.max(0, sent - 1) % 3;
  const last = ticks[Math.max(0, sent - 1)] - 6;
  const counts = [0, 1, 2].map((i) => Math.ceil(Math.max(0, sent - i) / 3));
  const tDef = at(id, "default");
  return (
    <>
      <Head kicker="02 / ALGORITHM 1" title="Round" accent="robin" p={prog(f, 0, 12)} />
      <Board f={f} servers={counts.map((n, i) => ({ name: `S${i + 1}`, n }))} ptr={ptr} algo="round robin" flash={last} />
      <div style={{ position: "absolute", left: 1440, top: 300, width: 400, opacity: prog(f, tDef - 4, 10), transform: `translateY(${(1 - prog(f, tDef - 4, 10)) * 16}px)` }}>
        <Pill text="NGINX DEFAULT" solid size={24} />
        <div style={{ marginTop: 16, ...card(0), padding: "16px 20px", fontFamily: brand.font.mono, fontSize: 21, lineHeight: 1.5, color: c.text }}>
          <div><span style={{ color: c.accent }}>upstream</span> app {"{"}</div>
          <div>&nbsp;&nbsp;server s1;</div>
          <div>&nbsp;&nbsp;server s2;</div>
          <div>&nbsp;&nbsp;server s3;</div>
          <div>{"}"}</div>
        </div>
      </div>
    </>
  );
};

/* ------------------------------------------------------------------ 04 weights */
export const Weighted: React.FC = () => {
  const f = useCurrentFrame();
  const id = "weighted";
  const tW = at(id, "weight");
  const tFive = at(id, "five");
  const tOthers = at(id, "others");
  const order = [0, 0, 1, 0, 2]; // 3 to s1, 1 each to s2/s3 (order illustrative)
  const step = (tOthers - tFive) / 5;
  const xs = [460, 960, 1460];
  const dropped = order.map((s, k) => ({ s, t: tFive + k * step }));
  return (
    <>
      <Head kicker="03 / WEIGHTED" title="Bigger box," accent="more traffic" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 80, top: 290 }}>
        <Mono size={20} color={c.muted} weight={700} spacing={3}>EXAMPLE FROM THE NGINX DOCS</Mono>
      </div>
      {xs.map((x, i) => {
        const got = dropped.filter((d) => d.s === i && f >= d.t + 12).length;
        const big = i === 0;
        return (
          <div key={i}>
            <div style={{ position: "absolute", left: x - 190, top: 360, width: 380, height: big ? 470 : 380, ...card(big ? 0.25 + 0.4 * pop(f, tW - 4) : 0), borderColor: big ? c.accent : brand.t.cardBorder, boxSizing: "border-box", padding: "22px 26px" }}>
              <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
                <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: c.text }}>S{i + 1}</div>
                <Pill text={`weight=${big ? 3 : 1}`} col={big ? c.accent : c.muted} solid={big && f >= tW - 4} size={22} p={big ? Math.max(0.4, prog(f, tW - 4, 8)) : 1} />
              </div>
              <div style={{ display: "flex", flexDirection: "column-reverse", gap: 12, position: "absolute", left: 26, right: 26, bottom: 26 }}>
                {Array.from({ length: got }, (_, k) => (
                  <div key={k} style={{ height: 54, borderRadius: 12, background: alpha(c.accent, 0.22), border: `2px solid ${c.accent}`, display: "flex", alignItems: "center", paddingLeft: 16 }}>
                    <Mono size={20} color={c.text} weight={700}>request</Mono>
                  </div>
                ))}
              </div>
            </div>
            <div style={{ position: "absolute", left: x - 100, top: big ? 840 : 750, width: 200, textAlign: "center", opacity: prog(f, tOthers - 2, 10) }}>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, color: big ? c.accent : c.text }}>{big ? "3 of 5" : "1 of 5"}</span>
            </div>
          </div>
        );
      })}
      {dropped.map((d, k) => (
        <Dot key={k} f={f} from={d.t} dur={12} x1={960} y1={300} x2={xs[d.s]} y2={600} size={26} />
      ))}
    </>
  );
};

/* ------------------------------------------------------------------ 05 the blind spot: requests vs work */
export const Flaw: React.FC = () => {
  const f = useCurrentFrame();
  const id = "flaw";
  const tQuick = at(id, "quick");
  const tTen = at(id, "ten");
  const tStuck = at(id, "stuck");
  const x0 = 330, x1 = 1780, T = 12;
  const tx = (s: number) => x0 + (s / T) * (x1 - x0);
  // simulated time cursor: 0 -> 12 s over the scene, starting at "quick"
  const now = lerp(0, T, prog(f, tQuick - 10, len(id) - tQuick, (v) => v));
  type Job = { srv: number; arrive: number; dur: number; long?: boolean };
  const jobs: Job[] = [
    { srv: 0, arrive: 0, dur: 0.6 }, { srv: 1, arrive: 1, dur: 10, long: true }, { srv: 0, arrive: 2, dur: 0.6 }, { srv: 1, arrive: 3, dur: 0.6 },
    { srv: 0, arrive: 4, dur: 0.6 }, { srv: 1, arrive: 5, dur: 0.6 }, { srv: 0, arrive: 6, dur: 0.6 }, { srv: 1, arrive: 7, dur: 0.6 },
    { srv: 0, arrive: 8, dur: 0.6 }, { srv: 1, arrive: 9, dur: 0.6 },
  ];
  const free = [0, 0];
  const sched = jobs.map((j) => {
    const start = Math.max(j.arrive, free[j.srv]);
    free[j.srv] = start + j.dur;
    return { ...j, start };
  });
  const rows = [430, 640];
  const queued = sched.filter((j) => j.srv === 1 && j.arrive <= now && j.start > now).length;
  return (
    <>
      <Head kicker="04 / THE BLIND SPOT" title="Requests" accent="≠ work" p={prog(f, 0, 12)} />
      {rows.map((y, r) => (
        <div key={r} style={{ position: "absolute", left: 80, top: y, width: 1720, height: 150, ...card(r === 1 && queued > 0 ? 0.4 : 0, c.red), boxSizing: "border-box", borderColor: r === 1 && queued > 0 ? c.red : brand.t.cardBorder }}>
          <div style={{ position: "absolute", left: 30, top: 34 }}>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: c.text }}>S{r + 1}</div>
            <Mono size={18} color={r === 1 && queued > 0 ? c.red : c.muted} weight={700} spacing={2}>{r === 1 && queued > 0 ? `${queued} WAITING` : "IDLE / OK"}</Mono>
          </div>
        </div>
      ))}
      {sched.map((j, k) => {
        if (j.arrive > now) return null;
        const y = rows[j.srv];
        const waiting = j.start > now;
        if (waiting) {
          const qi = sched.filter((q) => q.srv === j.srv && q.arrive <= now && q.start > now).indexOf(j);
          return (
            <div key={k} style={{ position: "absolute", left: 210 + 0 * qi, top: y + 18 + qi * 0, width: 0, height: 0 }}>
              <div style={{ position: "absolute", left: qi * 26, top: 0, width: 20, height: 112, borderRadius: 6, background: alpha(c.red, 0.6), border: `2px solid ${c.red}` }} />
            </div>
          );
        }
        const w = Math.max(6, tx(Math.min(now, j.start + j.dur)) - tx(j.start));
        return (
          <div key={k} style={{ position: "absolute", left: tx(j.start), top: y + 30, width: w, height: 90, borderRadius: 12, background: j.long ? alpha(c.amber, 0.3) : alpha(c.accent, 0.35), border: `2px solid ${j.long ? c.amber : c.accent}`, overflow: "hidden", boxSizing: "border-box" }}>
            {j.long && w > 260 && <div style={{ padding: "26px 18px" }}><Mono size={24} color={c.amber} weight={700}>10 s report export</Mono></div>}
          </div>
        );
      })}
      <div style={{ position: "absolute", left: tx(now), top: 410, width: 3, height: 400, background: ink(0.35) }} />
      <div style={{ position: "absolute", left: x0, right: 120, top: 818, display: "flex", justifyContent: "space-between" }}>
        {[0, 2, 4, 6, 8, 10, 12].map((s) => <Mono key={s} size={18} color={c.muted}>{s}s</Mono>)}
      </div>
      <div style={{ position: "absolute", left: 1380, top: 300, opacity: prog(f, tTen - 2, 10) }}>
        <Pill text="ALTERNATES S1, S2, S1, S2…" col={c.muted} size={20} />
      </div>
      <div style={{ position: "absolute", left: 80, top: 300, opacity: prog(f, tStuck - 4, 10) }}>
        <Pill text="S2 IS STUCK, ROUND ROBIN KEEPS SENDING" col={c.red} solid size={22} />
      </div>
    </>
  );
};

/* ------------------------------------------------------------------ 06 least connections */
export const Least: React.FC = () => {
  const f = useCurrentFrame();
  const id = "least";
  const tStill = at(id, "still");
  const tFew = at(id, "fewest");
  const base = [3, 7, 1];
  // after "fewest", requests go to the current minimum, one every 20 frames; slow S2 never receives
  const sends: number[] = [];
  const counts = [...base];
  const ticks: number[] = [];
  for (let t = tFew - 6; t < len(id) - 10; t += 22) ticks.push(t);
  ticks.forEach((t, k) => {
    if (f < t) return;
    let m = 0;
    counts.forEach((v, i) => { if (v < counts[m]) m = i; });
    counts[m] += 1;
    sends.push(m);
    if (k % 2 === 1) counts[0] = Math.max(0, counts[0] - 1); // fast servers finish work
    if (k % 3 === 2) counts[2] = Math.max(0, counts[2] - 1);
  });
  let ptr = 0;
  counts.forEach((v, i) => { if (v < counts[ptr]) ptr = i; });
  const dotTo = sends.length ? sends[sends.length - 1] : -1;
  const lastT = ticks.filter((t) => f >= t).pop() ?? -100;
  return (
    <>
      <Head kicker="05 / ALGORITHM 2" title="Least" accent="connections" p={prog(f, 0, 12)} />
      <Board f={f} servers={counts.map((n, i) => ({ name: `S${i + 1}`, n: f >= tStill - 4 ? n : "", health: i === 1 ? "slow" : "up" }))} ptr={f >= tFew - 10 ? ptr : -1} algo="least_conn" flash={lastT} dotTo={dotTo} />
      <div style={{ position: "absolute", left: 80, top: 300, opacity: prog(f, tStill - 4, 10) }}>
        <Pill text="COUNT = ACTIVE CONNECTIONS" col={c.muted} size={20} />
      </div>
    </>
  );
};

/* ------------------------------------------------------------------ 07 herd behavior */
export const Herd: React.FC = () => {
  const f = useCurrentFrame();
  const id = "herd";
  const tMany = at(id, "many");
  const tStale = at(id, "stale");
  const tRush = at(id, "rush");
  const tHerd = at(id, "herd");
  const lbs = [360, 760, 1160, 1560];
  const srv = Array.from({ length: 6 }, (_, i) => 250 + i * 284);
  const target = 3;
  const rush = prog(f, tRush - 6, 14);
  const load = (i: number) => (i === target ? lerp(0.12, 1.05, rush) : [0.55, 0.6, 0.5, 0.12, 0.58, 0.52][i]);
  return (
    <>
      <Head kicker="06 / AT SCALE" title="Herd" accent="behavior" p={prog(f, 0, 12)} />
      <svg width={1920} height={1080} style={{ position: "absolute", left: 0, top: 0 }}>
        {lbs.map((x, i) => (
          <Wire key={i} x1={x} y1={410} x2={srv[target]} y2={600} col={alpha(c.red, 0.8)} w={4} p={rush} />
        ))}
      </svg>
      {lbs.map((x, i) => (
        <div key={i}>
          <LB x={x - 160} y={300} w={320} h={110} label={`LB ${i + 1}`} sub={f >= tStale - 4 ? "view: 2 s old" : " "} p={pop(f, tMany - 6 + i * 3)} col={f >= tStale - 4 ? c.amber : c.accent} glow={0.3} />
        </div>
      ))}
      {srv.map((x, i) => (
        <Server key={i} x={x - 125} y={600} w={250} h={150} name={`S${i + 1}`} load={load(i)} health={i === target && rush > 0.6 ? "down" : "up"} sub={i === target ? (rush > 0.6 ? "OVERLOADED" : "LOOKS EMPTIEST") : undefined} on={i === target && rush < 0.6 && f >= tStale} />
      ))}
      {lbs.map((x, i) => [0, 1, 2].map((k) => <Dot key={`${i}${k}`} f={f} from={tRush - 6 + k * 9 + i * 2} dur={16} x1={x} y1={410} x2={srv[target]} y2={600} col={c.red} />))}
      <div style={{ position: "absolute", left: 0, right: 0, top: 790, textAlign: "center", opacity: prog(f, tHerd - 4, 10) }}>
        <Pill text="ALL BALANCERS PICK THE SAME 'BEST' SERVER" col={c.red} solid size={24} />
      </div>
    </>
  );
};

/* ------------------------------------------------------------------ 08 power of two choices */
export const Two: React.FC = () => {
  const f = useCurrentFrame();
  const id = "two";
  const tPick = at(id, "pick");
  const tRand = at(id, "random");
  const tLess = at(id, "less");
  const tPow = at(id, "power");
  const tShip = at(id, "ships");
  const loads = [0.62, 0.35, 0.8, 0.5, 0.7, 0.28, 0.55, 0.66];
  const rounds = [
    { a: 2, b: 5, t: tRand - 4 },
    { a: 0, b: 3, t: tPow + 10 },
  ];
  const cur = f >= rounds[1].t ? rounds[1] : rounds[0];
  const pick = loads[cur.a] < loads[cur.b] ? cur.a : cur.b;
  const decided = f >= (cur === rounds[0] ? tLess - 4 : cur.t + 24);
  const xs = loads.map((_, i) => 160 + i * 205);
  return (
    <>
      <Head kicker="07 / ALGORITHM 3" title="Power of" accent="two choices" p={prog(f, 0, 12)} />
      {loads.map((l, i) => {
        const chosen = f >= tPick - 4 && (i === cur.a || i === cur.b);
        const win = decided && i === pick;
        const lose = decided && chosen && !win;
        const extra = (win && cur === rounds[0] && f >= tLess + 8) || (rounds[1] === cur && win && f >= cur.t + 34) ? 0.08 : 0;
        return (
          <div key={i}>
            <div style={{ position: "absolute", left: xs[i], top: 420, width: 170, height: 330, ...card(win ? 0.6 : chosen ? 0.3 : 0, win ? c.accent : c.amber), borderColor: win ? c.accent : lose ? c.amber : chosen ? c.text : brand.t.cardBorder, borderWidth: chosen ? 3 : 1.5, boxSizing: "border-box", opacity: lose ? 0.6 : 1 }}>
              <div style={{ textAlign: "center", marginTop: 18, fontFamily: brand.font.sans, fontWeight: 800, fontSize: 36, color: c.text }}>S{i + 1}</div>
              <div style={{ position: "absolute", left: 40, right: 40, bottom: 24, height: 220, borderRadius: 10, background: ink(0.06), overflow: "hidden" }}>
                <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: `${(l + extra) * 100}%`, background: l > 0.7 ? c.amber : alpha(c.accent, 0.8), borderRadius: 10 }} />
              </div>
            </div>
            {chosen && (
              <div style={{ position: "absolute", left: xs[i] + 35, top: 360, width: 100, textAlign: "center" }}>
                <Pill text={win ? "PICK" : lose ? "BUSIER" : "?"} col={win ? c.accent : lose ? c.amber : c.text} solid={win} size={20} />
              </div>
            )}
          </div>
        );
      })}
      <div style={{ position: "absolute", left: 160, top: 300, opacity: prog(f, tPick - 4, 10) }}>
        <Pill text="2 AT RANDOM → SEND TO THE LESS BUSY ONE" col={c.accent} size={22} />
      </div>
      <div style={{ position: "absolute", left: 160, top: 790, opacity: prog(f, tShip - 4, 10), ...card(0), padding: "12px 22px", fontFamily: brand.font.mono, fontSize: 24, color: c.text }}>
        <span style={{ color: c.accent }}>upstream</span> app {"{"} <span style={{ color: c.accent }}>random two</span>; … {"}"}
      </div>
    </>
  );
};

/* ------------------------------------------------------------------ 09 proof: Mitzenmacher */
export const Proof: React.FC = () => {
  const f = useCurrentFrame();
  const id = "proof";
  const tMitz = at(id, "mitzenmacher");
  const tTwo = at(id, "two");
  const tExp = at(id, "exponential");
  const tThree = at(id, "three");
  const tConst = at(id, "constant");
  const steps = [
    { k: "d = 1", t: "one random pick", v: "baseline", at: at(id, "one"), col: c.muted },
    { k: "d = 2", t: "two random picks", v: "exponential improvement", at: tTwo, col: c.accent, hit: tExp },
    { k: "d = 3", t: "three random picks", v: "only a constant factor better", at: tThree, col: c.alt, hit: tConst },
  ];
  return (
    <>
      <Head kicker="08 / THE MATH" title="Why two" accent="is enough" p={prog(f, 0, 12)} />
      {steps.map((s, i) => {
        const p = pop(f, s.at - 6, 170, 14);
        const hit = s.hit ? prog(f, s.hit - 4, 10) : 1;
        return (
          <div key={i} style={{ position: "absolute", left: 80 + i * 590, top: 330 + (2 - i) * 0, width: 560, height: 360, ...card(i === 1 ? hit * 0.6 : 0, s.col), borderColor: i === 1 ? c.accent : brand.t.cardBorder, boxSizing: "border-box", padding: "30px 34px", opacity: Math.max(0.35, p), transform: `translateY(${(1 - p) * 30}px)` }}>
            <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 52, color: s.col }}>{s.k}</div>
            <Mono size={22} color={c.muted} weight={700} spacing={3}>{s.t.toUpperCase()}</Mono>
            <div style={{ marginTop: 40, fontFamily: brand.font.sans, fontWeight: 800, fontSize: i === 1 ? 52 : 44, lineHeight: 1.05, color: c.text, letterSpacing: -1.5, opacity: hit }}>
              {s.v}
            </div>
          </div>
        );
      })}
      <div style={{ position: "absolute", left: 80, top: 730, opacity: prog(f, tMitz - 4, 10) }}>
        <Mono size={22} color={c.muted} weight={700} spacing={2}>M. Mitzenmacher, "The Power of Two Choices in Randomized Load Balancing", IEEE TPDS, 2001</Mono>
      </div>
      <div style={{ position: "absolute", left: 1220, top: 290, opacity: prog(f, tExp - 4, 10) }}>
        <Pill text="EXPECTED WAITING TIME" col={c.accent} size={20} />
      </div>
      {void eInOut}{void clamp}
    </>
  );
};
