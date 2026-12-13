import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import path from "path";
import { fileURLToPath } from "url";

const root = path.join(fileURLToPath(new URL(".", import.meta.url)), "..");
const frames = (process.argv[2] || "0,90,118,120,216,300,480,704,776,843,1056,1110,1200,1356,1499")
  .split(",")
  .map((s) => Number(s.trim()))
  .filter((n) => Number.isFinite(n));

const serveUrl = await bundle({
  entryPoint: path.join(root, "src/index.ts"),
  onProgress: (p) => process.stdout.write(`\rbundle ${Math.round(p * 100)}%   `),
});
console.log("\nbundled", serveUrl);

const composition = await selectComposition({ serveUrl, id: "RockShort" });
for (const frame of frames) {
  const out = path.join(root, "qc", `f${frame}.png`);
  const t0 = Date.now();
  await renderStill({ composition, serveUrl, frame, output: out, imageFormat: "png" });
  console.log("wrote", out, `${((Date.now() - t0) / 1000).toFixed(1)}s`);
}
