import { VideoDef, VideoData } from "../../lib";
import { HashMapCover, HashMapVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "HashMap", Component: HashMapVideo, data: data as VideoData };
export const cover: VideoDef = { compositionId: "HashMapCover", Component: HashMapCover, data: { ...(data as VideoData), durationInFrames: 1 } };
