import React from "react";
import { alpha, brand, ink } from "../../../brand";
import { lerp } from "../../../lib";

const c = brand.color;

/* Facts (sources in ig_reel_2026-12-01_meta.json, checked 2026-11-30 PKT; behaviour re-checked on the box with git 2.47.3):
   - Git stores data as snapshots of the whole project; if a file has not changed, Git does not store it again, only a link
     to the previous identical file (Pro Git 1.3 "What is Git?").
   - Everything is check-summed with SHA-1: a 40-character string of hex characters (0-9, a-f) (Pro Git 1.3; Wikipedia SHA-1).
     Newer Git can optionally use SHA-256 repositories (git-scm docs: hash-function-transition).
   - A commit object stores the tree (snapshot) hash, the parent commit hash(es), author/committer with timestamps and the
     message (Pro Git 10.2 "Git Objects"; `git cat-file -p HEAD` on the box). Any change -> a new hash; rewriting an old commit
     gives new hashes to every commit after it (each one stores its parent's hash).
   - A branch is a lightweight movable pointer to a commit: a simple file containing the 40-character SHA-1 of the commit
     it points to (Pro Git 3.1 "Branches in a Nutshell"; on the box .git/refs/heads/main = 41 bytes = 40 hex + newline).
     It moves forward automatically on every commit. HEAD is a pointer to the local branch you are on (Pro Git 3.1; 10.3).
   - Edge-case answer (not spoken): both branches edit the same line -> merge conflict; Git stops, marks the file, you pick
     or combine the lines, then `git add` + commit (Pro Git 3.2 "Basic Branching and Merging").
   - All hashes on screen are examples (SHA-1 of placeholder strings), file names / messages are made up. */

export const Svg: React.FC<{ d: string; col: string; size?: number; sw?: number; fill?: string; style?: React.CSSProperties }> = ({ d, col, size = 64, sw = 1.8, fill = "none", style }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill={fill} stroke={col} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round" style={style}><path d={d} /></svg>
);
export const I = {
  file: "M6 2h8l4 4v16H6zM14 2v4h4M9 12h6M9 16h6",
  folder: "M3 6h6l2 2h10v12H3z",
  branch: "M6 3v12M18 9a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM6 21a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM18 9a9 9 0 0 1-9 9",
  clock: "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 7v5l3 2",
  msg: "M4 5h16v11H9l-5 4z",
  check: "M5 12l5 5L20 7",
  x: "M6 6l12 12M18 6L6 18",
  copy: "M8 8h12v12H8zM4 16V4h12",
  undo: "M9 14L4 9l5-5M4 9h10a6 6 0 0 1 0 12h-3",
  tag: "M3 12V3h9l9 9-9 9zM7.5 7.5h.01",
};
/** Camera line art for the analogy card (custom AnalogyCard paths). */
export const CAMERA = ["M3 8h4l2-3h6l2 3h4v11H3z", "M8.5 13a3.5 3.5 0 1 0 7 0 3.5 3.5 0 1 0-7 0", "M18 10.5h.01"] as const;

/** Example 40-char SHA-1 strings (SHA-1 of placeholder strings, NOT real Git object ids). */
export const H = {
  hook: "6bab147e478a11267ab5e2f82df5e41144ed1fe7",
  c1: "2f22765d04931a078909145ca628d2264c852d7d",
  c2: "6b1f53303a732ccc8c6aae6640399827c15250e3",
  c3: "a625406f6977d45c1391b078f4d3656e0b75bfcb",
  c4: "e4666a670f042877c67a84473a71675ee0950a08",
  m1: "0fbda1197a621b7f14928774fa6f32977cb007fb",
  m2: "80ebb0d0c9715e58bd6ecb4a5c7cb8c796679776",
  n1: "40b3eab63f3f1d4fa48e09559401c5ed4efceaa6",
  n2: "40243476fcaaf8dca4d9eda7fde4232c5c18f75d",
};
export const short = (h: string) => h.slice(0, 7);

/** Dark plate so red / amber type always has contrast (warm magenta theme rule). */
export const plate = (col: string): React.CSSProperties => ({ background: alpha("#000000", 0.8), border: `2px solid ${col}`, borderRadius: 14, padding: "8px 18px" });

export const Chip: React.FC<{ text: string; col?: string; p: number; solid?: boolean; size?: number }> = ({ text, col = c.accent, p, solid, size = 26 }) => (
  <span
    style={{
      fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, letterSpacing: 1, whiteSpace: "nowrap",
      color: solid ? c.bg : col, background: solid ? col : alpha("#000000", 0.55),
      border: `2px solid ${col}`, borderRadius: 12, padding: "8px 14px", opacity: Math.min(1, p),
      transform: `scale(${lerp(0.8, 1, Math.min(1, p))})`, display: "inline-block",
    }}
  >
    {text}
  </span>
);
export const RedTag: React.FC<{ text: string; p: number; size?: number; col?: string }> = ({ text, p, size = 24, col = c.red }) => (
  <span style={{ opacity: Math.min(1, p), transform: `scale(${lerp(0.85, 1, Math.min(1, p))})`, display: "inline-block", ...plate(col), padding: "6px 12px", fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, color: col, whiteSpace: "nowrap" }}>{text}</span>
);

/** A hash string; `n` = how many chars are visible (rest fully hidden), `hi` = index of a scanning highlight. */
export const Hash: React.FC<{ h: string; n?: number; size?: number; col?: string; perLine?: number; hi?: number; flip?: number; ghost?: boolean }> = ({ h, n = 40, size = 40, col = c.accent, perLine = 20, hi = -99, flip, ghost }) => {
  const lines: string[] = [];
  for (let i = 0; i < h.length; i += perLine) lines.push(h.slice(i, i + perLine));
  return (
    <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, lineHeight: 1.18, letterSpacing: 1 }}>
      {lines.map((ln, li) => (
        <div key={li} style={{ whiteSpace: "nowrap" }}>
          {[...ln].map((ch, k) => {
            const i = li * perLine + k;
            const on = i < n;
            const lit = Math.abs(i - hi) < 1.5;
            const fl = flip !== undefined && i < flip;
            return <span key={k} style={{ color: fl ? c.red : lit ? c.text : on ? col : ink(0.5), opacity: on ? 1 : ghost ? 0.35 : 0, textShadow: lit ? `0 0 14px ${alpha(col, 0.9)}` : "none" }}>{on || !ghost ? ch : "·"}</span>;
          })}
        </div>
      ))}
    </div>
  );
};

/** One commit box: title, short hash, parent row. */
export const CommitBox: React.FC<{ title: string; h: string; parent?: string; p?: number; col?: string; glow?: number; w?: number; parentP?: number; flipped?: boolean }> = ({
  title, h, parent, p = 1, col = c.accent, glow = 0, w = 230, parentP = 1, flipped,
}) => (
  <div style={{ width: w, padding: "16px 18px", boxSizing: "border-box", borderRadius: 18, background: brand.t.code, border: `2.5px solid ${col}`, boxShadow: `0 0 ${10 + 26 * glow}px ${alpha(col, 0.2 + 0.4 * glow)}`, opacity: Math.min(1, p), transform: `scale(${lerp(0.85, 1, Math.min(1, p))})` }}>
    <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 20, letterSpacing: 2, color: c.muted }}>{title}</div>
    <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, color: flipped ? c.red : col, marginTop: 4 }}>{short(h)}</div>
    {parent !== undefined ? (
      <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 19, color: c.text, marginTop: 8, opacity: parentP, whiteSpace: "nowrap" }}>
        parent: <span style={{ color: parent ? col : c.muted }}>{parent ? short(parent) : "none"}</span>
      </div>
    ) : null}
  </div>
);

/** Arrow pointing left (newer -> older). */
export const ArrowL: React.FC<{ w: number; p?: number; col?: string }> = ({ w, p = 1, col = c.accent }) => (
  <svg width={w} height={30} style={{ overflow: "visible", opacity: Math.min(1, p) }}>
    <path d={`M${w} 15 L${lerp(w, 8, Math.min(1, p))} 15`} stroke={col} strokeWidth={5} strokeLinecap="round" />
    <path d="M18 4 L6 15 L18 26" stroke={col} strokeWidth={5} fill="none" strokeLinecap="round" strokeLinejoin="round" opacity={p > 0.8 ? 1 : 0} />
  </svg>
);

/** Branch / HEAD label tag. */
export const Ptr: React.FC<{ text: string; col?: string; solid?: boolean; size?: number }> = ({ text, col = c.accent, solid = true, size = 28 }) => (
  <div style={{ display: "flex", flexDirection: "column", alignItems: "center" }}>
    <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, color: solid ? c.bg : col, background: solid ? col : alpha("#000000", 0.7), border: `2.5px solid ${col}`, borderRadius: 12, padding: "6px 16px", whiteSpace: "nowrap", boxShadow: `0 0 18px ${alpha(col, 0.5)}` }}>{text}</span>
    <svg width={30} height={26}><path d="M15 0 L15 18 M7 11 L15 20 L23 11" stroke={col} strokeWidth={4} fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg>
  </div>
);

/** File tile (name + optional status). */
export const FileTile: React.FC<{ name: string; col?: string; p?: number; dashed?: boolean; note?: string; w?: number; rot?: number }> = ({ name, col = c.accent, p = 1, dashed, note, w = 330, rot = 0 }) => (
  <div style={{ width: w, display: "flex", alignItems: "center", gap: 14, padding: "12px 16px", boxSizing: "border-box", borderRadius: 14, background: dashed ? "transparent" : brand.t.code, border: `2px ${dashed ? "dashed" : "solid"} ${col}`, opacity: Math.min(1, p), transform: `scale(${lerp(0.85, 1, Math.min(1, p))}) rotate(${rot}deg)` }}>
    <Svg d={I.file} col={col} size={34} sw={2} />
    <div>
      <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, color: c.text, whiteSpace: "nowrap" }}>{name}</div>
      {note ? <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 17, color: col, whiteSpace: "nowrap", marginTop: 2 }}>{note}</div> : null}
    </div>
  </div>
);

export const inkLine = (a: number) => ink(a);
