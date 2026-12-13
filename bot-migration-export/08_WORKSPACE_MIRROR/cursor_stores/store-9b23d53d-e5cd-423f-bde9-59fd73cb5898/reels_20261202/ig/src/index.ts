import { VideoDef, VideoData } from "../../lib";
import { LoadBalancerCover, LoadBalancerVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "LoadBalancer", Component: LoadBalancerVideo, data: data as VideoData };
export const cover: VideoDef = { compositionId: "LoadBalancerCover", Component: LoadBalancerCover, data: { ...(data as VideoData), durationInFrames: 1 } };
