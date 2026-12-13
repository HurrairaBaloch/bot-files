// any switches the checker off — bad value reaches runtime
function double(n: any): number {
  return n * 2;
}
const raw: any = "oops"; // pretend API returned a string
const result = double(raw);
console.log("result=" + String(result));
console.log("typeof=" + typeof result);
