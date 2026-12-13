// AI-suggested ZIP regex vs the checked one (Node)
const ai = /\d{5}/, fixed = /^\d{5}$/;
for (const s of ["12345","123456","abc12345xyz"]) console.log(`${ai}.test("${s}") ->`, ai.test(s), ` ${fixed}.test("${s}") ->`, fixed.test(s));
