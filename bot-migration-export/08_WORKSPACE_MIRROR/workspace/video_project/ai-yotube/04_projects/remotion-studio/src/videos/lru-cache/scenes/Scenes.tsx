import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { clamp, eInOut, fmt, lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { Badge, CtaScene, Headline, RealCards, RecapRows } from "../../../shared/Kit";
import { sceneOf, wf } from "../timeline";

const c = brand.color;
const SLOT_W = 260;
const SLOT_X = (i: number) => 110 + i * 300;

const Item: React.FC<{ k: string; x: number; y: number; p?: number; col?: string; glow?: number; sub?: string; rot?: number; h?: number }> = ({ k, x, y, p = 1, col, glow = 0, sub, rot = 0, h = 200 }) => {
  const cc = col ?? c.accent;
  return (
    <div
      style={{
        position: "absolute", left: x, top: y, width: SLOT_W, height: h, ...card(glow, cc),
        display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center",
        opacity: p, transform: `scale(${lerp(0.7, 1, p)}) rotate(${rot}deg)`,
      }}
    >
      <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 104, color: cc, letterSpacing: -3, lineHeight: 1 }}>{k}</div>
      {sub && <Mono size={22} color={c.muted} spacing={3} style={{ marginTop: 8 }}>{sub}</Mono>}
    </div>
  );
};

const EmptySlot: React.FC<{ i: number; y: number; p: number }> = ({ i, y, p }) => (
  <div style={{ position: "absolute", left: SLOT_X(i), top: y, width: SLOT_W, height: 200, borderRadius: 26, border: `2px dashed ${ink(0.18)}`, opacity: p }} />
);

const Meter: React.FC<{ y: number; n: number; label?: string; col: string; p?: number }> = ({ y, n, label = "CAPACITY", col, p = 1 }) => (
  <div style={{ position: "absolute", left: 110, width: 860, top: y, opacity: p }}>
    <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 12 }}>
      <Mono size={24} spacing={4}>{label}</Mono>
      <Mono size={26} color={col} weight={700} spacing={3}>{n} / 3{n >= 3 ? "  FULL" : ""}</Mono>
    </div>
    <div style={{ height: 18, borderRadius: 9, background: ink(0.08), overflow: "hidden" }}>
      <div style={{ width: `${(n / 3) * 100}%`, height: "100%", background: col, boxShadow: `0 0 24px ${alpha(col, 0.6)}` }} />
    </div>
  </div>
);

/* ---------------------------------------------------------------------- 01 hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("hook").startFrame;
  const tWho = wf("hook", "who") - s0;
  const tKick = wf("hook", "kicked") - s0;
  const dIn = pop(f, tWho - 4, 170, 12);
  const shake = f >= tKick ? Math.sin(f * 1.6) * 5 * Math.max(0, 1 - (f - tKick) / 20) : 0;
  const q = pop(f, tKick, 200, 11);
  return (
    <>
      <Headline kicker="01 / LRU CACHE" title="Cache is" accent="full." p={1} />
      <Meter y={470} n={3} col={c.red} />
      {["C", "B", "A"].map((k, i) => (
        <div key={k} style={{ transform: `translateX(${shake * (i % 2 ? -1 : 1)}px)` }}>
          <Item k={k} x={SLOT_X(i)} y={600} col={c.text} />
        </div>
      ))}
      {[0, 1, 2].map((i) => (
        <div key={i} style={{ position: "absolute", left: SLOT_X(i) + SLOT_W / 2 - 40, top: 820, width: 80, textAlign: "center", opacity: q, transform: `scale(${lerp(0.4, 1, q) * (1 + Math.sin((f + i * 5) / 5) * 0.06)})` }}>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 80, color: c.red }}>?</span>
        </div>
      ))}
      <div style={{ position: "absolute", left: 0, right: 0, top: 960, display: "flex", justifyContent: "center", alignItems: "center", gap: 30, opacity: dIn, transform: `translateY(${(1 - dIn) * 60}px)` }}>
        <Badge text="NEW ITEM" col={c.accent} size={26} />
        <div style={{ width: 170, height: 170, ...card(0.8), display: "flex", alignItems: "center", justifyContent: "center" }}>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 96, color: c.accent }}>D</span>
        </div>
      </div>
    </>
  );
};

/* -------------------------------------------------------------------- 02 answer */
export const Answer: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("answer").startFrame;
  const tUsed = wf("answer", "used") - s0;
  const tLru = wf("answer", "lru") - s0;
  const rows = [
    { name: "home.html", age: "1s ago" },
    { name: "cat.jpg", age: "4s ago" },
    { name: "logo.png", age: "9s ago" },
  ];
  const hit = prog(f, tUsed, 10);
  const big = pop(f, tLru - 2, 170, 12);
  return (
    <>
      <Headline kicker="02 / THE RULE" title="Least recently" accent="used" p={prog(f, 0, 12)} />
      {rows.map((r, i) => {
        const p = pop(f, 4 + i * 4, 180, 13);
        const old = i === 2;
        const col = old && hit > 0 ? c.red : c.text;
        return (
          <div key={r.name} style={{ position: "absolute", left: 60, right: 60, top: 470 + i * 150, height: 124, ...card(old ? hit * 0.8 : 0, c.red), display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 36px", opacity: p * (old ? 1 : lerp(1, 0.55, hit)), transform: `translateX(${(1 - p) * 80 + (old ? Math.sin(f * 1.5) * 4 * Math.max(0, 1 - (f - tUsed) / 16) * (f >= tUsed ? 1 : 0) : 0)}px)` }}>
            <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: col }}>{r.name}</span>
            <div style={{ display: "flex", alignItems: "center", gap: 20 }}>
              <Mono size={28} color={c.muted}>used {r.age}</Mono>
              {old && <Badge text="EVICT" col={c.red} solid p={hit} size={24} />}
            </div>
          </div>
        );
      })}
      <div style={{ position: "absolute", left: 0, right: 0, top: 960, display: "flex", justifyContent: "center", gap: 26, opacity: big }}>
        {["L", "R", "U"].map((l, i) => {
          const p = pop(f, tLru - 2 + i * 3, 200, 11);
          return (
            <div key={l} style={{ width: 170, height: 200, ...card(p * 0.9), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", transform: `scale(${lerp(0.5, 1, p)})` }}>
              <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 110, color: c.accent, lineHeight: 1 }}>{l}</span>
              <Mono size={20} color={c.muted} spacing={2}>{["LEAST", "RECENTLY", "USED"][i]}</Mono>
            </div>
          );
        })}
      </div>
    </>
  );
};

/* ---------------------------------------------------------------------- 03 idea */
export const Idea: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("idea").startFrame;
  const tRecent = wf("idea", "recently") - s0;
  const tAgain = wf("idea", "again") - s0;
  const tGo = wf("idea", "go") - s0;
  const axis = prog(f, 4, 24, eInOut);
  const dots = [0.06, 0.15, 0.24, 0.36, 0.62, 0.76, 0.86, 0.94];
  const x0 = 110, x1 = 970, Y = 760;
  const keep = prog(f, tRecent, 10);
  const again = prog(f, tAgain - 4, 18, eInOut);
  const go = prog(f, tGo - 4, 12);
  return (
    <>
      <Headline kicker="03 / THE BET" title="Recent means" accent="reuse" p={prog(f, 0, 12)} />
      <Mono size={24} spacing={4} style={{ position: "absolute", left: 110, top: 480 }}>READS OVER TIME</Mono>
      <svg width={1080} height={700} style={{ position: "absolute", left: 0, top: 500 }}>
        <line x1={x0} y1={Y - 500} x2={lerp(x0, x1, axis)} y2={Y - 500} stroke={ink(0.3)} strokeWidth={4} strokeLinecap="round" />
        {again > 0 && (
          <path d={`M ${lerp(x0, x1, 0.94)} ${Y - 540} C ${lerp(x0, x1, 0.94)} ${Y - 700}, ${lerp(x0, x1, 0.66)} ${Y - 700}, ${lerp(x0, x1, 0.66)} ${Y - 545}`} fill="none" stroke={c.accent} strokeWidth={5} strokeDasharray={600} strokeDashoffset={600 * (1 - again)} strokeLinecap="round" />
        )}
      </svg>
      {dots.map((d, i) => {
        const p = pop(f, 8 + i * 3, 200, 12);
        const recent = d > 0.5;
        const col = recent ? (keep > 0 ? c.accent : c.text) : go > 0 ? c.red : c.text;
        const op = recent ? 1 : lerp(1, 0.35, go);
        return (
          <div key={i} style={{ position: "absolute", left: lerp(x0, x1, d) - 22, top: Y - 22, width: 44, height: 44, borderRadius: 44, background: col, opacity: p * op, transform: `scale(${p * (recent && keep > 0 ? 1 + Math.sin((f + i * 4) / 6) * 0.08 : 1)})`, boxShadow: recent && keep > 0 ? `0 0 30px ${alpha(c.accent, 0.7)}` : "none" }} />
        );
      })}
      <Mono size={24} color={c.muted} spacing={3} style={{ position: "absolute", left: 110, top: 830, opacity: axis }}>LONG AGO</Mono>
      <Mono size={24} color={c.muted} spacing={3} style={{ position: "absolute", right: 110, top: 830, opacity: axis }}>NOW</Mono>
      <div style={{ position: "absolute", left: 600, top: 920, width: 370, ...card(keep * 0.7), padding: "22px 28px", opacity: keep, transform: `scale(${lerp(0.9, 1, keep)})` }}>
        <Mono size={24} color={c.accent} weight={700} spacing={3}>KEEP</Mono>
        <div style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 44, color: c.text, marginTop: 4 }}>{again > 0.5 ? "used again soon" : "used recently"}</div>
      </div>
      <div style={{ position: "absolute", left: 110, top: 920, width: 370, ...card(go * 0.7, c.red), padding: "22px 28px", opacity: go, transform: `scale(${lerp(0.9, 1, go)})` }}>
        <Mono size={24} color={c.red} weight={700} spacing={3}>CAN GO</Mono>
        <div style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 44, color: c.text, marginTop: 4 }}>not touched</div>
      </div>
    </>
  );
};

/* ------------------------------------------------------------ 04-05 read + evict */
type Pos = { k: string; slot: number; y: number; p: number; col?: string; glow?: number; sub?: string };

export const Stage: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("read").startFrame;
  const e0 = sceneOf("evict").startFrame - s0;
  const tA = wf("read", "a", 0) - s0;
  const tB = wf("read", "b") - s0;
  const tC = wf("read", "c") - s0;
  const tRead = wf("read", "read") - s0;
  const tFront = wf("read", "front") - s0;
  const tD = wf("evict", "d") - s0;
  const tFull = wf("evict", "full") - s0;
  const tBack = wf("evict", "back") - s0;
  const tEv = wf("evict", "evicted") - s0;

  const mv1 = prog(f, tFront - 6, 16, eInOut); // A to front
  const drop = prog(f, tEv, 18, eInOut); // B falls out
  const mv2 = prog(f, tEv + 10, 16, eInOut); // D in, A and C shift back
  const Y = 600;

  const items: Pos[] = [
    // A: back(2) -> front(0) -> middle(1)
    { k: "A", slot: lerp(lerp(2, 0, mv1), 1, mv2), y: Y - Math.sin(mv1 * Math.PI) * 120, p: pop(f, tA - 2, 200, 12), glow: f >= tRead && f < tFront + 20 ? 0.9 : 0, col: f >= tRead && f < tFront + 30 ? c.accent : c.text, sub: f >= tRead && f < tFront + 30 ? "HIT" : undefined },
    // B: middle(1) -> back(2) -> evicted
    { k: "B", slot: lerp(1, 2, mv1), y: Y + drop * 260, p: pop(f, tB - 2, 200, 12) * (1 - drop), col: f >= tBack ? c.red : c.text, glow: f >= tBack ? 0.9 : 0, sub: f >= tBack ? "LRU" : undefined },
    // C: front(0) -> middle(1) -> back(2)
    { k: "C", slot: lerp(lerp(0, 1, mv1), 2, mv2), y: Y, p: pop(f, tC - 2, 200, 12), col: c.text },
  ];
  const dP = pop(f, tD - 2, 180, 12);
  const dX = lerp(SLOT_X(1), SLOT_X(0), mv2);
  const dY = lerp(880, Y, mv2);
  const count = f < tA ? 0 : f < tB ? 1 : f < tC ? 2 : 3;
  const head1 = 1 - prog(f, e0 - 8, 8);
  const head2 = prog(f, e0, 10);
  const stampP = pop(f, tEv, 220, 10);
  return (
    <>
      <Headline kicker="04 / READ" title="Recent goes" accent="first" p={Math.min(prog(f, 0, 12), head1)} />
      <Headline kicker="05 / EVICT" title="Oldest goes" accent="out" p={head2} />
      <Mono size={24} color={c.accent} weight={700} spacing={4} style={{ position: "absolute", left: SLOT_X(0), top: 525 }}>FRONT · NEWEST</Mono>
      <Mono size={24} color={c.muted} weight={700} spacing={4} style={{ position: "absolute", right: 110, top: 525 }}>BACK · OLDEST</Mono>
      {[0, 1, 2].map((i) => <EmptySlot key={i} i={i} y={Y} p={prog(f, 0, 12)} />)}
      {items.map((it) => (
        <Item key={it.k} k={it.k} x={SLOT_X(0) + (SLOT_X(1) - SLOT_X(0)) * it.slot} y={it.y} p={it.p} col={it.col} glow={it.glow} sub={it.sub} rot={it.k === "B" ? drop * 14 : 0} />
      ))}
      {f >= tD - 2 && <Item k="D" x={dX} y={dY} p={dP} col={c.accent} glow={0.7} sub={mv2 < 0.5 ? "NEW" : undefined} />}
      {f >= tEv && drop < 1 && (
        <div style={{ position: "absolute", left: SLOT_X(2) - 10, top: Y + 70 + drop * 260, width: SLOT_W + 20, textAlign: "center", opacity: stampP * (1 - drop * 0.6), transform: `rotate(-8deg) scale(${lerp(1.4, 1, stampP)})` }}>
          <Badge text="EVICTED" col={c.red} solid size={34} />
        </div>
      )}
      <Meter y={1110} n={count} col={count >= 3 ? (f >= tFull ? c.red : c.amber) : c.accent} p={prog(f, 0, 12)} />
      {/* request log */}
      <div style={{ position: "absolute", left: 110, top: 1200, width: 860, display: "flex", gap: 18 }}>
        {f >= tRead && (
          <span style={{ opacity: f >= tD ? 0.45 : prog(f, tRead, 10) }}><Badge text="GET A → HIT" col={c.alt} size={24} /></span>
        )}
        {f >= tD && (
          <span style={{ opacity: prog(f, tD, 10) }}><Badge text={f >= tEv ? "SET D → EVICT B" : "SET D"} col={f >= tEv ? c.red : c.accent} size={24} /></span>
        )}
      </div>
    </>
  );
};

/* -------------------------------------------------------------- 06-07 map + list */
export const Parts: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("map").startFrame;
  const l0 = sceneOf("list").startFrame - s0;
  const tTwo = wf("map", "two") - s0;
  const tHash = wf("map", "hash") - s0;
  const tFinds = wf("map", "finds") - s0;
  const tConst = wf("map", "constant") - s0;
  const tDoubly = wf("list", "doubly") - s0;
  const tOrder = wf("list", "order") - s0;
  const tFront = wf("list", "front") - s0;
  const tBack = wf("list", "back") - s0;
  const tConst2 = wf("list", "constant") - s0;

  const head1 = Math.min(prog(f, 0, 12), 1 - prog(f, l0 - 8, 8));
  const head2 = prog(f, l0, 10);
  const chips = pop(f, tTwo - 2, 180, 12);
  const ghost = prog(f, 2, 10) * 0.3; // map + list are faintly visible from the start, then pop in when named
  const mapPop = pop(f, tHash - 2, 170, 13);
  const mapP = Math.max(ghost, mapPop);
  const nodesP = Math.max(ghost, prog(f, tHash + 4, 12));
  const listOn = prog(f, tDoubly - 2, 14);
  const look = prog(f, tFinds, 16, eInOut);
  const o1 = pop(f, tConst - 2, 200, 11);
  const o2 = pop(f, tConst2 - 2, 200, 11);
  const ord = prog(f, tOrder - 2, 12);
  const fr = f >= tFront - 2 && f < tBack - 2;
  const bk = f >= tBack - 2;

  const NODES = ["D", "A", "C"];
  const NX = (i: number) => 150 + i * 300;
  const NY = 930;
  const keys = ["A", "C", "D"];
  return (
    <>
      <Headline kicker="06 / PART ONE" title="Find it" accent="fast" p={head1} />
      <Headline kicker="07 / PART TWO" title="Keep the" accent="order" p={head2} />
      {/* two chips */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 450, display: "flex", gap: 20, opacity: chips }}>
        <Badge text="1 · HASH MAP" col={c.accent} solid={f < l0} size={26} p={chips} />
        <Badge text="2 · LINKED LIST" col={c.alt} solid={f >= l0} size={26} p={chips} />
      </div>
      {/* hash map */}
      <div style={{ position: "absolute", left: 60, top: 530, width: 420, ...card(look * 0.5), padding: "18px 26px", opacity: mapP, transform: `scale(${lerp(0.97, 1, mapPop)})`, transformOrigin: "left top" }}>
        <Mono size={22} spacing={4}>HASH MAP</Mono>
        {keys.map((k, i) => {
          const on = k === "A" && look > 0;
          return (
            <div key={k} style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginTop: 12, padding: "8px 16px", borderRadius: 12, background: on ? alpha(c.accent, 0.18) : ink(0.04), border: `1.5px solid ${on ? c.accent : "transparent"}` }}>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 38, color: on ? c.accent : c.text }}>"{k}"</span>
              <span style={{ fontFamily: brand.font.mono, fontSize: 30, color: c.muted }}>→ node</span>
            </div>
          );
        })}
      </div>
      {/* lookup query + O(1) */}
      <div style={{ position: "absolute", left: 540, top: 560, width: 480, opacity: prog(f, tFinds - 2, 10) }}>
        <div style={{ ...card(0), padding: "16px 22px", display: "inline-block" }}>
          <span style={{ fontFamily: brand.font.mono, fontSize: 34, color: c.text }}>get(<span style={{ color: c.accent }}>"A"</span>)</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 540, top: 680, opacity: o1, transform: `scale(${lerp(0.6, 1, o1)})`, transformOrigin: "left center" }}>
        <Badge text="O(1) LOOKUP" col={c.accent} solid size={32} />
      </div>
      {/* pointer from map row A to node A */}
      <svg width={1080} height={1920} style={{ position: "absolute", left: 0, top: 0, pointerEvents: "none" }}>
        {look > 0 && f < l0 && (
          <path d={`M 470 ${600 + 18} C 560 ${700}, ${NX(1) + 90} ${820}, ${NX(1) + 90} ${NY - 6}`} fill="none" stroke={c.accent} strokeWidth={5} strokeDasharray={700} strokeDashoffset={700 * (1 - look)} strokeLinecap="round" />
        )}
        {/* double arrows */}
        {[0, 1].map((i) => {
          const p = prog(f, tDoubly + i * 4, 12);
          const xa = NX(i) + 180, xb = NX(i + 1);
          return (
            <g key={i} opacity={p}>
              <line x1={xa + 8} y1={NY + 60} x2={lerp(xa + 8, xb - 12, p)} y2={NY + 60} stroke={c.alt} strokeWidth={4} />
              <polygon points={`${xb - 8},${NY + 60} ${xb - 24},${NY + 50} ${xb - 24},${NY + 70}`} fill={c.alt} />
              <line x1={xb - 8} y1={NY + 110} x2={lerp(xb - 8, xa + 12, p)} y2={NY + 110} stroke={c.alt} strokeWidth={4} />
              <polygon points={`${xa + 8},${NY + 110} ${xa + 24},${NY + 100} ${xa + 24},${NY + 120}`} fill={c.alt} />
            </g>
          );
        })}
      </svg>
      {NODES.map((k, i) => {
        const isFront = i === 0 && fr;
        const isBack = i === 2 && bk;
        const col = isBack ? c.red : isFront ? c.accent : k === "A" && look > 0 && f < l0 ? c.accent : c.text;
        return (
          <div key={k} style={{ position: "absolute", left: NX(i), top: NY, width: 180, height: 170, ...card(isFront || isBack ? 0.9 : 0, isBack ? c.red : c.accent), display: "flex", alignItems: "center", justifyContent: "center", opacity: lerp(0.35, 1, listOn) * nodesP }}>
            <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 84, color: col }}>{k}</span>
          </div>
        );
      })}
      <Mono size={24} color={c.accent} weight={700} spacing={3} style={{ position: "absolute", left: NX(0), top: NY - 46, opacity: ord }}>HEAD · NEWEST</Mono>
      <Mono size={24} color={bk ? c.red : c.muted} weight={700} spacing={3} style={{ position: "absolute", left: NX(2) - 40, top: NY - 46, opacity: ord }}>TAIL · OLDEST</Mono>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1150, display: "flex", justifyContent: "center", gap: 22 }}>
        <Badge text="MOVE TO FRONT" col={c.accent} p={prog(f, tFront - 2, 10)} size={24} />
        <Badge text="DROP FROM BACK" col={c.red} p={prog(f, tBack - 2, 10)} size={24} />
        <Badge text="O(1)" col={c.alt} solid p={o2} size={28} />
      </div>
    </>
  );
};

/* --------------------------------------------------------------------- 08 twist */
export const Twist: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("twist").startFrame;
  const tScan = wf("twist", "scan") - s0;
  const tEvery = wf("twist", "every") - s0;
  const tHot = wf("twist", "hot") - s0;
  const tOut = wf("twist", "out") - s0;
  const s = interpolate(f, [tEvery, tOut + 6], [0, 5], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: eInOut });
  const rows = Array.from({ length: 7 }, (_, i) => ({ k: `r${i + 1}`, base: -1 - i, hot: false }));
  const hot = [
    { k: "D", base: 0, hot: true },
    { k: "A", base: 1, hot: true },
    { k: "C", base: 2, hot: true },
  ];
  const sqlP = pop(f, tScan - 4, 180, 12);
  const n = Math.round(interpolate(f, [tEvery, tOut + 6], [0, 50000], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }));
  const gone = pop(f, tHot, 200, 11);
  return (
    <>
      <Headline kicker="08 / THE TWIST" title="One big" accent="scan" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 450, ...card(sqlP * 0.5, c.amber), padding: "18px 28px", opacity: sqlP, display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <span style={{ fontFamily: brand.font.mono, fontSize: 34, color: c.text }}>SELECT * FROM <span style={{ color: c.amber }}>logs</span>;</span>
        <Mono size={26} color={c.amber} weight={700}>{fmt(n)} rows</Mono>
      </div>
      <Mono size={24} color={c.accent} weight={700} spacing={4} style={{ position: "absolute", left: SLOT_X(0), top: 600 }}>FRONT</Mono>
      <Mono size={24} color={c.muted} weight={700} spacing={4} style={{ position: "absolute", right: 110, top: 600 }}>BACK →</Mono>
      <div style={{ position: "absolute", left: 60, width: 960, top: 640, height: 440, overflow: "hidden" }}>
        {[...rows, ...hot].map((it) => {
          const pos = it.base + s;
          const vis = clamp(pos + 1) * clamp(3 - pos);
          const fall = it.hot ? clamp(pos - 2) : 0;
          return (
            <div key={it.k} style={{ position: "absolute", left: 50 + pos * 300, top: 20 + fall * 160, width: SLOT_W, height: 200, ...card(it.hot ? 0.6 : 0, it.hot ? (fall > 0 ? c.red : c.accent) : c.amber), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", opacity: vis }}>
              <span style={{ fontFamily: it.hot ? brand.font.sans : brand.font.mono, fontWeight: 800, fontSize: it.hot ? 96 : 56, color: it.hot ? (fall > 0 ? c.red : c.accent) : c.amber, lineHeight: 1 }}>{it.k}</span>
              <Mono size={22} color={c.muted} spacing={3} style={{ marginTop: 8 }}>{it.hot ? "HOT" : "SCAN ROW"}</Mono>
            </div>
          );
        })}
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 1130, textAlign: "center", opacity: gone, transform: `scale(${lerp(1.3, 1, gone)})` }}>
        <Badge text="HOT DATA PUSHED OUT" col={c.red} solid size={34} />
      </div>
    </>
  );
};

/* ----------------------------------------------------------------------- 09 fix */
export const Fix: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("fix").startFrame;
  const tInno = wf("fix", "innodb") - s0;
  const tMid = wf("fix", "middle") - s0;
  const tScan = wf("fix", "scan") - s0;
  const tHot = wf("fix", "hot") - s0;
  const bar = prog(f, tInno - 6, 18, eInOut);
  const X0 = 60, X1 = 1020, MID = X0 + (X1 - X0) * (5 / 8);
  const markP = pop(f, tMid - 2, 200, 11);
  const flow = Math.max(0, f - tScan + 6);
  const hotOk = pop(f, tHot, 200, 11);
  return (
    <>
      <Headline kicker="09 / THE FIX" title="Insert in the" accent="middle" p={prog(f, 0, 12)} />
      <Mono size={24} spacing={4} style={{ position: "absolute", left: 60, top: 470, opacity: bar }}>MYSQL · INNODB BUFFER POOL LIST</Mono>
      <div style={{ position: "absolute", left: X0, top: 530, width: (X1 - X0) * bar, height: 150, borderRadius: 22, overflow: "hidden", display: "flex", border: `1.5px solid ${ink(0.14)}` }}>
        <div style={{ width: (MID - X0), background: alpha(c.accent, 0.12), display: "flex", alignItems: "flex-end", padding: "0 0 14px 22px", boxSizing: "border-box" }}>
          <Mono size={24} color={c.accent} weight={700} spacing={3}>NEW · 5/8</Mono>
        </div>
        <div style={{ flex: 1, background: alpha(c.amber, 0.1), display: "flex", alignItems: "flex-end", justifyContent: "flex-end", padding: "0 22px 14px 0", boxSizing: "border-box" }}>
          <Mono size={24} color={c.amber} weight={700} spacing={3}>OLD · 3/8</Mono>
        </div>
      </div>
      {/* hot pages living in the new sublist */}
      {[0, 1, 2].map((i) => (
        <div key={i} style={{ position: "absolute", left: 100 + i * 140, top: 556, width: 100, height: 72, borderRadius: 14, background: alpha(c.accent, 0.3), border: `2px solid ${c.accent}`, display: "flex", alignItems: "center", justifyContent: "center", opacity: bar, transform: `scale(${1 + (hotOk > 0 ? Math.sin((f + i * 5) / 6) * 0.05 : 0)})`, boxShadow: hotOk > 0 ? `0 0 26px ${alpha(c.accent, 0.6)}` : "none" }}>
          <Mono size={22} color={c.accent} weight={700}>HOT</Mono>
        </div>
      ))}
      {/* scan pages entering at the midpoint and flowing to the tail */}
      {Array.from({ length: 6 }, (_, i) => {
        const t = flow - i * 9;
        if (t <= 0) return null;
        const x = MID + 10 + t * 7;
        if (x > X1 - 40) return null;
        return <div key={i} style={{ position: "absolute", left: x, top: 572, width: 60, height: 44, borderRadius: 10, background: alpha(c.amber, 0.35), border: `2px solid ${c.amber}`, opacity: clamp((X1 - 40 - x) / 60) }} />;
      })}
      <div style={{ position: "absolute", left: MID - 3, top: 505, width: 6, height: 200, background: c.text, opacity: markP, borderRadius: 3 }} />
      <div style={{ position: "absolute", left: MID - 150, top: 720, width: 300, textAlign: "center", opacity: markP, transform: `scale(${lerp(0.6, 1, markP)})` }}>
        <Badge text="↑ NEW PAGES IN" col={c.text} size={24} />
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 830, ...card(0), padding: "22px 30px", opacity: prog(f, tMid + 6, 12) }}>
        <Mono size={22} spacing={4}>DEFAULT SETTING</Mono>
        <div style={{ fontFamily: brand.font.mono, fontSize: 38, color: c.text, marginTop: 8 }}>innodb_old_blocks_pct = <span style={{ color: c.amber }}>37</span></div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1050, display: "flex", justifyContent: "center", gap: 22 }}>
        <Badge text="SCAN PAGES AGE OUT" col={c.amber} p={prog(f, tScan, 10)} size={26} />
        <Badge text="HOT PAGES STAY" col={c.accent} solid p={hotOk} size={26} />
      </div>
    </>
  );
};

/* -------------------------------------------------------------------- outro */
export const Real: React.FC = () => {
  const s0 = sceneOf("real").startFrame;
  return (
    <RealCards
      kicker="10 / IN THE WILD"
      tagAt={wf("real", "policy") - s0}
      items={[
        { at: wf("real", "redis") - s0, label: "REDIS", sub: "approximated LRU", tag: "LRU", code: [["maxmemory-policy ", c.muted], ["allkeys-lru", c.accent]] },
        { at: wf("real", "python") - s0, label: "PYTHON", sub: "functools", tag: "LRU", code: [["@functools.", c.muted], ["lru_cache", c.accent], ["(maxsize=", c.muted], ["128", c.amber], [")", c.muted]] },
      ]}
    />
  );
};

export const Recap: React.FC = () => {
  const s0 = sceneOf("recap").startFrame;
  return (
    <RecapRows
      kicker="11 / RECAP"
      title="Four"
      accent="moves"
      rows={[
        { at: wf("recap", "hash") - s0, n: "1", t: "HASH MAP TO FIND", s: "O(1) lookup by key", col: c.accent },
        { at: wf("recap", "linked") - s0, n: "2", t: "LINKED LIST FOR ORDER", s: "newest at the front", col: c.alt },
        { at: wf("recap", "use") - s0, n: "3", t: "USED? MOVE TO FRONT", s: "every read and write", col: c.accent },
        { at: wf("recap", "full") - s0, n: "4", t: "FULL? DROP THE BACK", s: "evict least recently used", col: c.red },
      ]}
    />
  );
};

export const Cta: React.FC = () => {
  const s0 = sceneOf("cta").startFrame;
  return <CtaScene kicker="12 / YOUR TURN" line1="What would you" accent="cache first?" typedText="user sessions" tComment={wf("cta", "comment") - s0} tFollow={wf("cta", "follow") - s0} />;
};
