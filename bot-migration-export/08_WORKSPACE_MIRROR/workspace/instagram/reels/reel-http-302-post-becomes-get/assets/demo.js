// Real local HTTP server + Node's built-in fetch (WHATWG Fetch redirect rules, same as browsers).
// /old/<code> answers with that redirect status + Location: /new; /new echoes the method and whether a body arrived.
const http = require("http");
const log = console.log;

const server = http.createServer((req, res) => {
  let body = "";
  req.on("data", (c) => (body += c));
  req.on("end", () => {
    const m = req.url.match(/^\/old\/(\d{3})$/);
    if (m) {
      res.writeHead(Number(m[1]), { Location: "/new" });
      return res.end();
    }
    res.end(`${req.method}, body ${body ? "kept" : "empty"}`);
  });
});

let base = "";
const post = async (code, body) => {
  const r = await fetch(`${base}/old/${code}`, { method: "POST", body });
  return `${code} -> ${await r.text()}`;
};

async function main() {
  await new Promise((r) => server.listen(0, "127.0.0.1", r));
  base = `http://127.0.0.1:${server.address().port}`;
  log(await post(301, "id=7"));
  log(await post(302, "id=7"));
  log(await post(307, "id=7"));
  log(await post(308, "id=7"));
  server.close();
}
main();
