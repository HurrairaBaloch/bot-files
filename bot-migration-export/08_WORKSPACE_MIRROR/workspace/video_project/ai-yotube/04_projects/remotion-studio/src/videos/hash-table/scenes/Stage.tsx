import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { clamp, eInOut, lerp, pop, prog } from "../../../lib";
import { sceneOf, wf } from "../timeline";
import { card, Mono, SceneTitle } from "../../../ui";

const c = brand.color;

/* ------------------------------------------------------------------ geometry */
const SLOT_W = 112;
const SLOT_GAP = 10;
const SLOT_H = 124;
const TABLE_X = (1080 - (8 * SLOT_W + 7 * SLOT_GAP)) / 2;
const ROW1_Y = 905;
const ROW2_Y = 1095;
const slotX = (i: number) => TABLE_X + (i % 8) * (SLOT_W + SLOT_GAP);
const slotY = (i: number) => (i < 8 ? ROW1_Y : ROW2_Y);
const slotC = (i: number) => ({ x: slotX(i) + SLOT_W / 2, y: slotY(i) + SLOT_H / 2 });

const KEY = { x: 60, y: 440, w: 250, h: 120 };
const HASH = { x: 400, y: 410, w: 290, h: 180 };
const IDX = { x: 770, y: 440, w: 250, h: 120 };
const IDX_C = { x: IDX.x + IDX.w / 2, y: IDX.y + IDX.h / 2 };

const HEX = "0123456789abcdef";
const scramble = (f: number, n = 4) =>
  Array.from({ length: n }, (_, i) => HEX[Math.floor(Math.abs(Math.sin(Math.floor(f / 2) * 12.9898 + i * 78.233) * 43758.5453) * 16) % 16]).join("");

/* --------------------------------------------------------------------- bits */
const Chip: React.FC<{ x: number; y: number; w: number; h: number; label: string; color?: string; glow?: number; scale?: number; size?: number; fill?: string }> = ({
  x, y, w, h, label, color = c.text, glow = 0, scale = 1, size = 40, fill,
}) => (
  <div
    style={{
      position: "absolute", left: x, top: y, width: w, height: h, transform: `scale(${scale})`, ...card(glow, color === c.text ? c.accent : color),
      background: fill ?? undefined, display: "flex", alignItems: "center", justifyContent: "center",
      borderColor: glow > 0 ? color : undefined,
    }}
  >
    <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, color, letterSpacing: 1 }}>{label}</span>
  </div>
);

const Arrow: React.FC<{ x1: number; x2: number; y: number; on: number; pulse?: number }> = ({ x1, x2, y, on, pulse = 0 }) => (
  <svg style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 1920, overflow: "visible", pointerEvents: "none" }}>
    <line x1={x1} y1={y} x2={lerp(x1, x2 - 12, on)} y2={y} stroke={pulse > 0 ? c.accent : ink(0.35)} strokeWidth={4} strokeLinecap="round" />
    <polygon points={`${x2},${y} ${x2 - 16},${y - 11} ${x2 - 16},${y + 11}`} fill={pulse > 0 ? c.accent : ink(0.35)} opacity={on} />
  </svg>
);

const Fly: React.FC<{ f: number; from: number; dur: number; a: { x: number; y: number }; b: { x: number; y: number }; label: string; color?: string; arc?: number }> = ({
  f, from, dur, a, b, label, color = c.accent, arc = 110,
}) => {
  const t = prog(f, from, dur, eInOut);
  if (f < from || f >= from + dur) return null;
  const x = lerp(a.x, b.x, t);
  const y = lerp(a.y, b.y, t) - Math.sin(Math.PI * t) * arc;
  return <Chip x={x - 56} y={y - 32} w={112} h={64} label={label} color={color} glow={1} size={30} fill={alpha(c.bg, 0.92)} scale={lerp(1.15, 1, t)} />;
};

/* --------------------------------------------------------------------- stage */
export const Stage: React.FC = () => {
  const f = useCurrentFrame();
  const base = sceneOf("idea").startFrame;
  const A = (sc: string, w: string, n = 0) => wf(sc, w, n) - base;
  const sc = (id: string) => ({ s: sceneOf(id).startFrame - base, e: sceneOf(id).endFrame - base });

  /* anchors */
  const tIdeaFn = A("idea", "function");

  const tAlex = A("hash", "alex", 0);
  const tHFn = A("hash", "function");
  const tH3 = A("hash", "three", 0);
  const tHSlot = A("hash", "slot");
  const tLand = tHSlot + 22;

  const tLAlex = A("lookup", "alex");
  const tLHash = A("lookup", "hash");
  const tLSame = A("lookup", "same", 0);
  const tLJump = A("lookup", "jump");
  const tLStep = A("lookup", "step");
  const tLConst = A("lookup", "constant");

  const tMaya = A("collision", "maya");
  const tCHash = A("collision", "hashes");
  const tC3 = A("collision", "three");
  const tCol = A("collision", "collision");
  const tMayaLand = tC3 + 20;

  const tChain = A("chain", "chaining");
  const tList = A("chain", "list");
  const tChAlex = A("chain", "alex");
  const tChMaya = A("chain", "maya");
  const tTwo = A("chain", "two");

  const tSeventy = A("resize", "seventy");
  const tDoubles = A("resize", "doubles");
  const tRehash = A("resize", "rehashes");
  const tFast = A("resize", "fast");
  const tMove = tRehash + 22;
  const tMoveDone = tMove + 26;

  /* hash-flow events: which key is up, and what the index box shows */
  const events = [
    { key: "alex", keyAt: tAlex, scr: tHFn, res: tH3 + 2, idx: "3" },
    { key: "alex", keyAt: tLAlex, scr: tLHash, res: tLSame + 4, idx: "3" },
    { key: "maya", keyAt: tMaya, scr: tCHash, res: tC3 + 2, idx: "3" },
    { key: "maya", keyAt: tRehash - 3, scr: tRehash, res: tRehash + 16, idx: "11" },
  ];
  let ev = -1;
  events.forEach((e, i) => { if (f >= e.keyAt) ev = i; });
  const cur = ev >= 0 ? events[ev] : null;
  const keyLabel = cur ? cur.key : "key";
  const keyPop = cur ? pop(f, cur.keyAt, 220, 12) : 1;
  const hashing = cur ? f >= cur.scr && f < cur.res : false;
  const idxLabel = !cur ? "?" : f < cur.scr ? "?" : f < cur.res ? scramble(f, 2) : cur.idx;
  const idxResolved = cur ? f >= cur.res : false;
  const idxPop = cur ? pop(f, cur.res, 240, 10) : 0;
  const hashGlow = (!cur && f >= tIdeaFn && f < tIdeaFn + 40) || hashing ? 1 : 0;
  const resolvedColor = cur && cur.idx === "11" ? c.alt : c.accent;

  const flowIn = prog(f, 0, 18);
  const modLabel = f >= tDoubles ? "% 16" : "% 8";

  /* table */
  const row2 = prog(f, tDoubles + 4, 18);
  const slotsIn = (i: number) => prog(f, 6 + (i % 8) * 2.4, 14);

  /* what sits in each slot */
  const alexIn = f >= tLand;
  const mayaLandedS3 = f >= tMayaLand && f < tChain + 6;
  const collided = f >= tCol && f < tChain;
  const chainOn = f >= tChain && f < tDoubles;
  const chainCollapse = prog(f, tDoubles, 14);
  const mayaInS11 = f >= tMoveDone;

  const s3Glow =
    f >= tLJump + 14 && f < tLStep + 40 ? 1 : collided ? 1 : chainOn ? 0.7 : 0;
  const s3Color = collided ? c.red : c.accent;
  const shake = f >= tCol && f < tCol + 14 ? Math.sin((f - tCol) * 2.6) * 7 : 0;
  const s11Glow = mayaInS11 && f < tMoveDone + 40 ? 1 : 0;

  /* beam (lookup) */
  const beam = prog(f, tLJump, 20, eInOut);
  const beamPath = `M ${IDX_C.x} ${IDX.y + IDX.h} V 770 H ${slotC(3).x} V ${ROW1_Y - 50}`;
  const beamLen = 2000;

  /* load bar */
  const loadIn = prog(f, A("resize", "table") - 6, 12);
  const fill70 = prog(f, tSeventy, 18);
  const dropTo35 = prog(f, tDoubles + 6, 22, eInOut);
  const loadShown = f >= tDoubles + 6 ? lerp(0.7, 0.35, dropTo35) : lerp(0.18, 0.7, fill70);
  const barColor = loadShown >= 0.69 ? c.amber : c.accent;
  const loadOut = 1 - prog(f, tFast - 4, 10, (t) => t);
  const fastBadge = pop(f, tFast, 180, 12);

  /* badges */
  const stepBadge = pop(f, tLStep, 190, 12);
  const constBadge = pop(f, tLConst, 190, 12);
  const colBadge = pop(f, tCol, 200, 11);
  const twoBadge = pop(f, tTwo, 190, 12);

  /* title swaps */
  const titles = [
    { id: "idea", kicker: "02 / THE IDEA", title: "Hash", accent: "table" },
    { id: "hash", kicker: "03 / STORE IT", title: "Hash it,", accent: "store it" },
    { id: "lookup", kicker: "04 / FIND IT", title: "Hash again,", accent: "find it" },
    { id: "collision", kicker: "05 / THE CATCH", title: "A", accent: "collision" },
    { id: "chain", kicker: "06 / FIX #1", title: "Use", accent: "chaining" },
    { id: "resize", kicker: "07 / FIX #2", title: "Grow &", accent: "re-hash" },
  ];

  const Slot = (i: number) => {
    const x = slotX(i);
    const y = slotY(i);
    const appear = i < 8 ? slotsIn(i) : row2;
    let glow = 0;
    let tint: string = c.accent;
    let content: React.ReactNode = null;
    let dx = 0;

    if (i === 3) {
      glow = s3Glow;
      tint = s3Color;
      dx = shake;
      if (chainOn) content = <Mono size={30} color={c.accent} weight={700}>alex</Mono>;
      else if (mayaLandedS3 && collided)
        content = (
          <div style={{ display: "flex", flexDirection: "column", gap: 6, alignItems: "center" }}>
            <Mono size={24} color={c.text} weight={700}>alex</Mono>
            <Mono size={24} color={c.red} weight={700}>maya</Mono>
          </div>
        );
      else if (mayaLandedS3) content = <Mono size={26} color={c.red} weight={700}>maya</Mono>;
      else if (alexIn) content = <Mono size={30} color={c.text} weight={700}>alex</Mono>;
    }
    if (i === 11 && mayaInS11) {
      glow = s11Glow;
      tint = c.alt;
      content = <Mono size={30} color={c.alt} weight={700}>maya</Mono>;
    }
    if (i === 3 && alexIn && !chainOn && !(mayaLandedS3 && collided) && !mayaLandedS3) content = <Mono size={30} color={c.text} weight={700}>alex</Mono>;

    return (
      <div key={i}>
        <div style={{ position: "absolute", left: x, top: y - 38, width: SLOT_W, textAlign: "center", opacity: appear }}>
          <Mono size={24} color={i === 3 && s3Glow > 0 ? tint : c.muted} weight={700}>{i}</Mono>
        </div>
        <div
          style={{
            position: "absolute", left: x + dx, top: y, width: SLOT_W, height: SLOT_H, ...card(glow, tint),
            opacity: appear, transform: `translateY(${(1 - appear) * 24}px)`, display: "flex", alignItems: "center", justifyContent: "center",
            background: glow > 0 ? `${tint}1f` : undefined,
          }}
        >
          {content}
        </div>
      </div>
    );
  };

  const titleWindows = titles.map((t) => {
    const w = sc(t.id);
    const o = Math.min(prog(f, w.s, 8, (v) => v), 1 - prog(f, w.e - 8, 8, (v) => v));
    return { ...t, ...w, o };
  });

  return (
    <>
      {titleWindows.map((t) => t.o > 0.001 && (
        <div key={t.id} style={{ opacity: t.o }}>
          <SceneTitle kicker={t.kicker} title={t.title} accent={t.accent} at={t.s} />
        </div>
      ))}

      {/* ---- flow: key -> hash() -> index ---- */}
      <div style={{ opacity: flowIn }}>
        <Chip x={KEY.x} y={KEY.y} w={KEY.w} h={KEY.h} label={keyLabel} color={cur ? c.text : c.muted} glow={cur && f < (cur?.keyAt ?? 0) + 18 ? 1 : 0} scale={lerp(0.9, 1, keyPop)} size={46} />
        <Arrow x1={KEY.x + KEY.w + 12} x2={HASH.x - 8} y={KEY.y + KEY.h / 2} on={prog(f, 4, 14)} pulse={hashing ? 1 : 0} />

        <div style={{ position: "absolute", left: HASH.x, top: HASH.y, width: HASH.w, height: HASH.h, ...card(hashGlow, c.accent), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 8 }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 54, color: hashGlow ? c.accent : c.text }}>
            {hashing ? scramble(f, 4) : "hash()"}
          </span>
          <Mono size={30} color={c.muted} weight={700}>{modLabel}</Mono>
        </div>

        <Arrow x1={HASH.x + HASH.w + 10} x2={IDX.x - 8} y={IDX.y + IDX.h / 2} on={prog(f, 8, 14)} pulse={hashing ? 1 : 0} />
        <Chip
          x={IDX.x} y={IDX.y} w={IDX.w} h={IDX.h} label={idxLabel} size={idxResolved ? 70 : 54}
          color={idxResolved ? resolvedColor : c.muted} glow={idxResolved ? 1 : 0} scale={idxResolved ? lerp(0.8, 1, idxPop) : 1}
          fill={idxResolved ? alpha(resolvedColor, 0.10) : undefined}
        />

        <div style={{ position: "absolute", left: KEY.x, top: 610, width: KEY.w, textAlign: "center" }}><Mono size={22}>KEY</Mono></div>
        <div style={{ position: "absolute", left: HASH.x, top: 610, width: HASH.w, textAlign: "center" }}><Mono size={22}>HASH FUNCTION</Mono></div>
        <div style={{ position: "absolute", left: IDX.x, top: 610, width: IDX.w, textAlign: "center" }}><Mono size={22}>INDEX</Mono></div>
      </div>

      {/* ---- load factor (resize scene) ---- */}
      {loadIn > 0 && loadOut > 0 && (
        <div style={{ position: "absolute", left: 60, right: 60, top: 680, opacity: loadIn * loadOut }}>
          <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 12 }}>
            <Mono size={26} spacing={5}>LOAD FACTOR</Mono>
            <Mono size={32} color={barColor} weight={700}>{Math.round(loadShown * 100)}%</Mono>
          </div>
          <div style={{ position: "relative", height: 26, borderRadius: 13, background: c.faint, overflow: "visible" }}>
            <div style={{ width: `${loadShown * 100}%`, height: "100%", borderRadius: 13, background: barColor, boxShadow: `0 0 24px ${barColor}88` }} />
            <div style={{ position: "absolute", left: "70%", top: -10, width: 3, height: 46, background: c.amber }} />
            <div style={{ position: "absolute", left: "70%", top: 42, transform: "translateX(-50%)" }}><Mono size={20} color={c.amber}>LIMIT 70%</Mono></div>
          </div>
        </div>
      )}
      {fastBadge > 0 && (
        <div style={{ position: "absolute", left: 60, right: 60, top: 715, display: "flex", justifyContent: "center", opacity: fastBadge, transform: `scale(${lerp(0.7, 1, fastBadge)})` }}>
          <div style={{ border: `2px solid ${c.accent}`, background: alpha(c.accent, 0.12), borderRadius: 22, padding: "14px 34px", boxShadow: `0 0 40px ${c.accentDim}`, display: "flex", gap: 22, alignItems: "center" }}>
            <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 56, color: c.accent }}>O(1)</span>
            <Mono size={26} color={c.accent} spacing={4}>STAYS FAST</Mono>
          </div>
        </div>
      )}

      {/* ---- table ---- */}
      <div style={{ position: "absolute", left: TABLE_X, top: ROW1_Y - 88, opacity: slotsIn(0) }}>
        <Mono size={22} spacing={4}>ARRAY OF BUCKETS · {f >= tDoubles + 4 ? 16 : 8} SLOTS</Mono>
      </div>
      {Array.from({ length: 8 }, (_, i) => Slot(i))}
      {row2 > 0 && Array.from({ length: 8 }, (_, i) => Slot(i + 8))}

      {/* ---- flying chips ---- */}
      <Fly f={f} from={tHSlot} dur={22} a={IDX_C} b={slotC(3)} label="alex" />
      <Fly f={f} from={tC3 - 2} dur={22} a={IDX_C} b={slotC(3)} label="maya" color={c.red} />
      <Fly f={f} from={tMove} dur={26} a={slotC(3)} b={slotC(11)} label="maya" color={c.alt} arc={70} />

      {/* ---- lookup beam + badges ---- */}
      {beam > 0 && f < tLConst + 60 && (
        <svg style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 1920, pointerEvents: "none", overflow: "visible" }}>
          <path d={beamPath} fill="none" stroke={c.accent} strokeWidth={5} strokeLinecap="round" strokeLinejoin="round"
            strokeDasharray={beamLen} strokeDashoffset={beamLen * (1 - beam)} style={{ filter: `drop-shadow(0 0 10px ${c.accent})` }} />
        </svg>
      )}
      {stepBadge > 0 && f < sc("lookup").e && (
        <div style={{ position: "absolute", left: 60, right: 60, top: 1085, display: "flex", gap: 22, justifyContent: "center", alignItems: "center" }}>
          <span style={{ opacity: stepBadge, transform: `scale(${lerp(0.6, 1, stepBadge)})`, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 44, color: c.bg, background: c.accent, padding: "10px 26px", borderRadius: 14 }}>1 STEP</span>
          {constBadge > 0 && (
            <span style={{ opacity: constBadge, transform: `scale(${lerp(0.6, 1, constBadge)})`, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: c.accent, border: `2px solid ${c.accent}`, padding: "8px 24px", borderRadius: 14 }}>
              O(1) · CONSTANT
            </span>
          )}
        </div>
      )}

      {/* ---- collision badge ---- */}
      {colBadge > 0 && f < tChain && (
        <div style={{ position: "absolute", left: slotC(3).x - 170, top: 1062, width: 340, display: "flex", justifyContent: "center", opacity: colBadge, transform: `scale(${lerp(0.6, 1, colBadge)})` }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 38, color: c.red, background: alpha(c.red, 0.14), border: `2px solid ${c.red}`, padding: "10px 26px", borderRadius: 14, letterSpacing: 2 }}>
            ! COLLISION
          </span>
        </div>
      )}

      {/* ---- chain ---- */}
      {f >= tChain && f < tDoubles + 14 && (
        <ChainNodes f={f} tList={tList} tChAlex={tChAlex} tChMaya={tChMaya} tTwo={tTwo} twoBadge={twoBadge} collapse={chainCollapse} />
      )}
    </>
  );
};

const ChainNodes: React.FC<{ f: number; tList: number; tChAlex: number; tChMaya: number; tTwo: number; twoBadge: number; collapse: number }> = ({
  f, tList, tChAlex, tChMaya, tTwo, twoBadge, collapse,
}) => {
  const x = slotX(3);
  const y1 = ROW1_Y + SLOT_H + 36;
  const y2 = y1 + 100;
  const n1 = pop(f, tChAlex - 4, 200, 12);
  const n2 = pop(f, tChMaya - 4, 200, 12);
  const link = prog(f, tChMaya - 12, 14);
  const stem = prog(f, tList, 12);
  const op = 1 - collapse;
  const hi = clamp((f - tTwo) / 10);
  return (
    <div style={{ opacity: op }}>
      <svg style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 1920, pointerEvents: "none", overflow: "visible" }}>
        <line x1={x + SLOT_W / 2} y1={ROW1_Y + SLOT_H} x2={x + SLOT_W / 2} y2={lerp(ROW1_Y + SLOT_H, y1, stem)} stroke={c.accent} strokeWidth={4} strokeLinecap="round" />
        <line x1={x + SLOT_W / 2} y1={y1 + 74} x2={x + SLOT_W / 2} y2={lerp(y1 + 74, y2, link)} stroke={c.accent} strokeWidth={4} strokeLinecap="round" />
      </svg>
      <Chip x={x} y={y1} w={SLOT_W} h={74} label="alex" size={28} color={c.text} glow={hi * 0.8} scale={lerp(0.6, 1, n1)} />
      <Chip x={x} y={y2} w={SLOT_W} h={74} label="maya" size={28} color={c.text} glow={hi * 0.8} scale={lerp(0.6, 1, n2)} />
      {twoBadge > 0 && (
        <div style={{ position: "absolute", left: x + SLOT_W + 40, top: y1 + 62, opacity: twoBadge, transform: `scale(${lerp(0.6, 1, twoBadge)})`, transformOrigin: "0 50%" }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 32, color: c.accent, border: `2px solid ${c.accent}`, background: alpha(c.accent, 0.12), padding: "8px 20px", borderRadius: 12 }}>
            2 CHECKS
          </span>
        </div>
      )}
    </div>
  );
};
