"use strict";
// unknown forces narrowing before use
function double(n) {
    if (typeof n !== "number") {
        throw new Error("not a number");
    }
    return n * 2;
}
const raw = "oops";
try {
    const result = double(raw);
    console.log("result=" + String(result));
}
catch (e) {
    console.log("caught=" + e.message);
}
console.log("safe=true");
