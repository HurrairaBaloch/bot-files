import { useEffect, useState } from "react";
import { continueRender, delayRender, staticFile } from "remotion";

let loaded: Promise<void> | null = null;
const load = () => {
  if (!loaded) {
    const a = new FontFace("BebasNeue", `url(${staticFile("fonts/BebasNeue-Regular.ttf")})`);
    const b = new FontFace("Montserrat", `url(${staticFile("fonts/Montserrat-Bold.ttf")})`);
    const c = new FontFace("MontserratSemi", `url(${staticFile("fonts/Montserrat-SemiBold.ttf")})`);
    loaded = Promise.all([a.load(), b.load(), c.load()]).then(([fa, fb, fc]) => {
      document.fonts.add(fa);
      document.fonts.add(fb);
      document.fonts.add(fc);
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
