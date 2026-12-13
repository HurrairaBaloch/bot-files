/** Fix: functional updater setCount(c => c + 1) — never reads a closed-over count. */
function fixedCounter(ticks) {
  let count = 0;
  function setCount(next) {
    count = typeof next === "function" ? next(count) : next;
  }
  for (let i = 0; i < ticks; i++) {
    setCount((c) => c + 1);
  }
  return count;
}

const after1 = fixedCounter(1);
const after3 = fixedCounter(3);
const after5 = fixedCounter(5);
console.log("after1=" + after1);
console.log("after3=" + after3);
console.log("after5=" + after5);
console.log("ok=" + (after1 === 1 && after3 === 3 && after5 === 5));
