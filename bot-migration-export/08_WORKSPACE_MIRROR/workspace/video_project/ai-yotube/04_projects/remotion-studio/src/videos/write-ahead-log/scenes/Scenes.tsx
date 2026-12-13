import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { clamp, eInOut, lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { Badge, CtaScene, Headline, RealCards, RecapRows } from "../../../shared/Kit";
import { sceneOf, wf } from "../timeline";

const c = brand.color;

const Bolt: React.FC<{ size?: number; col?: string }> = ({ size = 44, col = c.red }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill={col}><path d="M13 2L3 14h7l-1 8 10-12h-7z" /></svg>
);

const Row: React.FC<{ lsn: number; sql: string; col?: string; p?: number; hi?: number; tag?: string }> = ({ lsn, sql, col, p = 1, hi = 0, tag }) => (
  <div style={{ display: "flex", alignItems: "center", gap: 20, padding: "8px 16px", borderRadius: 12, background: hi > 0 ? alpha(col ?? c.accent, 0.16 * hi) : ink(0.035), border: `1.5px solid ${hi > 0 ? alpha(col ?? c.accent, hi) : "transparent"}`, opacity: p, marginTop: 10, transform: `translateX(${(1 - p) * 60}px)` }}>
    <Mono size={24} color={c.muted} weight={700}>LSN {lsn}</Mono>
    <span style={{ fontFamily: brand.font.mono, fontSize: 30, color: col ?? c.text, flex: 1 }}>{sql}</span>
    {tag && <Mono size={22} color={col ?? c.accent} weight={700}>{tag}</Mono>}
  </div>
);

/* ---------------------------------------------------------------------- 01 hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("hook").startFrame;
  const tMid = wf("hook", "midwrite") - s0;
  const tThere = wf("hook", "there") - s0;
  const progW = f < tMid ? lerp(0.35, 0.62, clamp(f / tMid)) : 0.62;
  const cut = f >= tMid;
  const flash = cut ? Math.max(0, 1 - (f - tMid) / 14) : 0;
  const shake = flash * Math.sin(f * 1.8) * 7;
  const lost = pop(f, tMid, 200, 11);
  const q = pop(f, tThere - 4, 190, 12);
  return (
    <>
      <Headline kicker="01 / DATABASES" title="Power dies" accent="mid-write" p={1} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 470, ...card(cut ? 0.8 : 0.3, cut ? c.red : c.accent), padding: "28px 34px", transform: `translateX(${shake}px)` }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={24} spacing={4}>DATABASE · WRITING</Mono>
          <Mono size={26} color={cut ? c.red : c.accent} weight={700}>{Math.round(progW * 100)}%</Mono>
        </div>
        <div style={{ fontFamily: brand.font.mono, fontSize: 36, color: c.text, marginTop: 18 }}>UPDATE accounts</div>
        <div style={{ fontFamily: brand.font.mono, fontSize: 36, color: c.text }}>SET balance = <span style={{ color: c.accent }}>90</span></div>
        <div style={{ height: 18, borderRadius: 9, background: ink(0.08), overflow: "hidden", marginTop: 22 }}>
          <div style={{ width: `${progW * 100}%`, height: "100%", background: cut ? c.red : c.accent }} />
        </div>
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 860, display: "flex", justifyContent: "center", alignItems: "center", gap: 18, opacity: lost, transform: `scale(${lerp(1.4, 1, lost)})` }}>
        <Bolt size={56} />
        <Badge text="POWER LOST" col={c.red} solid size={40} />
      </div>
      <div style={{ position: "absolute", left: 200, right: 200, top: 1000, height: 200, ...card(q * 0.7), display: "flex", alignItems: "center", justifyContent: "center", gap: 20, opacity: q, transform: `scale(${lerp(0.8, 1, q)})` }}>
        <span style={{ fontFamily: brand.font.mono, fontSize: 44, color: c.text }}>balance =</span>
        <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 110, color: c.accent }}>?</span>
      </div>
      {flash > 0 && <AbsoluteFill style={{ background: alpha(c.red, 0.22 * flash) }} />}
    </>
  );
};

/* -------------------------------------------------------------------- 02 answer */
export const Answer: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("answer").startFrame;
  const tLog = wf("answer", "writeahead") - s0;
  const tChange = wf("answer", "change") - s0;
  const tFirst = wf("answer", "first") - s0;
  const logP = pop(f, tLog - 4, 170, 13);
  const tabP = pop(f, tLog + 4, 170, 13);
  const fly = prog(f, tChange - 4, 18, eInOut);
  const first = pop(f, tFirst - 2, 200, 11);
  return (
    <>
      <Headline kicker="02 / THE ANSWER" title="Write-ahead" accent="log" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 340, width: 400, top: 470, ...card(0.2), padding: "16px 20px", textAlign: "center", boxSizing: "border-box", opacity: prog(f, 4, 10) * (1 - prog(f, tChange + 14, 4)), transform: `translate(${fly * -260}px, ${fly * 268}px) scale(${lerp(1, 0.9, fly)})` }}>
        <span style={{ fontFamily: brand.font.mono, fontSize: 32, color: c.text }}>balance = <span style={{ color: c.accent }}>90</span></span>
      </div>
      <div style={{ position: "absolute", left: 60, top: 620, width: 440, height: 400, ...card(first * 0.8), padding: "26px 30px", opacity: logP, transform: `scale(${lerp(0.9, 1, logP)})` }}>
        <Mono size={26} color={c.accent} weight={700} spacing={4}>LOG</Mono>
        <div style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 40, color: c.text, marginTop: 6 }}>append only</div>
        <div style={{ height: 50, borderRadius: 10, marginTop: 14, background: fly >= 1 ? alpha(c.accent, 0.18) : ink(0.07), border: `1.5px solid ${fly >= 1 ? c.accent : "transparent"}`, display: "flex", alignItems: "center", paddingLeft: 14, opacity: f >= tChange + 14 ? 1 : 0.6 }}>
          {f >= tChange + 14 && <span style={{ fontFamily: brand.font.mono, fontSize: 28, color: c.accent }}>balance = 90</span>}
        </div>
        {[1, 2].map((i) => <div key={i} style={{ height: 34, borderRadius: 8, background: ink(0.07), marginTop: 14, width: `${90 - i * 10}%` }} />)}
      </div>
      <div style={{ position: "absolute", left: 580, top: 620, width: 440, height: 400, ...card(0), padding: "26px 30px", opacity: tabP * lerp(1, 0.5, first), transform: `scale(${lerp(0.9, 1, tabP)})` }}>
        <Mono size={26} color={c.muted} weight={700} spacing={4}>TABLE</Mono>
        <div style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 40, color: c.text, marginTop: 6 }}>the real data</div>
        <div style={{ display: "grid", gridTemplateColumns: "repeat(3, 1fr)", gap: 12, marginTop: 18 }}>
          {Array.from({ length: 6 }, (_, i) => <div key={i} style={{ height: 70, borderRadius: 10, background: ink(0.07) }} />)}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, top: 1060, width: 440, textAlign: "center" }}><Badge text="1 · FIRST" col={c.accent} solid p={first} size={30} /></div>
      <div style={{ position: "absolute", left: 580, top: 1060, width: 440, textAlign: "center" }}><Badge text="2 · LATER" col={c.muted} p={first} size={30} /></div>
    </>
  );
};

/* ----------------------------------------------------------------------- 03 why */
export const Why: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("why").startFrame;
  const tRandom = wf("why", "random") - s0;
  const tAdding = wf("why", "adding") - s0;
  const tSeq = wf("why", "sequential") - s0;
  const order = [13, 2, 21, 7, 17, 4, 23, 10];
  const hits = Math.max(0, Math.floor((f - tRandom) / 6) + 1);
  const fill = Math.max(0, Math.floor((f - tAdding) / 4) + 1);
  const seqP = pop(f, tSeq - 2, 200, 11);
  const topP = pop(f, 4, 170, 13);
  const botP = pop(f, tAdding - 6, 170, 13);
  const head = hits > 0 ? order[Math.min(hits, order.length) - 1] : -1;
  return (
    <>
      <Headline kicker="03 / WHY A LOG" title="Random vs" accent="sequential" p={prog(f, 0, 12)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 460, height: 360, ...card(0), padding: "22px 30px", opacity: topP }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={24} spacing={4}>TABLE PAGES ON DISK</Mono>
          <Badge text="RANDOM WRITES" col={c.amber} p={prog(f, tRandom, 10)} size={22} />
        </div>
        <div style={{ display: "grid", gridTemplateColumns: "repeat(8, 1fr)", gap: 12, marginTop: 22 }}>
          {Array.from({ length: 24 }, (_, i) => {
            const k = order.indexOf(i);
            const on = k >= 0 && k < hits;
            return <div key={i} style={{ height: 72, borderRadius: 10, background: on ? alpha(c.amber, 0.45) : ink(0.06), border: `2px solid ${i === head ? c.amber : "transparent"}`, boxShadow: i === head ? `0 0 22px ${alpha(c.amber, 0.7)}` : "none" }} />;
          })}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 860, height: 300, ...card(seqP * 0.8), padding: "22px 30px", opacity: botP, transform: `translateY(${(1 - botP) * 40}px)` }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={24} color={c.accent} weight={700} spacing={4}>THE LOG</Mono>
          <Badge text="ONE SEQUENTIAL WRITE" col={c.accent} solid p={seqP} size={22} />
        </div>
        <div style={{ display: "flex", gap: 8, marginTop: 30 }}>
          {Array.from({ length: 12 }, (_, i) => (
            <div key={i} style={{ flex: 1, height: 90, borderRadius: 8, background: i < fill ? alpha(c.accent, 0.5) : ink(0.06), boxShadow: i === fill - 1 ? `0 0 20px ${alpha(c.accent, 0.8)}` : "none" }} />
          ))}
        </div>
        <Mono size={24} color={c.muted} spacing={3} style={{ display: "block", marginTop: 20 }}>always adds to the end →</Mono>
      </div>
    </>
  );
};

/* -------------------------------------------------------- 04-05 append + commit */
export const Commit: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("append").startFrame;
  const c0 = sceneOf("commit").startFrame - s0;
  const tAppend = wf("append", "append") - s0;
  const tFlush = wf("append", "flush") - s0;
  const tFsync = wf("append", "fsync") - s0;
  const tCommitted = wf("commit", "committed") - s0;
  const tPages = wf("commit", "pages") - s0;
  const tLater = wf("commit", "later") - s0;
  const tBg = wf("commit", "background") - s0;
  const h1 = Math.min(prog(f, 0, 12), 1 - prog(f, c0 - 8, 8));
  const h2 = prog(f, c0, 10);
  const newRow = prog(f, tAppend - 4, 14);
  const flush = prog(f, tFlush, 20, eInOut);
  const synced = pop(f, tFsync + 6, 200, 11);
  const ok = pop(f, tCommitted - 2, 200, 11);
  const dirty = prog(f, tPages - 2, 10);
  const bg = interpolate(f, [tLater, tBg + 12], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <>
      <Headline kicker="04 / STEP 1 + 2" title="Log, then" accent="flush" p={h1} />
      <Headline kicker="05 / STEP 3" title="Then say" accent="committed" p={h2} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 460, ...card(newRow * 0.4), padding: "20px 26px", opacity: prog(f, 2, 10) }}>
        <Mono size={24} spacing={4}>LOG · IN MEMORY</Mono>
        <Row lsn={101} sql="INSERT order 7" />
        <Row lsn={102} sql="UPDATE stock" />
        <Row lsn={103} sql="UPDATE balance=90" col={c.accent} p={newRow} hi={newRow} tag={synced > 0.5 ? "ON DISK" : "NEW"} />
      </div>
      {/* flush arrow */}
      <svg width={1080} height={200} style={{ position: "absolute", left: 0, top: 760 }}>
        <line x1={280} y1={10} x2={280} y2={10 + 70 * flush} stroke={c.accent} strokeWidth={6} strokeLinecap="round" opacity={flush > 0 ? 1 : 0} />
        {flush > 0.95 && <polygon points="266,78 294,78 280,96" fill={c.accent} />}
      </svg>
      <div style={{ position: "absolute", left: 60, top: 870, width: 440, height: 150, ...card(synced * 0.8), padding: "18px 26px", opacity: pop(f, tFlush - 4, 170, 13) }}>
        <Mono size={24} spacing={4}>LOG FILE · DISK</Mono>
        <div style={{ display: "flex", alignItems: "center", gap: 16, marginTop: 14 }}>
          <span style={{ fontFamily: brand.font.mono, fontSize: 36, color: c.text }}>fsync()</span>
          <Badge text="✓ SAFE" col={c.accent} solid p={synced} size={24} />
        </div>
      </div>
      <div style={{ position: "absolute", left: 580, top: 870, width: 440, height: 150, ...card(ok * 0.8, c.alt), padding: "18px 26px", opacity: prog(f, 6, 10) }}>
        <Mono size={24} spacing={4}>APP</Mono>
        <div style={{ marginTop: 14 }}>
          {ok > 0 ? <Badge text="COMMITTED ✓" col={c.alt} solid p={ok} size={30} /> : <span style={{ fontFamily: brand.font.mono, fontSize: 34, color: c.muted }}>waiting{".".repeat(1 + (Math.floor(f / 8) % 3))}</span>}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 1060, height: 200, ...card(0), padding: "18px 26px", opacity: prog(f, c0 + 6, 12), boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={24} spacing={4}>TABLE PAGES</Mono>
          <Mono size={22} color={bg >= 1 ? c.accent : c.amber} weight={700}>{bg >= 1 ? "WRITTEN IN BACKGROUND" : dirty > 0 ? "DIRTY · WRITE LATER" : ""}</Mono>
        </div>
        <div style={{ display: "flex", gap: 12, marginTop: 18 }}>
          {Array.from({ length: 6 }, (_, i) => {
            const isD = i === 2;
            const col = isD ? (bg >= 1 ? c.accent : c.amber) : ink(0.2);
            return <div key={i} style={{ flex: 1, height: 64, borderRadius: 10, background: isD && dirty > 0 ? alpha(bg >= 1 ? c.accent : c.amber, 0.4) : ink(0.06), border: `2px solid ${isD && dirty > 0 ? col : "transparent"}` }} />;
          })}
        </div>
        <div style={{ height: 8, borderRadius: 4, background: ink(0.06), marginTop: 16, overflow: "hidden" }}>
          <div style={{ width: `${bg * 100}%`, height: "100%", background: c.amber }} />
        </div>
      </div>
    </>
  );
};

/* -------------------------------------------------------- 06-07 crash + replay */
export const Recovery: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("crash").startFrame;
  const r0 = sceneOf("replay").startFrame - s0;
  const tCuts = wf("crash", "cuts") - s0;
  const tStale = wf("crash", "stale") - s0;
  const tHalf = wf("crash", "half") - s0;
  const tReplays = wf("replay", "replays") - s0;
  const tCk = wf("replay", "checkpoint") - s0;
  const tBack = wf("replay", "back") - s0;
  const h1 = Math.min(prog(f, 0, 12), 1 - prog(f, r0 - 8, 8));
  const h2 = prog(f, r0, 10);
  const flash = f >= tCuts - 2 ? Math.max(0, 1 - (f - tCuts + 2) / 16) : 0;
  const lost = pop(f, tCuts - 2, 200, 11) * (1 - prog(f, r0 - 8, 8));
  const back = pop(f, tBack - 2, 200, 11);
  // pages: 0..7, stale: 1,4,6 ; torn: 3,5
  const stale = [1, 4, 6];
  const torn = [3, 5];
  const cursor = interpolate(f, [tCk, tBack], [0, 4], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const fixOrder = [1, 3, 4, 5, 6];
  const fixedN = f >= tCk ? Math.min(5, Math.floor(cursor * 1.25 + 0.001)) : 0;
  const ckP = pop(f, tReplays - 2, 180, 12);
  return (
    <>
      <Headline kicker="06 / THE CRASH" title="Power" accent="cuts" p={h1} />
      <Headline kicker="07 / RECOVERY" title="Replay the" accent="log" p={h2} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 450, height: 70, display: "flex", justifyContent: "center", alignItems: "center", gap: 16 }}>
        {lost > 0.01 && <><span style={{ opacity: lost }}><Bolt size={44} /></span><Badge text="POWER LOST" col={c.red} solid size={30} p={lost} /></>}
        {back > 0.01 && <Badge text="EVERY COMMIT IS BACK ✓" col={c.accent} solid size={30} p={back} />}
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 540, ...card(0), padding: "18px 26px" }}>
        <Mono size={24} spacing={4}>TABLE PAGES ON DISK</Mono>
        <div style={{ display: "grid", gridTemplateColumns: "repeat(4, 1fr)", gap: 14, marginTop: 16 }}>
          {Array.from({ length: 8 }, (_, i) => {
            const isS = stale.includes(i) && f >= tStale - 2;
            const isT = torn.includes(i) && f >= tHalf - 2;
            const fixed = fixOrder.indexOf(i) >= 0 && fixOrder.indexOf(i) < fixedN;
            const col = fixed ? c.accent : isT ? c.red : isS ? c.amber : ink(0.25);
            const label = fixed ? "✓ FIXED" : isT ? "TORN" : isS ? "STALE" : "OK";
            return (
              <div key={i} style={{ height: 96, borderRadius: 14, background: fixed || isS || isT ? alpha(fixed ? c.accent : isT ? c.red : c.amber, 0.18) : ink(0.05), border: `2px solid ${col}`, display: "flex", alignItems: "center", justifyContent: "center" }}>
                <Mono size={22} color={fixed ? c.accent : isT ? c.red : isS ? c.amber : c.muted} weight={700}>{label}</Mono>
              </div>
            );
          })}
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 880, height: 380, ...card(ckP * 0.5), padding: "16px 26px", opacity: ckP, transform: `translateY(${(1 - ckP) * 40}px)`, boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          <Mono size={24} color={c.accent} weight={700} spacing={4}>LOG ON DISK</Mono>
          <Mono size={22} color={c.muted}>replay →</Mono>
        </div>
        <div style={{ position: "relative" }}>
          <div style={{ display: "flex", alignItems: "center", gap: 14, marginTop: 10, opacity: pop(f, tCk - 2, 200, 12) }}>
            <div style={{ flex: 1, height: 3, background: c.alt }} />
            <Mono size={22} color={c.alt} weight={700} spacing={3}>LAST CHECKPOINT</Mono>
            <div style={{ flex: 1, height: 3, background: c.alt }} />
          </div>
          {["UPDATE stock", "UPDATE balance=90", "INSERT order 8", "UPDATE stock"].map((s, i) => (
            <Row key={i} lsn={102 + i} sql={s} col={cursor > i ? c.accent : undefined} hi={clamp(cursor - i)} tag={cursor > i + 0.9 ? "✓" : undefined} />
          ))}
        </div>
      </div>
      {flash > 0 && <AbsoluteFill style={{ background: alpha(c.red, 0.25 * flash) }} />}
      {f >= tCuts - 2 && f < r0 && <AbsoluteFill style={{ background: `rgba(0,0,0,${0.18 * (1 - prog(f, tCuts + 12, 20))})` }} />}
    </>
  );
};

/* --------------------------------------------------------------------- 08 twist */
export const Twist: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("twist").startFrame;
  const tForever = wf("twist", "forever") - s0;
  const tCk = wf("twist", "checkpoint") - s0;
  const tDisk = wf("twist", "disk") - s0;
  const tRec = wf("twist", "recycled") - s0;
  const n = Math.round(interpolate(f, [6, tForever, tForever + 24], [3, 5, 8], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }));
  const ck = pop(f, tCk - 2, 200, 11);
  const rec = prog(f, tRec - 2, 16, eInOut);
  const used = interpolate(f, [0, tForever + 24, tRec - 2, tRec + 14], [0.3, 0.92, 0.92, 0.45], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const flushP = pop(f, tDisk - 4, 200, 12);
  const CK_AT = 5; // checkpoint after segment 5
  return (
    <>
      <Headline kicker="08 / THE TWIST" title="It grows" accent="forever" p={prog(f, 0, 12)} />
      <Mono size={24} spacing={4} style={{ position: "absolute", left: 60, top: 470 }}>LOG SEGMENT FILES · POSTGRES DEFAULT 16 MB</Mono>
      <div style={{ position: "absolute", left: 60, right: 60, top: 520, display: "grid", gridTemplateColumns: "repeat(4, 1fr)", gap: 16 }}>
        {Array.from({ length: 8 }, (_, i) => {
          const p = i < n ? pop(f, i < 3 ? 0 : 6 + (i - 3) * 6, 200, 12) : 0;
          const old = i < CK_AT;
          const r = old ? rec : 0;
          return (
            <div key={i} style={{ height: 150, ...card(0, c.accent), display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", opacity: p * lerp(1, 0.35, r), transform: `scale(${lerp(0.7, 1, p)})`, border: `1.5px solid ${r > 0.5 ? c.alt : brand.t.cardBorder}` }}>
              <Mono size={26} color={r > 0.5 ? c.alt : c.text} weight={700}>{r > 0.5 ? "↻ REUSE" : `seg ${String(i + 1).padStart(2, "0")}`}</Mono>
              <Mono size={22} color={c.muted} style={{ marginTop: 6 }}>16 MB</Mono>
            </div>
          );
        })}
      </div>
      {/* checkpoint marker between segment 5 and 6 (row 2, between col 1 and 2) */}
      <div style={{ position: "absolute", left: 60 + 225 + 8 - 3, top: 690, width: 6, height: 150, background: c.alt, borderRadius: 3, opacity: ck, boxShadow: `0 0 20px ${alpha(c.alt, 0.8)}` }} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 880, display: "flex", justifyContent: "center", gap: 18 }}>
        <Badge text="CHECKPOINT" col={c.alt} solid p={ck} size={26} />
        <Badge text="PAGES → DISK" col={c.alt} p={flushP} size={26} />
        <Badge text="OLD FILES RECYCLED" col={c.accent} p={rec} size={26} />
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 990, ...card(0), padding: "22px 30px" }}>
        <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 14 }}>
          <Mono size={24} spacing={4}>DISK USED BY LOG</Mono>
          <Mono size={26} color={used > 0.8 ? c.red : c.accent} weight={700}>{Math.round(used * 100)}%</Mono>
        </div>
        <div style={{ height: 22, borderRadius: 11, background: ink(0.08), overflow: "hidden" }}>
          <div style={{ width: `${used * 100}%`, height: "100%", background: used > 0.8 ? c.red : used > 0.6 ? c.amber : c.accent }} />
        </div>
      </div>
    </>
  );
};

/* ------------------------------------------------------------------------ outro */
export const Real: React.FC = () => {
  const s0 = sceneOf("real").startFrame;
  return (
    <RealCards
      kicker="09 / IN THE WILD"
      tagAt={wf("real", "wal") - s0}
      items={[
        { at: wf("real", "postgres") - s0, label: "POSTGRES", sub: "the WAL", tag: "WAL", code: [["$PGDATA/", c.muted], ["pg_wal/", c.accent]] },
        { at: wf("real", "sqlite") - s0, label: "SQLITE", sub: "WAL mode", tag: "WAL", code: [["PRAGMA ", c.muted], ["journal_mode", c.text], ["=", c.muted], ["WAL", c.accent], [";", c.muted]] },
        { at: wf("real", "mysqls") - s0, label: "MYSQL INNODB", sub: "redo log", tag: "REDO", code: [["datadir/", c.muted], ["#innodb_redo/", c.accent]] },
      ]}
    />
  );
};

export const Recap: React.FC = () => {
  const s0 = sceneOf("recap").startFrame;
  return (
    <RecapRows
      kicker="10 / RECAP"
      title="Four"
      accent="steps"
      rows={[
        { at: wf("recap", "log") - s0, n: "1", t: "LOG IT FIRST", s: "append before touching tables", col: c.accent },
        { at: wf("recap", "flush") - s0, n: "2", t: "FLUSH IT", s: "fsync the log to disk", col: c.accent },
        { at: wf("recap", "say") - s0, n: "3", t: "SAY COMMITTED", s: "only after the flush", col: c.alt },
        { at: wf("recap", "replay") - s0, n: "4", t: "REPLAY AFTER A CRASH", s: "from the last checkpoint", col: c.amber },
      ]}
    />
  );
};

export const Cta: React.FC = () => {
  const s0 = sceneOf("cta").startFrame;
  return <CtaScene kicker="11 / YOUR TURN" line1="Which database" accent="do you use?" typedText="Postgres" tComment={wf("cta", "comment") - s0} tFollow={wf("cta", "follow") - s0} />;
};
