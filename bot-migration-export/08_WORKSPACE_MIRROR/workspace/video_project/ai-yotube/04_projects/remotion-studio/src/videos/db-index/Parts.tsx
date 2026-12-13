import React from "react";
import { alpha, brand } from "../../brand";
import { lerp } from "../../lib";

const c = brand.color;

/* Facts (sources in ig_reel_2026-12-01_meta.json):
   - Finding one item in a sorted list of n items with binary search takes at most ceil(log2(n)) comparisons
     (Wikipedia: Binary search algorithm). log2(100,000,000) ≈ 26.575, so about 27 steps. 100 million is an example size.
   - A database index is a separate structure that lets the database find rows without scanning the whole table
     (Wikipedia: Database index). The common real-life analogy is a book's index vs reading every page.
   - Database indexes are commonly B-trees or B+ trees: each node (page) holds many keys, so the tree is short
     (Wikipedia: B-tree, B+ tree, Database index). With a typical high fanout, 100 million keys often sit behind
     about 3 or 4 page reads. Spoken as "often a B-tree" and "often 3 or 4 page reads" — not an exact height for every engine.
   - Each leaf entry points at the matching table row (or holds the row in an index-organized / covering index).
     Spoken simply: the key "points to a real row in the table".
   - Edge-case answer (not spoken): if you search a column with no index, the database may scan the table;
     add an index on that column (or a composite index that starts with it). (Wikipedia: Database index; full table scan.)
   - Table names, key values and row ids on screen are made-up examples. */

export const Svg: React.FC<{ d: string; col: string; size?: number; sw?: number; fill?: string; style?: React.CSSProperties }> = ({ d, col, size = 64, sw = 1.8, fill = "none", style }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill={fill} stroke={col} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round" style={style}><path d={d} /></svg>
);
export const I = {
  book: "M4 3h7v18H4zM13 3h7v18h-7zM11 3v18",
  list: "M5 6h14M5 12h14M5 18h10",
  table: "M3 5h18v14H3zM3 9h18M8 9v10M16 9v10",
  search: "M11 6a5 5 0 1 0 0 10 5 5 0 0 0 0-10zM15 15l5 5",
  disk: "M4 6h16v12H4zM4 10h16M8 6v4",
  pointer: "M12 3v12M8 11l4 4 4-4M6 21h12",
  check: "M5 12l5 5L20 7",
  x: "M6 6l12 12M18 6L6 18",
  key: "M4 15a4 4 0 1 0 8 0 4 4 0 1 0-8 0M11 12l9-9M17 6l2 2M15 8l2 2",
  page: "M6 2h9l5 5v15H6zM15 2v5h5",
  rows: "M4 5h16v3H4zM4 10h16v3H4zM4 15h16v3H4z",
  tree: "M12 3v6M7 9h10l-2 5H9zM12 14v7M8 21h8",
};

/** Dark plate so red / amber type always has contrast. */
export const plate = (col: string): React.CSSProperties => ({ background: alpha("#000000", 0.78), border: `2px solid ${col}`, borderRadius: 14, padding: "8px 18px" });

export const Chip: React.FC<{ text: string; col?: string; p: number; solid?: boolean; size?: number }> = ({ text, col = c.accent, p, solid, size = 26 }) => (
  <span
    style={{
      fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, letterSpacing: 1, whiteSpace: "nowrap",
      color: solid ? c.bg : col, background: solid ? col : alpha(col, 0.12),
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

export const Node: React.FC<{ d: string; label: string; col?: string; size?: number; glow?: number; sub?: string; dim?: number }> = ({ d, label, col = c.accent, size = 150, glow = 0, sub, dim = 1 }) => (
  <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 10, width: size + 40, opacity: dim }}>
    <div style={{ width: size, height: size, borderRadius: size / 2, background: brand.t.code, border: `3px solid ${col}`, display: "flex", alignItems: "center", justifyContent: "center", boxShadow: `0 0 ${12 + 26 * glow}px ${alpha(col, 0.25 + 0.4 * glow)}` }}>
      <Svg d={d} col={col} size={size * 0.56} />
    </div>
    <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 24, letterSpacing: 3, color: c.text, whiteSpace: "nowrap" }}>{label}</span>
    {sub ? <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 19, letterSpacing: 1, color: c.muted, whiteSpace: "nowrap" }}>{sub}</span> : null}
  </div>
);
