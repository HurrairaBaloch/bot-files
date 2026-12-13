// usage: node stills.mjs <CompositionId> <outdir> <frame,frame,...> [scale]
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import path from "path";
const [id, out, framesArg, scaleArg] = process.argv.slice(2);
const root = "C:/Users/zahid/Downloads/bot-migration-export/bot-migration-export/08_WORKSPACE_MIRROR/workspace/video_project/ai-yotube/04_projects/remotion-studio";
const serveUrl = await bundle({ entryPoint: path.join(root, "src/index.ts") });
const composition = await selectComposition({ serveUrl, id, browserExecutable: "C:/Program Files/Google/Chrome/Application/chrome.exe" });
for (const fr of framesArg.split(",").map(Number)) {
  await renderStill({ composition, serveUrl, output: `${out}/f${String(fr).padStart(5, "0")}.png`, frame: fr, scale: Number(scaleArg ?? 0.5), browserExecutable: "C:/Program Files/Google/Chrome/Application/chrome.exe" });
  console.log("still", fr);
}
