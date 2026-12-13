import { VideoDef, VideoData } from "../../lib";
import { DbIndexCover, DbIndexVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "DbIndex", Component: DbIndexVideo, data: data as VideoData };
export const cover: VideoDef = { compositionId: "DbIndexCover", Component: DbIndexCover, data: { ...(data as VideoData), durationInFrames: 1 } };
