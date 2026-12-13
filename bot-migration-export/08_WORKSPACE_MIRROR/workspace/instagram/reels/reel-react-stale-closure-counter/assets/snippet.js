// Asked in React interviews
useEffect(() => {
  const id = setInterval(() => {
    setCount(count + 1); // stale!
  }, 1000);
  return () => clearInterval(id);
}, []); // empty deps
