import { useEffect, useState } from "react";
import { continueRender, delayRender, staticFile } from "remotion";

let loaded: Promise<void> | null = null;
const load = () => {
  if (!loaded) {
    const a = new FontFace("Anton", `url(${staticFile("fonts/Anton-Regular.ttf")})`);
    const b = new FontFace("BarlowC", `url(${staticFile("fonts/BarlowCondensed-Bold.ttf")})`);
    loaded = Promise.all([a.load(), b.load()]).then(([fa, fb]) => {
      document.fonts.add(fa);
      document.fonts.add(fb);
    });
  }
  return loaded;
};

export const useFonts = () => {
  const [handle] = useState(() => delayRender("fonts"));
  useEffect(() => {
    load().then(() => continueRender(handle)).catch((e) => { console.error(e); continueRender(handle); });
  }, [handle]);
};
