import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { eInOut, lerp, pop, prog } from "../../../lib";
import { sceneOf, wf } from "../timeline";
import { card, Mono, SceneTitle } from "../../../ui";

const c = brand.color;

/* ------------------------------------------------------------------ geometry */
const N = 12;
const BW = 70;
const BG = 7;
const BITS_X = (1080 - (N * BW + (N - 1) * BG)) / 2;
const BITS_Y = 860;
const BH = 96;
const bitX = (i: number) => BITS_X + i * (BW + BG);
const bitC = (i: number) => bitX(i) + BW / 2;

const INPUT = { x: 60, y: 420, w: 960, h: 118 };
const HW = 230;
const HY = 620;
const HH = 100;
const hashX = [100, 425, 750];

const DB = { x: 640, y: 1060, w: 300, h: 190 };

const HEX = "0123456789abcdef";
const scramble = (f: number, k: number) => HEX[Math.floor(Math.abs(Math.sin(Math.floor(f / 2) * 12.9898 + k * 78.233) * 43758.5453) * 16) % 16];

type Ev = { name: string; at: number; hashAt: number; res: number; idx: number[] };

export const Stage: React.FC = () => {
  const f = useCurrentFrame();
  const base = sceneOf("idea").startFrame;
  const A = (sc: string, w: string, n = 0) => wf(sc, w, n) - base;
  const sc = (id: string) => ({ s: sceneOf(id).startFrame - base, e: sceneOf(id).endFrame - base });

  /* anchors */
  const tBits = A("idea", "bits");
  const tZero = A("idea", "zero");
  const tMaya = A("add", "maya");
  const tThree = A("add", "three");
  const tFlip = A("add", "one", 1);
  const tSam = A("add", "sam");
  const tAlex = A("check", "alex");
  const tCHash = A("check", "hash");
  const tCZero = A("check", "zero");
  const tDef = A("check", "definitely");
  const tNoDb = A("check", "database");
  const tZoe = A("catch", "zoe");
  const tZThree = A("catch", "three");
  const tAlready = A("catch", "already");
  const tMaybe = A("catch", "maybe");
  const tMDb = A("maybe", "database");
  const tFree = A("maybe", "free");
  const tFalse = A("maybe", "false");
  const tNever = A("maybe", "never");

  const events: Ev[] = [
    { name: "maya", at: tMaya - 4, hashAt: tThree, res: tThree + 16, idx: [2, 5, 9] },
    { name: "sam", at: tSam - 4, hashAt: tSam + 4, res: tSam + 16, idx: [5, 7, 11] },
    { name: "alex", at: tAlex - 4, hashAt: tCHash, res: tCHash + 14, idx: [1, 5, 9] },
    { name: "zoe", at: tZoe - 4, hashAt: tZThree - 6, res: tZThree + 8, idx: [2, 7, 11] },
  ];
  let ev = -1;
  events.forEach((e, i) => { if (f >= e.at) ev = i; });
  const cur = ev >= 0 ? events[ev] : null;
  const typed = cur ? cur.name.slice(0, Math.max(0, Math.floor((f - cur.at) / 2.5))) : "";
  const caret = Math.floor(f / 8) % 2 === 0;
  const hashing = cur ? f >= cur.hashAt && f < cur.res : false;
  const resolved = cur ? f >= cur.res : false;

  /* which bits are 1 */
  const setAt: Record<number, number> = {};
  const mark = (idx: number[], at: number) => idx.forEach((i, k) => { if (setAt[i] === undefined) setAt[i] = at + k * 4; });
  mark([2, 5, 9], tFlip - 2);
  mark([5, 7, 11], tSam + 20);
  const isOne = (i: number) => setAt[i] !== undefined && f >= setAt[i];

  /* per-phase state */
  const isAdd = ev === 0 || ev === 1;
  const isCheck = ev === 2;
  const isZoe = ev === 3;
  const linesOn = cur && resolved ? prog(f, cur.res, 10) : 0;
  const lineColor = isCheck ? c.alt : isZoe ? c.amber : c.accent;

  const flowIn = prog(f, 0, 16);
  const bitsIn = (i: number) => prog(f, tBits - 6 + i * 2, 12);
  const zeroGlow = f >= tZero && f < tZero + 30 ? 1 - (f - tZero) / 30 : 0;

  /* verdicts */
  const noBadge = pop(f, tDef, 190, 12);
  const maybeBadge = pop(f, tMaybe, 190, 12);
  const fpBadge = pop(f, tFalse, 190, 12);
  const nfnBadge = pop(f, tNever, 190, 12);
  const dbIn = prog(f, tAlex, 14);
  const dbSkipped = f >= tNoDb && f < sc("catch").s;
  const beam = prog(f, tMDb - 4, 18, eInOut);
  const dbBusy = f >= tMDb + 10 && f < tFree;
  const dbFree = f >= tFree;
  const dbReads = f >= tMDb + 10 ? 1 : 0;

  const titles = [
    { id: "idea", kicker: "02 / THE IDEA", title: "Bloom", accent: "filter" },
    { id: "add", kicker: "03 / ADD A NAME", title: "Hash it,", accent: "flip bits" },
    { id: "check", kicker: "04 / CHECK A NAME", title: "Any zero?", accent: "No." },
    { id: "catch", kicker: "05 / THE CATCH", title: "All ones?", accent: "Maybe." },
    { id: "maybe", kicker: "06 / BE SURE", title: "Ask the", accent: "database" },
  ].map((t) => {
    const w = sc(t.id);
    const o = Math.min(prog(f, w.s, 8, (v) => v), 1 - prog(f, w.e - 8, 8, (v) => v));
    return { ...t, ...w, o };
  });

  const statusLabel = !cur ? "" : isAdd ? (resolved ? "ADDED" : "ADDING") : isCheck ? (f >= tDef ? "AVAILABLE" : "CHECKING") : f >= tFree ? "AVAILABLE" : f >= tMaybe ? "MAYBE TAKEN?" : "CHECKING";
  const statusColor = !cur ? c.muted : isAdd ? c.accent : isCheck ? (f >= tDef ? c.alt : c.muted) : f >= tFree ? c.alt : f >= tMaybe ? c.amber : c.muted;

  return (
    <>
      {titles.map((t) => t.o > 0.001 && (
        <div key={t.id} style={{ opacity: t.o }}>
          <SceneTitle kicker={t.kicker} title={t.title} accent={t.accent} at={t.s} />
        </div>
      ))}

      {/* ---- username field ---- */}
      <div style={{ position: "absolute", left: INPUT.x, top: INPUT.y, width: INPUT.w, height: INPUT.h, ...card(cur && f < cur.at + 16 ? 0.6 : 0), opacity: flowIn, display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 34px" }}>
        <div style={{ display: "flex", alignItems: "center", gap: 22 }}>
          <Mono size={26} spacing={4}>{isAdd ? "SIGN UP" : "USERNAME"}</Mono>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 56, color: c.text }}>
            {typed || <span style={{ color: ink(0.25) }}>{cur ? "" : "name"}</span>}
            <span style={{ display: "inline-block", width: 4, height: 50, marginLeft: 4, verticalAlign: "middle", background: caret ? c.accent : "transparent" }} />
          </span>
        </div>
        {statusLabel && (
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 28, letterSpacing: 2, color: statusColor, border: `2px solid ${statusColor}`, background: alpha(statusColor === c.muted ? c.accent : statusColor, 0.1), padding: "8px 18px", borderRadius: 12 }}>
            {statusLabel}
          </span>
        )}
      </div>

      {/* ---- three hash functions ---- */}
      {hashX.map((x, k) => {
        const p = prog(f, tThree - 10 + k * 3, 12);
        const shown = f >= tThree - 10 ? p : 0;
        const label = !cur ? `h${k + 1}()` : hashing ? `h${k + 1}→${scramble(f, k)}` : resolved ? `h${k + 1}→${cur.idx[k]}` : `h${k + 1}()`;
        const glow = hashing ? 1 : resolved && f < cur!.res + 20 ? 0.8 : 0;
        return (
          <div key={k} style={{ position: "absolute", left: x, top: HY, width: HW, height: HH, ...card(glow, lineColor), opacity: shown, transform: `translateY(${(1 - shown) * 20}px)`, display: "flex", alignItems: "center", justifyContent: "center" }}>
            <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: glow ? lineColor : c.text }}>{label}</span>
          </div>
        );
      })}
      {f >= tThree - 10 && (
        <div style={{ position: "absolute", left: 60, right: 60, top: HY - 44, textAlign: "center", opacity: prog(f, tThree - 4, 12) }}>
          <Mono size={22} spacing={4}>3 HASH FUNCTIONS · SAME NAME → SAME BITS</Mono>
        </div>
      )}

      {/* ---- lines hash -> bit ---- */}
      {cur && linesOn > 0 && (
        <svg style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 1920, pointerEvents: "none", overflow: "visible" }}>
          {cur.idx.map((b, k) => {
            const x1 = hashX[k] + HW / 2, y1 = HY + HH, x2 = bitC(b), y2 = BITS_Y - 8;
            const len = 600;
            return (
              <path key={k} d={`M ${x1} ${y1} C ${x1} ${y1 + 70}, ${x2} ${y2 - 70}, ${x2} ${y2}`} fill="none" stroke={lineColor} strokeWidth={4} strokeLinecap="round"
                strokeDasharray={len} strokeDashoffset={len * (1 - linesOn)} style={{ filter: `drop-shadow(0 0 8px ${lineColor})` }} />
            );
          })}
        </svg>
      )}

      {/* ---- bit array ---- */}
      <div style={{ position: "absolute", left: BITS_X, top: BITS_Y - 74, opacity: bitsIn(0) }}>
        <Mono size={22} spacing={4}>BIT ARRAY · {N} BITS</Mono>
      </div>
      {Array.from({ length: N }, (_, i) => {
        const one = isOne(i);
        const flipP = one ? pop(f, setAt[i], 220, 11) : 0;
        const hit = cur && resolved && cur.idx.includes(i) && !isAdd && (!isZoe || f >= tAlready - 6);
        const hitColor = isCheck ? (one ? c.alt : c.alt) : c.amber;
        const zeroHit = isCheck && hit && !one && f >= tCZero - 4;
        const glow = zeroHit ? 1 : hit ? 0.8 : one && f < setAt[i] + 24 ? 1 : zeroGlow * 0.5;
        const tint = zeroHit || hit ? hitColor : c.accent;
        const shake = zeroHit && f < tCZero + 12 ? Math.sin((f - tCZero) * 2.4) * 5 : 0;
        return (
          <div key={i}>
            <div style={{ position: "absolute", left: bitX(i), top: BITS_Y + BH + 10, width: BW, textAlign: "center", opacity: bitsIn(i) }}>
              <Mono size={22} color={hit ? hitColor : c.muted} weight={700}>{i}</Mono>
            </div>
            <div style={{
              position: "absolute", left: bitX(i) + shake, top: BITS_Y, width: BW, height: BH, ...card(glow, tint), borderRadius: 16,
              opacity: bitsIn(i), transform: `translateY(${(1 - bitsIn(i)) * 20}px) scale(${one ? lerp(0.8, 1, flipP) : 1})`,
              background: one ? alpha(c.accent, 0.22) : zeroHit ? alpha(c.alt, 0.18) : undefined,
              display: "flex", alignItems: "center", justifyContent: "center",
            }}>
              <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 46, color: one ? c.accent : zeroHit ? c.alt : ink(0.4) }}>{one ? "1" : "0"}</span>
            </div>
          </div>
        );
      })}

      {/* ---- verdict badges ---- */}
      {noBadge > 0 && isCheck && (
        <div style={{ position: "absolute", left: 60, top: 1100, opacity: noBadge, transform: `scale(${lerp(0.6, 1, noBadge)})`, transformOrigin: "0 50%" }}>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 40, color: c.alt, border: `2px solid ${c.alt}`, background: alpha(c.alt, 0.12), padding: "14px 24px", borderRadius: 16, letterSpacing: 1, lineHeight: 1.2 }}>
            DEFINITELY<br />NOT TAKEN
          </div>
        </div>
      )}
      {maybeBadge > 0 && isZoe && f < tFalse && (
        <div style={{ position: "absolute", left: 60, top: 1110, opacity: maybeBadge, transform: `scale(${lerp(0.6, 1, maybeBadge)})`, transformOrigin: "0 50%" }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 64, color: c.amber, border: `2px solid ${c.amber}`, background: alpha(c.amber, 0.12), padding: "10px 30px", borderRadius: 16 }}>MAYBE</span>
        </div>
      )}
      {fpBadge > 0 && (
        <div style={{ position: "absolute", left: 60, top: 1085, display: "flex", flexDirection: "column", gap: 16 }}>
          <span style={{ opacity: fpBadge, transform: `scale(${lerp(0.6, 1, fpBadge)})`, transformOrigin: "0 50%", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, color: c.amber, border: `2px solid ${c.amber}`, background: alpha(c.amber, 0.12), padding: "10px 20px", borderRadius: 14, alignSelf: "flex-start" }}>FALSE POSITIVE</span>
          {nfnBadge > 0 && (
            <span style={{ opacity: nfnBadge, transform: `scale(${lerp(0.6, 1, nfnBadge)})`, transformOrigin: "0 50%", fontFamily: brand.font.mono, fontWeight: 700, fontSize: 30, color: c.bg, background: c.accent, padding: "10px 20px", borderRadius: 14, alignSelf: "flex-start" }}>✓ NO FALSE NEGATIVES</span>
          )}
        </div>
      )}

      {/* ---- database ---- */}
      {dbIn > 0 && (
        <div style={{ position: "absolute", left: DB.x, top: DB.y, width: DB.w, height: DB.h, opacity: dbIn * (dbSkipped ? 0.4 : 1) }}>
          <svg width={DB.w} height={150} viewBox="0 0 300 150" style={{ position: "absolute", left: 0, top: 0 }}>
            {[0, 1, 2].map((r) => (
              <g key={r}>
                <path d={`M 70 ${28 + r * 38} v 30 a 80 18 0 0 0 160 0 v -30`} fill={alpha(dbBusy || dbFree ? c.alt : c.text, 0.08)} stroke={dbBusy ? c.alt : ink(0.4)} strokeWidth={3} />
              </g>
            ))}
            <ellipse cx={150} cy={28} rx={80} ry={18} fill={alpha(c.text, 0.06)} stroke={dbBusy ? c.alt : ink(0.4)} strokeWidth={3} />
          </svg>
          <div style={{ position: "absolute", left: 0, top: 150, width: DB.w, textAlign: "center" }}>
            <Mono size={22} spacing={3} color={dbSkipped ? c.muted : dbFree ? c.alt : c.muted}>
              {dbSkipped ? "DATABASE · SKIPPED" : dbFree ? "NOT FOUND · FREE" : `DATABASE · ${dbReads} READ`}
            </Mono>
          </div>
        </div>
      )}
      {beam > 0 && f < sc("maybe").e && (
        <svg style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 1920, pointerEvents: "none", overflow: "visible" }}>
          <path d={`M ${bitC(7)} ${BITS_Y + BH + 44} V 1010 H ${DB.x + DB.w / 2} V ${DB.y + 10}`} fill="none" stroke={c.amber} strokeWidth={5} strokeLinecap="round" strokeLinejoin="round"
            strokeDasharray={900} strokeDashoffset={900 * (1 - beam)} style={{ filter: `drop-shadow(0 0 10px ${c.amber})` }} />
        </svg>
      )}
    </>
  );
};
