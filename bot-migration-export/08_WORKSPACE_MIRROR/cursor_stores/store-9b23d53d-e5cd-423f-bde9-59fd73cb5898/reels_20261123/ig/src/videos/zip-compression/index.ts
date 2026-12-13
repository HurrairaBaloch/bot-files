import { VideoDef, VideoData } from "../../lib";
import { ZipCompressionCover, ZipCompressionVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "ZipCompression", Component: ZipCompressionVideo, data: data as VideoData };
export const cover: VideoDef = { compositionId: "ZipCompressionCover", Component: ZipCompressionCover, data: { ...(data as VideoData), durationInFrames: 1 } };
