// Tiny local rate-limited API: 1 request per second. Extra requests get 429 + Retry-After: 1.
import http from "node:http";
let last = 0;
const server = http.createServer((req, res) => {
  const now = Date.now();
  if (now - last < 1000) {
    res.writeHead(429, { "Retry-After": "1" });
    return res.end("Too Many Requests");
  }
  last = now;
  res.writeHead(200);
  res.end("ok");
});
await new Promise((r) => server.listen(0, "127.0.0.1", r));
server.unref();
export const url = `http://127.0.0.1:${server.address().port}/`;
