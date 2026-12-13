import { VideoDef, VideoData } from "../../lib";
import { BinarySearchCover, BinarySearchVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "BinarySearchHi", Component: BinarySearchVideo, data: data as unknown as VideoData };
export const cover: VideoDef = { compositionId: "BinarySearchCover", Component: BinarySearchCover, data: { ...(data as unknown as VideoData), durationInFrames: 1 } };
