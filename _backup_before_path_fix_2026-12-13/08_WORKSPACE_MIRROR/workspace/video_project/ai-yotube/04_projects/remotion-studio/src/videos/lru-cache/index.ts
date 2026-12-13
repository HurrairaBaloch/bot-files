import { VideoDef } from "../../lib";
import { LruCacheVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "LruCache", Component: LruCacheVideo, data };
