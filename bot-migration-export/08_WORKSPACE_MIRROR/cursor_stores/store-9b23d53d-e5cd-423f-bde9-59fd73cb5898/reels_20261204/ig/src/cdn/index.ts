import { VideoDef, VideoData } from "../../lib";
import { CdnCover, CdnVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "Cdn", Component: CdnVideo, data: data as VideoData };
export const cover: VideoDef = { compositionId: "CdnCover", Component: CdnCover, data: { ...(data as VideoData), durationInFrames: 1 } };
