import { VideoDef } from "../../lib";
import { WriteAheadLogVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "WriteAheadLog", Component: WriteAheadLogVideo, data };
