import { VideoDef, VideoData } from "../../lib";
import { HttpCookiesCover, HttpCookiesVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "HttpCookies", Component: HttpCookiesVideo, data: data as VideoData };
export const cover: VideoDef = { compositionId: "HttpCookiesCover", Component: HttpCookiesCover, data: { ...(data as VideoData), durationInFrames: 1 } };
