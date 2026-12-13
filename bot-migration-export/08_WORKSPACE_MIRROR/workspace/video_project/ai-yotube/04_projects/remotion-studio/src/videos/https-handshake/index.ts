import { VideoDef, VideoData } from "../../lib";
import { HttpsHandshakeCover, HttpsHandshakeVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "HttpsHandshake", Component: HttpsHandshakeVideo, data: data as VideoData };
export const cover: VideoDef = { compositionId: "HttpsHandshakeCover", Component: HttpsHandshakeCover, data: { ...(data as VideoData), durationInFrames: 1 } };
