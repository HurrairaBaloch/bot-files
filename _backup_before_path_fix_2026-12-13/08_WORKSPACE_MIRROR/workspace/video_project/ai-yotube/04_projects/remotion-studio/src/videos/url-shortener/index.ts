import { VideoDef, VideoData } from "../../lib";
import { UrlShortenerCover, UrlShortenerVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "UrlShortener", Component: UrlShortenerVideo, data: data as VideoData };
export const cover: VideoDef = { compositionId: "UrlShortenerCover", Component: UrlShortenerCover, data: { ...(data as VideoData), durationInFrames: 1 } };
