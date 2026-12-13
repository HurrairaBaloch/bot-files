import React from "react";
import { Sequence, useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { clamp, eInOut, fmt, lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { Badge, CtaScene, Headline, RecapRows } from "../../../shared/Kit";
import { TitleSlam } from "../../../shared/styles";
import { sceneOf, wf } from "../timeline";

const c = brand.color;

const Chip: React.FC<{ text: string; p: number; col?: string; glow?: boolean; size?: number }> = ({ text, p, col = c.text, glow, size = 36 }) => (
  <div style={{ padding: "12px 20px", borderRadius: 14, background: glow ? alpha(c.accent, 0.18) : ink(0.06), border: `1.5px solid ${glow ? c.accent : ink(0.14)}`, opacity: p, transform: `translateY(${(1 - p) * 20}px) scale(${lerp(0.9, 1, p)})`, fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, color: col, whiteSpace: "nowrap" }}>{text}</div>
);

/* ---------------------------------------------------------------------- 01 hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("hook").startFrame;
  const tSlow = wf("hook", "slower") - s0;
  const draw = lerp(0.35, 1, prog(f, 0, Math.max(20, tSlow + 6), (t) => t));
  const W = 880, H = 330;
  const N = 24;
  const pts = (fn: (x: number) => number) => Array.from({ length: N + 1 }, (_, i) => { const x = i / N; return `${i === 0 ? "M" : "L"}${(x * W).toFixed(1)},${(H - fn(x) * H).toFixed(1)}`; }).join(" ");
  const slow = pop(f, tSlow - 4, 190, 12);
  return (
    <>
      <Headline kicker="01 / LLM INFERENCE" title="The KV" accent="cache" p={1} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 480, ...card(0.2), padding: "26px 40px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={24} color={c.text} weight={700} spacing={4}>TIME PER NEW WORD</Mono>
          <Mono size={22} color={c.muted} spacing={2}>tokens written →</Mono>
        </div>
        <svg width={W} height={H} style={{ marginTop: 40, overflow: "visible" }}>
          <line x1="0" y1={H} x2={W} y2={H} stroke={ink(0.15)} strokeWidth="2" />
          <path d={pts((x) => 0.06 + x * 0.9)} fill="none" stroke={c.red} strokeWidth="7" strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - draw} />
          <path d={pts(() => 0.08)} fill="none" stroke={c.accent} strokeWidth="7" strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - draw} />
        </svg>
        <div style={{ position: "absolute", left: 60, top: 110 }}><Badge text="NO CACHE" col={c.red} size={24} /></div>
        <div style={{ position: "absolute", right: 50, bottom: 92 }}><Badge text="KV CACHE" col={c.accent} size={24} /></div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 950, height: 310, display: "flex", gap: 24 }}>
        <div style={{ flex: 1, ...card(slow * 0.5, c.red), padding: "28px 30px", boxSizing: "border-box" }}>
          <Mono size={24} color={c.muted} weight={700} spacing={3}>WITHOUT</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: c.red, letterSpacing: -2, marginTop: 18, lineHeight: 1.05, transform: `scale(${lerp(0.94, 1, slow)})`, transformOrigin: "left center" }}>slower<br />every word</div>
        </div>
        <div style={{ flex: 1, ...card(0.4), padding: "28px 30px", boxSizing: "border-box" }}>
          <Mono size={24} color={c.muted} weight={700} spacing={3}>WITH</Mono>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 64, color: c.accent, letterSpacing: -2, marginTop: 18, lineHeight: 1.05 }}>flat and<br />fast</div>
        </div>
      </div>
    </>
  );
};

/* -------------------------------------------------------------------- 02 attend */
const WORDS = ["The", "cat", "sat", "on", "the"];
export const Attend: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("attend").startFrame;
  const tTok = wf("attend", "token") - s0;
  const tLook = wf("attend", "looks") - s0;
  const tK = wf("attend", "keys") - s0;
  const tV = wf("attend", "values") - s0;
  const x0 = 75, step = 155, y = 520;
  const arcs = prog(f, tLook - 4, 22);
  const newX = x0 + 5 * step;
  return (
    <>
      <Headline kicker="02 / ATTENTION" title="Look" accent="back" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 520, ...card(0.15), opacity: prog(f, 2, 10) }} />
      <svg width={1080} height={1920} style={{ position: "absolute", left: 0, top: 0 }}>
        {WORDS.map((_, i) => {
          const sx = newX + 70, ex = x0 + i * step + 70;
          const k = clamp(arcs * 1.4 - i * 0.08);
          const mid = (sx + ex) / 2;
          return <path key={i} d={`M${sx},${y + 20} Q${mid},${y - 70 - (5 - i) * 10} ${lerp(sx, ex, k)},${y + 20}`} fill="none" stroke={alpha(c.accent, 0.7)} strokeWidth="3" strokeDasharray="6 6" opacity={k > 0 ? 1 : 0} />;
        })}
      </svg>
      {WORDS.map((w, i) => (
        <div key={i} style={{ position: "absolute", left: x0 + i * step, top: y + 20, width: 140, display: "flex", flexDirection: "column", alignItems: "center", gap: 14 }}>
          <Chip text={w} p={pop(f, 2 + i * 3, 180, 13)} size={32} />
          <div style={{ display: "flex", gap: 8 }}>
            <Chip text="K" p={pop(f, tK - 4 + i * 2, 180, 13)} col={c.alt} size={28} />
            <Chip text="V" p={pop(f, tV - 4 + i * 2, 180, 13)} col={c.amber} size={28} />
          </div>
        </div>
      ))}
      <div style={{ position: "absolute", left: newX, top: y + 20, width: 140, display: "flex", flexDirection: "column", alignItems: "center", gap: 14 }}>
        <Chip text="mat" p={pop(f, tTok - 4, 180, 13)} glow col={c.accent} size={32} />
        <Mono size={22} color={c.accent} weight={700} spacing={2} style={{ opacity: prog(f, tTok, 10) }}>NEW</Mono>
      </div>
      <div style={{ position: "absolute", left: 100, right: 100, top: 790, textAlign: "center", opacity: prog(f, tLook, 12) }}>
        <Mono size={28} color={c.text} weight={700} spacing={2}>new token → every earlier K and V</Mono>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 990, height: 270, display: "flex", gap: 24 }}>
        {[{ at: tK, l: "KEYS", s: "what each token is about", col: c.alt }, { at: tV, l: "VALUES", s: "what each token carries", col: c.amber }].map((b) => {
          const p = pop(f, b.at - 4, 180, 13);
          return (
            <div key={b.l} style={{ flex: 1, ...card(p * 0.4, b.col), padding: "28px 30px", boxSizing: "border-box", opacity: Math.max(0.35, p) }}>
              <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 56, color: b.col }}>{b.l}</div>
              <div style={{ fontFamily: brand.font.sans, fontWeight: 700, fontSize: 34, color: c.text, marginTop: 16, lineHeight: 1.15 }}>{b.s}</div>
            </div>
          );
        })}
      </div>
    </>
  );
};

/* --------------------------------------------------------------------- 03 naive */
export const Naive: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("naive").startFrame;
  const t1000 = wf("naive", "1000") - s0;
  const t999 = wf("naive", "999") - s0;
  const t1001 = wf("naive", "1001") - s0;
  const tAgain = wf("naive", "again") - s0;
  const rows = 12;
  const grow = prog(f, 4, Math.max(20, tAgain + 8 - 4), (t) => t);
  const work = Math.round(lerp(0, 1000 * 1001 / 2, Math.pow(prog(f, t999 - 6, Math.max(20, tAgain + 10 - t999), eInOut), 1.5)));
  return (
    <>
      <Headline kicker="03 / NO CACHE" title="Redo" accent="everything" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 300, display: "flex", flexDirection: "column", gap: 20 }}>
        {[{ at: t1000, a: "TOKEN 1,000", b: "recompute 999", bt: t999 }, { at: t1001, a: "TOKEN 1,001", b: "recompute 1,000", bt: t1001 + 6 }].map((r) => {
          const p = pop(f, r.at - 4, 180, 13);
          return (
            <div key={r.a} style={{ height: 140, ...card(prog(f, r.bt - 2, 10) * 0.4, c.red), display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 36px", opacity: p, transform: `translateX(${(1 - p) * -60}px)` }}>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 44, color: c.text }}>{r.a}</span>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: c.red, opacity: prog(f, r.bt - 4, 10) }}>{r.b}</span>
            </div>
          );
        })}
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 770, height: 490, ...card(0.15), padding: "26px 36px", boxSizing: "border-box", opacity: prog(f, 2, 10) }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={24} color={c.text} weight={700} spacing={4}>K,V RECOMPUTED</Mono>
          <Mono size={24} color={c.red} weight={700}>{fmt(work)}</Mono>
        </div>
        <div style={{ marginTop: 22, display: "flex", flexDirection: "column", gap: 8 }}>
          {Array.from({ length: rows }, (_, i) => {
            const vis = clamp(grow * rows - i);
            return <div key={i} style={{ height: 24, width: `${((i + 1) / rows) * 100 * vis}%`, borderRadius: 6, background: alpha(c.red, 0.25 + (i / rows) * 0.45) }} />;
          })}
        </div>
        <div style={{ position: "absolute", right: 36, bottom: 26, opacity: prog(f, tAgain - 4, 10) }}><Badge text="AGAIN. AND AGAIN." col={c.red} solid size={26} /></div>
      </div>
    </>
  );
};

/* ----------------------------------------------------------------------- 04 fix */
export const Fix: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("fix").startFrame;
  const tOnce = wf("fix", "once") - s0;
  const tStore = wf("fix", "store") - s0;
  const tReuse = wf("fix", "reuse") - s0;
  const tRow = wf("fix", "one") - s0;
  const toks = ["The", "cat", "sat", "on", "the", "mat"];
  return (
    <>
      <Headline kicker="04 / THE FIX" title="Keep" accent="them" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 640, ...card(0.2 + prog(f, tReuse, 10) * 0.3), padding: "26px 36px", boxSizing: "border-box", opacity: prog(f, 2, 10) }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={26} color={c.text} weight={700} spacing={4}>KV CACHE</Mono>
          <div style={{ display: "flex", gap: 12 }}>
            <Badge text="COMPUTED ONCE" size={22} p={pop(f, tOnce - 4, 190, 12)} />
            <Badge text="REUSED" size={22} solid p={pop(f, tReuse - 4, 190, 12)} />
          </div>
        </div>
        <div style={{ display: "flex", marginTop: 26, gap: 16 }}>
          <div style={{ width: 170 }}><Mono size={22} color={c.muted} weight={700} spacing={3}>TOKEN</Mono></div>
          <div style={{ flex: 1 }}><Mono size={22} color={c.alt} weight={700} spacing={3}>KEY</Mono></div>
          <div style={{ flex: 1 }}><Mono size={22} color={c.amber} weight={700} spacing={3}>VALUE</Mono></div>
        </div>
        {toks.map((t, i) => {
          const last = i === toks.length - 1;
          const at = last ? tRow - 4 : Math.min(4 + i * 4, tStore);
          const p = pop(f, at, 180, 13);
          return (
            <div key={i} style={{ display: "flex", gap: 16, marginTop: 14, opacity: p, transform: `translateY(${(1 - p) * 20}px)` }}>
              <div style={{ width: 170, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 36, color: last ? c.accent : c.text }}>{t}</div>
              {[c.alt, c.amber].map((col, k) => (
                <div key={k} style={{ flex: 1, height: 52, borderRadius: 12, background: alpha(col, last ? 0.45 : 0.2), border: `1.5px solid ${alpha(col, last ? 1 : 0.5)}`, display: "flex", gap: 6, alignItems: "center", padding: "0 12px" }}>
                  {Array.from({ length: 8 }, (_, j) => <div key={j} style={{ flex: 1, height: 8 + ((i * 7 + j * 3 + k * 5) % 5) * 6, borderRadius: 3, background: alpha(col, 0.8) }} />)}
                </div>
              ))}
            </div>
          );
        })}
        <div style={{ position: "absolute", right: 36, bottom: 26, opacity: prog(f, tRow - 2, 10) }}><Mono size={26} color={c.accent} weight={700}>+1 row per new token</Mono></div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1110, height: 150, ...card(0.1), display: "flex", alignItems: "center", justifyContent: "center", gap: 20, opacity: prog(f, 6, 12) }}>
        <Mono size={30} color={c.muted} weight={700}>work per token:</Mono>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 44, color: c.red, textDecoration: "line-through", opacity: 0.8 }}>all rows</span>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 44, color: c.accent, opacity: prog(f, tRow - 2, 10) }}>1 row</span>
      </div>
    </>
  );
};

/* -------------------------------------------------------------------- 05 rehook */
export const Rehook: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("rehook").startFrame;
  const tNot = wf("rehook", "not") - s0;
  const tCatch = wf("rehook", "catch") - s0;
  const tMem = wf("rehook", "memory") - s0;
  const fill = prog(f, 4, Math.max(30, tMem + 14), eInOut);
  return (
    <>
      <Headline kicker="05 / FREE SPEED?" title="Not" accent="quite" p={prog(f, tNot - 4, 10)} />
      <Sequence from={Math.max(0, tCatch - 6)} layout="none">
        <TitleSlam line1="THE CATCH:" line2="MEMORY" tone="bad" />
      </Sequence>
      <div style={{ position: "absolute", left: 60, right: 60, top: 920, height: 340, ...card(fill > 0.8 ? 0.5 : 0.15, c.red), padding: "28px 36px", boxSizing: "border-box", opacity: prog(f, 0, 8) }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={26} color={c.text} weight={700} spacing={4}>GPU MEMORY</Mono>
          <Mono size={26} color={fill > 0.8 ? c.red : c.muted} weight={700}>{Math.round(fill * 96)}%</Mono>
        </div>
        <div style={{ marginTop: 28, height: 90, borderRadius: 20, background: ink(0.06), overflow: "hidden", display: "flex" }}>
          <div style={{ width: "30%", background: alpha(c.alt, 0.45), display: "flex", alignItems: "center", paddingLeft: 18 }}><Mono size={22} color={c.text} weight={700}>WEIGHTS</Mono></div>
          <div style={{ width: `${fill * 66}%`, background: fill > 0.8 ? alpha(c.red, 0.6) : alpha(c.accent, 0.5), display: "flex", alignItems: "center", paddingLeft: 18 }}><Mono size={22} color={c.text} weight={700}>KV CACHE</Mono></div>
        </div>
        <div style={{ marginTop: 26 }}><Mono size={26} color={c.muted}>grows with every token, every user</Mono></div>
      </div>
    </>
  );
};

/* ---------------------------------------------------------------------- 06 size */
export const Size: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("size").startFrame;
  const tHalf = wf("size", "half") - s0;
  const t4096 = wf("size", "4096token") - s0;
  const tGb = wf("size", "gigabytes") - s0;
  const tUser = wf("size", "user") - s0;
  const terms = [["2", "K and V"], ["32", "layers"], ["4,096", "dims"], ["2 B", "fp16"]];
  const gb = prog(f, t4096 - 2, Math.max(16, tGb - t4096 + 6), eInOut);
  return (
    <>
      <Headline kicker="06 / LLAMA 2 7B" title="Per" accent="token" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 360, ...card(0.2 + prog(f, tHalf, 10) * 0.3), padding: "26px 30px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", gap: 10, alignItems: "center", justifyContent: "space-between" }}>
          {terms.map(([v, l], i) => (
            <React.Fragment key={i}>
              {i > 0 && <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: c.muted, opacity: prog(f, 4 + i * 5, 8) }}>×</span>}
              <div style={{ textAlign: "center", opacity: pop(f, 2 + i * 5, 180, 13) }}>
                <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 50, color: c.text }}>{v}</div>
                <Mono size={20} color={c.muted} weight={700} spacing={2}>{l}</Mono>
              </div>
            </React.Fragment>
          ))}
        </div>
        <div style={{ marginTop: 34, textAlign: "center", opacity: pop(f, tHalf - 4, 190, 12) }}>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 120, color: c.accent, letterSpacing: -4, textShadow: `0 0 40px ${alpha(c.accent, 0.4)}` }}>0.5 MB</span>
          <Mono size={26} color={c.muted} weight={700} spacing={3} style={{ marginLeft: 16 }}>/ TOKEN</Mono>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 830, height: 430, ...card(gb > 0.9 ? 0.5 : 0.15, gb > 0.9 ? c.red : c.accent), padding: "26px 36px", boxSizing: "border-box", opacity: prog(f, 6, 12) }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={24} color={c.text} weight={700} spacing={4}>ONE 4,096-TOKEN CHAT</Mono>
          <Badge text="ONE USER" col={c.red} size={22} p={pop(f, tUser - 4, 190, 12)} />
        </div>
        <div style={{ marginTop: 26, display: "grid", gridTemplateColumns: "repeat(32, 1fr)", gap: 4 }}>
          {Array.from({ length: 128 }, (_, i) => <div key={i} style={{ height: 22, borderRadius: 4, background: i / 128 < gb ? alpha(gb > 0.9 ? c.red : c.accent, 0.7) : ink(0.06) }} />)}
        </div>
        <div style={{ marginTop: 26, display: "flex", alignItems: "baseline", gap: 18 }}>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 120, color: gb > 0.9 ? c.red : c.text, letterSpacing: -4, lineHeight: 1 }}>{(2 * gb).toFixed(1)} GB</span>
          <Mono size={26} color={c.muted} weight={700} spacing={3}>KV CACHE</Mono>
        </div>
      </div>
    </>
  );
};

/* -------------------------------------------------------------------- 07 shrink */
export const Shrink: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("shrink").startFrame;
  const tShare = wf("shrink", "shares") - s0;
  const tHeads = wf("shrink", "heads") - s0;
  const t8 = wf("shrink", "8x") - s0;
  const group = prog(f, tShare - 2, 24, eInOut);
  const W = 960;
  return (
    <>
      <Headline kicker="07 / LLAMA 2 70B" title="Shared" accent="heads" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 440, height: 740, ...card(0.15 + prog(f, t8, 10) * 0.4), padding: "26px 36px", boxSizing: "border-box" }}>
        <Mono size={24} color={c.text} weight={700} spacing={4}>64 QUERY HEADS</Mono>
        <div style={{ marginTop: 18, display: "grid", gridTemplateColumns: "repeat(16, 1fr)", gap: 8 }}>
          {Array.from({ length: 64 }, (_, i) => {
            const g = Math.floor((i % 16) / 2) ;
            return <div key={i} style={{ height: 48, borderRadius: 8, background: alpha(c.accent, 0.18 + (g % 2) * 0.14), border: `1.5px solid ${alpha(c.accent, 0.5)}`, opacity: pop(f, 2 + (i % 16) * 0.7, 180, 13) }} />;
          })}
        </div>
        <svg width={W - 120} height={150} style={{ marginTop: 8 }}>
          {Array.from({ length: 8 }, (_, g) => {
            const cx = ((g + 0.5) / 8) * (W - 120);
            return [0, 1].map((k) => {
              const sx = ((g * 2 + k + 0.5) / 16) * (W - 120);
              return <line key={`${g}${k}`} x1={sx} y1={0} x2={lerp(sx, cx, group)} y2={140 * group} stroke={alpha(c.accent, 0.6)} strokeWidth="3" />;
            });
          })}
        </svg>
        <div style={{ display: "flex", justifyContent: "space-between", opacity: prog(f, tHeads - 6, 12) }}>
          <Mono size={24} color={c.text} weight={700} spacing={4}>8 SHARED KV HEADS</Mono>
          <Mono size={22} color={c.muted}>was 64</Mono>
        </div>
        <div style={{ marginTop: 18, display: "grid", gridTemplateColumns: "repeat(8, 1fr)", gap: 14 }}>
          {Array.from({ length: 8 }, (_, i) => (
            <div key={i} style={{ height: 110, borderRadius: 16, display: "flex", overflow: "hidden", border: `2px solid ${c.accent}`, opacity: pop(f, tHeads - 6 + i * 2, 180, 13) }}>
              <div style={{ flex: 1, background: alpha(c.alt, 0.5), display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 32, color: c.text }}>K</div>
              <div style={{ flex: 1, background: alpha(c.amber, 0.5), display: "flex", alignItems: "center", justifyContent: "center", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 32, color: c.text }}>V</div>
            </div>
          ))}
        </div>
        <div style={{ marginTop: 30 }}><Mono size={28} color={c.muted}>grouped-query attention (GQA)</Mono></div>
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 1206, display: "flex", justifyContent: "center" }}>
        <Badge text="8× SMALLER CACHE" solid size={44} p={pop(f, t8 - 4, 190, 12)} />
      </div>
    </>
  );
};

/* --------------------------------------------------------------------- 08 pages */
export const Pages: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("pages").startFrame;
  const tPages = wf("pages", "pages") - s0;
  const t80 = wf("pages", "80%") - s0;
  const t4 = wf("pages", "4%") - s0;
  const strip = (top: number, title: string, cells: ("used" | "waste" | "free")[], at: number, tag: string, tagCol: string, tagAt: number) => (
    <div style={{ position: "absolute", left: 60, right: 60, top, height: 380, ...card(0.15), padding: "26px 36px", boxSizing: "border-box", opacity: Math.max(prog(f, 2, 10) * 0.45, prog(f, at, 10)) }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <Mono size={24} color={c.text} weight={700} spacing={4}>{title}</Mono>
        <Badge text={tag} col={tagCol} size={24} p={pop(f, tagAt, 190, 12)} />
      </div>
      <div style={{ marginTop: 28, display: "grid", gridTemplateColumns: "repeat(10, 1fr)", gap: 10 }}>
        {cells.map((k, i) => {
          const p = prog(f, at + 4 + i * 0.8, 8);
          const bg = k === "used" ? alpha(c.accent, 0.55) : k === "waste" ? alpha(c.red, 0.35) : ink(0.05);
          return <div key={i} style={{ height: 52, borderRadius: 10, background: bg, border: `1.5px solid ${k === "used" ? c.accent : k === "waste" ? alpha(c.red, 0.8) : ink(0.12)}`, opacity: p, backgroundImage: k === "waste" ? `repeating-linear-gradient(45deg, ${alpha(c.red, 0.35)} 0 6px, transparent 6px 12px)` : undefined }} />;
        })}
      </div>
    </div>
  );
  const old: ("used" | "waste" | "free")[] = Array.from({ length: 30 }, (_, i) => { const r = i % 10; const row = Math.floor(i / 10); return r < [3, 2, 2][row] ? "used" : "waste"; });
  const paged: ("used" | "waste" | "free")[] = Array.from({ length: 30 }, (_, i) => (i < 22 ? "used" : i === 22 ? "waste" : "free"));
  return (
    <>
      <Headline kicker="08 / vLLM" title="Cache in" accent="pages" p={prog(f, 0, 12)} />
      {strip(440, "RESERVED UP FRONT", old, 2, "UP TO 80% WASTED", c.red, t80 - 4)}
      {strip(850, "PAGED", paged, tPages - 6, "UNDER 4% WASTED", c.accent, t4 - 4)}
      <div style={{ position: "absolute", left: 0, right: 0, top: 1240, textAlign: "center", opacity: prog(f, t4, 12) }}>
        <Mono size={24} color={c.muted} weight={700} spacing={3}>PAGEDATTENTION · vLLM, 2023</Mono>
      </div>
    </>
  );
};

/* --------------------------------------------------------------------- 09 recap */
export const Recap: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("recap").startFrame;
  return (
    <>
      <RecapRows
        kicker="09 / RECAP"
        title="Three"
        accent="ideas"
        rows={[
          { at: wf("recap", "store") - s0, n: "1", t: "STORE KEYS AND VALUES", s: "computed once per token", col: c.accent },
          { at: wf("recap", "reuse") - s0, n: "2", t: "REUSE THEM EVERY TOKEN", s: "each new token adds one row", col: c.alt },
          { at: wf("recap", "pay") - s0, n: "3", t: "PAY IN MEMORY", s: "0.5 MB per token on Llama 2 7B", col: c.amber },
        ]}
      />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1060, height: 200, ...card(0.1), display: "flex", alignItems: "center", justifyContent: "center", gap: 26, opacity: prog(f, 6, 12) }}>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: c.text }}>8× <span style={{ color: c.muted }}>shared heads</span></span>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: c.muted }}>·</span>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: c.text }}>&lt;4% <span style={{ color: c.muted }}>waste</span></span>
      </div>
    </>
  );
};

export const Cta: React.FC = () => {
  const s0 = sceneOf("cta").startFrame;
  return <CtaScene kicker="10 / YOUR TURN" line1="Did you know" accent="this one?" typedText="Yes, from vLLM" tComment={wf("cta", "comment") - s0} tFollow={wf("cta", "follow") - s0} />;
};
