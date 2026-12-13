import React, { createContext, useContext } from "react";
import { makeTimeline, VideoData } from "../../lib";
import dataUr from "./data_ur.json";
import dataHi from "./data_hi.json";

// One scene set, two narrations (ur-PK Asad = main, hi-IN Madhur = A/B alt). Scenes read timing from context.
export type TL = ReturnType<typeof makeTimeline>;
export const tlUr = makeTimeline(dataUr as unknown as VideoData);
export const tlHi = makeTimeline(dataHi as unknown as VideoData);

const Ctx = createContext<TL | null>(null);
export const TLProvider: React.FC<{ tl: TL; children: React.ReactNode }> = ({ tl, children }) => <Ctx.Provider value={tl}>{children}</Ctx.Provider>;
export const useTL = (): TL => {
  const t = useContext(Ctx);
  if (!t) throw new Error("timeline context missing");
  return t;
};
/** frame (relative to the scene's own Sequence) at which `word` is spoken in `scene` */
export const useAt = (scene: string) => {
  const { sceneOf, wf } = useTL();
  const s0 = sceneOf(scene).startFrame;
  return (word: string, nth = 0) => wf(scene, word, nth) - s0;
};
