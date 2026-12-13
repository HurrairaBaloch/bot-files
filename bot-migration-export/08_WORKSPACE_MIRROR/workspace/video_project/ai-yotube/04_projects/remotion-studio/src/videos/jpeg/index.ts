import { VideoDef, VideoData } from "../../lib";
import { JpegCover, JpegVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "Jpeg", Component: JpegVideo, data: data as VideoData };
export const cover: VideoDef = { compositionId: "JpegCover", Component: JpegCover, data: { ...(data as VideoData), durationInFrames: 1 } };
