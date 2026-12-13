const log = console.log;
const p = Promise.resolve();
log("A");
setTimeout(() => log("B"), 0);
p.then(() => log("C"));
log("D");
