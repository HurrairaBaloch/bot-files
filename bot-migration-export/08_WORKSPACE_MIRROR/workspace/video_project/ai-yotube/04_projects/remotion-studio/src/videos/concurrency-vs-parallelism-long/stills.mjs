// usage: node stills.mjs <CompositionId> <outdir> <frame,frame,...> [scale]
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import path from "path";
const [id, out, framesArg, scaleArg] = process.argv.slice(2);
const root = "/workspace/video_project/ai-yotube/04_projects/remotion-studio";
const serveUrl = await bundle({ entryPoint: path.join(root, "src/videos/concurrency-vs-parallelism-long/entry.ts") });
const composition = await selectComposition({ serveUrl, id, browserExecutable: "/usr/bin/google-chrome" });
for (const fr of framesArg.split(",").map(Number)) {
  await renderStill({ composition, serveUrl, output: `${out}/f${String(fr).padStart(5, "0")}.png`, frame: fr, scale: Number(scaleArg ?? 0.5), browserExecutable: "/usr/bin/google-chrome" });
  console.log("still", fr);
}
