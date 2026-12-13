import { VideoDef, VideoData } from "../../lib";
import { JwtLoginCover, JwtLoginVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "JwtLogin", Component: JwtLoginVideo, data: data as VideoData };
export const cover: VideoDef = { compositionId: "JwtLoginCover", Component: JwtLoginCover, data: { ...(data as VideoData), durationInFrames: 1 } };
