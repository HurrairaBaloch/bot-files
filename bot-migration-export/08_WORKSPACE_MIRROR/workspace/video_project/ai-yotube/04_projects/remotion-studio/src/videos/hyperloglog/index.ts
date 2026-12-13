import { VideoDef } from "../../lib";
import { HyperloglogVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "Hyperloglog", Component: HyperloglogVideo, data };
