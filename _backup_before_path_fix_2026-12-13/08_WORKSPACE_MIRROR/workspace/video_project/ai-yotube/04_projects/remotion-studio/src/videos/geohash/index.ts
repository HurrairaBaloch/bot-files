import { VideoDef, VideoData } from "../../lib";
import { GeohashCover, GeohashVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "Geohash", Component: GeohashVideo, data: data as unknown as VideoData };
export const cover: VideoDef = { compositionId: "GeohashCover", Component: GeohashCover, data: { ...(data as unknown as VideoData), durationInFrames: 1 } };
