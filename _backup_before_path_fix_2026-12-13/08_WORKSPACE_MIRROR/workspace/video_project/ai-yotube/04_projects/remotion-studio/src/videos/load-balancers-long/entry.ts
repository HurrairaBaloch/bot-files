// Separate entry for the 16:9 long video so the shared 9:16 Root/registry stay untouched.
import { registerRoot } from "remotion";
import { Root16 } from "./Root16";

registerRoot(Root16);
