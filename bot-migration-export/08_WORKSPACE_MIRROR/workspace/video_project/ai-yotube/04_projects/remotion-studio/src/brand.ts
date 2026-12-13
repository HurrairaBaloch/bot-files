// Single source of truth for the look. Themes are switched per video via `applyTheme()`.
// Mirrors 00_brand-kit/brand.json - keep both in sync.

export type ThemeName = "mint" | "cyan" | "lime" | "orange" | "purple" | "magenta" | "paper";

type Theme = {
  mode: "dark" | "light";
  bg: string; bg2: string; text: string; muted: string;
  accent: string;   // the ONE decorative colour
  alt: string;      // secondary / alternate highlight
  amber: string;    // warning / limit
  red: string;      // error / bad
  inkRGB: string;   // "r,g,b" of foreground tint for lines + glass
  cardTop: string; cardBottom: string; cardBorder: string; cardShadow: string;
  pill: string;     // caption pill background
  code: string;     // code panel background
  vignette: number; glowOpacity: number;
};

const darkGlass = (ink = "255,255,255") => ({
  inkRGB: ink,
  cardTop: `rgba(${ink},0.075)`, cardBottom: `rgba(${ink},0.025)`, cardBorder: `rgba(${ink},0.13)`,
  cardShadow: "0 0 0 1px rgba(0,0,0,0.5), 0 24px 60px rgba(0,0,0,0.45)",
  code: "rgba(0,0,0,0.38)", vignette: 0.55, glowOpacity: 0.8,
});

const dark = (bg: string, bg2: string, accent: string, alt: string, pill: string): Theme => ({
  mode: "dark", bg, bg2, text: "#F3F7F5", muted: "#7F918D", accent, alt, amber: "#FFC857", red: "#FF5C6C",
  pill, ...darkGlass(),
});

export const themes: Record<ThemeName, Theme> = {
  mint: dark("#060A0D", "#0B1318", "#3DFFA2", "#5EE7FF", "rgba(6,10,13,0.78)"),
  cyan: dark("#050B10", "#0A141C", "#5EE7FF", "#3DFFA2", "rgba(5,11,16,0.78)"),
  lime: dark("#080A06", "#10140B", "#C6FF3D", "#5EE7FF", "rgba(8,10,6,0.78)"),
  orange: dark("#0C0806", "#16100B", "#FF7A1A", "#5EE7FF", "rgba(12,8,6,0.78)"),
  purple: dark("#09070F", "#110D1C", "#B07CFF", "#5EE7FF", "rgba(9,7,15,0.78)"),
  magenta: dark("#0D060B", "#170A14", "#FF4FD8", "#5EE7FF", "rgba(13,6,11,0.8)"),
  paper: {
    mode: "light", bg: "#F4F3EE", bg2: "#ECEBE3", text: "#0F1A14", muted: "#69736E",
    accent: "#0E9F55", alt: "#2563EB", amber: "#D98A00", red: "#D6293E",
    inkRGB: "15,26,20",
    cardTop: "rgba(255,255,255,0.92)", cardBottom: "rgba(255,255,255,0.7)", cardBorder: "rgba(15,26,20,0.12)",
    cardShadow: "0 1px 0 rgba(15,26,20,0.04), 0 18px 40px rgba(15,26,20,0.10)",
    pill: "rgba(255,255,255,0.9)", code: "rgba(15,26,20,0.06)", vignette: 0.07, glowOpacity: 0.55,
  },
};

export const brand = {
  name: "ByteCode Media",
  handle: "@bytecodemedia",
  color: {
    bg: "", bg2: "", text: "", muted: "", faint: "", accent: "", accentDim: "", alt: "", amber: "", red: "",
  },
  t: themes.mint as Theme,
  theme: "mint" as ThemeName,
  font: {
    sans: "'Inter', 'Segoe UI', sans-serif",
    mono: "'JetBrains Mono', 'Consolas', monospace",
    serif: "'Instrument Serif', Georgia, serif",
  },
  // 9:16 safe zones (Reels / Shorts / TikTok UI overlays)
  safe: { top: 230, bottom: 420 },
};

/** "#rrggbb" + alpha -> rgba() string */
export const alpha = (hex: string, a: number) => {
  const n = parseInt(hex.slice(1), 16);
  return `rgba(${(n >> 16) & 255},${(n >> 8) & 255},${n & 255},${a})`;
};

/** Foreground tint at alpha: white on dark themes, near-black on light themes. */
export const ink = (a: number) => `rgba(${brand.t.inkRGB},${a})`;

/** Mutates `brand.color` in place so every module holding a reference sees the new theme. */
export const applyTheme = (name?: string) => {
  const key = (name && name in themes ? name : "mint") as ThemeName;
  const t = themes[key];
  brand.t = t;
  brand.theme = key;
  Object.assign(brand.color, {
    bg: t.bg, bg2: t.bg2, text: t.text, muted: t.muted, faint: ink(0.1),
    accent: t.accent, accentDim: alpha(t.accent, t.mode === "dark" ? 0.16 : 0.14),
    alt: t.alt, amber: t.amber, red: t.red,
  });
};

applyTheme("mint");

export const WIDTH = 1080;
export const HEIGHT = 1920;
