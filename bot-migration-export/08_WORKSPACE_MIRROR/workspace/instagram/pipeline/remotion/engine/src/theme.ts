// Per-topic theme tokens. The motion/type system is constant; only these change per topic.
// 2026-10-31 19:40 PKT (Waqas via tech expert): topic theme library in themes.json — each topic gets its own
// background type (dark/light/gradient/tinted), accent palette and text/keyword colours.
import LIB from './themes.json';
export type Theme = {bg: string; bgGrid: string; card: string; ink: string; sub: string; accent: string; accent2: string; line: string; shadow: string; bad?: string; bgBase?: string; kind?: string; id?: string; nodes?: Record<string,string>};
export const THEMES: Record<string, Theme> = Object.fromEntries(Object.entries(LIB as any).filter(([k]) => !k.startsWith('_')).map(([k, v]: any) => [k, {...v, id: k}]));
const hex = (h: string) => { const m = h.replace('#', ''); return [0, 2, 4].map(i => parseInt(m.slice(i, i + 2), 16) / 255); };
// WCAG relative luminance of the (base) background colour
export const lum = (h: string) => { const [r, g, b] = hex(h).map(c => c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4)); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
export const isDark = (T: {bg: string; bgBase?: string}) => { const b = T.bgBase ?? (T.bg.startsWith('#') ? T.bg : '#FFFFFF'); return lum(b) < 0.25; };
// Subtitle pill: light pill on light backgrounds (unchanged look), dark outlined pill on dark backgrounds.
export const pillStyle = (T: {bg: string; bgBase?: string; accent: string}) => isDark(T)
  ? {background: 'rgba(8,10,18,0.82)', boxShadow: `inset 0 0 0 2px ${T.accent}66`}
  : {background: 'rgba(255,255,255,0.88)'};
export const solid = (T: {bg: string; bgBase?: string}) => T.bgBase ?? T.bg;
// "Click a link" = the web / network topic: cool paper-blue sky, indigo request + teal response.
export const linkTheme: Theme = {
  bg: '#EEF3FB', bgGrid: 'rgba(60,90,160,0.07)', card: '#FFFFFF', ink: '#14213D', sub: '#5B6785',
  accent: '#4F5BD5', accent2: '#12A594', line: '#9AA6C4',
  shadow: '0 10px 30px rgba(20,33,61,0.10), 0 2px 6px rgba(20,33,61,0.06)',
  nodes: {browser: '#4F5BD5', dns: '#F59E0B', server: '#0EA5E9', db: '#12A594'},
};
