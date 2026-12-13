import { VideoDef, VideoData } from "../../lib";
import { PacketRoutingCover, PacketRoutingVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "PacketRouting", Component: PacketRoutingVideo, data: data as VideoData };
export const cover: VideoDef = { compositionId: "PacketRoutingCover", Component: PacketRoutingCover, data: { ...(data as VideoData), durationInFrames: 1 } };
