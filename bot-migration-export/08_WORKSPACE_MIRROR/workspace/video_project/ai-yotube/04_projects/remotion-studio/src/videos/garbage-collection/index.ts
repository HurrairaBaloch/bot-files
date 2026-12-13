import { VideoDef, VideoData } from "../../lib";
import { GarbageCollectionCover, GarbageCollectionVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "GarbageCollection", Component: GarbageCollectionVideo, data: data as VideoData };
export const cover: VideoDef = { compositionId: "GarbageCollectionCover", Component: GarbageCollectionCover, data: { ...(data as VideoData), durationInFrames: 1 } };
