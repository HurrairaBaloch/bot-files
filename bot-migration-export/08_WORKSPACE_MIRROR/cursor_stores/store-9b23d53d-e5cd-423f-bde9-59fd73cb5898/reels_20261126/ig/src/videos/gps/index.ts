import { VideoDef, VideoData } from "../../lib";
import { GpsCover, GpsVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "Gps", Component: GpsVideo, data: data as VideoData };
export const cover: VideoDef = { compositionId: "GpsCover", Component: GpsCover, data: { ...(data as VideoData), durationInFrames: 1 } };
