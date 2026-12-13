import { makeTimeline, VideoData } from "../../lib";
import data from "./data_hi.json";

// Hindi/Urdu test Reel (hi-IN-MadhurNeural +14%, Roman Urdu captions, sync_shift 0.085)
export const { sceneOf, wf, DURATION } = makeTimeline(data as unknown as VideoData);
export { data };
/** frame (relative to the scene's own Sequence) at which `word` is spoken in `scene` */
export const atOf = (scene: string) => {
  const s0 = sceneOf(scene).startFrame;
  return (word: string, nth = 0) => wf(scene, word, nth) - s0;
};
