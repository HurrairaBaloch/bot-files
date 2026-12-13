import { VideoDef, VideoData } from "../../lib";
import { QrCodeCover, QrCodeVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "QrCode", Component: QrCodeVideo, data: data as VideoData };
export const cover: VideoDef = { compositionId: "QrCodeCover", Component: QrCodeCover, data: { ...(data as VideoData), durationInFrames: 1 } };
