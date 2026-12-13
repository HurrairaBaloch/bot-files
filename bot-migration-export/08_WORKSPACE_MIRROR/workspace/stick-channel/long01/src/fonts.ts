import { useEffect, useState } from "react";
import { continueRender, delayRender, staticFile } from "remotion";
let loaded: Promise<void> | null = null;
const load = () => {
  if (!loaded) {
    const defs: [string, string][] = [
      ["BebasNeue", "BebasNeue-Regular.ttf"], ["Montserrat", "Montserrat-Bold.ttf"],
      ["MontserratSemi", "Montserrat-SemiBold.ttf"], ["MontserratMed", "Montserrat-Medium.ttf"],
    ];
    loaded = Promise.all(defs.map(([n, f]) => new FontFace(n, `url(${staticFile("fonts/" + f)})`).load()))
      .then((fs) => { fs.forEach((f) => document.fonts.add(f)); });
  }
  return loaded;
};
export const useFonts = () => {
  const [h] = useState(() => delayRender("fonts"));
  useEffect(() => { load().then(() => continueRender(h)).catch((e) => { console.error(e); continueRender(h); }); }, [h]);
};
