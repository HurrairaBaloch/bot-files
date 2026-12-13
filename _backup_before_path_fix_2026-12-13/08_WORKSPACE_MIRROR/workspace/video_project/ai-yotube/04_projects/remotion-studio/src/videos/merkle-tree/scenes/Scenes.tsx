import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { clamp, eInOut, fmt, lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { Badge, CtaScene, Headline, RealCards, RecapRows } from "../../../shared/Kit";
import { sceneOf, wf } from "../timeline";

const c = brand.color;

/* ------------------------------------------------------------------ tree model */
// 8 data blocks -> 8 leaf hashes -> 4 -> 2 -> 1 root. Level 0 = leaves, level 3 = root.
const COUNTS = [8, 4, 2, 1];
const LEVEL_Y = [960, 800, 640, 480];
const NODE_W = [104, 190, 300, 380];
const NODE_H = [70, 78, 84, 96];
const cx = (lvl: number, i: number) => {
  const span = 960 / COUNTS[lvl];
  return 60 + span * i + span / 2;
};
const HEX = "0123456789abcdef";
const hx = (seed: number, n = 4) => {
  let s = (seed * 2654435761) >>> 0;
  let out = "";
  for (let k = 0; k < n; k++) {
    s = (s * 1103515245 + 12345) >>> 0;
    out += HEX[(s >>> 16) & 15];
  }
  return out;
};
export type NodeStyle = { p: number; col?: string; glow?: number; dim?: number; label?: string };
type StyleFn = (lvl: number, i: number) => NodeStyle;

const Node: React.FC<{ lvl: number; i: number; st: NodeStyle }> = ({ lvl, i, st }) => {
  const col = st.col ?? c.accent;
  const w = NODE_W[lvl];
  const h = NODE_H[lvl];
  const label = st.label ?? (lvl === 3 ? "9f3ac71e" : hx(lvl * 31 + i + 7, lvl === 0 ? 4 : 6));
  return (
    <div
      style={{
        position: "absolute", left: cx(lvl, i) - w / 2, top: LEVEL_Y[lvl], width: w, height: h, ...card(st.glow ?? 0, col),
        borderRadius: 18, display: "flex", alignItems: "center", justifyContent: "center",
        opacity: st.p * (1 - (st.dim ?? 0) * 0.7), transform: `scale(${lerp(0.6, 1, st.p)})`,
      }}
    >
      <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: lvl === 3 ? 40 : lvl === 0 ? 26 : 30, color: col, letterSpacing: 1 }}>
        {lvl === 3 ? "ROOT " : ""}{label}
      </span>
    </div>
  );
};

const changedLabel = (lvl: number, i: number) => (lvl === 3 ? "f9a81448" : hx(lvl * 97 + i + 300, lvl === 0 ? 4 : 6));

/** Lines between a node and its two children, drawn when the parent appears. */
const Edges: React.FC<{ st: StyleFn }> = ({ st }) => {
  const lines: React.ReactNode[] = [];
  for (let lvl = 1; lvl < 4; lvl++) {
    for (let i = 0; i < COUNTS[lvl]; i++) {
      const parent = st(lvl, i);
      [0, 1].forEach((k) => {
        const ci = i * 2 + k;
        const child = st(lvl - 1, ci);
        const x1 = cx(lvl, i), y1 = LEVEL_Y[lvl] + NODE_H[lvl];
        const x2 = cx(lvl - 1, ci), y2 = LEVEL_Y[lvl - 1];
        const len = Math.hypot(x2 - x1, y2 - y1);
        const draw = clamp(parent.p * 1.2);
        const hot = parent.col && child.col && parent.col === child.col && parent.col !== c.accent;
        lines.push(
          <line key={`${lvl}-${i}-${k}`} x1={x1} y1={y1} x2={x2} y2={y2} stroke={hot ? parent.col : ink(0.28)} strokeWidth={hot ? 5 : 3}
            strokeDasharray={len} strokeDashoffset={len * (1 - draw)} opacity={1 - Math.max(parent.dim ?? 0, child.dim ?? 0) * 0.7} />,
        );
      });
    }
  }
  return <svg width={1080} height={1920} style={{ position: "absolute", left: 0, top: 0 }}>{lines}</svg>;
};

const Tree: React.FC<{ st: StyleFn }> = ({ st }) => (
  <>
    <Edges st={st} />
    {COUNTS.map((n, lvl) => Array.from({ length: n }, (_, i) => <Node key={`${lvl}-${i}`} lvl={lvl} i={i} st={st(lvl, i)} />))}
  </>
);

/** Row of 8 data blocks under the leaves (file icons). */
const Blocks: React.FC<{ p: (i: number) => number; col?: (i: number) => string | undefined; y?: number; dim?: (i: number) => number }> = ({ p, col, y = 1100, dim }) => (
  <>
    {Array.from({ length: 8 }, (_, i) => {
      const cc = col?.(i) ?? c.text;
      const pp = p(i);
      return (
        <div key={i} style={{ position: "absolute", left: cx(0, i) - 50, top: y, width: 100, height: 128, ...card(cc !== c.text ? 0.8 : 0, cc), borderRadius: 14, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 8, opacity: pp * (1 - (dim?.(i) ?? 0) * 0.7), transform: `translateY(${(1 - pp) * 40}px)` }}>
          <svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke={cc} strokeWidth="1.8" strokeLinejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" /><path d="M14 2v6h6" /></svg>
          <Mono size={22} color={cc} weight={700}>B{i + 1}</Mono>
        </div>
      );
    })}
  </>
);

const Arrow: React.FC<{ x: number; y: number; p: number; col?: string; rot?: number; size?: number }> = ({ x, y, p, col = c.accent, rot = 0, size = 64 }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" style={{ position: "absolute", left: x - size / 2, top: y - size / 2, opacity: p, transform: `rotate(${rot}deg) scale(${lerp(0.5, 1, p)})` }} fill="none" stroke={col} strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round">
    <path d="M12 4v16M5 13l7 7 7-7" />
  </svg>
);

/* ---------------------------------------------------------------------- 01 hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("hook").startFrame;
  const tMil = wf("hook", "million") - s0;
  const tOne = wf("hook", "one") - s0;
  const count = Math.round(lerp(1000, 1000000, prog(f, 0, Math.max(10, tMil + 12))));
  const one = pop(f, tOne - 4, 190, 11);
  const funnel = prog(f, tOne - 10, 14, eInOut);
  return (
    <>
      <Headline kicker="01 / DISTRIBUTED SYSTEMS" title="Merkle" accent="trees" p={1} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 450, height: 470, ...card(0.25), padding: "24px 30px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={24} spacing={4}>FILES ON SERVER</Mono>
          <Mono size={34} color={c.accent} weight={700}>{fmt(count)}</Mono>
        </div>
        <div style={{ display: "grid", gridTemplateColumns: "repeat(12, 1fr)", gap: 10, marginTop: 22 }}>
          {Array.from({ length: 60 }, (_, i) => {
            const lit = prog(f, (i % 12) * 0.6 + Math.floor(i / 12) * 2, 8);
            const pull = funnel;
            return <div key={i} style={{ height: 54, borderRadius: 8, background: alpha(c.accent, lerp(0.1, 0.32, lit)), border: `1.5px solid ${alpha(c.accent, lerp(0.15, 0.5, lit))}`, transform: `translateY(${pull * 30}px) scale(${lerp(1, 0.85, pull)})` }} />;
          })}
        </div>
      </div>
      <Arrow x={540} y={985} p={Math.max(0.35, funnel)} size={80} />
      <div style={{ position: "absolute", left: 150, right: 150, top: 1050, height: 190, ...card(0.4 + one * 0.6), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 10, transform: `scale(${lerp(0.94, 1.04, one) - (one > 0.99 ? 0.04 : 0)})` }}>
        <Mono size={24} spacing={5} color={c.muted}>ONE HASH</Mono>
        <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 64, color: c.accent, letterSpacing: 2 }}>ROOT 9f3ac71e</span>
      </div>
    </>
  );
};

/* -------------------------------------------------- 02-03 build + change (one canvas) */
export const BuildChange: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("build").startFrame;
  const at = (sc: string, w: string, n = 0) => wf(sc, w, n) - s0;
  const tBlock = at("build", "block");
  const tPair = at("build", "pair");
  const tAgain2 = at("build", "again", 1);
  const tRoot = at("build", "root");
  const tChange = sceneOf("change").startFrame - s0;
  const tByte = at("change", "byte");
  const tHash = at("change", "hash");
  const tAbove = at("change", "above");
  const tRoot2 = at("change", "root");
  const lvlAt = [tBlock + 6, tPair, tAgain2, tRoot - 4];
  const redAt = [tHash, tAbove - 4, tAbove + 8, tRoot2 - 4];
  const changed = (lvl: number, i: number) => Math.floor(5 / 2 ** lvl) === i; // block B6 -> its path up
  const st: StyleFn = (lvl, i) => {
    const p = pop(f, lvlAt[lvl] + i * 2, 190, 13);
    const red = changed(lvl, i) && f >= redAt[lvl];
    return {
      p, col: red ? c.red : lvl === 3 ? c.accent : undefined, glow: red ? 0.8 : lvl === 3 ? prog(f, tRoot, 12) : 0,
      label: red ? changedLabel(lvl, i) : undefined,
    };
  };
  const inChange = f >= tChange;
  const flash = f >= tByte ? Math.max(0, 1 - (f - tByte) / 12) : 0;
  const rootBadge = pop(f, tRoot2 + 4, 190, 12);
  return (
    <>
      <Headline kicker="02 / BUILD IT" title="Hash, then" accent="pair up" p={prog(f, 0, 12) * (1 - prog(f, tChange - 6, 6))} />
      <Headline kicker="03 / CHANGE ONE BYTE" title="Every hash" accent="above" p={prog(f, tChange, 10)} />
      <Tree st={st} />
      <Blocks p={(i) => pop(f, 2 + i * 2, 180, 14)} col={(i) => (i === 5 && f >= tByte ? c.red : undefined)} />
      {!inChange && (
        <div style={{ position: "absolute", left: 60, right: 60, top: 1250, display: "flex", justifyContent: "center", gap: 16, opacity: prog(f, tRoot, 10) }}>
          <Badge text="8 BLOCKS → 1 ROOT" col={c.accent} solid size={26} />
        </div>
      )}
      {inChange && (
        <div style={{ position: "absolute", left: 60, right: 60, top: 1250, display: "flex", justifyContent: "center", gap: 16 }}>
          <Badge text="1 BYTE CHANGED" col={c.red} p={pop(f, tByte, 200, 12)} size={26} />
          <Badge text="ROOT CHANGED" col={c.red} solid p={rootBadge} size={26} />
        </div>
      )}
      {flash > 0 && <AbsoluteFill style={{ background: alpha(c.red, 0.16 * flash) }} />}
    </>
  );
};

/* -------------------------------------------------------------------- 04 compare */
const Server: React.FC<{ x: number; name: string; hash: string; col: string; p: number; glow: number }> = ({ x, name, hash, col, p, glow }) => (
  <div style={{ position: "absolute", left: x, top: 480, width: 430, height: 520, ...card(glow, col), padding: "28px 30px", boxSizing: "border-box", opacity: p, transform: `translateY(${(1 - p) * 50}px)` }}>
    <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
      <svg width="46" height="46" viewBox="0 0 24 24" fill="none" stroke={c.text} strokeWidth="1.8"><rect x="3" y="3" width="18" height="7" rx="2" /><rect x="3" y="14" width="18" height="7" rx="2" /><path d="M7 6.5h.01M7 17.5h.01" strokeWidth="3" strokeLinecap="round" /></svg>
      <Mono size={28} color={c.text} weight={700} spacing={3}>{name}</Mono>
    </div>
    <div style={{ display: "grid", gridTemplateColumns: "repeat(4, 1fr)", gap: 10, marginTop: 26 }}>
      {Array.from({ length: 16 }, (_, i) => <div key={i} style={{ height: 44, borderRadius: 8, background: ink(0.07) }} />)}
    </div>
    <Mono size={22} spacing={4} style={{ display: "block", marginTop: 30 }}>ROOT HASH</Mono>
    <div style={{ marginTop: 10, padding: "14px 18px", borderRadius: 14, background: alpha(col, 0.12), border: `1.5px solid ${col}` }}>
      <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: col }}>{hash}</span>
    </div>
  </div>
);

export const Compare: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("compare").startFrame;
  const tRoots = wf("compare", "roots") - s0;
  const tSame = wf("compare", "same") - s0;
  const tMatch = wf("compare", "matches") - s0;
  const tDone = wf("compare", "done") - s0;
  const a = pop(f, 2, 170, 13);
  const b = pop(f, 8, 170, 13);
  const eq = pop(f, tSame - 2, 200, 11);
  const ok = prog(f, tMatch - 2, 10);
  const one = pop(f, tDone - 2, 190, 12);
  const beam = prog(f, tRoots - 6, 16, eInOut);
  return (
    <>
      <Headline kicker="04 / COMPARE" title="Just compare" accent="roots" p={prog(f, 0, 12)} />
      <Server x={60} name="SERVER A" hash="9f3ac71e" col={c.accent} p={a} glow={ok * 0.8} />
      <Server x={590} name="SERVER B" hash="9f3ac71e" col={c.accent} p={b} glow={ok * 0.8} />
      <div style={{ position: "absolute", left: 490, top: 870, width: 100, height: 6, borderRadius: 3, background: c.accent, opacity: beam, transform: `scaleX(${beam})` }} />
      <div style={{ position: "absolute", left: 0, right: 0, top: 1040, display: "flex", justifyContent: "center", alignItems: "center", gap: 26 }}>
        <div style={{ width: 120, height: 120, borderRadius: 120, background: c.accent, display: "flex", alignItems: "center", justifyContent: "center", opacity: eq, transform: `scale(${lerp(0.4, 1, eq)})`, boxShadow: `0 0 ${50 * ok}px ${alpha(c.accent, 0.6)}` }}>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 80, color: c.bg, lineHeight: 1 }}>=</span>
        </div>
        <div style={{ display: "flex", flexDirection: "column", gap: 14, alignItems: "flex-start" }}>
          <Badge text="EVERY BLOCK MATCHES" col={c.accent} solid p={ok} size={28} />
          <Badge text="1 CHECK · 0 FILES SENT" col={c.accent} p={one} size={28} />
        </div>
      </div>
    </>
  );
};

/* ----------------------------------------------------------------------- 05 find */
export const Find: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("find").startFrame;
  const tRoot = wf("find", "root") - s0;
  const tDown = wf("find", "down") - s0;
  const tDis = wf("find", "disagree") - s0;
  const tMil = wf("find", "million") - s0;
  const tTw = wf("find", "twenty") - s0;
  // mismatch path: root -> L2#1 -> L1#2 -> leaf#5 (block B6)
  const path = [5, 2, 1, 0];
  const walkAt = [tDown + 18, tDown + 8, tDown - 2, tRoot - 4]; // level 0..3 turns red
  const st: StyleFn = (lvl, i) => {
    const onPath = path[lvl] === i;
    const red = onPath && f >= walkAt[lvl];
    const ok = !onPath && f >= tDis - 6 && lvl < 3 && (lvl === 2 || path[lvl + 1] === Math.floor(i / 2));
    const skipped = !onPath && !ok && f >= tDis;
    return { p: 1, col: red ? c.red : ok ? c.accent : undefined, glow: red ? 0.8 : ok ? 0.3 : 0, dim: skipped ? 0.8 : 0, label: red ? changedLabel(lvl, i) : undefined };
  };
  const lv = pop(f, tTw - 4, 190, 12);
  const levels = Math.round(lerp(4, 20, prog(f, tTw - 4, 16)));
  return (
    <>
      <Headline kicker="05 / FIND THE DIFF" title="Walk" accent="down" p={prog(f, 0, 12)} />
      <Tree st={st} />
      <Blocks p={() => 1} col={(i) => (i === 5 && f >= walkAt[0] ? c.red : undefined)} dim={(i) => (i !== 5 && f >= tDis ? 0.8 : 0)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1250, display: "flex", justifyContent: "center", gap: 16 }}>
        <Badge text={`1,048,576 BLOCKS`} col={c.text} p={pop(f, tMil - 4, 190, 12)} size={26} />
        <Badge text={`${levels} LEVELS DEEP`} col={c.accent} solid p={lv} size={26} />
      </div>
    </>
  );
};

/* ---------------------------------------------------------------------- 06 twist */
export const Twist: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("twist").startFrame;
  const tProve = wf("twist", "prove") - s0;
  const tInside = wf("twist", "inside") - s0;
  const tMil = wf("twist", "million") - s0;
  const tTw = wf("twist", "twenty") - s0;
  const tPath = wf("twist", "path") - s0;
  // prove leaf#2 (block B3): siblings needed = leaf#3, L1#0, L2#1
  const path = [2, 1, 0, 0];
  const sib = [3, 0, 1, -1];
  const st: StyleFn = (lvl, i) => {
    const onPath = path[lvl] === i;
    const isSib = sib[lvl] === i;
    const pathP = f >= tInside - 2 + (3 - lvl) * 3;
    const sibOn = f >= tTw - 2 + lvl * 4;
    return {
      p: 1,
      col: isSib && sibOn ? c.alt : onPath && f >= tInside ? c.accent : undefined,
      glow: isSib && sibOn ? 0.8 : onPath && pathP ? (f >= tPath - 4 ? 0.9 : 0.6) : 0,
      dim: f >= tMil - 4 && !onPath && !isSib ? 0.85 : 0,
    };
  };
  const dimOthers = prog(f, tMil - 4, 10);
  return (
    <>
      <Headline kicker="06 / THE TWIST" title="Prove it's" accent="inside" p={prog(f, 0, 12)} />
      <Tree st={st} />
      <Blocks p={() => 1} col={(i) => (i === 2 && f >= tProve ? c.accent : undefined)} dim={(i) => (i !== 2 ? dimOthers : 0)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 1250, display: "flex", justifyContent: "center", gap: 16 }}>
        <Badge text="SKIP 1,000,000 BLOCKS" col={c.muted} p={pop(f, tMil - 4, 190, 12)} size={26} />
        <Badge text="NEED 20 HASHES" col={c.alt} solid p={pop(f, tTw - 2, 190, 12)} size={26} />
      </div>
    </>
  );
};

/* ------------------------------------------------------------------------ outro */
export const Real: React.FC = () => {
  const s0 = sceneOf("real").startFrame;
  return (
    <RealCards
      kicker="07 / IN THE WILD"
      tagAt={wf("real", "repair") - s0}
      items={[
        { at: wf("real", "git") - s0, label: "GIT", sub: "tree objects", tag: "SHA HASH", code: [["$ ", c.muted], ["git cat-file -p ", c.text], ["HEAD^{tree}", c.accent]] },
        { at: wf("real", "bitcoin") - s0, label: "BITCOIN", sub: "block header", tag: "ROOT", code: [["header.", c.muted], ["merkle_root", c.accent]] },
        { at: wf("real", "cassandra") - s0, label: "CASSANDRA", sub: "anti-entropy", tag: "REPAIR", code: [["$ ", c.muted], ["nodetool ", c.text], ["repair", c.accent]] },
      ]}
    />
  );
};

export const Recap: React.FC = () => {
  const s0 = sceneOf("recap").startFrame;
  return (
    <RecapRows
      kicker="08 / RECAP"
      title="Four"
      accent="moves"
      rows={[
        { at: wf("recap", "hash") - s0, n: "1", t: "HASH THE BLOCKS", s: "one hash per data block", col: c.accent },
        { at: wf("recap", "pair") - s0, n: "2", t: "PAIR THEM UP", s: "hash pairs until one root", col: c.accent },
        { at: wf("recap", "compare") - s0, n: "3", t: "COMPARE THE ROOTS", s: "same root = same data", col: c.alt },
        { at: wf("recap", "walk") - s0, n: "4", t: "WALK DOWN THE MISMATCH", s: "~20 levels for a million", col: c.amber },
      ]}
    />
  );
};

export const Cta: React.FC = () => {
  const s0 = sceneOf("cta").startFrame;
  return <CtaScene kicker="09 / YOUR TURN" line1="Where would you" accent="use one?" typedText="Backup sync" tComment={wf("cta", "comment") - s0} tFollow={wf("cta", "follow") - s0} />;
};
