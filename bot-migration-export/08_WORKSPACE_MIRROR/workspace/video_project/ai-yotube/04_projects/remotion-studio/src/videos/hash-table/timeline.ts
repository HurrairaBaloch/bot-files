import { makeTimeline, VideoData } from "../../lib";
import data from "./data.json";

export const { sceneOf, wf, DURATION } = makeTimeline(data as VideoData);
export { data };
