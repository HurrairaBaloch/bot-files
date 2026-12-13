import { VideoDef, VideoData } from "../../lib";
import { BrowserCachingCover, BrowserCachingVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "BrowserCaching", Component: BrowserCachingVideo, data: data as VideoData };
export const cover: VideoDef = { compositionId: "BrowserCachingCover", Component: BrowserCachingCover, data: { ...(data as VideoData), durationInFrames: 1 } };
