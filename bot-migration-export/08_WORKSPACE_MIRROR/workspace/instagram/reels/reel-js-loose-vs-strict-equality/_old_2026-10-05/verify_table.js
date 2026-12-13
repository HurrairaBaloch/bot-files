// Asserts every row of the table scene against real Node output.
const assert = require("assert");
const rows = [
  ["[] == false", [] == false, true],
  ["[] === false", [] === false, false],
  ["'' == 0", '' == 0, true],
  ["null == 0", null == 0, false],
  ["null == undefined", null == undefined, true],
  ["NaN == NaN", NaN == NaN, false],
];
for (const [expr, got, want] of rows) { assert.strictEqual(got, want, expr); console.log("PASS", expr, "->", got); }
// flow steps: false -> 0, [] -> "" -> 0
assert.strictEqual(Number(false), 0); assert.strictEqual(String([]), ""); assert.strictEqual(Number(""), 0);
console.log("PASS flow: Number(false)=0, String([])='', Number('')=0");
