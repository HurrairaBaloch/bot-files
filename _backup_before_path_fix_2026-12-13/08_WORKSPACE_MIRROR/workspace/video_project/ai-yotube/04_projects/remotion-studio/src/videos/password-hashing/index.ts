import { VideoDef, VideoData } from "../../lib";
import { PasswordHashingCover, PasswordHashingVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "PasswordHashing", Component: PasswordHashingVideo, data: data as VideoData };
export const cover: VideoDef = { compositionId: "PasswordHashingCover", Component: PasswordHashingCover, data: { ...(data as VideoData), durationInFrames: 1 } };
