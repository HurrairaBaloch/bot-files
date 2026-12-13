// Every JS line shown in the Reel, run for real (Node)
console.log('> [1,10,2].sort()      ', JSON.stringify([1,10,2].sort()));
console.log('> [5, 25, 100].sort()  ', JSON.stringify([5,25,100].sort()));
console.log('> [1, 10, 2].sort((a, b) => a - b)', JSON.stringify([1,10,2].sort((a, b) => a - b)));
console.log('"10" < "2" :', "10" < "2", '| 10 < 2 :', 10 < 2);
console.log('Node', process.version);
