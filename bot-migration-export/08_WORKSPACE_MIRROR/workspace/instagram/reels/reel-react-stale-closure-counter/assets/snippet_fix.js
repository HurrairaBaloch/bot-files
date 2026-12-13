useEffect(() => {
  const id = setInterval(() => {
    setCount(c => c + 1); // functional
  }, 1000);
  return () => clearInterval(id);
}, []);
