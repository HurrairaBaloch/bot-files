// Per-topic theme tokens. The motion/type system is constant; only these change per topic.
export type Theme = {bg: string; bgGrid: string; card: string; ink: string; sub: string; accent: string; accent2: string; line: string; shadow: string; nodes: Record<string,string>};
// "Click a link" = the web / network topic: cool paper-blue sky, indigo request + teal response.
export const linkTheme: Theme = {
  bg: '#EEF3FB', bgGrid: 'rgba(60,90,160,0.07)', card: '#FFFFFF', ink: '#14213D', sub: '#5B6785',
  accent: '#4F5BD5', accent2: '#12A594', line: '#9AA6C4',
  shadow: '0 10px 30px rgba(20,33,61,0.10), 0 2px 6px rgba(20,33,61,0.06)',
  nodes: {browser: '#4F5BD5', dns: '#F59E0B', server: '#0EA5E9', db: '#12A594'},
};
