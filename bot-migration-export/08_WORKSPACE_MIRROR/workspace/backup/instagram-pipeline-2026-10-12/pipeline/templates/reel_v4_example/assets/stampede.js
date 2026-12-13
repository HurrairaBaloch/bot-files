// Cache stampede demo: 10,000 concurrent requests for ONE expired key.
let dbCalls = 0;
const cache = new Map();
const inflight = new Map();
const db = {
  query: async (key) => {
    dbCalls++;
    await new Promise((r) => setTimeout(r, 50));
    return `row:${key}`;
  },
};

async function getNaive(key) {
  const hit = cache.get(key);
  if (hit) return hit;
  const v = await db.query(key);
  cache.set(key, v);
  return v;
}

async function getShared(key) {
  const hit = cache.get(key);
  if (hit) return hit;
  if (!inflight.has(key))
    inflight.set(key, db.query(key));
  const v = await inflight.get(key);
  inflight.delete(key);
  cache.set(key, v);
  return v;
}

async function run(get) {
  dbCalls = 0;
  cache.clear();
  await Promise.all(Array.from({ length: 10000 }, () => get("product:42")));
  return dbCalls;
}

(async () => {
  console.log(`naive db calls: ${await run(getNaive)}`);
  console.log(`shared db calls: ${await run(getShared)}`);
})();
