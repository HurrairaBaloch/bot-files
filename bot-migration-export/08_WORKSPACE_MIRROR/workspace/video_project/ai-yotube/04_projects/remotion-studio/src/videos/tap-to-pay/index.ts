import { VideoDef, VideoData } from "../../lib";
import { TapToPayCover, TapToPayVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "TapToPay", Component: TapToPayVideo, data: data as VideoData };
export const cover: VideoDef = { compositionId: "TapToPayCover", Component: TapToPayCover, data: { ...(data as VideoData), durationInFrames: 1 } };
