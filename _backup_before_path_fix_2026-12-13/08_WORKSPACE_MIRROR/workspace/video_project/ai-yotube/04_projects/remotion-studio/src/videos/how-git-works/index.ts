import { VideoDef, VideoData } from "../../lib";
import { HowGitWorksCover, HowGitWorksVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "HowGitWorks", Component: HowGitWorksVideo, data: data as VideoData };
export const cover: VideoDef = { compositionId: "HowGitWorksCover", Component: HowGitWorksCover, data: { ...(data as VideoData), durationInFrames: 1 } };
