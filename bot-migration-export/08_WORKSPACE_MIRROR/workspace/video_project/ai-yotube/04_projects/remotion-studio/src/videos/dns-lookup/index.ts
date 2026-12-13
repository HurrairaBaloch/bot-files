import { VideoDef, VideoData } from "../../lib";
import { DnsLookupCover, DnsLookupVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "DnsLookup", Component: DnsLookupVideo, data: data as VideoData };
export const cover: VideoDef = { compositionId: "DnsLookupCover", Component: DnsLookupCover, data: { ...(data as VideoData), durationInFrames: 1 } };
