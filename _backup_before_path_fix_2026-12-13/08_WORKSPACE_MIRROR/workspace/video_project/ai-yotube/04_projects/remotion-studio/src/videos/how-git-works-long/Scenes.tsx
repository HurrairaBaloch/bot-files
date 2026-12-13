import React from "react";
import { useCurrentFrame } from "remotion";
import { clamp, pop } from "../../lib";
import { Arrow, at, Big, C, F, Hand, Mono, Note, Pop, Stamp, Title } from "./WB";

const HASH = "24b9da6552252987aa493b52f8696cd6d3b00373";
const nowrap: React.CSSProperties = { whiteSpace: "nowrap" };

const Dot: React.FC<{ x: number; y: number; label: string; color?: string; at: number; size?: number }> = ({ x, y, label, color = C.blue, at: a, size = 86 }) => (
  <Pop at={a} style={{ left: x, top: y }}>
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", width: size + 40 }}>
      <div style={{ width: size, height: size, borderRadius: size, background: color, border: `5px solid ${C.ink}`, boxShadow: `5px 5px 0 ${C.ink}` }} />
      <Hand size={32} style={{ marginTop: 8, ...nowrap }}>{label}</Hand>
    </div>
  </Pop>
);

const FileCard: React.FC<{ x: number; y: number; w: number; at: number; title: string; body: React.ReactNode; bg?: string; rot?: number }> = ({ x, y, w, at: a, title, body, bg = "#fff", rot = -1 }) => (
  <Note x={x} y={y} w={w} at={a} bg={bg} rot={rot}>
    <Hand size={32} color={C.soft} style={nowrap}>{title}</Hand>
    <div style={{ marginTop: 10 }}>{body}</div>
  </Note>
);

/* 1 HOOK */
export const Hook: React.FC = () => {
  const id = "hook";
  return (
    <>
      <Title kicker="coding interview" text="How Git Works" />
      <Note x={110} y={280} w={640} at={-12} bg={C.mint} rot={-2}>
        <Hand size={40} color={C.soft} style={nowrap}>A Git branch can be</Hand>
        <Big size={200} color={C.blue} style={nowrap}>41</Big>
        <Hand size={52} style={nowrap}>bytes — a tiny file</Hand>
      </Note>
      <FileCard x={820} y={270} w={980} at={at(id, "40", 0, 80)} title=".git/refs/heads/main" body={
        <>
          <Mono size={36} style={{ ...nowrap, letterSpacing: -0.5 }}>{HASH}</Mono>
          <Hand size={40} style={{ marginTop: 18, ...nowrap }}>+ a newline = <b style={{ color: C.blue }}>41 bytes</b></Hand>
        </>
      } />
      <Stamp at={at(id, "project", 0, 200)} x={860} y={680} text="A WHOLE PROJECT?!" size={64} rot={-6} />
    </>
  );
};

/* 2 WHAT */
export const What: React.FC = () => {
  const id = "what";
  const items: [string, string, string, string, string][] = [
    ["version", "1", "Version control", "It saves your file history", C.sky],
    ["ideas", "2", "Go back, try ideas", "And work with other people", C.cream],
    ["distributed", "3", "Distributed", "Each copy can hold full history", C.mint],
  ];
  return (
    <>
      <Title kicker="step 1" text="What is Git?" />
      {items.map(([w, n, h, s, bg], i) => (
        <Note key={n} x={90 + i * 610} y={300} w={580} h={360} at={i === 0 ? 4 : at(id, w, 0, 40 + i * 50)} bg={bg} rot={[-2, 1.5, -1][i]}>
          <Big size={90} color={[C.blue, C.orange, C.green][i]}>{n}</Big>
          <Hand size={48} style={{ marginTop: 10, ...nowrap }}>{h}</Hand>
          <Hand size={36} color={C.soft} style={{ marginTop: 16, ...nowrap }}>{s}</Hand>
        </Note>
      ))}
    </>
  );
};

/* 3 SNAPSHOT */
export const Snapshot: React.FC = () => {
  const id = "snapshot";
  const snaps: [string, string[], string][] = [
    ["Commit 1", ["app.js", "readme", "logo.png"], C.sky],
    ["Commit 2", ["app.js ★", "readme", "logo.png"], C.mint],
    ["Commit 3", ["app.js", "readme", "logo.png ★"], C.cream],
  ];
  return (
    <>
      <Title kicker="step 2" text="Snapshots, not diffs" />
      {snaps.map(([title, files, bg], i) => (
        <Note key={title} x={90 + i * 460} y={270} w={430} h={400} at={i === 0 ? 4 : at(id, "commit", 0, 60) + i * 8} bg={bg} rot={[-1.5, 1, -1][i]}>
          <Hand size={36} color={C.soft} style={nowrap}>{title}</Hand>
          <Hand size={34} style={{ marginTop: 4, ...nowrap }}>full snapshot</Hand>
          {files.map((f) => (
            <Mono key={f} size={34} style={{ marginTop: 14, ...nowrap }} color={f.includes("★") ? C.blue : C.ink}>{f}</Mono>
          ))}
        </Note>
      ))}
      <Pop at={at(id, "points", 0, 220)} style={{ left: 1470, top: 300 }}>
        <div style={{ width: 400, padding: "22px 26px", background: C.pink, border: `4px solid ${C.ink}`, borderRadius: 20, boxShadow: `8px 8px 0 ${C.ink}` }}>
          <Hand size={42} style={{ textDecoration: "line-through", color: C.red, ...nowrap }}>a list of diffs</Hand>
          <Hand size={42} style={{ marginTop: 16 }}>Unchanged file? Just a pointer.</Hand>
        </div>
      </Pop>
      <Stamp at={at(id, "snapshot", 0, 160)} x={1280} y={700} text="FULL PICTURE" color={C.green} rot={-4} size={52} />
    </>
  );
};

/* 4 HASH */
export const Hash: React.FC = () => {
  const id = "hash";
  return (
    <>
      <Title kicker="step 3" text="A 40-character name" />
      <Pop at={4} style={{ left: 110, top: 250 }}>
        <Hand size={36} color={C.soft} style={nowrap}>default SHA-1 hash</Hand>
        <Big size={220} color={C.blue} style={nowrap}>40</Big>
        <Hand size={48} style={nowrap}>hexadecimal characters</Hand>
        <Hand size={36} color={C.soft} style={{ marginTop: 8, ...nowrap }}>digits 0–9 and letters a–f</Hand>
      </Pop>
      <Note x={820} y={270} w={1020} at={at(id, "40", 0, 80)} bg="#fff" rot={1}>
        <Hand size={32} color={C.soft} style={nowrap}>official Pro Git example</Hand>
        <Mono size={34} style={{ marginTop: 16, ...nowrap, letterSpacing: -0.4 }}>{HASH}</Mono>
        <Hand size={36} style={{ marginTop: 18, ...nowrap }}>Change one character in a file,</Hand>
        <Hand size={36} style={nowrap}>and the hash changes.</Hand>
      </Note>
      <Note x={820} y={620} w={1020} at={at(id, "SHA-256", 0, 260)} bg={C.cream} rot={-1}>
        <Hand size={48} style={nowrap}>Git is moving toward <b style={{ color: C.orange }}>SHA-256</b> → <b>64 characters</b></Hand>
      </Note>
    </>
  );
};

/* 5 OBJECTS */
export const Objects: React.FC = () => {
  const id = "objects";
  return (
    <>
      <Title kicker="step 4" text="Inside a commit" />
      <Note x={110} y={300} w={560} h={340} at={4} bg={C.sky} rot={-1.5}>
        <Hand size={36} color={C.soft} style={nowrap}>commit object</Hand>
        <Big size={80} style={{ marginTop: 8, ...nowrap }}>Commit</Big>
        <Mono size={32} color={C.blue} style={{ marginTop: 16, ...nowrap }}>{HASH.slice(0, 12)}…</Mono>
      </Note>
      <Arrow x1={680} y1={400} x2={860} y2={320} at={at(id, "tree", 0, 60)} color={C.blue} />
      <Arrow x1={680} y1={470} x2={860} y2={500} at={at(id, "author", 0, 100)} />
      <Arrow x1={680} y1={540} x2={860} y2={680} at={at(id, "parent", 0, 160)} color={C.orange} />
      <Note x={860} y={250} w={920} at={at(id, "tree", 0, 60)} bg={C.mint} rot={1}>
        <Hand size={48} style={nowrap}><b style={{ color: C.blue }}>Tree</b> — snapshot of the folder</Hand>
      </Note>
      <Note x={860} y={430} w={920} at={at(id, "author", 0, 100)} bg="#fff" rot={1}>
        <Hand size={48} style={nowrap}>Plus the author and the message</Hand>
      </Note>
      <Note x={860} y={610} w={920} at={at(id, "parent", 0, 160)} bg={C.cream} rot={-1}>
        <Hand size={48} style={nowrap}><b style={{ color: C.orange }}>Parent</b> — the commit before it</Hand>
      </Note>
    </>
  );
};

/* 6 HEAD */
export const Head: React.FC = () => {
  const id = "head";
  const f = useCurrentFrame();
  const moved = f >= at(id, "moves", 0, 280);
  return (
    <>
      <Title kicker="step 5" text="HEAD is where you are" />
      <Dot x={200} y={520} label="C1" color="#fff" at={4} />
      <Dot x={520} y={520} label="C2" color="#fff" at={12} />
      <Dot x={840} y={520} label="C3" color={C.blue} at={20} />
      <Pop at={28} style={{ left: 1180, top: 520, opacity: moved ? 1 : 0.15 }}>
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", width: 126 }}>
          <div style={{ width: 86, height: 86, borderRadius: 86, background: moved ? C.green : "#fff", border: `5px solid ${C.ink}`, boxShadow: `5px 5px 0 ${C.ink}`, opacity: moved ? 1 : 0.35 }} />
          <Hand size={32} style={{ marginTop: 8, ...nowrap }}>C4</Hand>
        </div>
      </Pop>
      <Arrow x1={310} y1={563} x2={520} y2={563} at={8} width={6} />
      <Arrow x1={630} y1={563} x2={840} y2={563} at={16} width={6} />
      <Arrow x1={950} y1={563} x2={1180} y2={563} at={at(id, "moves", 0, 280)} color={C.green} width={6} />
      <Note x={200} y={260} w={420} at={4} bg={C.yellow} rot={-2}>
        <Hand size={40} color={C.soft} style={nowrap}>you are here</Hand>
        <Big size={90} style={nowrap}>HEAD</Big>
      </Note>
      <Arrow x1={520} y1={400} x2={700} y2={300} at={at(id, "branch", 0, 80)} color={C.blue} />
      <Note x={700} y={250} w={520} at={at(id, "branch", 0, 80)} bg={C.sky} rot={1}>
        <Hand size={40} color={C.soft} style={nowrap}>points to a branch</Hand>
        <Big size={80} color={C.blue} style={nowrap}>main</Big>
      </Note>
      <Arrow x1={1000} y1={400} x2={900} y2={520} at={at(id, "commit", 0, 140)} />
      <Pop at={at(id, "moves", 0, 280)} style={{ left: 1180, top: 250 }}>
        <Hand size={42} color={C.green} style={nowrap}>New commit → branch moves</Hand>
      </Pop>
    </>
  );
};

/* 7 BRANCH */
export const Branch: React.FC = () => {
  const id = "branch";
  return (
    <>
      <Title kicker="step 6" text="A branch is a pointer" />
      <Note x={110} y={270} w={720} h={380} at={4} bg={C.mint} rot={-1}>
        <Hand size={36} color={C.soft} style={nowrap}>a name that points to a commit</Hand>
        <Big size={90} color={C.blue} style={{ marginTop: 8, ...nowrap }}>pointer</Big>
        <Hand size={36} style={{ marginTop: 20, ...nowrap }}>Simple case: a tiny file in Git</Hand>
      </Note>
      <FileCard x={900} y={260} w={920} at={at(id, "pointer", 0, 40)} title=".git/refs/heads/main" body={
        <>
          <Mono size={32} style={{ ...nowrap, letterSpacing: -0.3 }}>{HASH}</Mono>
          <Hand size={42} style={{ marginTop: 20, ...nowrap }}>40 characters + newline</Hand>
        </>
      } />
      <Pop at={at(id, "41", 0, 200)} style={{ left: 900, top: 600 }}>
        <Big size={120} color={C.blue} style={nowrap}>41 bytes</Big>
      </Pop>
      <Stamp at={at(id, "cheap", 0, 280)} x={140} y={720} text="CHEAP + INSTANT" color={C.green} rot={-4} size={52} />
    </>
  );
};

/* 8 MERGE */
export const Merge: React.FC = () => {
  const id = "merge";
  return (
    <>
      <Title kicker="step 7" text="Merge keeps both sides" />
      <Dot x={200} y={360} label="A" color="#fff" at={4} />
      <Dot x={480} y={360} label="B" color="#fff" at={10} />
      <Dot x={760} y={280} label="C" color={C.blue} at={16} />
      <Dot x={760} y={520} label="D" color={C.orange} at={22} />
      <Dot x={980} y={400} label="M" color={C.green} at={at(id, "merge", 1, 140)} size={100} />
      <Pop at={16} style={{ left: 880, top: 250 }}><Hand size={36} color={C.blue} style={nowrap}>main</Hand></Pop>
      <Pop at={22} style={{ left: 880, top: 650 }}><Hand size={36} color={C.orange} style={nowrap}>feature</Hand></Pop>
      <Arrow x1={310} y1={403} x2={480} y2={403} at={8} width={6} />
      <Arrow x1={590} y1={390} x2={760} y2={340} at={14} width={6} color={C.blue} />
      <Arrow x1={590} y1={420} x2={760} y2={560} at={20} width={6} color={C.orange} />
      <Arrow x1={870} y1={325} x2={1020} y2={435} at={at(id, "merge", 1, 140)} width={6} color={C.blue} />
      <Arrow x1={870} y1={565} x2={1020} y2={475} at={at(id, "merge", 1, 140)} width={6} color={C.orange} />
      <Note x={1320} y={280} w={520} at={at(id, "two", 0, 200)} bg={C.mint} rot={2}>
        <Hand size={36} color={C.soft} style={nowrap}>a merge commit has</Hand>
        <Big size={80} color={C.green} style={nowrap}>2 parents</Big>
        <Hand size={34} style={{ marginTop: 12, ...nowrap }}>It remembers both lines of history.</Hand>
      </Note>
      <Stamp at={at(id, "two", 0, 220)} x={1320} y={680} text="BOTH SIDES KEPT" color={C.green} rot={-4} size={48} />
    </>
  );
};

/* 9 REBASE */
export const Rebase: React.FC = () => {
  const id = "rebase";
  return (
    <>
      <Title kicker="step 8" text="Rebase replays commits" />
      <Hand size={40} color={C.soft} style={{ position: "absolute", left: 130, top: 250, ...nowrap }}>before</Hand>
      <Dot x={120} y={300} label="A" color="#fff" at={4} />
      <Dot x={340} y={300} label="B" color={C.blue} at={8} />
      <Dot x={560} y={230} label="C" color={C.blue} at={12} />
      <Dot x={560} y={400} label="D" color={C.orange} at={16} />
      <Dot x={780} y={400} label="E" color={C.orange} at={20} />
      <Arrow x1={230} y1={343} x2={340} y2={343} at={6} width={6} />
      <Arrow x1={450} y1={330} x2={560} y2={290} at={10} width={6} color={C.blue} />
      <Arrow x1={450} y1={360} x2={560} y2={440} at={14} width={6} color={C.orange} />
      <Arrow x1={680} y1={443} x2={780} y2={443} at={18} width={6} color={C.orange} />
      <Pop at={at(id, "replays", 0, 80)} style={{ left: 130, top: 600 }}>
        <Hand size={40} color={C.soft} style={nowrap}>after — a straight line, new hashes</Hand>
      </Pop>
      <Dot x={120} y={660} label="A" color="#fff" at={at(id, "replays", 0, 80)} />
      <Dot x={340} y={660} label="B" color={C.blue} at={at(id, "replays", 0, 88)} />
      <Dot x={560} y={660} label="C" color={C.blue} at={at(id, "replays", 0, 96)} />
      <Dot x={780} y={660} label="D′" color={C.green} at={at(id, "new", 0, 160)} />
      <Dot x={1000} y={660} label="E′" color={C.green} at={at(id, "new", 1, 180)} />
      <Arrow x1={230} y1={703} x2={340} y2={703} at={at(id, "replays", 0, 84)} width={6} />
      <Arrow x1={450} y1={703} x2={560} y2={703} at={at(id, "replays", 0, 92)} width={6} />
      <Arrow x1={670} y1={703} x2={780} y2={703} at={at(id, "new", 0, 160)} width={6} color={C.green} />
      <Arrow x1={890} y1={703} x2={1000} y2={703} at={at(id, "new", 1, 180)} width={6} color={C.green} />
      <Stamp at={at(id, "new", 0, 160)} x={1300} y={620} text="NEW HASHES" color={C.red} rot={-6} size={56} />
    </>
  );
};

/* 10 DANGER */
export const Danger: React.FC = () => {
  const id = "danger";
  return (
    <>
      <Title kicker="the rule" text="Never rebase shared work" color={C.red} />
      <Note x={140} y={260} w={1640} h={340} at={4} bg={C.pink} rot={-0.5}>
        <Hand size={36} color={C.soft} style={nowrap}>from the official Git book</Hand>
        <Hand size={48} style={{ marginTop: 16 }}>Do not rebase commits that exist outside your repository and that people may have based work on.</Hand>
        <Pop at={at(id, "outside", 0, 200)} style={{ position: "relative", marginTop: 24 }}>
          <Hand size={44} color={C.red} style={nowrap}>Rebase rewrites history. Their copies no longer match.</Hand>
        </Pop>
      </Note>
      <Stamp at={at(id, "outside", 0, 220)} x={140} y={640} text="GOLDEN RULE" color={C.red} rot={-5} size={60} />
    </>
  );
};

/* 11 REMOTE */
export const Remote: React.FC = () => {
  const id = "remote";
  const cards: [string, string, string, string, string][] = [
    ["remote", "Remote", "Another copy of the repo,", "often named origin", C.sky],
    ["Fetch", "Fetch", "Downloads new commits.", "Does not change your files.", C.mint],
    ["Pull", "Pull", "Fetch, then update your branch.", "May merge, or rebase.", C.cream],
  ];
  return (
    <>
      <Title kicker="step 9" text="Fetch vs pull" />
      {cards.map(([w, h, l1, l2, bg], i) => (
        <Note key={h} x={80 + i * 620} y={300} w={590} h={380} at={i === 0 ? 4 : at(id, w, 0, 50 + i * 40)} bg={bg} rot={[-1.5, 1, -1][i]}>
          <Big size={80} color={[C.blue, C.green, C.orange][i]} style={nowrap}>{["1", "2", "3"][i]}</Big>
          <Hand size={52} style={{ marginTop: 8, ...nowrap }}>{h}</Hand>
          <Hand size={34} style={{ marginTop: 18, ...nowrap }}>{l1}</Hand>
          <Hand size={34} style={nowrap}>{l2}</Hand>
        </Note>
      ))}
    </>
  );
};

/* 12 PUSH */
export const Push: React.FC = () => {
  const id = "push";
  return (
    <>
      <Title kicker="step 10" text="Push can be rejected" />
      <Note x={80} y={270} w={640} h={320} at={4} bg={C.sky} rot={-1}>
        <Hand size={36} color={C.soft} style={nowrap}>your laptop</Hand>
        <Hand size={48} style={{ marginTop: 8, ...nowrap }}>You have commit C</Hand>
        <Mono size={36} style={{ marginTop: 16, ...nowrap }}>main → C</Mono>
      </Note>
      <Note x={1200} y={270} w={640} h={320} at={12} bg={C.cream} rot={1}>
        <Hand size={36} color={C.soft} style={nowrap}>the remote (origin)</Hand>
        <Hand size={44} style={{ marginTop: 8, ...nowrap }}>Remote already has D</Hand>
        <Mono size={36} style={{ marginTop: 16, ...nowrap }}>origin/main → D</Mono>
      </Note>
      <Stamp at={at(id, "rejects", 0, 160)} x={760} y={340} text="REJECTED" size={60} rot={-8} />
      <Note x={80} y={660} w={1760} at={at(id, "fetch", 0, 240)} bg={C.mint} rot={0.4}>
        <Hand size={42} style={nowrap}>Fix: fetch the new commits, combine, then push again.</Hand>
      </Note>
    </>
  );
};

/* 13 INTERVIEW */
export const Interview: React.FC = () => {
  const id = "interview";
  const rows: [string, number, string, string, string][] = [
    ["One", 0, "1. Snapshots", "Commits are snapshots, named by a hash", C.sky],
    ["Two", 0, "2. Branch + HEAD", "Branch = pointer; HEAD = where you are", C.mint],
    ["Three", 0, "3. Merge vs rebase", "Merge keeps both; never rebase shared work", C.cream],
    ["Four", 1, "4. Fetch, pull, push", "Push is rejected if the remote is ahead", C.pink],
  ];
  return (
    <>
      <Title kicker="interview answer" text="4 steps to say" />
      {rows.map(([w, nth, h, a, bg], i) => (
        <Note key={h} x={i % 2 === 0 ? 100 : 1000} y={i < 2 ? 250 : 560} w={820} h={220} at={at(id, w, nth, 30 + i * 50)} bg={bg} rot={[-1, 1, 1, -1][i]}>
          <Hand size={44} style={nowrap}>{h}</Hand>
          <Hand size={36} style={{ marginTop: 16, ...nowrap }}>{a}</Hand>
        </Note>
      ))}
    </>
  );
};

/* 14 RECAP — keep all rows above y~640 (end-screen safe zone) */
export const Recap: React.FC = () => {
  const id = "recap";
  const rows: [string, string][] = [
    ["40-character", "Commits are snapshots with 40-character names"],
    ["tiny", "Branches are tiny pointers (often 41 bytes)"],
    ["Merge", "Merge joins; rebase replays and rewrites"],
    ["Fetch", "Fetch, pull, and push move work to a remote"],
  ];
  return (
    <>
      <Title kicker="quick recap" text="Remember this" />
      {rows.map(([w, t], i) => (
        <Pop key={w} at={at(id, w, 0, 20 + i * 40)} style={{ left: 120, top: 250 + i * 90 }}>
          <Hand size={48} style={nowrap}><span style={{ color: C.green }}>✓</span> {t}</Hand>
        </Pop>
      ))}
    </>
  );
};

/* 15 CTA — top-left only; end-screen cards occupy the bottom/right band */
export const Cta: React.FC = () => {
  const id = "cta";
  const f = useCurrentFrame();
  const p = pop(f, at(id, "subscribe", 0, 20));
  return (
    <>
      <Title kicker="thanks for watching" text="Want more like this?" />
      <div style={{ position: "absolute", left: 120, top: 270, opacity: clamp(p * 3), transform: `scale(${0.6 + 0.4 * p})`, transformOrigin: "left center" }}>
        <div style={{ display: "inline-block", padding: "18px 44px", background: C.red, color: "#fff", fontFamily: F.sans, fontWeight: 800, fontSize: 64, borderRadius: 18, border: `5px solid ${C.ink}`, boxShadow: `8px 8px 0 ${C.ink}`, whiteSpace: "nowrap" }}>SUBSCRIBE</div>
      </div>
      <Pop at={at(id, "Next", 0, 120)} style={{ left: 120, top: 440 }}>
        <Hand size={48} style={{ maxWidth: 1200 }}>Watch next: rate limiting + load balancers ↓</Hand>
      </Pop>
    </>
  );
};
