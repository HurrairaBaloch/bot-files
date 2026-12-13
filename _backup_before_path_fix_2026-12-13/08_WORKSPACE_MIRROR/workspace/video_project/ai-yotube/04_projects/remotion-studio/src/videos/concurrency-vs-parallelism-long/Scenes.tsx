import React from "react";
import { useCurrentFrame } from "remotion";
import { clamp, prog } from "../../lib";
import { Arrow, at, Bar, Big, C, Chip, Cook, Fade, I, Lane, Pill, Pop, Seg, slen, T, Tile, TONE, Tone, Win } from "./K";

// Visual-first fix: the earliest element of each scene pops ~4 frames after the headline (hook: visible at frame 0).
// Elements within 90 frames of the first one are blended toward their spoken word; later ones stay on the word.
const FIRST: Record<string, number> = {"hook": 50, "hook2": 70, "oneline": 49, "promise": 97, "task": 164, "core": 43, "kitchen": 62, "serial": 101, "second": 95, "map": 73, "switch": 26, "illusion": 30, "usewait": 65, "async": 66, "cpubound": 132, "matrix": 180, "threads": 87, "danger": 146, "race": 128, "which": 82, "recap": 118, "cta": 60};
const warp = (id: string, r: number) => {
  const E0 = FIRST[id];
  if (E0 === undefined) return r;
  const tgt = id === "hook" ? -6 : 4;
  const lead = E0 - tgt;
  return Math.round(r - lead * Math.max(0, 1 - (r - E0) / 90));
};
// Sparse scenes: reveal their elements in about 60 percent of the narration time, then hold them on screen.
const SCALE: Record<string, number> = { promise: 0.6, serial: 0.6, map: 0.6, switch: 0.6, illusion: 0.6, race: 0.6, which: 0.6, interview: 0.6 };
const A = (id: string) => (w: string, n = 0, fb = 0) => { const r = warp(id, at(id, w, n, fb)); return SCALE[id] ? Math.max(4, Math.round(r * SCALE[id])) : r; };
const ink = "#06141A";

/* 1 HOOK: one core, a hundred users */
export const Hook: React.FC = () => {
  const a = A("hook"); const L = slen("hook");
  const tU = -2, tA = a("answer", 0, L - 60);
  const users = Array.from({ length: 25 }, (_, i) => i);
  return (
    <>
      {users.map((i) => (
        <Pop key={i} at={tU + i * 1.2} x={180 + (i % 5) * 92} y={300 + Math.floor(i / 5) * 106}>
          <div style={{ width: 72, height: 72, borderRadius: 16, background: C.card2, border: `2px solid ${C.line}`, display: "flex", alignItems: "center", justifyContent: "center" }}><I.user s={44} c={C.soft} /></div>
        </Pop>
      ))}
      <Fade at={tU + 10} x={180} y={850}><T size={30} color={C.soft} mono>100 users click</T></Fade>
      {[0, 1, 2, 3, 4].map((i) => <Arrow key={i} x1={650} y1={336 + i * 106} x2={810} y2={560} at={tU + 14 + i * 2} color="#3A4560" w={3} />)}
      <Chip x={840} y={470} s={240} at={a("core", 0, 6)} label={"1 CORE"} busy={1} />
      {[0, 1, 2, 3, 4].map((i) => <Arrow key={i} x1={1110} y1={590} x2={1270} y2={336 + i * 106} at={tA - 6 + i * 2} color={C.green} w={3} />)}
      {users.map((i) => (
        <Pop key={i} at={tA + i * 1.4} x={1300 + (i % 5) * 92} y={300 + Math.floor(i / 5) * 106}>
          <div style={{ width: 72, height: 72, borderRadius: 16, background: `linear-gradient(180deg, ${TONE.green[0]}, ${TONE.green[1]})`, boxShadow: `0 0 20px ${C.green}55`, display: "flex", alignItems: "center", justifyContent: "center" }}><I.check s={42} c={ink} /></div>
        </Pop>
      ))}
      <Fade at={tA + 12} x={1300} y={850}><T size={30} color={C.green} mono>everyone gets an answer</T></Fade>
    </>
  );
};

/* 2 HOOK2 */
export const Hook2: React.FC = () => {
  const a = A("hook2");
  const f = useCurrentFrame();
  const tNot = a("not", 0, 60);
  const neq = f >= tNot;
  return (
    <>
      <Tile x={250} y={400} w={620} h={240} tone="cyan" at={a("concurrency", 0, 10)} label="CONCURRENCY" size={54} />
      <Tile x={1050} y={400} w={620} h={240} tone="purple" at={a("parallelism", 0, 70)} label="PARALLELISM" size={54} dark={false} />
      <Pop at={a("concurrency", 1, 50)} x={900} y={455}>
        <div style={{ width: 120, height: 120, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: "Inter", fontWeight: 800, fontSize: 110, color: neq ? C.red : C.soft, textShadow: neq ? `0 0 30px ${C.red}` : "none" }}>{neq ? "≠" : "="}</div>
      </Pop>
    </>
  );
};

/* 3 CONFUSE */
export const Confuse: React.FC = () => {
  const a = A("confuse");
  return (
    <>
      <Tile x={300} y={290} w={560} h={170} tone="cyan" at={2} label="CONCURRENCY" size={46} />
      <Tile x={1060} y={290} w={560} h={170} tone="purple" at={a("parallelism", 0, 20)} label="PARALLELISM" size={46} dark={false} />
      <Pill x={765} y={530} at={a("Both", 0, 60)} tone="yellow">Both = many tasks</Pill>
      <Win x={610} y={660} w={700} h={250} at={a("interviews", 0, 120)} title="interview.txt" border={C.red}>
        <T size={30} color={C.soft} w={700}>Q: What is the difference?</T>
        <div style={{ display: "flex", alignItems: "center", gap: 16, marginTop: 22 }}><I.x s={44} c={C.red} /><T size={34}>"They are the same thing"</T></div>
      </Win>
    </>
  );
};

/* 4 ONELINE */
const mini: Seg[] = [[0, .16, "cyan"], [.16, .3, "green"], [.3, .45, "purple"], [.45, .6, "cyan"], [.6, .76, "green"], [.76, .9, "purple"]];
export const Oneline: React.FC = () => {
  const a = A("oneline");
  const t1 = a("Concurrency", 0, 40), t2 = a("Parallelism", 0, 140);
  return (
    <>
      <Win x={150} y={230} w={780} h={620} at={t1} title="concurrency" border={C.cyan}>
        <T size={64} color={C.cyan}>DEALING</T>
        <T size={40} w={700} style={{ marginTop: 8 }}>with many tasks at once</T>
        <T size={24} color={C.soft} mono style={{ marginTop: 50 }}>1 worker, switching</T>
        <Lane x={0} y={300} w={700} segs={mini} a={t1 + 10} d={80} />
      </Win>
      <Win x={990} y={230} w={780} h={620} at={t2} title="parallelism" border={C.purple}>
        <T size={64} color={C.purple}>DOING</T>
        <T size={40} w={700} style={{ marginTop: 8 }}>many tasks at the same instant</T>
        <T size={24} color={C.soft} mono style={{ marginTop: 50 }}>many workers, together</T>
        <Lane x={0} y={260} w={700} h={52} segs={[[0, .95, "cyan"]]} a={t2 + 10} d={60} />
        <Lane x={0} y={330} w={700} h={52} segs={[[0, .95, "green"]]} a={t2 + 10} d={60} />
        <Lane x={0} y={400} w={700} h={52} segs={[[0, .95, "purple"]]} a={t2 + 10} d={60} />
      </Win>
    </>
  );
};

/* 5 PROMISE */
export const Promise_: React.FC = () => {
  const rows: [string, string, Tone, number][] = [["01", "Concurrency", "cyan", 4], ["02", "Parallelism", "purple", 22], ["03", "When to use each", "green", 40]];
  return (
    <>
      {rows.map(([n, t, tone, f], i) => (
        <Tile key={n} x={110 + i * 590} y={330} w={560} h={380} tone={tone} at={f} icon={<T size={110} color={tone === "purple" ? "#fff" : ink} mono>{n}</T>} label={t} size={44} dark={tone !== "purple"} />
      ))}
    </>
  );
};

/* 6 TASK */
export const Task: React.FC = () => {
  const a = A("task");
  const items: [React.FC<{ s?: number; c?: string }>, string, number][] = [[I.user, "Answer a user", a("answering", 0, 120)], [I.file, "Read a file", a("reading", 0, 150)], [I.photo, "Resize a photo", a("resizing", 0, 180)]];
  return (
    <>
      <Pill x={640} y={250} at={a("piece", 0, 50)} tone="purple" size={38}>Task = one piece of work</Pill>
      {items.map(([Ic, t, f], i) => (
        <Tile key={t} x={250 + i * 500} y={480} w={420} h={300} tone={(["cyan", "green", "purple"] as Tone[])[i]} at={f} icon={<Ic s={110} c={ink} />} label={t} size={34} dark />
      ))}
    </>
  );
};

/* 7 CORE */
export const Core: React.FC = () => {
  const a = A("core");
  const f = useCurrentFrame();
  const tS = a("stream", 0, 160);
  const ops = ["LOAD", "ADD", "STORE", "JUMP", "LOAD", "MUL", "STORE", "ADD"];
  return (
    <>
      <Chip x={300} y={420} s={260} at={a("core", 0, 20)} label="CPU CORE" busy={1} />
      <Fade at={a("processor", 0, 80)} x={230} y={760} style={{ width: 400, textAlign: "center" }}><T size={28} color={C.soft} w={700}>the part of the processor that runs instructions</T></Fade>
      <div style={{ position: "absolute", left: 700, top: 500, width: 1100, height: 120, overflow: "hidden", opacity: clamp((f - tS + 10) / 10) }}>
        {ops.map((o, i) => {
          const x = ((i * 190 - (f - tS) * 3) % 1520 + 1520) % 1520 - 200;
          return <div key={i} style={{ position: "absolute", left: x, top: 20, width: 160, height: 80, borderRadius: 12, background: `linear-gradient(180deg, ${TONE.cyan[0]}, ${TONE.cyan[1]})`, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: "JetBrains Mono", fontWeight: 700, fontSize: 28, color: ink }}>{o}</div>;
        })}
      </div>
      <Arrow x1={700} y1={560} x2={590} y2={560} at={tS} color={C.cyan} />
      <Pill x={830} y={700} at={tS + 10} tone="cyan" size={34}>1 core = 1 stream of instructions at a time</Pill>
    </>
  );
};

/* 8 KITCHEN */
export const Kitchen: React.FC = () => {
  const a = A("kitchen");
  const d: [React.FC<{ s?: number; c?: string }>, string, Tone, number][] = [[I.pot, "SOUP", "cyan", a("soup", 0, 80)], [I.bowl, "RICE", "green", a("rice", 0, 100)], [I.cup, "TEA", "purple", a("tea", 0, 120)]];
  return (
    <>
      <Cook x={300} y={360} at={a("cook", 0, 40)} s={260} label="YOU (1 cook)" />
      {d.map(([Ic, t, tone, f], i) => <Tile key={t} x={800 + i * 340} y={420} w={290} h={260} tone={tone} at={f} icon={<Ic s={110} />} label={t} size={40} />)}
    </>
  );
};

/* 9 SERIAL */
const serialSegs: Seg[] = [[0, .07, "cyan", "soup"], [.07, .33, "red", "wait…", true], [.33, .39, "cyan", "soup"], [.39, .46, "green", "rice"], [.46, .66, "red", "wait…", true], [.66, .71, "green", "rice"], [.71, 1, "purple", "tea"]];
const Legend: React.FC<{ y: number; at: number }> = ({ y, at: t }) => (
  <Fade at={t} x={460} y={y}>
    <div style={{ display: "flex", gap: 40 }}>
      {([["SOUP", "cyan"], ["RICE", "green"], ["TEA", "purple"], ["IDLE WAIT", "red"]] as [string, Tone][]).map(([l, tn]) => (
        <div key={l} style={{ display: "flex", alignItems: "center", gap: 12 }}><div style={{ width: 28, height: 28, borderRadius: 6, background: TONE[tn][1] }} /><T size={26} color={C.soft} mono>{l}</T></div>
      ))}
    </div>
  </Fade>
);
export const Serial: React.FC = () => {
  const a = A("serial"); const L = slen("serial");
  const t0 = a("soup", 0, 30);
  return (
    <>
      <Legend y={300} at={4} />
      <Lane x={420} y={480} w={1300} h={90} segs={serialSegs} a={t0} d={L - t0 - 30} label="1 COOK" />
      <Tile x={560} y={620} w={800} h={170} tone="cyan" at={4} label="1 COOK · ONE DISH AT A TIME" size={40} />
      <Pill x={700} y={860} at={a("wait", 0, L - 50)} tone="red" size={38}>Standing idle = wasted time</Pill>
    </>
  );
};

/* 10 JUGGLE */
const juggleSegs: Seg[] = [[0, .07, "cyan", "soup"], [.07, .24, "green", "rice"], [.24, .5, "purple", "tea"], [.5, .56, "cyan", "soup"], [.56, .62, "green", "rice"]];
export const Juggle: React.FC = () => {
  const a = A("juggle"); const L = slen("juggle");
  const t0 = a("Put", 0, 30);
  return (
    <>
      <Legend y={260} at={2} />
      <Lane x={420} y={400} w={1300} h={80} segs={serialSegs} a={0} d={1} full dim={0.35} label="ONE BY ONE" />
      <Lane x={420} y={560} w={1300} h={80} segs={juggleSegs} a={t0} d={(L - t0 - 20) / 0.62 * 0.62} label="SWITCHING" />
      <Pill x={1240} y={700} at={L - 22} tone="green" size={32}>Done much sooner</Pill>
    </>
  );
};

/* 11 CONCDEF */
export const Concdef: React.FC = () => {
  const a = A("concdef");
  const tP = a("progress", 0, 150);
  const d: [string, Tone, number][] = [["SOUP", "cyan", 0.7], ["RICE", "green", 0.45], ["TEA", "purple", 0.6]];
  return (
    <>
      <Big y={230} at={2} text="CONCURRENCY" tone="cyan" size={140} sub="many tasks in progress, one worker" />
      <Cook x={330} y={600} at={a("cook", 0, 60)} s={180} label="1 cook" />
      {d.map(([t, tone, to], i) => (
        <Pop key={t} at={tP + i * 4} x={720 + i * 360} y={640}>
          <div style={{ width: 320, height: 150, borderRadius: 18, background: C.card, border: `2px solid ${TONE[tone][2]}`, padding: 24, boxSizing: "border-box" }}>
            <T size={34} color={TONE[tone][2]} mono>{t}</T>
            <T size={22} color={C.soft} w={700} style={{ marginTop: 6 }}>in progress…</T>
          </div>
          <Bar x={24} y={110} w={272} a={tP} d={70} tone={tone} to={to} />
        </Pop>
      ))}
    </>
  );
};

/* 12 SECOND COOK */
export const Second: React.FC = () => {
  const a = A("second"); const L = slen("second");
  const f = useCurrentFrame();
  const t0 = a("soup", 0, 60), tS = a("same", 0, L - 70);
  const bandX = 420 + 1300 * clamp((tS - t0) / (L - t0 - 20));
  return (
    <>
      <Cook x={150} y={300} at={2} s={130} tone="cyan" />
      <Cook x={150} y={560} at={a("second", 0, 20)} s={130} tone="purple" />
      <Lane x={420} y={360} w={1300} h={86} segs={[[0, 1, "cyan", "SOUP"]]} a={t0} d={L - t0 - 20} label="COOK 1" />
      <Lane x={420} y={620} w={1300} h={86} segs={[[0, 1, "green", "RICE"]]} a={a("other", 0, t0)} d={L - t0 - 20} label="COOK 2" />
      {f >= tS && <div style={{ position: "absolute", left: bandX - 40, top: 320, width: 80, height: 430, borderRadius: 14, border: `3px solid ${C.yellow}`, background: `${C.yellow}22`, opacity: prog(f, tS, 8) }} />}
      <Pill x={bandX - 130} y={790} at={tS} tone="yellow" size={30}>same second</Pill>
    </>
  );
};

/* 13 PARDEF */
export const Pardef: React.FC = () => {
  const a = A("pardef");
  return (
    <>
      <Big y={230} at={2} text="PARALLELISM" tone="purple" size={140} sub="many workers, same instant" />
      <Cook x={640} y={600} at={a("workers", 0, 40)} s={170} tone="cyan" />
      <Cook x={880} y={600} at={a("workers", 0, 40) + 5} s={170} tone="purple" />
      <Cook x={1120} y={600} at={a("workers", 0, 40) + 10} s={170} tone="green" />
    </>
  );
};

/* 14 MAP */
export const MapS: React.FC = () => {
  const a = A("map");
  const tC = 4, tD = 16;
  return (
    <>
      <Cook x={230} y={230} at={tC} s={210} label="COOK" />
      <Arrow x1={470} y1={350} x2={690} y2={350} at={tC + 8} color={C.cyan} />
      <Chip x={730} y={250} s={210} at={tC + 10} label="CORE" />
      <Pop at={tD} x={230} y={580}><div style={{ display: "flex", gap: 18 }}><I.pot s={96} c={C.cyan} /><I.bowl s={96} c={C.green} /><I.cup s={96} c={C.purple} /></div></Pop>
      <Arrow x1={560} y1={640} x2={690} y2={640} at={tD + 8} color={C.cyan} />
      <Pop at={tD + 12} x={730} y={570}><div style={{ display: "flex", gap: 14 }}>{(["cyan", "green", "purple"] as Tone[]).map((t, i) => <div key={i} style={{ width: 130, height: 130, borderRadius: 16, background: `linear-gradient(180deg, ${TONE[t][0]}, ${TONE[t][1]})`, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: "JetBrains Mono", fontWeight: 700, fontSize: 28, color: ink }}>TASK</div>)}</div></Pop>
      <Pill x={1180} y={320} at={a("switching", 0, 130)} tone="cyan" size={32}>1 core switching = CONCURRENCY</Pill>
      <Pill x={1180} y={620} at={a("Many", 0, 180)} tone="purple" size={32}>many cores at once = PARALLELISM</Pill>
    </>
  );
};

/* 15 CONTEXT SWITCH */
export const Switch: React.FC = () => {
  const a = A("switch");
  const tSave = Math.min(a("saves", 0, 80), 14), tLoad = Math.min(a("loads", 0, 140), 40), tMs = a("milliseconds", 0, 190), tTh = a("thousandth", 0, 250);
  return (
    <>
      <Win x={170} y={300} w={520} h={300} at={tSave - 6} title="task A" border={C.cyan}>
        <T size={34}>Paused</T>
        <T size={26} color={C.soft} mono style={{ marginTop: 14 }}>saved: line 42</T>
        <Pop at={tSave + 6} x={330} y={140}><div style={{ padding: "8px 18px", borderRadius: 10, background: C.cyan, fontFamily: "JetBrains Mono", fontWeight: 700, fontSize: 24, color: ink }}>SAVED</div></Pop>
      </Win>
      <Chip x={830} y={340} s={240} at={2} label="CORE" busy={1} />
      <Arrow x1={700} y1={460} x2={800} y2={460} at={tSave} color={C.cyan} />
      <Arrow x1={1100} y1={460} x2={1210} y2={460} at={tLoad} color={C.purple} />
      <Win x={1230} y={300} w={520} h={300} at={tLoad - 6} title="task B" border={C.purple}>
        <T size={34}>Running</T>
        <T size={26} color={C.soft} mono style={{ marginTop: 14 }}>for a few ms</T>
        <Bar x={0} y={150} w={460} a={tLoad + 4} d={60} tone="purple" />
      </Win>
      <Pill x={760} y={700} at={tMs} tone="yellow" size={34}>a few milliseconds</Pill>
      <Fade at={tTh} x={0} y={820} style={{ width: 1920, textAlign: "center" }}><T size={40} color={C.soft} w={700}>1 millisecond = 1/1000 of a second</T></Fade>
    </>
  );
};

/* 16 ILLUSION */
const fine: Seg[] = Array.from({ length: 30 }, (_, i) => [i / 30, (i + 1) / 30, (["cyan", "green", "purple"] as Tone[])[i % 3]] as Seg);
export const Illusion: React.FC = () => {
  const a = A("illusion"); const L = slen("illusion");
  const tI = a("illusion", 0, L - 90);
  return (
    <>
      <Fade at={2} x={420} y={250}><T size={28} color={C.soft} mono>WHAT YOU SEE</T></Fade>
      {(["cyan", "green", "purple"] as Tone[]).map((t, i) => <Bar key={t} x={420} y={300 + i * 50} w={1300} h={26} a={6} d={L - 30} tone={t} />)}
      <Fade at={tI - 30} x={420} y={520}><T size={28} color={C.soft} mono>WHAT REALLY HAPPENS (1 core)</T></Fade>
      <Lane x={420} y={570} w={1300} h={80} segs={fine} a={tI - 30} d={L - tI + 10} />
      <Pop at={tI} x={760} y={730}><div style={{ padding: "16px 40px", border: `4px solid ${C.red}`, borderRadius: 14, transform: "rotate(-4deg)", fontFamily: "Inter", fontWeight: 800, fontSize: 52, color: C.red, letterSpacing: 4 }}>ILLUSION</div></Pop>
    </>
  );
};

/* 17 WAITING (web server + I/O) */
export const Waiting: React.FC = () => {
  const a = A("waiting"); const L = slen("waiting");
  const tU = Math.min(6, a("user", 0, 60)), tDb = a("database", 0, 120), tW = a("waits", 0, 160), tIO = a("I/O", 0, 220);
  return (
    <>
      <Tile x={200} y={330} w={260} h={220} tone="gray" at={tU} icon={<I.user s={90} c={C.text} />} label="USER" size={30} />
      <Arrow x1={480} y1={440} x2={760} y2={440} at={tU + 10} color={C.cyan} />
      <Fade at={tU + 10} x={520} y={385}><T size={22} color={C.soft} mono>"my orders?"</T></Fade>
      <Tile x={780} y={330} w={300} h={220} tone="cyan" at={a("server", 0, 40)} icon={<I.server s={90} />} label="SERVER" size={30} />
      <Arrow x1={1100} y1={440} x2={1380} y2={440} at={tDb} color={C.purple} />
      <Tile x={1400} y={330} w={300} h={220} tone="purple" at={tDb} icon={<I.db s={90} />} label="DATABASE" size={30} />
      <Pop at={tW} x={780} y={590}><div style={{ display: "flex", alignItems: "center", gap: 14, width: 300 }}><I.clock s={48} c={C.orange} /><T size={30} color={C.orange} mono>waiting…</T></div></Pop>
      <Bar x={780} y={660} w={300} a={tW} d={L - tW - 10} tone="orange" />
      <Pill x={540} y={780} at={tIO} tone="orange" size={32}>I/O = input / output: disk, network</Pill>
    </>
  );
};

/* 18 USE WAIT */
const noConc: Seg[] = [[0, .1, "cyan", "R1"], [.1, .4, "red", "idle", true], [.4, .48, "cyan", "R1"], [.48, .58, "green", "R2"], [.58, .88, "red", "idle", true], [.88, .96, "green", "R2"]];
const conc: Seg[] = [[0, .1, "cyan", "R1"], [.1, .2, "green", "R2"], [.2, .3, "purple", "R3"], [.3, .4, "yellow", "R4"], [.4, .48, "cyan", "R1"], [.48, .56, "green", "R2"], [.56, .64, "purple", "R3"], [.64, .72, "yellow", "R4"], [.72, .82, "cyan", "R5"], [.82, .92, "green", "R6"], [.92, 1, "purple", "R7"]];
export const Usewait: React.FC = () => {
  const a = A("usewait"); const L = slen("usewait");
  const t0 = a("waits", 0, 20);
  return (
    <>
      <Lane x={420} y={330} w={1300} h={80} segs={noConc} a={t0} d={L * 0.6} label="NO SWITCH" />
      <Lane x={420} y={520} w={1300} h={80} segs={conc} a={a("another", 0, t0 + 20)} d={L * 0.6} label="CONCURRENT" />
      <Pill x={420} y={680} at={a("wasted", 0, L * 0.55)} tone="green" size={32}>No time wasted</Pill>
      <Pill x={1000} y={680} at={a("thousands", 0, L - 50)} tone="cyan" size={32}>1 server, 1000s of users</Pill>
    </>
  );
};

/* 19 ASYNC */
export const Async: React.FC = () => {
  const a = A("async");
  const f = useCurrentFrame();
  const tAw = a("Await", 0, 170);
  const lines: [string, string][][] = [
    [["async ", C.purple], ["function ", C.purple], ["getOrders", C.cyan], ["(user) {", C.text]],
    [["  const ", C.purple], ["orders = ", C.text], ["await ", C.yellow], ["db.find(user);", C.text]],
    [["  return ", C.purple], ["orders;", C.text]],
    [["}", C.text]],
  ];
  const hl = f >= tAw;
  return (
    <>
      <Win x={230} y={260} w={1000} h={420} at={2} title="orders.js">
        {lines.map((ln, i) => (
          <div key={i} style={{ fontFamily: "JetBrains Mono", fontWeight: 500, fontSize: 38, lineHeight: "70px", whiteSpace: "pre", borderRadius: 8, background: hl && i === 1 ? `${C.yellow}1F` : "transparent", outline: hl && i === 1 ? `2px solid ${C.yellow}88` : "none" }}>
            {ln.map(([t, c], j) => <span key={j} style={{ color: c }}>{t}</span>)}
          </div>
        ))}
      </Win>
      <Win x={1300} y={300} w={420} h={340} at={tAw + 14} title="meanwhile" border={C.yellow}>
        <T size={30} w={700}>Task paused here.</T>
        <T size={30} w={700} color={C.cyan} style={{ marginTop: 14 }}>Other tasks run</T>
        <T size={30} w={700} style={{ marginTop: 14 }}>until the answer comes back.</T>
      </Win>
      <Pill x={420} y={760} at={a("JavaScript", 0, 80)} tone="purple" size={30}>JavaScript · Python · C# · and more</Pill>
    </>
  );
};

/* 20 CPU-BOUND */
export const Cpubound: React.FC = () => {
  const a = A("cpubound");
  const tP = a("photos", 0, 80), tM = a("model", 0, 120), tCB = a("CPU-bound", 0, 160);
  return (
    <>
      <Pop at={tP} x={200} y={280}>
        <div style={{ display: "grid", gridTemplateColumns: "repeat(6, 86px)", gap: 14 }}>
          {Array.from({ length: 24 }, (_, i) => <div key={i} style={{ width: 86, height: 70, borderRadius: 10, background: C.card2, border: `2px solid ${C.line}`, display: "flex", alignItems: "center", justifyContent: "center" }}><I.photo s={40} c={C.cyan} /></div>)}
        </div>
        <T size={28} color={C.soft} mono style={{ marginTop: 18 }}>1,000 photos to resize</T>
      </Pop>
      <Tile x={980} y={290} w={300} h={260} tone="purple" at={tM} icon={<I.brain s={100} c="#fff" />} label="TRAIN A MODEL" size={26} dark={false} />
      <Pop at={tCB} x={1360} y={300}>
        <div style={{ width: 360, height: 240, borderRadius: 20, background: C.card, border: `3px solid ${C.orange}`, boxShadow: `0 0 40px ${C.orange}40`, padding: 26, boxSizing: "border-box" }}>
          <T size={40} color={C.orange} mono>CPU-BOUND</T>
          <T size={26} color={C.soft} w={700} style={{ marginTop: 10 }}>just calculating, no waiting</T>
        </div>
      </Pop>
      <Fade at={a("processor", 0, 220)} x={980} y={640}><T size={34} w={700}>speed limit = <span style={{ color: C.orange }}>the processor</span></T></Fade>
      <Bar x={980} y={710} w={740} h={34} a={a("processor", 0, 220)} d={30} tone="orange" />
    </>
  );
};

/* 21 NO HELP */
const sw: Seg[] = Array.from({ length: 8 }, (_, i) => [[i / 8, i / 8 + 0.11, (i % 2 ? "green" : "cyan") as Tone, i % 2 ? "B" : "A"] as Seg, [i / 8 + 0.11, (i + 1) / 8, "red" as Tone, undefined, false] as Seg]).flat();
export const Nohelp: React.FC = () => {
  const a = A("nohelp"); const L = slen("nohelp");
  return (
    <>
      <Chip x={180} y={380} s={180} at={2} label="1 CORE" tone="orange" busy={1} />
      <Lane x={480} y={430} w={1260} h={90} segs={sw} a={10} d={L - 30} />
      <Pill x={480} y={600} at={a("busy", 0, 80)} tone="orange" size={30}>100% busy already</Pill>
      <Pill x={1000} y={600} at={a("switch", 0, 140)} tone="red" size={30}>red = switch cost</Pill>
    </>
  );
};

/* 22 SPLIT */
export const Split: React.FC = () => {
  const a = A("split"); const L = slen("split");
  const tG = a("groups", 0, 80), tC = a("core", 0, 130), tF = a("four", 2, L - 50);
  return (
    <>
      <Tile x={150} y={440} w={240} h={170} tone="gray" at={2} icon={<I.photo s={60} c={C.text} />} label="1,000" size={34} />
      {[0, 1, 2, 3].map((i) => <Arrow key={i} x1={400} y1={525} x2={540} y2={300 + i * 160} at={tG + i * 2} color={C.soft} w={3} />)}
      {[0, 1, 2, 3].map((i) => <Tile key={i} x={560} y={260 + i * 160} w={160} h={90} tone={(["cyan", "green", "purple", "yellow"] as Tone[])[i]} at={tG + 6 + i * 3} label="250" size={30} />)}
      {[0, 1, 2, 3].map((i) => <Lane key={i} x={1000} y={265 + i * 160} w={720} h={80} segs={[[0, 1, (["cyan", "green", "purple", "yellow"] as Tone[])[i], "resizing"]]} a={tC + 10} d={L - tC - 40} label={`CORE ${i + 1}`} />)}
      <Pill x={1210} y={930} at={tF} tone="green" size={34}>up to 4x faster</Pill>
    </>
  );
};

/* 23 UP TO */
export const Upto: React.FC = () => {
  const a = A("upto");
  const tS = a("splitting", 0, 40), tC = a("cannot", 0, 140);
  const W = 1300, X = 420;
  return (
    <>
      <Lane x={X} y={300} w={W} h={70} segs={[[0, 1, "gray", "1 core: all the work"]]} a={0} d={1} full label="1 CORE" />
      <Lane x={X} y={470} w={W} h={70} segs={[[0, .25, "cyan", "ideal: 1/4"]]} a={0} d={1} full label="IDEAL 4x" />
      <Lane x={X} y={640} w={W} h={70} segs={[[0, .06, "orange", "split"], [.06, .31, "cyan", "4 cores"], [.31, .37, "orange", "join"], [.37, .47, "red", "can't split"]]} a={tS} d={Math.max(30, (tC - tS) / 0.47)} label="REAL" showHead={false} />
      <Pill x={X} y={790} at={tS + 20} tone="orange" size={30}>splitting + joining take time</Pill>
      <Pill x={X + 600} y={790} at={tC} tone="red" size={30}>some parts can't be split</Pill>
    </>
  );
};

/* 24 MATRIX */
export const Matrix: React.FC = () => {
  const a = A("matrix");
  const cells: [string, string, Tone, number][] = [
    ["1 core · 1 task", "NEITHER", "gray", a("neither", 0, 60)],
    ["1 core · many tasks", "CONCURRENCY", "cyan", a("concurrency", 0, 120)],
    ["many cores · 1 big job", "PARALLELISM", "purple", a("parallelism", 0, 180)],
    ["many cores · many tasks", "BOTH", "green", a("both", 0, 240)],
  ];
  return (
    <>
      {cells.map(([top, big, tone, f], i) => (
        <Pop key={big} at={f} x={300 + (i % 2) * 680} y={230 + Math.floor(i / 2) * 370}>
          <div style={{ width: 640, height: 330, borderRadius: 22, background: C.card, border: `3px solid ${TONE[tone][2]}`, boxShadow: `0 0 40px ${TONE[tone][2]}30`, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 20 }}>
            <T size={34} color={C.soft} w={700}>{top}</T>
            <T size={64} color={TONE[tone][2]}>{big}</T>
          </div>
        </Pop>
      ))}
      <Fade at={a("servers", 0, 300)} x={0} y={990} style={{ width: 1920, textAlign: "center" }}><T size={30} color={C.soft} w={700}>most modern servers = both</T></Fade>
    </>
  );
};

/* 25 THREADS */
export const Threads: React.FC = () => {
  const a = A("threads");
  const t1 = a("one", 1, 140), tM = a("many", 1, 200);
  return (
    <>
      <Win x={710} y={230} w={500} h={330} at={a("thread", 0, 20)} title="your program">
        {(["cyan", "green", "purple"] as Tone[]).map((t, i) => <Tile key={t} x={0} y={i * 85} w={440} h={66} tone={t} at={a("line", 0, 60) + i * 4} label={`THREAD ${i + 1}`} size={26} />)}
      </Win>
      <Arrow x1={760} y1={580} x2={520} y2={680} at={t1} color={C.cyan} />
      <Chip x={350} y={700} s={150} at={t1 + 6} label="1 CORE" />
      <Pill x={250} y={900} at={t1 + 14} tone="cyan" size={28}>concurrency</Pill>
      <Arrow x1={1160} y1={580} x2={1400} y2={680} at={tM} color={C.purple} />
      {[0, 1, 2].map((i) => <Chip key={i} x={1250 + i * 170} y={720} s={120} at={tM + 6 + i * 3} label="CORE" tone="purple" />)}
      <Pill x={1380} y={900} at={tM + 14} tone="purple" size={28}>parallelism</Pill>
    </>
  );
};

/* 26 DANGER */
export const Danger: React.FC = () => {
  const a = A("danger");
  const f = useCurrentFrame();
  const tR = a("race", 0, 80), tS = a("same", 0, 160);
  const shake = f > tS ? Math.sin(f * 1.6) * 6 * clamp((f - tS) / 6) : 0;
  return (
    <>
      <Tile x={250} y={330} w={300} h={180} tone="cyan" at={a("two", 0, 120)} label="TASK A" size={38} />
      <Tile x={250} y={600} w={300} h={180} tone="green" at={a("two", 0, 120) + 5} label="TASK B" size={38} />
      <Arrow x1={570} y1={420} x2={820} y2={520} at={tS - 8} color={C.cyan} />
      <Arrow x1={570} y1={690} x2={820} y2={590} at={tS - 8} color={C.green} />
      <div style={{ position: "absolute", left: 840 + shake, top: 450 }}>
        <Tile x={0} y={0} w={320} h={210} tone={f > tS ? "red" : "gray"} at={a("data", 0, 140)} label="SHARED DATA" size={30} />
      </div>
      <Pop at={tR} x={1260} y={430}><div style={{ padding: "18px 40px", border: `4px solid ${C.red}`, borderRadius: 14, transform: "rotate(-3deg)", fontFamily: "Inter", fontWeight: 800, fontSize: 48, color: C.red }}>RACE CONDITION</div></Pop>
      <Fade at={a("first", 0, 230)} x={1290} y={600}><T size={36} color={C.soft} w={700}>result = who goes first?</T></Fade>
    </>
  );
};

/* 27 RACE example */
export const Race: React.FC = () => {
  const a = A("race");
  const f = useCurrentFrame();
  const rows: [string, string, number][] = [["read → 5", "read → 5", a("says", 0, 30)], ["5 + 1 = 6", "5 + 1 = 6", a("add", 0, 60)], ["write 6", "write 6", a("write", 0, 90)]];
  const tWrong = a("7", 0, 120), tLock = a("lock", 0, 170);
  const locked = f >= tLock;
  const val = locked ? "7" : f >= rows[2][2] ? "6" : "5";
  return (
    <>
      <Fade at={2} x={200} y={240}><T size={44} color={C.cyan} mono>TASK A</T></Fade>
      <Fade at={2} x={730} y={240}><T size={44} color={C.green} mono>TASK B</T></Fade>
      {rows.map(([l, r, t], i) => (
        <React.Fragment key={i}>
          <Fade at={Math.min(t, 4 + i * 8)} x={200} y={320 + i * 120}><div style={{ width: 480, padding: "20px 26px", borderRadius: 14, background: `linear-gradient(180deg, ${TONE.cyan[0]}, ${TONE.cyan[1]})`, fontFamily: "JetBrains Mono", fontWeight: 700, fontSize: 38, color: ink, opacity: locked ? 0.35 : 1 }}>{l}</div></Fade>
          <Fade at={Math.min(t, 4 + i * 8) + 3} x={730} y={320 + i * 120}><div style={{ width: 480, padding: "20px 26px", borderRadius: 14, background: `linear-gradient(180deg, ${TONE.green[0]}, ${TONE.green[1]})`, fontFamily: "JetBrains Mono", fontWeight: 700, fontSize: 38, color: ink, opacity: locked ? 0.35 : 1 }}>{r}</div></Fade>
        </React.Fragment>
      ))}
      <Pop at={2} x={1290} y={290}>
        <div style={{ width: 380, height: 300, borderRadius: 24, background: C.card, border: `4px solid ${locked ? C.green : f >= tWrong ? C.red : C.line}`, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", boxShadow: `0 0 40px ${locked ? C.green : f >= tWrong ? C.red : "#000"}44` }}>
          <T size={30} color={C.soft} mono>counter</T>
          <T size={150} color={locked ? C.green : f >= tWrong ? C.red : C.text}>{val}</T>
        </div>
      </Pop>
      <Fade at={tWrong} x={1290} y={620}><T size={32} color={C.red} w={800}>should be 7: 1 update lost</T></Fade>
      <Pop at={tLock} x={200} y={760}>
        <div style={{ display: "flex", alignItems: "center", gap: 22, padding: "20px 34px", borderRadius: 18, background: `${C.green}1A`, border: `3px solid ${C.green}` }}>
          <I.lock s={64} c={C.green} />
          <T size={34}>LOCK: one task at a time → A: 5→6, then B: 6→7</T>
        </div>
      </Pop>
    </>
  );
};

/* 28 WHICH */
export const Which: React.FC = () => {
  const t1 = 4, t2 = 60;
  return (
    <>
      <Win x={170} y={240} w={760} h={600} at={t1} title="tasks that wait" border={C.cyan}>
        <div style={{ display: "flex", gap: 30 }}><I.globe s={120} c={C.cyan} /><I.db s={120} c={C.cyan} /><I.file s={120} c={C.cyan} /></div>
        <T size={36} color={C.soft} w={700} style={{ marginTop: 16 }}>network · database · files</T>
        <Tile x={0} y={230} w={700} h={230} tone="cyan" at={t1 + 8} label="CONCURRENCY" sub="async code" size={52} />
      </Win>
      <Win x={990} y={240} w={760} h={600} at={t2} title="heavy math" border={C.purple}>
        <div style={{ display: "flex", gap: 30 }}><I.photo s={120} c={C.purple} /><I.brain s={120} c={C.purple} /></div>
        <T size={36} color={C.soft} w={700} style={{ marginTop: 16 }}>photos · video · models</T>
        <Tile x={0} y={230} w={700} h={230} tone="purple" at={t2 + 8} label="PARALLELISM" sub="spread across cores" size={52} dark={false} />
      </Win>
    </>
  );
};

/* 29 INTERVIEW */
export const Interview: React.FC = () => {
  const col = (x: number, tone: Tone, title: string, word: string, rows: string[], t: number) => (
    <Win x={x} y={220} w={780} h={720} at={t} title={title.toLowerCase()} border={TONE[tone][2]}>
      <Tile x={0} y={0} w={724} h={150} tone={tone} at={t + 4} label={title.toUpperCase()} sub={`is about ${word}`} size={48} dark={tone !== "purple"} />
      {rows.map((r, i) => (
        <Fade key={i} at={t + 16 + i * 34} x={10} y={200 + i * 130}>
          <div style={{ display: "flex", alignItems: "center", gap: 20, width: 700 }}><I.check s={56} c={TONE[tone][2]} /><T size={42} w={700}>{r}</T></div>
        </Fade>
      ))}
    </Win>
  );
  return (
    <>
      {col(150, "cyan", "Concurrency", "structure", ["Many tasks at once", "By switching between them", "Helps with waiting"], 4)}
      {col(990, "purple", "Parallelism", "execution", ["Same instant", "On many cores", "Helps with heavy work"], 90)}
    </>
  );
};

/* 30 RECAP */
export const Recap: React.FC = () => {
  const a = A("recap");
  const rows: [string, Tone, number][] = [
    ["1 cook switching dishes = concurrency", "cyan", a("One", 0, 30)],
    ["Many cooks together = parallelism", "purple", a("Many", 0, 90)],
    ["Waiting tasks → concurrency", "cyan", a("Waiting", 0, 150)],
    ["Heavy tasks → parallelism", "purple", a("Heavy", 0, 200)],
    ["Shared data → use a lock", "green", a("share", 0, 250)],
  ];
  return (
    <>
      {rows.map(([t, tone, f], i) => (
        <Pop key={i} at={f} x={420} y={220 + i * 150}>
          <div style={{ width: 1080, height: 120, borderRadius: 18, background: C.card, border: `2px solid ${TONE[tone][2]}`, display: "flex", alignItems: "center", gap: 30, padding: "0 34px", boxSizing: "border-box" }}>
            <T size={44} color={TONE[tone][2]} mono>{`0${i + 1}`}</T><T size={40}>{t}</T>
          </div>
        </Pop>
      ))}
    </>
  );
};

/* 31 CTA */
export const Cta: React.FC = () => {
  const a = A("cta");
  return (
    <>
      <Pop at={a("subscribe", 0, 40)} x={760} y={300}>
        <div style={{ width: 400, height: 110, borderRadius: 999, background: "linear-gradient(180deg,#FF6B81,#E11D48)", boxShadow: "0 0 50px #E11D4877", display: "flex", alignItems: "center", justifyContent: "center", fontFamily: "Inter", fontWeight: 800, fontSize: 48, color: "#fff" }}>SUBSCRIBE</div>
      </Pop>
      <Fade at={a("ByteCode", 0, 60)} x={0} y={450} style={{ width: 1920, textAlign: "center" }}><T size={44}>ByteCode Media</T><T size={30} color={C.soft} w={700} style={{ marginTop: 10 }}>simple explanations for developers</T></Fade>
      <Fade at={a("next", 0, 120)} x={0} y={650} style={{ width: 1920, textAlign: "center" }}><T size={34} color={C.purple}>Watch next: how Git really works →</T></Fade>
    </>
  );
};
