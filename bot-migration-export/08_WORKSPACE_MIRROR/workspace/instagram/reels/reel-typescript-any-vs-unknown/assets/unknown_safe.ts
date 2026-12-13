// unknown forces narrowing before use
function double(n: unknown): number {
  if (typeof n !== "number") {
    throw new Error("not a number");
  }
  return n * 2;
}
const raw: unknown = "oops";
try {
  const result = double(raw);
  console.log("result=" + String(result));
} catch (e: any) {
  console.log("caught=" + e.message);
}
console.log("safe=true");
