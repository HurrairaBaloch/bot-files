import { VideoDef, VideoData } from "../../lib";
import { BluetoothCover, BluetoothVideo } from "./Video";
import { data } from "./timeline";

export const video: VideoDef = { compositionId: "Bluetooth", Component: BluetoothVideo, data: data as VideoData };
export const cover: VideoDef = { compositionId: "BluetoothCover", Component: BluetoothCover, data: { ...(data as VideoData), durationInFrames: 1 } };
