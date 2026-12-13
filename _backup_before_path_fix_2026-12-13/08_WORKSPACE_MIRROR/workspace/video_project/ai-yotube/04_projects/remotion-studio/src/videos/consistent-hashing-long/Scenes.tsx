import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../brand";
import { clamp, lerp, pop, prog } from "../../lib";
import { card as uiCard, Mono } from "../../ui";
const card = (g = 0, t?: string): React.CSSProperties => ({ ...uiCard(g, t), backdropFilter: undefined });
import { at as atRaw, Dot, len, Pill, Server, Strike } from "./Parts";
import { c, Head } from "./Shell16";

/** safe word anchor: falls back to `fb` frames if the word is missing */
const A = (id: string, w: string, nth = 0, fb = 0) => {
  try { return atRaw(id, w, nth); } catch { return fb; }
};
const SC = ["#4FC3FF", "#C3F53C", "#FFC23D", "#B78CFF", "#FF7AC6"]; // S1..S5
const big = (size: number, col: string): React.CSSProperties => ({ fontFamily: brand.font.sans, fontWeight: 800, fontSize: size, letterSpacing: -size / 30, lineHeight: 1, color: col });
const In: React.FC<{ p: number; x: number; y: number; w?: number; children: React.ReactNode; center?: boolean }> = ({ p, x, y, w, children, center }) => (
  <div style={{ position: "absolute", left: x, top: y, width: w, textAlign: center ? "center" : undefined, opacity: clamp(p * 1.6), transform: `translateY(${(1 - clamp(p)) * 18}px)` }}>{children}</div>
);
const Txt: React.FC<{ s?: number; col?: string; children: React.ReactNode }> = ({ s = 44, col, children }) => (
  <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: s, color: col ?? c.text, letterSpacing: -1, lineHeight: 1.15 }}>{children}</div>
);
const KeyChip: React.FC<{ x: number; y: number; label: string; p?: number; col?: string }> = ({ x, y, label, p = 1, col }) => (
  <div style={{ position: "absolute", left: x, top: y, opacity: clamp(p * 1.5), transform: `scale(${lerp(0.85, 1, clamp(p))})`, ...card(0.3, col ?? c.accent), borderColor: col ?? c.accent, borderWidth: 2.5, padding: "14px 26px" }}>
    <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: c.text }}>{label}</span>
  </div>
);

/* ------------------------------------------------------------------ ring */
const pt = (cx: number, cy: number, r: number, a: number) => [cx + r * Math.sin((a * Math.PI) / 180), cy - r * Math.cos((a * Math.PI) / 180)];
export type RS = { a: number; label: string; col: string; p?: number; dead?: boolean; small?: boolean; hi?: boolean; lr?: number };
export const ownerOf = (k: number, servers: RS[]) => {
  const live = servers.filter((s) => !s.dead && (s.p ?? 1) > 0.5).sort((x, y) => x.a - y.a);
  return live.find((s) => s.a >= k) ?? live[0];
};
const Ring: React.FC<{ cx?: number; cy?: number; r?: number; servers: RS[]; keys?: { a: number; col: string; p?: number; big?: boolean }[]; draw?: number; labels?: boolean; arc?: { from: number; to: number; col: string } }> = ({
  cx = 1300, cy = 540, r = 290, servers, keys = [], draw = 1, labels = true, arc,
}) => {
  const C = 2 * Math.PI * r;
  const arcPath = (a1: number, a2: number) => {
    const [x1, y1] = pt(cx, cy, r, a1);
    const [x2, y2] = pt(cx, cy, r, a2);
    const sweep = ((a2 - a1) % 360 + 360) % 360;
    return `M ${x1} ${y1} A ${r} ${r} 0 ${sweep > 180 ? 1 : 0} 1 ${x2} ${y2}`;
  };
  return (
    <>
      <svg width={1920} height={1080} style={{ position: "absolute", left: 0, top: 0 }}>
        <circle cx={cx} cy={cy} r={r} fill="none" stroke={ink(0.18)} strokeWidth={10} strokeDasharray={`${C * draw} ${C}`} transform={`rotate(-90 ${cx} ${cy})`} strokeLinecap="round" />
        {arc && <path d={arcPath(arc.from, arc.to)} fill="none" stroke={arc.col} strokeWidth={12} strokeLinecap="round" />}
        {labels && draw > 0.95 && (
          <>
            <text x={cx + 14} y={cy - r - 26} fill={c.muted} fontFamily={brand.font.mono} fontWeight={700} fontSize={22}>0</text>
            <text x={cx - 78} y={cy - r - 26} fill={c.muted} fontFamily={brand.font.mono} fontWeight={700} fontSize={22}>MAX</text>
          </>
        )}
        {keys.map((k, i) => {
          const [x, y] = pt(cx, cy, r, k.a);
          const p = k.p ?? 1;
          return <circle key={i} cx={x} cy={y} r={(k.big ? 16 : 9) * clamp(p)} fill={k.col} stroke={c.bg} strokeWidth={3} />;
        })}
        {servers.map((s, i) => {
          const [x, y] = pt(cx, cy, r, s.a);
          const p = clamp(s.p ?? 1);
          const col = s.dead ? c.red : s.col;
          if (s.small) return <rect key={i} x={x - 5} y={y - 14} width={10} height={28} rx={3} fill={col} opacity={p} transform={`rotate(${s.a} ${x} ${y})`} />;
          return (
            <g key={i} opacity={p}>
              <circle cx={x} cy={y} r={30 * lerp(0.6, 1, p) + (s.hi ? 6 : 0)} fill={alpha(col, 0.25)} stroke={col} strokeWidth={5} />
              {s.dead && <text x={x} y={y + 13} textAnchor="middle" fill={c.red} fontFamily={brand.font.sans} fontWeight={800} fontSize={38}>✕</text>}
            </g>
          );
        })}
      </svg>
      {servers.filter((s) => !s.small).map((s, i) => {
        const [x, y] = pt(cx, cy, r + (s.lr ?? 78), s.a);
        return (
          <div key={i} style={{ position: "absolute", left: x - 50, top: y - 24, width: 100, textAlign: "center", opacity: clamp(s.p ?? 1) }}>
            <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: s.dead ? c.red : s.col }}>{s.label}</span>
          </div>
        );
      })}
    </>
  );
};
const S4: RS[] = [
  { a: 40, label: "S1", col: SC[0] }, { a: 130, label: "S2", col: SC[1] }, { a: 200, label: "S3", col: SC[2] }, { a: 300, label: "S4", col: SC[3] },
];
const KEYS = Array.from({ length: 30 }, (_, i) => ((i * 137.508 + 17) % 360));
const keyCol = (k: number, servers: RS[]) => ownerOf(k, servers)?.col ?? c.muted;

/* ------------------------------------------------------------------ small boxes row */
const Row: React.FC<{ n: number; y: number; hi?: number; f: number; pNew?: number; labels?: string[]; dim?: number; w?: number; x0?: number }> = ({ n, y, hi = -1, pNew = 1, labels, dim = -1, w = 250, x0 }) => {
  const gap = 40;
  const total = n * w + (n - 1) * gap;
  const left = x0 ?? 960 - total / 2;
  return (
    <>
      {Array.from({ length: n }, (_, i) => (
        <Server key={i} x={left + i * (w + gap)} y={y} w={w} h={130} name={labels ? labels[i] : `S${i + 1}`} on={i === hi} health={i === dim ? "slow" : "up"} p={i === n - 1 && n === 5 ? pNew : 1} sub={i === hi ? "THIS ONE" : "CACHE"} />
      ))}
    </>
  );
};

/* ================================================================== scenes */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const id = "hook";
  const t5 = A(id, "fifth", 0, 60), t80 = A(id, "80", 0, 140), tW = A(id, "wrong", 0, 170), t20 = A(id, "20", 0, 380), tC = A(id, "consistent", 0, 420);
  const p5 = pop(f, t5 - 4);
  const moved = f >= t80 - 4;
  return (
    <>
      <Head kicker="SYSTEM DESIGN / CONSISTENT HASHING" title="Add one server." accent="Lose 80%?" />
      <Row n={5} y={300} f={f} pNew={f < t5 - 4 ? 0 : p5} />
      {f < t5 - 4 && (
        <div style={{ position: "absolute", left: 1415, top: 300, width: 250, height: 130, borderRadius: 26, border: `3px dashed ${ink(0.3)}`, display: "flex", alignItems: "center", justifyContent: "center" }}>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 44, color: c.muted }}>+ S5 ?</span>
        </div>
      )}
      <div style={{ position: "absolute", left: 0, right: 0, top: 480, textAlign: "center", opacity: 1 - prog(f, t80 - 10, 6) }}>
        <Mono size={30} color={c.muted} weight={700} spacing={4}>TRAFFIC GROWS · ADD ONE MORE CACHE SERVER</Mono>
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 560, display: "flex", justifyContent: "center", gap: 80 }}>
        <div style={{ textAlign: "center", opacity: Math.max(0.45, prog(f, t80 - 6, 10)) }}>
          <div style={big(170, f < t80 - 6 ? c.muted : c.red)}>{f < t80 - 6 ? "?%" : `${Math.round(80 * prog(f, t80 - 6, 24))}%`}</div>
          <Mono size={26} color={f < t80 - 6 ? c.muted : c.red} weight={700} spacing={4}>{f < t80 - 6 ? "OF YOUR CACHED DATA MOVES" : f >= tW - 4 ? "OF KEYS IN THE WRONG PLACE" : "OF KEYS MOVE"}</Mono>
        </div>
        <div style={{ textAlign: "center", opacity: prog(f, t20 - 6, 10) }}>
          <div style={big(170, c.alt)}>20%</div>
          <Mono size={26} color={c.alt} weight={700} spacing={4}>WITH THE CLEVER TRICK</Mono>
        </div>
      </div>
      <In p={prog(f, tC - 6, 12)} x={0} y={780} w={1920} center>
        <Pill text="CONSISTENT HASHING" solid size={34} />
      </In>
    </>
  );
};

export const Cache: React.FC = () => {
  const f = useCurrentFrame();
  const id = "cache";
  const tDb = A(id, "database", 0, 60), tHit = A(id, "hit", 0, 200), tMiss = A(id, "miss", 0, 300);
  const box = (x: number, label: string, sub: string, col: string, p: number) => (
    <div style={{ position: "absolute", left: x, top: 400, width: 380, height: 220, ...card(0.3, col), borderColor: col, borderWidth: 2.5, display: "flex", flexDirection: "column", justifyContent: "center", alignItems: "center", gap: 10, opacity: clamp(p * 1.5) }}>
      <Txt s={52}>{label}</Txt>
      <Mono size={22} color={col} weight={700} spacing={3}>{sub}</Mono>
    </div>
  );
  return (
    <>
      <Head kicker="01 / QUICK REMINDER" title="What is a" accent="cache?" p={prog(f, 0, 10)} />
      {box(140, "Your app", "ASKS FOR DATA", c.text, 1)}
      {box(770, "Cache", "FAST · IN MEMORY", c.accent, prog(f, 0, 10))}
      {box(1400, "Database", "SLOW · ON DISK", c.amber, prog(f, tDb - 6, 10))}
      <svg width={1920} height={1080} style={{ position: "absolute", left: 0, top: 0 }}>
        <line x1={520} y1={510} x2={770} y2={510} stroke={ink(0.25)} strokeWidth={4} />
        <line x1={1150} y1={510} x2={1400} y2={510} stroke={ink(0.25)} strokeWidth={4} strokeDasharray="10 10" opacity={prog(f, tDb - 6, 10)} />
      </svg>
      <Dot f={f} from={tHit - 14} dur={12} x1={520} y1={510} x2={770} y2={510} col={c.alt} size={26} />
      <Dot f={f} from={tMiss - 14} dur={20} x1={520} y1={510} x2={1400} y2={510} col={c.red} size={26} />
      <In p={prog(f, tHit - 4, 10)} x={770} y={660} w={380} center><Pill text="HIT · FAST" col={c.alt} solid size={30} /></In>
      <In p={prog(f, tMiss - 4, 10)} x={1400} y={660} w={380} center><Pill text="MISS · SLOW" col={c.red} solid size={30} /></In>
    </>
  );
};

export const Many: React.FC = () => {
  const f = useCurrentFrame();
  const id = "many";
  const tSev = A(id, "several", 0, 50), tKey = A(id, "user", 0, 200), tWh = A(id, "which", 0, 260);
  return (
    <>
      <Head kicker="02 / MORE THAN ONE" title="Split the data" accent="across servers" p={prog(f, 0, 10)} />
      <Row n={f >= tSev - 6 ? 4 : 1} y={560} f={f} />
      <KeyChip x={790} y={330} label="user:42" p={prog(f, tKey - 6, 10)} />
      <In p={prog(f, tWh - 4, 10)} x={1180} y={334} w={600}><Pill text="WHICH SERVER?" col={c.amber} solid size={34} /></In>
    </>
  );
};

export const Hash: React.FC = () => {
  const f = useCurrentFrame();
  const id = "hash";
  const tNum = A(id, "number", 0, 60), tSame = A(id, "same", 0, 120), tRand = A(id, "random", 0, 200);
  const rows = [
    { k: "user:42", v: "27", t: 0 }, { k: "user:42", v: "27", t: tSame - 6 }, { k: "user:43", v: "9,018", t: tRand - 8 }, { k: "cart:7", v: "431", t: tRand },
  ];
  return (
    <>
      <Head kicker="03 / STEP ONE" title="Hash the key" accent="into a number" p={prog(f, 0, 10)} />
      {rows.map((r, i) => {
        const p = i === 0 ? 1 : prog(f, r.t, 10);
        return (
          <div key={i} style={{ position: "absolute", left: 300, top: 290 + i * 128, display: "flex", alignItems: "center", gap: 36, opacity: clamp(p * 1.5) }}>
            <div style={{ width: 300, ...card(0), padding: "16px 24px", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 38, color: c.text }}>{r.k}</div>
            <span style={{ fontSize: 44, color: c.muted }}>→</span>
            <div style={{ ...card(0.3), borderColor: c.accent, padding: "16px 24px", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 38, color: c.accent }}>hash()</div>
            <span style={{ fontSize: 44, color: c.muted }}>→</span>
            <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 52, color: i === 1 ? c.alt : c.text, opacity: i === 0 ? prog(f, tNum - 6, 10) : 1 }}>{r.v}</div>
            {i === 1 && <Pill text="SAME KEY, SAME NUMBER" col={c.alt} size={24} />}
          </div>
        );
      })}
      <In p={prog(f, 4, 10)} x={1500} y={300} w={360}><Mono size={20} color={c.muted} weight={700} spacing={3}>SMALL EXAMPLE NUMBERS</Mono></In>
    </>
  );
};

const Equation: React.FC<{ f: number; n: number; r: number; t0: number; col: string }> = ({ f, n, r, t0, col }) => (
  <div style={{ position: "absolute", left: 0, right: 0, top: 290, display: "flex", justifyContent: "center", alignItems: "baseline", gap: 30 }}>
    <span style={big(120, c.text)}>27</span>
    <span style={big(80, c.muted)}>mod</span>
    <span style={big(120, c.text)}>{n}</span>
    <span style={big(80, c.muted)}>=</span>
    <span style={{ ...big(140, col), opacity: prog(f, t0 - 4, 8), display: "inline-block", transform: `scale(${lerp(0.7, 1, clamp(pop(f, t0 - 4)))})` }}>{r}</span>
  </div>
);
const Servers0: React.FC<{ n: number; hi: number; f: number; tHi: number; data?: number; pNew?: number }> = ({ n, hi, f, tHi, data = -1, pNew = 1 }) => {
  const w = 250, gap = 36, total = n * w + (n - 1) * gap, left = 960 - total / 2;
  return (
    <>
      {Array.from({ length: n }, (_, i) => (
        <Server key={i} x={left + i * (w + gap)} y={560} w={w} h={150} name={`server ${i}`} on={i === hi && f >= tHi - 4} p={i === 4 ? pNew : 1}
          health={i === data ? "slow" : "up"} sub={i === data ? "DATA IS HERE" : i === hi && f >= tHi - 4 ? "APP LOOKS HERE" : "CACHE"} />
      ))}
    </>
  );
};

export const Mod: React.FC = () => {
  const f = useCurrentFrame();
  const id = "mod";
  const tRem = A(id, "remainder", 0, 60), t3 = A(id, "3", 0, 250), tS = A(id, "server", 0, 280);
  return (
    <>
      <Head kicker="04 / STEP TWO" title="Take the" accent="remainder" p={prog(f, 0, 10)} />
      <Equation f={f} n={4} r={3} t0={t3} col={c.accent} />
      <In p={prog(f, tRem - 4, 10)} x={0} y={460} w={1920} center><Mono size={28} color={c.muted} weight={700} spacing={3}>27 ÷ 4 = 6, REMAINDER 3</Mono></In>
      <Servers0 n={4} hi={3} f={f} tHi={tS} />
    </>
  );
};

export const Add: React.FC = () => {
  const f = useCurrentFrame();
  const id = "add";
  const t5 = A(id, "fifth", 0, 30), t2 = A(id, "2", 0, 150), tDiff = A(id, "different", 0, 190), tMiss = A(id, "miss", 0, 300);
  return (
    <>
      <Head kicker="05 / ADD A SERVER" title="Same key." accent="New answer." p={prog(f, 0, 10)} />
      <Equation f={f} n={5} r={2} t0={t2} col={c.red} />
      <Servers0 n={5} hi={2} f={f} tHi={tDiff} data={3} pNew={pop(f, t5 - 4)} />
      <In p={prog(f, tMiss - 4, 10)} x={0} y={760} w={1920} center><Pill text="CACHE MISS" col={c.red} solid size={34} /></In>
    </>
  );
};

export const Eighty: React.FC = () => {
  const f = useCurrentFrame();
  const id = "eighty";
  const tBoth = A(id, "both", 0, 80), tOne = A(id, "one", 0, 140), tMil = A(id, "million", 0, 260), t80 = A(id, "8003", 0, 300);
  return (
    <>
      <Head kicker="06 / HOW MANY MOVE?" title="Most of" accent="them" p={prog(f, 0, 10)} />
      <div style={{ position: "absolute", left: 120, top: 290, width: 900, display: "flex", flexWrap: "wrap", gap: 14 }}>
        {Array.from({ length: 20 }, (_, k) => {
          const stay = k % 4 === k % 5;
          const p = prog(f, 2 + k * 2, 8);
          const show = f >= tBoth - 4;
          const col = show ? (stay ? c.alt : c.red) : c.accent;
          return (
            <div key={k} style={{ width: 160, height: 92, borderRadius: 14, border: `2.5px solid ${col}`, background: alpha(col, 0.14), opacity: clamp(p * 1.5), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center" }}>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 26, color: c.text }}>hash {k}</span>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 20, color: col, opacity: show ? 1 : 0 }}>{k % 4} → {k % 5}</span>
            </div>
          );
        })}
      </div>
      <In p={prog(f, tOne - 4, 10)} x={1100} y={300} w={720}>
        <div style={{ display: "flex", gap: 20 }}>
          <Pill text="4 STAY" col={c.alt} solid size={30} /><Pill text="16 MOVE" col={c.red} solid size={30} />
        </div>
        <div style={{ marginTop: 18 }}><Mono size={24} color={c.muted} weight={700} spacing={2}>mod 4 vs mod 5: only 1 key in 5 stays</Mono></div>
      </In>
      <In p={prog(f, tMil - 4, 10)} x={1100} y={480} w={720}>
        <div style={{ ...card(0.3, c.red), borderColor: c.red, padding: "26px 34px" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={3}>MY TEST · 1,000,000 KEYS · 4 → 5 SERVERS</Mono>
          <div style={{ ...big(130, c.red), marginTop: 12, opacity: prog(f, t80 - 6, 8) }}>80.03%</div>
          <Mono size={26} color={c.text} weight={700} spacing={3}>MOVED</Mono>
        </div>
      </In>
    </>
  );
};

const Bars: React.FC<{ f: number; rows: { label: string; v: number; t: number; col: string; txt?: string }[]; x?: number; y?: number; w?: number; max?: number; h?: number }> = ({ f, rows, x = 240, y = 300, w = 1100, max = 100, h = 96 }) => (
  <>
    {rows.map((r, i) => {
      const p = prog(f, r.t, 16);
      return (
        <div key={i} style={{ position: "absolute", left: x, top: y + i * (h + 26), display: "flex", alignItems: "center", gap: 30, opacity: clamp(prog(f, r.t - 4, 6) * 1.5) }}>
          <div style={{ width: 300, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, color: c.text }}>{r.label}</div>
          <div style={{ width: w, height: h * 0.62, borderRadius: 14, background: ink(0.07), overflow: "hidden" }}>
            <div style={{ width: `${(r.v / max) * 100 * p}%`, height: "100%", background: r.col, borderRadius: 14 }} />
          </div>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 52, color: r.col, width: 200 }}>{r.txt ?? `${Math.round(r.v * p)}%`}</div>
        </div>
      );
    })}
  </>
);

export const Worse: React.FC = () => {
  const f = useCurrentFrame();
  const id = "worse";
  return (
    <>
      <Head kicker="07 / IT GETS WORSE" title="Bigger system," accent="bigger damage" p={prog(f, 0, 10)} />
      <In p={1} x={240} y={258} w={1400}><Mono size={22} color={c.muted} weight={700} spacing={3}>SHARE OF KEYS THAT MOVE WITH MOD N · MY TEST, 1,000,000 KEYS</Mono></In>
      <Bars f={f} y={330} rows={[
        { label: "4 → 5", v: 80, t: 0, col: c.amber },
        { label: "10 → 11", v: 91, t: A(id, "11", 0, 80) - 6, col: c.red },
        { label: "100 → 101", v: 99, t: A(id, "99", 0, 180) - 6, col: c.red },
      ]} />
    </>
  );
};

export const Stampede: React.FC = () => {
  const f = useCurrentFrame();
  const id = "stampede";
  const tEight = A(id, "eight", 0, 150), tX = A(id, "times", 0, 200), tDown = A(id, "down", 0, 330);
  const gauge = (x: number, title: string, n: number, col: string, p: number) => (
    <div style={{ position: "absolute", left: x, top: 290, width: 700, ...card(0.2, col), borderColor: col, padding: "26px 34px", opacity: clamp(p * 1.5) }}>
      <Mono size={24} color={col} weight={700} spacing={3}>{title}</Mono>
      <div style={{ display: "flex", gap: 12, marginTop: 22 }}>
        {Array.from({ length: 10 }, (_, k) => (
          <div key={k} style={{ width: 54, height: 120, borderRadius: 12, background: k < n ? col : ink(0.08) }} />
        ))}
      </div>
      <div style={{ marginTop: 18 }}><Txt s={40}>{n} in 10 requests hit the database</Txt></div>
    </div>
  );
  return (
    <>
      <Head kicker="08 / WHY IT HURTS" title="The database" accent="gets flooded" p={prog(f, 0, 10)} />
      {gauge(160, "BEFORE · 90% CACHE HITS", 1, c.alt, 1)}
      {gauge(1060, "AFTER ADDING 1 SERVER", 8, c.red, prog(f, tEight - 6, 10))}
      <In p={prog(f, tX - 4, 10)} x={0} y={690} w={1920} center><Pill text="~8x DATABASE LOAD" col={c.red} solid size={36} /></In>
      <Strike x={1040} y={470} w={740} rot={-4} label="SITE DOWN" p={prog(f, tDown - 6, 12)} />
    </>
  );
};

export const Idea: React.FC = () => {
  const f = useCurrentFrame();
  const id = "idea";
  const tC = A(id, "consistent", 0, 60), tStop = A(id, "stop", 0, 150), tCirc = A(id, "circle", 0, 220);
  return (
    <>
      <Head kicker="09 / THE CLEVER TRICK" title="1997," accent="MIT" p={prog(f, 0, 10)} />
      <In p={1} x={140} y={300} w={760}>
        <div style={{ ...card(0.2), padding: "24px 32px" }}>
          <Mono size={22} color={c.muted} weight={700} spacing={3}>KARGER ET AL. · ACM STOC 1997</Mono>
          <div style={{ marginTop: 10, ...big(64, c.accent), opacity: prog(f, tC - 6, 10) }}>Consistent hashing</div>
        </div>
      </In>
      <In p={prog(f, tStop - 4, 10)} x={140} y={530} w={760}>
        <div style={{ display: "flex", alignItems: "center", gap: 20 }}>
          <span style={{ ...big(56, c.muted), textDecoration: "line-through", textDecorationColor: c.red }}>hash mod N</span>
        </div>
        <div style={{ marginTop: 20 }}><Txt s={48}>Put everything on a <span style={{ color: c.accent }}>circle</span></Txt></div>
      </In>
      <Ring cx={1380} cy={560} r={260} servers={[]} draw={prog(f, tCirc - 10, 24)} labels={false} />
    </>
  );
};

export const RingScene: React.FC = () => {
  const f = useCurrentFrame();
  const id = "ring";
  const tZero = A(id, "zero", 0, 120), tName = A(id, "name", 0, 200), tFour = A(id, "four", 0, 300);
  const servers = S4.map((s, i) => ({ ...s, p: pop(f, tName + i * 6) }));
  return (
    <>
      <Head kicker="10 / THE HASH RING" title="Bend the numbers" accent="into a ring" p={prog(f, 0, 10)} />
      <Ring servers={servers} draw={prog(f, 0, 30)} />
      <In p={prog(f, tZero - 4, 10)} x={140} y={320} w={700}>
        <Txt s={44}>0 → MAX goes around,</Txt>
        <Txt s={44} col={c.accent}>then wraps back to 0</Txt>
      </In>
      <In p={prog(f, tName - 4, 10)} x={140} y={500} w={700}>
        <div style={{ ...card(0), padding: "18px 26px", fontFamily: brand.font.mono, fontSize: 32, color: c.text, fontWeight: 700 }}>
          spot = hash(<span style={{ color: c.accent }}>"S1"</span>)
        </div>
      </In>
      <In p={prog(f, tFour - 4, 10)} x={140} y={640} w={700}><Pill text="4 SERVERS = 4 POINTS" size={28} /></In>
    </>
  );
};

export const Clockwise: React.FC = () => {
  const f = useCurrentFrame();
  const id = "clockwise";
  const tKey = A(id, "key", 0, 30), tCw = A(id, "clockwise", 0, 120), tFirst = A(id, "first", 0, 160);
  const ka = 75;
  const walk = prog(f, tCw - 4, 30);
  const reach = f >= tFirst + 4;
  const servers = S4.map((s) => ({ ...s, hi: reach && s.label === "S2" }));
  return (
    <>
      <Head kicker="11 / THE ONE RULE" title="Walk" accent="clockwise" p={prog(f, 0, 10)} />
      <Ring servers={servers} keys={[{ a: ka, col: c.text, big: true, p: prog(f, tKey - 4, 8) }]} arc={walk > 0 ? { from: ka, to: ka + (130 - ka) * walk, col: c.alt } : undefined} />
      <KeyChip x={140} y={320} label="user:42" p={prog(f, tKey - 4, 10)} />
      <In p={prog(f, tFirst - 4, 10)} x={140} y={470} w={760}>
        <Txt s={48}>First server you meet</Txt>
        <Txt s={48} col={c.alt}>owns the key → S2</Txt>
      </In>
      <In p={prog(f, A(id, "division", 0, 300) - 4, 10)} x={140} y={660} w={760}><Pill text="NO MOD N ANYWHERE" col={c.alt} size={28} /></In>
    </>
  );
};

export const AddRing: React.FC = () => {
  const f = useCurrentFrame();
  const id = "addring";
  const t5 = A(id, "fifth", 0, 20), tOnly = A(id, "only", 0, 120), tFair = A(id, "fair", 0, 300);
  const p5 = pop(f, t5 - 4);
  const S5: RS[] = [...S4, { a: 250, label: "S5", col: SC[4], p: p5 }];
  const moved = f >= tOnly - 4;
  const servers = moved ? S5 : S5.map((s) => (s.label === "S5" ? { ...s, p: Math.min(0.49, s.p ?? 1) } : s));
  const keys = KEYS.map((a) => ({ a, col: keyCol(a, moved ? S5 : S4) }));
  return (
    <>
      <Head kicker="12 / ADD SERVER 5" title="Only one slice" accent="moves" p={prog(f, 0, 10)} />
      <Ring servers={servers} keys={keys} arc={moved ? { from: 200, to: 250, col: SC[4] } : undefined} />
      <In p={prog(f, tOnly - 4, 10)} x={140} y={320} w={720}>
        <Txt s={44}>Keys between S3 and S5:</Txt>
        <Txt s={44} col={SC[4]}>now owned by S5</Txt>
      </In>
      <In p={prog(f, A(id, "exactly", 0, 200) - 4, 10)} x={140} y={480} w={720}><Txt s={44} col={c.muted}>Everything else stays put</Txt></In>
      <In p={prog(f, tFair - 6, 10)} x={140} y={600} w={720}>
        <div style={{ display: "flex", gap: 18 }}><Pill text="~1 IN 5 MOVES" col={c.alt} solid size={30} /><Pill text="VS 4 IN 5" col={c.red} size={30} /></div>
      </In>
    </>
  );
};

export const Remove: React.FC = () => {
  const f = useCurrentFrame();
  const id = "remove";
  const tDie = A(id, "dies", 0, 60), tNext = A(id, "next", 0, 140);
  const dead = f >= tDie - 2;
  const servers = S4.map((s) => (s.label === "S2" ? { ...s, dead } : s));
  const after = f >= tNext - 4;
  const keys = KEYS.map((a) => ({ a, col: keyCol(a, after ? servers : S4) }));
  return (
    <>
      <Head kicker="13 / A SERVER DIES" title="Only its keys" accent="move" p={prog(f, 0, 10)} />
      <Ring servers={servers} keys={keys} arc={after ? { from: 40, to: 130, col: SC[2] } : undefined} />
      <In p={prog(f, tDie - 4, 10)} x={140} y={340} w={720}><Pill text="S2 DOWN" col={c.red} solid size={32} /></In>
      <In p={prog(f, tNext - 4, 10)} x={140} y={440} w={720}>
        <Txt s={44}>S2's keys go to the</Txt>
        <Txt s={44} col={SC[2]}>next server clockwise: S3</Txt>
      </In>
      <In p={prog(f, A(id, "hits", 0, 250) - 6, 10)} x={140} y={620} w={720}><Pill text="MOST CACHE HITS SURVIVE" col={c.alt} size={28} /></In>
    </>
  );
};

const UNEVEN: RS[] = [
  { a: 20, label: "S1", col: SC[0] }, { a: 210, label: "S2", col: SC[1] }, { a: 250, label: "S3", col: SC[2] }, { a: 265, label: "S4", col: SC[3], lr: 150 }, { a: 279, label: "S5", col: SC[4] },
];
export const Uneven: React.FC = () => {
  const f = useCurrentFrame();
  const id = "uneven";
  const t53 = A(id, "53", 0, 150), t4 = A(id, "4", 0, 200);
  const shares = [28.0, 52.7, 11.0, 4.3, 3.9];
  return (
    <>
      <Head kicker="14 / THE CATCH" title="Random gaps," accent="uneven load" p={prog(f, 0, 10)} />
      <Ring cx={1460} cy={560} r={250} servers={UNEVEN} />
      <In p={1} x={140} y={262} w={900}><Mono size={22} color={c.muted} weight={700} spacing={3}>MY TEST · 5 SERVERS · 1 POINT EACH · SHARE OF KEYS</Mono></In>
      <Bars f={f} x={140} y={310} w={520} max={60} h={84} rows={shares.map((v, i) => ({ label: `S${i + 1}`, v, t: i === 1 ? t53 - 8 : i >= 3 ? t4 - 8 : 4 + i * 4, col: i === 1 ? c.red : i >= 3 ? c.amber : SC[i], txt: `${v.toFixed(1)}%` }))} />
    </>
  );
};

export const VNodes: React.FC = () => {
  const f = useCurrentFrame();
  const id = "vnodes";
  const tMany = A(id, "many", 0, 60), t200 = A(id, "200", 0, 200), t20 = A(id, "20", 0, 320);
  const pts: RS[] = [];
  const nv = 14;
  for (let s = 0; s < 5; s++) for (let i = 0; i < nv; i++) pts.push({ a: ((s * 71.3 + i * 137.508 * 1.618 + s * i * 3.1) % 360), label: "", col: SC[s], small: true, p: prog(f, tMany - 6 + (s * nv + i) * 0.6, 6) });
  const shares = [20.8, 20.0, 18.7, 20.7, 19.8];
  return (
    <>
      <Head kicker="15 / THE FIX" title="Virtual" accent="nodes" p={prog(f, 0, 10)} />
      <Ring cx={1460} cy={560} r={250} servers={pts} />
      <In p={prog(f, A(id, "names", 0, 120) - 4, 10)} x={140} y={262} w={900}>
        <div style={{ display: "flex", gap: 14 }}>{["S1-1", "S1-2", "S1-3", "…", "S1-200"].map((n) => <Pill key={n} text={n} col={SC[0]} size={24} />)}</div>
      </In>
      <In p={prog(f, t200 - 6, 10)} x={140} y={350} w={900}><Mono size={22} color={c.muted} weight={700} spacing={3}>MY TEST · 200 POINTS PER SERVER · SHARE OF KEYS</Mono></In>
      {f >= t200 - 6 && <Bars f={f} x={140} y={400} w={520} max={60} h={72} rows={shares.map((v, i) => ({ label: `S${i + 1}`, v, t: t200 - 4 + i * 3, col: SC[i], txt: `${v.toFixed(1)}%` }))} />}
      <In p={prog(f, t20 - 6, 10)} x={1260} y={850 - 80} w={420} center><Pill text="ALL CLOSE TO 20%" col={c.alt} solid size={28} /></In>
    </>
  );
};

export const Bonus: React.FC = () => {
  const f = useCurrentFrame();
  const id = "bonus";
  const tBig = A(id, "bigger", 0, 40), tDie = A(id, "dies", 0, 160);
  const cardS = (x: number, p: number, title: string, body: React.ReactNode, col: string) => (
    <div style={{ position: "absolute", left: x, top: 300, width: 760, height: 430, ...card(0.25, col), borderColor: col, padding: "30px 36px", boxSizing: "border-box", opacity: clamp(p * 1.5), transform: `translateY(${(1 - clamp(p)) * 18}px)` }}>
      <Mono size={24} color={col} weight={700} spacing={3}>{title}</Mono>
      <div style={{ marginTop: 20 }}>{body}</div>
    </div>
  );
  return (
    <>
      <Head kicker="16 / TWO MORE WINS" title="Virtual nodes" accent="also help" p={prog(f, 0, 10)} />
      {cardS(160, Math.max(0.6, prog(f, tBig - 6, 10)), "WIN 1 · BIG MACHINES", (
        <>
          <Txt s={44}>Bigger machine, more points</Txt>
          <div style={{ display: "flex", gap: 12, marginTop: 30, alignItems: "flex-end" }}>
            {[200, 200, 400].map((n, i) => (
              <div key={i} style={{ textAlign: "center" }}>
                <div style={{ width: 150, height: n / 2.2, borderRadius: 12, background: alpha(SC[i], 0.5), border: `2px solid ${SC[i]}` }} />
                <Mono size={22} color={c.text} weight={700}>{n} pts</Mono>
              </div>
            ))}
          </div>
        </>
      ), c.accent)}
      {cardS(1000, prog(f, tDie - 6, 10), "WIN 2 · A SERVER DIES", (
        <>
          <Txt s={44}>Its keys spread to many servers</Txt>
          <svg width={680} height={200} style={{ marginTop: 20 }}>
            <circle cx={90} cy={100} r={44} fill={alpha(c.red, 0.2)} stroke={c.red} strokeWidth={5} />
            {[0, 1, 2, 3].map((i) => {
              const p = prog(f, tDie + 6 + i * 4, 12);
              return (
                <g key={i}>
                  <line x1={140} y1={100} x2={lerp(140, 520, p)} y2={lerp(100, 25 + i * 50, p)} stroke={SC[i]} strokeWidth={5} />
                  <circle cx={560} cy={25 + i * 50} r={20} fill={alpha(SC[i], 0.3)} stroke={SC[i]} strokeWidth={4} opacity={p} />
                </g>
              );
            })}
          </svg>
        </>
      ), c.alt)}
    </>
  );
};

export const Replicas: React.FC = () => {
  const f = useCurrentFrame();
  const id = "replicas";
  const tNext = A(id, "next", 0, 90), tDyn = A(id, "dynamo", 0, 180), tAlr = A(id, "already", 0, 280);
  const ka = 75;
  const servers = S4.map((s) => ({ ...s, hi: s.label === "S2" || (f >= tNext && (s.label === "S3" || s.label === "S4")) }));
  return (
    <>
      <Head kicker="17 / COPIES" title="Owner +" accent="next two" p={prog(f, 0, 10)} />
      <Ring servers={servers} keys={[{ a: ka, col: c.text, big: true }]} arc={f >= tNext - 4 ? { from: ka, to: ka + (300 - ka) * prog(f, tNext - 4, 30), col: c.alt } : { from: ka, to: 130, col: c.alt }} />
      <In p={1} x={140} y={310} w={760}>
        <div style={{ display: "flex", flexDirection: "column", gap: 16 }}>
          <Pill text="OWNER: S2" col={SC[1]} solid size={30} style={{ alignSelf: "flex-start" }} />
          <Pill text="COPY 1: S3" col={SC[2]} size={30} p={prog(f, tNext - 4, 10)} style={{ alignSelf: "flex-start" }} />
          <Pill text="COPY 2: S4" col={SC[3]} size={30} p={prog(f, tNext + 4, 10)} style={{ alignSelf: "flex-start" }} />
        </div>
      </In>
      <In p={prog(f, tDyn - 4, 10)} x={140} y={580} w={760}><Mono size={24} color={c.muted} weight={700} spacing={2}>AMAZON DYNAMO: N HOSTS = OWNER + N-1 CLOCKWISE SUCCESSORS</Mono></In>
      <In p={prog(f, tAlr - 4, 10)} x={140} y={660} w={760}><Pill text="A CRASH LOSES NOTHING" col={c.alt} size={28} /></In>
    </>
  );
};

export const Lookup: React.FC = () => {
  const f = useCurrentFrame();
  const id = "lookup";
  const tSorted = A(id, "sorted", 0, 60), tBin = A(id, "binary", 0, 120), tTen = A(id, "10", 0, 250);
  const N = 32;
  const target = 21;
  // halving steps
  let lo = 0, hi = N - 1;
  const steps: [number, number][] = [[lo, hi]];
  while (lo < hi) { const m = Math.floor((lo + hi) / 2); if (m < target) lo = m + 1; else hi = m; steps.push([lo, hi]); }
  const st = Math.min(steps.length - 1, Math.max(0, Math.floor((f - tBin) / 12)));
  const [L, R] = f >= tBin ? steps[st] : [0, N - 1];
  return (
    <>
      <Head kicker="18 / IS IT FAST?" title="Binary search" accent="the ring" p={prog(f, 0, 10)} />
      <In p={prog(f, tSorted - 6, 10)} x={140} y={262} w={1600}><Mono size={22} color={c.muted} weight={700} spacing={3}>RING POINTS, KEPT IN A SORTED LIST</Mono></In>
      <div style={{ position: "absolute", left: 140, top: 320, display: "flex", gap: 8 }}>
        {Array.from({ length: N }, (_, i) => {
          const inR = i >= L && i <= R;
          return <div key={i} style={{ width: 44, height: 110, borderRadius: 8, background: i === target && L === R ? c.alt : inR ? alpha(c.accent, 0.5) : ink(0.06), border: `2px solid ${inR ? c.accent : ink(0.1)}`, opacity: prog(f, i * 0.6, 6) }} />;
        })}
      </div>
      <In p={prog(f, tBin - 4, 10)} x={140} y={470} w={900}><Txt s={44}>Each step cuts the list <span style={{ color: c.accent }}>in half</span></Txt></In>
      <In p={prog(f, tTen - 8, 10)} x={140} y={580} w={1600}>
        <div style={{ display: "flex", gap: 30, alignItems: "baseline" }}>
          <span style={big(110, c.text)}>1,000</span><Mono size={30} color={c.muted} weight={700}>points →</Mono>
          <span style={big(110, c.alt)}>~10</span><Mono size={30} color={c.muted} weight={700}>steps</Mono>
        </div>
      </In>
    </>
  );
};

export const Real: React.FC = () => {
  const f = useCurrentFrame();
  const id = "real";
  const tCas = A(id, "cassandra", 0, 120), t16 = A(id, "16", 0, 200), tLib = A(id, "libraries", 0, 300);
  return (
    <>
      <Head kicker="19 / USED IN REAL LIFE" title="Not just" accent="theory" p={prog(f, 0, 10)} />
      <In p={1} x={160} y={300} w={760}>
        <div style={{ ...card(0.25), padding: "30px 36px", height: 300, boxSizing: "border-box" }}>
          <Mono size={24} color={c.accent} weight={700} spacing={3}>AMAZON DYNAMO · SOSP 2007</Mono>
          <div style={{ marginTop: 20 }}><Txt s={46}>Consistent hashing + virtual nodes</Txt></div>
        </div>
      </In>
      <In p={prog(f, tCas - 6, 10)} x={1000} y={300} w={760}>
        <div style={{ ...card(0.25, c.alt), borderColor: c.alt, padding: "30px 36px", height: 300, boxSizing: "border-box" }}>
          <Mono size={24} color={c.alt} weight={700} spacing={3}>APACHE CASSANDRA 4.0</Mono>
          <div style={{ marginTop: 18, fontFamily: brand.font.mono, fontSize: 40, fontWeight: 700, color: c.text }}>num_tokens: <span style={{ color: c.alt, opacity: prog(f, t16 - 4, 8) }}>16</span></div>
          <div style={{ marginTop: 14, opacity: prog(f, t16 + 10, 8) }}><Mono size={26} color={c.muted} weight={700}>default, down from 256</Mono></div>
        </div>
      </In>
      <In p={prog(f, tLib - 6, 10)} x={0} y={660} w={1920} center><Pill text="+ MANY CACHE CLIENT LIBRARIES" size={28} /></In>
    </>
  );
};

export const Nginx: React.FC = () => {
  const f = useCurrentFrame();
  const id = "nginx";
  const tCons = A(id, "consistent", 0, 100), tSame = A(id, "same", 0, 180), tK = A(id, "ketama", 0, 300);
  return (
    <>
      <Head kicker="20 / LOAD BALANCERS TOO" title="In" accent="NGINX" p={prog(f, 0, 10)} />
      <In p={1} x={160} y={300} w={900}>
        <div style={{ ...card(0.2), padding: "28px 36px", fontFamily: brand.font.mono, fontSize: 38, lineHeight: 1.6, color: c.text, fontWeight: 700 }}>
          <div><span style={{ color: c.accent }}>upstream</span> cache {"{"}</div>
          <div>&nbsp;&nbsp;hash $request_uri <span style={{ color: c.alt, background: f >= tCons - 4 ? alpha(c.alt, 0.18) : "transparent", borderRadius: 8, padding: "0 6px" }}>consistent</span>;</div>
          <div>&nbsp;&nbsp;server s1;</div>
          <div>&nbsp;&nbsp;server s2;</div>
          <div>&nbsp;&nbsp;server s3;</div>
          <div>{"}"}</div>
        </div>
      </In>
      <In p={prog(f, tSame - 6, 10)} x={1140} y={330} w={680}><Txt s={46}>Same key → <span style={{ color: c.alt }}>same server</span>, even when servers change</Txt></In>
      <In p={prog(f, tK - 6, 10)} x={1140} y={560} w={680}><Pill text="METHOD: KETAMA" solid size={30} /></In>
    </>
  );
};

export const Jump: React.FC = () => {
  const f = useCurrentFrame();
  const id = "jump";
  const tFive = A(id, "five", 0, 100), tMem = A(id, "memory", 0, 160), tEven = A(id, "evenly", 0, 220), tOrder = A(id, "order", 0, 300);
  const lines = [
    "def jump(key, n):",
    "  b, j = -1, 0",
    "  while j < n:",
    "    b = j",
    "    key = (key * 2862933555777941757 + 1) % 2**64",
    "    j = int((b + 1) * (2**31 / ((key >> 33) + 1)))",
    "  return b",
  ];
  return (
    <>
      <Head kicker="21 / GOOGLE, 2014" title="Jump" accent="consistent hash" p={prog(f, 0, 10)} />
      <In p={1} x={140} y={290} w={1100}>
        <div style={{ ...card(0.2), padding: "24px 30px", fontFamily: brand.font.mono, fontSize: 27, lineHeight: 1.55, color: c.text, fontWeight: 600 }}>
          {lines.map((l, i) => <div key={i} style={{ whiteSpace: "pre", color: i === 0 ? c.accent : c.text, opacity: f >= tFive - 4 || i === 0 ? 1 : 0.35 }}>{l}</div>)}
        </div>
        <div style={{ marginTop: 10 }}><Mono size={20} color={c.muted} weight={700}>Lamping &amp; Veach, arXiv:1406.2294 (Python port)</Mono></div>
      </In>
      <div style={{ position: "absolute", left: 1330, top: 300, display: "flex", flexDirection: "column", gap: 22 }}>
        <Pill text="~5 LINES OF CODE" solid size={28} p={prog(f, tFive - 4, 10)} style={{ alignSelf: "flex-start" }} />
        <Pill text="NO RING IN MEMORY" col={c.alt} size={28} p={prog(f, tMem - 4, 10)} style={{ alignSelf: "flex-start" }} />
        <Pill text="MORE EVEN SPREAD" col={c.alt} size={28} p={prog(f, tEven - 4, 10)} style={{ alignSelf: "flex-start" }} />
        <Pill text="CATCH: SERVERS 0..N-1" col={c.amber} size={28} p={prog(f, tOrder - 4, 10)} style={{ alignSelf: "flex-start" }} />
      </div>
    </>
  );
};

export const Recap: React.FC = () => {
  const f = useCurrentFrame();
  const id = "recap";
  const rows = [
    { n: "1", t: "Mod N: change N, almost every key moves", col: c.red, at: A(id, "mod", 0, 20) },
    { n: "2", t: "Consistent hashing: a ring, only a fair share moves", col: c.accent, at: A(id, "consistent", 0, 120) },
    { n: "3", t: "Virtual nodes: fix the uneven gaps", col: c.alt, at: A(id, "virtual", 0, 240) },
    { n: "4", t: "Jump hash: same idea, no ring at all", col: c.amber, at: A(id, "jump", 0, 300) },
  ];
  return (
    <>
      <Head kicker="22 / RECAP" title="The short" accent="version" p={1} />
      {rows.map((r, i) => {
        const p = Math.max(0.35, prog(f, r.at - 6, 10));
        return (
          <div key={i} style={{ position: "absolute", left: 160, right: 160, top: 270 + i * 112, height: 94, ...card(prog(f, r.at, 10) * 0.35, r.col), boxSizing: "border-box", display: "flex", alignItems: "center", gap: 26, padding: "0 30px", opacity: p }}>
            <div style={{ width: 56, height: 56, borderRadius: 16, background: r.col, color: "#0C0816", display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 30 }}>{r.n}</div>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: c.text, letterSpacing: -1 }}>{r.t}</div>
          </div>
        );
      })}
    </>
  );
};

export const Cta: React.FC = () => {
  const f = useCurrentFrame();
  const id = "cta";
  const tCom = A(id, "comments", 0, 60), tSub = A(id, "subscribe", 0, 120);
  const sub = pop(f, tSub - 4, 200, 12);
  return (
    <>
      <Head kicker="YOUR TURN" title="Seen a cache" accent="fall over?" p={1} />
      <div style={{ position: "absolute", left: 0, right: 0, top: 330, display: "flex", justifyContent: "center", gap: 40, alignItems: "center" }}>
        <div style={{ display: "flex", alignItems: "center", gap: 14, ...card(0.3), padding: "20px 34px", opacity: Math.max(0.5, prog(f, tCom - 4, 10)) }}>
          <svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke={c.accent} strokeWidth="2" strokeLinejoin="round"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z" /></svg>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: c.text }}>Tell me in the comments</span>
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 14, background: c.accent, borderRadius: 999, padding: "22px 42px", opacity: Math.max(0.4, Math.min(1, sub)), transform: `scale(${lerp(0.9, 1, Math.min(1, sub))})`, boxShadow: `0 0 40px ${alpha(c.accent, 0.5)}` }}>
          <svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#0C0816" strokeWidth="2.2" strokeLinecap="round"><path d="M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9" /><path d="M13.7 21a2 2 0 0 1-3.4 0" /></svg>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: "#0C0816" }}>Subscribe</span>
        </div>
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 500, textAlign: "center" }}>
        <Mono size={26} color={c.muted} weight={700} spacing={3}>{brand.handle} · SYSTEM DESIGN, EXPLAINED SIMPLY</Mono>
      </div>
    </>
  );
};
export { len };
