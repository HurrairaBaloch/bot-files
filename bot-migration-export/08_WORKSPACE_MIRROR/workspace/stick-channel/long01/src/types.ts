export type Motion = "push-in" | "push-out" | "pan-left" | "pan-right" | "pan-up" | "pan-down" | "drift" | "static";
export interface TitleSpec {
  text: string; start: number; end: number;
  style?: "kinetic" | "center" | "lowerthird" | "chapter" | "quote" | "card";
  hideCaptions?: boolean;
  lineStarts?: number[];        // card: per-line reveal offsets (s) from title start       // suppress subtitles while this title is on screen
  emphasis?: string[];          // words (case-insens.) shown in gold
  sub?: string;                 // smaller line under the title / lowerthird subtitle
  position?: "center" | "top" | "bottom" | "left";
  size?: number;
}
export interface SceneSpec {
  id?: string; start: number; end: number;
  asset: string;                // path under public/, e.g. "assets/a.jpg"
  kind?: "image" | "video";
  motion?: Motion; motionAmount?: number; // 0.12 = 12% zoom/pan over the scene
  transition?: "crossfade" | "cut" | "dip"; transitionDur?: number; // into this scene
  videoStartFrom?: number; clipDur?: number; playbackRate?: number; // video only (seconds)
  zoom?: number; origin?: string; flip?: boolean; // static crop: base scale + transform-origin (e.g. "30% 40%")
  captionBottom?: number;       // per-shot subtitle height override (px from bottom)
  dim?: number;                 // 0..1 black overlay for text legibility
  grade?: { brightness?: number; contrast?: number; saturate?: number; tint?: string; blur?: number; grayscale?: number };
  titles?: TitleSpec[];
}
export interface TimelineSpec {
  fps: number; width: number; height: number; duration: number; audio: string;
  style?: { captionBottom?: number; vignette?: number; scrim?: number; gold?: string; captionSize?: number; titleCase?: boolean; wordPop?: boolean; grain?: number; captionFont?: string; captionStroke?: number };
  scenes: SceneSpec[]; titles?: TitleSpec[];
}
export interface CapWord { w: string; start: number; end: number; gold?: boolean }
export interface CapPhrase { start: number; end: number; words: CapWord[] }
