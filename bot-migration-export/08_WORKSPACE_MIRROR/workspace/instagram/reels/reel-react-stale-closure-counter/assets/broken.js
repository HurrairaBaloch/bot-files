/** Minimal repro of React stale-closure counter trap (no React needed).
 * Models: useEffect(() => { setInterval(() => setCount(count + 1), 1000) }, [])
 * The effect closes over count=0, so every tick does setCount(0 + 1) → stuck at 1.
 */
function brokenCounter(ticks) {
  let count = 0;
  function setCount(next) {
    count = typeof next === "function" ? next(count) : next;
  }
  // Mount: effect with [] captures count === 0
  const closedOverCount = count; // 0 — stale forever
  for (let i = 0; i < ticks; i++) {
    setCount(closedOverCount + 1); // always setCount(1)
  }
  return count;
}

const after1 = brokenCounter(1);
const after3 = brokenCounter(3);
const after5 = brokenCounter(5);
console.log("after1=" + after1);
console.log("after3=" + after3);
console.log("after5=" + after5);
console.log("stuck=" + (after1 === 1 && after3 === 1 && after5 === 1));
