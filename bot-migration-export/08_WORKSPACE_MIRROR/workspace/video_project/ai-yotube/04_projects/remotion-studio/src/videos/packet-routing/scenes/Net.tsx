import React from "react";
import { alpha, brand, ink } from "../../../brand";
import { clamp, eInOut, lerp } from "../../../lib";

const c = brand.color;

/* Facts (see ig_reel_2026-11-28_meta.json sources, all Wikipedia, checked 2026-11-27 PKT):
   - Standard Ethernet MTU = 1500 bytes (Maximum transmission unit). 3 MB = 3,000,000 bytes / 1,500 = 2,000 packets ("about").
   - Every IP packet header carries a source and a destination IP address (Internet Protocol / IPv4).
   - A routing table holds network -> next hop associations; hop-by-hop forwarding (Routing table).
   - Packets are routed individually, sometimes taking different paths, resulting in out-of-order delivery (Packet switching).
   - TCP detects lost / out-of-order data, requests re-transmission and rearranges data; sequence numbers (TCP).
   - Edge case answer (not spoken): TTL / hop limit drops looping packets (Time to live).
   - IPs on screen are documentation ranges (192.0.2.x / 198.51.100.x / 203.0.113.x, RFC 5737) or private (192.168.x). */

export const Svg: React.FC<{ d: string; col: string; size?: number; sw?: number; fill?: string }> = ({ d, col, size = 64, sw = 1.8, fill = "none" }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill={fill} stroke={col} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>
);
export const I = {
  phone: "M8 2h8a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H8a1 1 0 0 1-1-1V3a1 1 0 0 1 1-1zM11 18.5h2",
  router: "M3 13h18v6H3zM7 16h.01M11 16h.01M7 13l-2-6M17 13l2-6",
  map: "M3 6l6-3 6 3 6-3v15l-6 3-6-3-6 3zM9 3v15M15 6v15",
  x: "M6 6l12 12M18 6L6 18",
  check: "M5 12l5 5L20 7",
  arrow: "M5 12h14M13 6l6 6-6 6",
  mail: "M3 6h18v12H3zM3 6l9 7 9-7",
  photo: "M3 5h18v14H3zM3 16l5-5 4 4 3-3 6 6M15.5 9.5a1.5 1.5 0 1 0 0-.01",
  loop: "M17 2l4 4-4 4M3 11V9a3 3 0 0 1 3-3h15M7 22l-4-4 4-4M21 13v2a3 3 0 0 1-3 3H3",
};

/** Dark plate so red / amber type always has contrast. */
export const plate = (col: string): React.CSSProperties => ({ background: alpha("#000000", 0.75), border: `2px solid ${col}`, borderRadius: 14, padding: "8px 18px" });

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
export const RedTag: React.FC<{ text: string; p: number; size?: number }> = ({ text, p, size = 24 }) => (
  <span style={{ opacity: Math.min(1, p), transform: `scale(${lerp(0.85, 1, Math.min(1, p))})`, display: "inline-block", ...plate(c.red), padding: "6px 12px", fontFamily: brand.font.mono, fontWeight: 700, fontSize: size, color: c.red, whiteSpace: "nowrap" }}>{text}</span>
);

/* ------------------------------------------------------------- the photo */
/** Little stylised photo (sky, sun, hills). `cut` draws a tile grid over it, `scramble` shuffles tiles, `missing` blanks one. */
export const Photo: React.FC<{ w: number; h?: number; cut?: number; scramble?: number; missing?: number[] }> = ({ w, h = Math.round(w * 0.72), cut = 0, scramble = 0, missing = [] }) => {
  const cols = 4, rows = 3;
  const tw = w / cols, th = h / rows;
  const order = [5, 2, 9, 0, 11, 7, 3, 10, 1, 8, 4, 6];
  return (
    <svg width={w} height={h} viewBox={`0 0 ${w} ${h}`} style={{ borderRadius: 14, overflow: "hidden", display: "block" }}>
      <defs>
        <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#2A1B4D" /><stop offset="1" stopColor="#6B3FB8" /></linearGradient>
        <clipPath id="ph"><rect x={0} y={0} width={w} height={h} rx={14} /></clipPath>
      </defs>
      {Array.from({ length: cols * rows }).map((_, k) => {
        const cx = k % cols, cy = Math.floor(k / cols);
        const t = order[k];
        const tx = (t % cols) * tw, ty = Math.floor(t / cols) * th;
        const dx = lerp(0, tx - cx * tw, scramble), dy = lerp(0, ty - cy * th, scramble);
        const gone = missing.includes(k);
        return (
          <g key={k} transform={`translate(${dx} ${dy})`} opacity={gone ? 0 : 1}>
            <svg x={cx * tw} y={cy * th} width={tw} height={th} viewBox={`${cx * tw} ${cy * th} ${tw} ${th}`}>
              <rect x={0} y={0} width={w} height={h} fill="url(#sky)" />
              <circle cx={w * 0.74} cy={h * 0.3} r={h * 0.13} fill="#FFC857" />
              <path d={`M0 ${h * 0.78} L${w * 0.28} ${h * 0.42} L${w * 0.5} ${h * 0.66} L${w * 0.68} ${h * 0.5} L${w} ${h * 0.82} L${w} ${h} L0 ${h}z`} fill={c.accent} opacity={0.85} />
              <path d={`M0 ${h * 0.9} L${w * 0.4} ${h * 0.7} L${w} ${h * 0.92} L${w} ${h} L0 ${h}z`} fill="#3B2470" />
            </svg>
          </g>
        );
      })}
      {missing.map((k) => (
        <rect key={`m${k}`} x={(k % cols) * tw + 3} y={Math.floor(k / cols) * th + 3} width={tw - 6} height={th - 6} rx={6} fill="none" stroke={c.red} strokeWidth={3} strokeDasharray="8 6" />
      ))}
      {cut > 0 && (
        <g opacity={cut} stroke={brand.t.mode === "dark" ? "#09070F" : "#fff"} strokeWidth={5}>
          {Array.from({ length: cols - 1 }).map((_, i) => <line key={`v${i}`} x1={(i + 1) * tw} y1={0} x2={(i + 1) * tw} y2={h * cut} />)}
          {Array.from({ length: rows - 1 }).map((_, i) => <line key={`h${i}`} x1={0} y1={(i + 1) * th} x2={w * cut} y2={(i + 1) * th} />)}
        </g>
      )}
    </svg>
  );
};

/* ----------------------------------------------------------- the network */
export type NetNode = { id: string; x: number; y: number; kind: "phone" | "router"; label?: string };
export type NetPacket = { path: string[]; u: number; col?: string; tag?: string; show?: number };
type E = [string, string];
const same = (a: E, b: E) => (a[0] === b[0] && a[1] === b[1]) || (a[0] === b[1] && a[1] === b[0]);

/** Position along a node path at u in [0,1] (each hop gets the same share, eased inside the hop). */
export const along = (nodes: NetNode[], path: string[], u: number) => {
  const pts = path.map((id) => nodes.find((n) => n.id === id)!);
  const segs = pts.length - 1;
  const v = clamp(u) * segs;
  const i = Math.min(segs - 1, Math.floor(v));
  const t = eInOut(clamp(v - i));
  return { x: lerp(pts[i].x, pts[i + 1].x, t), y: lerp(pts[i].y, pts[i + 1].y, t) };
};
/** u that steps hop by hop: each hop takes `hop` frames, then waits `wait` frames at the router. */
export const hopU = (f: number, start: number, hops: number, hop = 12, wait = 6) => {
  if (f <= start) return 0;
  const k = Math.floor((f - start) / (hop + wait));
  if (k >= hops) return 1;
  const r = (f - start) - k * (hop + wait);
  return (k + Math.min(1, r / hop)) / hops;
};

export const Network: React.FC<{
  w: number; h: number; f: number; nodes: NetNode[]; edges: E[];
  packets?: NetPacket[]; hot?: E[]; hotCol?: string; broken?: E[]; brokenP?: number; q?: number; dim?: number; scale?: number;
}> = ({ w, h, f, nodes, edges, packets = [], hot = [], hotCol, broken = [], brokenP = 1, q = 0, dim = 0, scale = 1 }) => {
  const N = (id: string) => nodes.find((n) => n.id === id)!;
  const hc = hotCol ?? c.accent;
  const R = 34 * scale;
  return (
    <svg width={w} height={h} viewBox={`0 0 ${w} ${h}`} style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}>
      {edges.map((e, i) => {
        const a = N(e[0]), b = N(e[1]);
        const isHot = hot.some((x) => same(x, e));
        const isBroken = broken.some((x) => same(x, e));
        const col = isBroken && brokenP > 0.5 ? c.red : isHot ? hc : ink(0.22);
        return (
          <g key={i}>
            <line x1={a.x} y1={a.y} x2={b.x} y2={b.y} stroke={col} strokeWidth={isHot ? 6 : 3.5} strokeLinecap="round"
              strokeDasharray={isHot ? "14 10" : isBroken && brokenP > 0.5 ? "6 10" : undefined} strokeDashoffset={isHot ? -f * 1.5 : 0}
              opacity={isHot ? 1 : lerp(0.9, 0.4, dim)} style={{ filter: isHot ? `drop-shadow(0 0 8px ${alpha(hc, 0.7)})` : undefined }} />
            {isBroken && brokenP > 0 && (
              <g transform={`translate(${(a.x + b.x) / 2 - 22} ${(a.y + b.y) / 2 - 22}) scale(${1.85 * Math.min(1.15, brokenP)})`}>
                <circle cx={12} cy={12} r={11} fill="#000" stroke={c.red} strokeWidth={1.4} />
                <path d="M8 8l8 8M16 8l-8 8" stroke={c.red} strokeWidth={2.4} strokeLinecap="round" />
              </g>
            )}
          </g>
        );
      })}
      {nodes.map((n) => {
        const isPhone = n.kind === "phone";
        return (
          <g key={n.id} opacity={lerp(1, 0.55, dim)}>
            {isPhone ? (
              <g>
                <rect x={n.x - 30 * scale} y={n.y - 48 * scale} width={60 * scale} height={96 * scale} rx={12 * scale} fill={brand.t.code} stroke={c.accent} strokeWidth={3} style={{ filter: `drop-shadow(0 0 10px ${alpha(c.accent, 0.5)})` }} />
                <line x1={n.x - 8 * scale} y1={n.y + 36 * scale} x2={n.x + 8 * scale} y2={n.y + 36 * scale} stroke={c.accent} strokeWidth={3} strokeLinecap="round" />
              </g>
            ) : (
              <g>
                <circle cx={n.x} cy={n.y} r={R} fill={brand.t.code} stroke={alpha(c.text, 0.55)} strokeWidth={3} />
                <path d={`M${n.x - 14 * scale} ${n.y - 6 * scale}h24l-6 -6M${n.x + 14 * scale} ${n.y + 8 * scale}h-24l6 6`} fill="none" stroke={c.text} strokeWidth={3} strokeLinecap="round" strokeLinejoin="round" opacity={0.85} />
              </g>
            )}
            {n.label && (
              <text x={n.x} y={n.y + (isPhone ? 80 : 62) * scale} textAnchor="middle" fontFamily={brand.font.mono} fontWeight={700} fontSize={22 * scale} letterSpacing={2} fill={c.muted}>{n.label}</text>
            )}
            {!isPhone && q > 0 && (
              <g opacity={Math.min(1, q)} transform={`translate(${n.x + 20 * scale} ${n.y - 64 * scale + Math.sin((f + n.x) / 9) * 3})`}>
                <rect x={0} y={0} width={36} height={36} rx={10} fill={alpha("#000", 0.75)} stroke={c.amber} strokeWidth={2} />
                <text x={18} y={27} textAnchor="middle" fontFamily={brand.font.sans} fontWeight={800} fontSize={26} fill={c.amber}>?</text>
              </g>
            )}
          </g>
        );
      })}
      {packets.map((p, i) => {
        if ((p.show ?? 1) <= 0) return null;
        const pos = along(nodes, p.path, p.u);
        const col = p.col ?? c.accent;
        return (
          <g key={i} transform={`translate(${pos.x} ${pos.y})`} opacity={Math.min(1, p.show ?? 1)}>
            <rect x={-20} y={-14} width={40} height={28} rx={6} fill={col} style={{ filter: `drop-shadow(0 0 10px ${alpha(col, 0.9)})` }} />
            <path d="M-20 -14 L0 2 L20 -14" fill="none" stroke={brand.t.code} strokeWidth={2.5} />
            {p.tag && <text x={0} y={-24} textAnchor="middle" fontFamily={brand.font.mono} fontWeight={700} fontSize={22} fill={col}>{p.tag}</text>}
          </g>
        );
      })}
    </svg>
  );
};

/* Shared map used in the hook, the puzzle and step 3 (internal x kept <= 820 so nothing reaches the IG buttons). */
export const NODES: NetNode[] = [
  { id: "S", x: 70, y: 280, kind: "phone", label: "YOU" },
  { id: "R1", x: 240, y: 140, kind: "router" },
  { id: "R2", x: 240, y: 420, kind: "router" },
  { id: "R3", x: 440, y: 90, kind: "router" },
  { id: "R4", x: 440, y: 280, kind: "router" },
  { id: "R5", x: 440, y: 470, kind: "router" },
  { id: "R6", x: 630, y: 170, kind: "router" },
  { id: "R7", x: 630, y: 400, kind: "router" },
  { id: "D", x: 800, y: 280, kind: "phone", label: "FRIEND" },
];
export const EDGES: E[] = [
  ["S", "R1"], ["S", "R2"], ["R1", "R3"], ["R1", "R4"], ["R2", "R4"], ["R2", "R5"],
  ["R3", "R6"], ["R4", "R6"], ["R4", "R7"], ["R5", "R7"], ["R6", "D"], ["R7", "D"], ["R6", "R7"],
];
export const PATH_A = ["S", "R1", "R3", "R6", "D"];
export const PATH_B = ["S", "R2", "R5", "R7", "D"];
export const PATH_C = ["S", "R1", "R4", "R7", "D"];
export const PATH_AROUND = ["S", "R1", "R4", "R6", "D"];
export const pathEdges = (p: string[]): E[] => p.slice(1).map((id, i) => [p[i], id] as E);
