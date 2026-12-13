const items = [1, 2, 3];
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function work(n) {
  await sleep(50);
  console.log("item", n);
}

(async () => {
  console.log("start");
  for (const n of items) {
    await work(n);
  }
  console.log("done");
})();
