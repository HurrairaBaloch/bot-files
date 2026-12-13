import { VideoDef, VideoData } from "../../lib";
import { WifiCover, WifiVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "Wifi", Component: WifiVideo, data: data as VideoData };
export const cover: VideoDef = { compositionId: "WifiCover", Component: WifiCover, data: { ...(data as VideoData), durationInFrames: 1 } };
