import { url } from "./server.mjs";
for (let i = 0; i < 4; i++) {
  const res = await fetch(url);
  console.log(res.status);
}
process.exit(0);
import { url } from "./server.mjs";
// sleep: node:timers/promises
import { setTimeout as sleep } from "node:timers/promises";
for (let i = 0; i < 4; i++) {
  let res = await fetch(url);
  if (res.status === 429) {
    const sec = res.headers
      .get("retry-after");
    await sleep(sec * 1000);
    res = await fetch(url);
  }
  console.log(res.status);
}
process.exit(0);
