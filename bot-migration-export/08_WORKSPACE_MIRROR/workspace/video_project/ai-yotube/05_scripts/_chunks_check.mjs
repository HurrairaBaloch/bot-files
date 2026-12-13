// Prints KeywordCaptions chunks (bundles shared/ReelUpgrades buildKeywordChunks via esbuild) for a data.json.
import { readFileSync } from "fs";
import { execSync } from "child_process";
const root = "/workspace/video_project/ai-yotube/04_projects/remotion-studio";
const src = readFileSync(`${root}/src/shared/ReelUpgrades.tsx`, "utf8");
const m = src.match(/const stripP[\s\S]*?\n};\n/);
const code = execSync(`${root}/node_modules/.bin/esbuild --loader=ts --format=esm`, { input: m[0].replace("export const", "const") + "\nexport { buildKeywordChunks };" }).toString();
const mod = await import("data:text/javascript," + encodeURIComponent(code));
const d = JSON.parse(readFileSync(process.argv[2], "utf8"));
const ch = mod.buildKeywordChunks(d.words);
let bad = 0;
for (const c of ch) {
  const t = c.words.map((w) => w.text).join(" ");
  const flag = c.words.length === 1 ? "  <-- LONE" : "";
  if (flag) bad++;
  console.log(`${c.start.toFixed(2).padStart(6)} ${c.words[0].scene.padEnd(8)} ${t}${flag}`);
}
// number+unit split check: chunk ending in a number followed by chunk starting with a unit-like word
for (let i = 0; i + 1 < ch.length; i++) {
  const a = ch[i].words.at(-1).text, b = ch[i + 1].words[0].text;
  if (/\d/.test(a) && /^(characters|GHz|KB|MB|bytes|ms|billion|hex)/i.test(b)) { console.log("SPLIT:", a, "|", b); bad++; }
}
console.log("chunks", ch.length, "issues", bad);
