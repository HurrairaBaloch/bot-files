// Runs both snippets shown in the Reel (Node) and prints their real output with headers.
const { execFileSync } = require("child_process");
const path = require("path");
for (const [title, f] of [["var (broken)", "demo.js"], ["let (fixed)", "fix.js"]]) {
  console.log(`-- ${title}:`);
  process.stdout.write(execFileSync(process.execPath, [path.join(__dirname, f)]).toString());
}
