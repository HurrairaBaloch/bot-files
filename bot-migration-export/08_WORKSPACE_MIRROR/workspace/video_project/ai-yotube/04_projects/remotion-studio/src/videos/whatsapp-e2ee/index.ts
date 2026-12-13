import { VideoDef } from "../../lib";
import { WhatsappE2eeHiVideo, WhatsappE2eeUrVideo } from "./Video";
import { tlHi, tlUr } from "./timeline";

// Urdu-voice sample (main: ur-PK-AsadNeural) + Hindi-voice A/B (hi-IN-MadhurNeural). Same scenes and captions.
export const videoUr: VideoDef = { compositionId: "WhatsappE2eeUr", Component: WhatsappE2eeUrVideo, data: tlUr.data };
export const videoHi: VideoDef = { compositionId: "WhatsappE2eeHi", Component: WhatsappE2eeHiVideo, data: tlHi.data };
