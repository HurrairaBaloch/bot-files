// Runs both snippets shown in the Reel (Node, real local HTTP server) and prints their real output with headers.
import { execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import path from "node:path";
const dir = path.dirname(fileURLToPath(import.meta.url));
for (const [title, f] of [["retry right away (broken)", "demo.mjs"], ["wait Retry-After (fixed)", "fix.mjs"]]) {
  console.log(`-- ${title}:`);
  process.stdout.write(execFileSync(process.execPath, [path.join(dir, f)]).toString());
}
