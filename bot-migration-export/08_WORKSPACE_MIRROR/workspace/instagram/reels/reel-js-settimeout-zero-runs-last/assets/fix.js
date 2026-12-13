const log = console.log;
setTimeout(() => log("timer"), 0);
queueMicrotask(() => log("microtask"));
log("sync");
