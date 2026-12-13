import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import path from "path";
import { fileURLToPath } from "url";

const root = path.join(fileURLToPath(new URL(".", import.meta.url)), "..");
const frames = (process.argv[2] || "0")
  .split(",")
  .map((s) => Number(s.trim()))
  .filter((n) => Number.isFinite(n));
const id = process.argv[3] || "LanternShort";

const serveUrl = await bundle({
  entryPoint: path.join(root, "src/index.ts"),
  onProgress: (p) => process.stdout.write(`\rbundle ${Math.round(p * 100)}%   `),
});
console.log("\nbundled", serveUrl);

const composition = await selectComposition({ serveUrl, id });
for (const frame of frames) {
  const out = path.join(root, "qc", id === "LanternShort" ? `f${frame}.png` : `${id}.png`);
  const t0 = Date.now();
  await renderStill({ composition, serveUrl, frame, output: out, imageFormat: "png" });
  console.log("wrote", out, `${((Date.now() - t0) / 1000).toFixed(1)}s`);
}
