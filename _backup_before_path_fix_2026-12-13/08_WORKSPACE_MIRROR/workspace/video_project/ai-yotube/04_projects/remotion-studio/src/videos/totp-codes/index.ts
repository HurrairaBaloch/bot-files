import { VideoDef, VideoData } from "../../lib";
import { TotpCodesCover, TotpCodesVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "TotpCodes", Component: TotpCodesVideo, data: data as VideoData };
export const cover: VideoDef = { compositionId: "TotpCodesCover", Component: TotpCodesCover, data: { ...(data as VideoData), durationInFrames: 1 } };
