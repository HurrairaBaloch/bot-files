import { url } from "./server.mjs";
for (let i = 0; i < 4; i++) {
  const res = await fetch(url);
  console.log(res.status);
}
process.exit(0);
