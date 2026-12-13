import React, { useEffect, useState } from "react";
import { continueRender, delayRender, staticFile } from "remotion";

const faces: [string, string, string, string][] = [
  ["Inter", "fonts/inter-latin-500-normal.woff2", "500", "normal"],
  ["Inter", "fonts/inter-latin-700-normal.woff2", "700", "normal"],
  ["Inter", "fonts/inter-latin-800-normal.woff2", "800", "normal"],
  ["JetBrains Mono", "fonts/jetbrains-mono-latin-500-normal.woff2", "500", "normal"],
  ["JetBrains Mono", "fonts/jetbrains-mono-latin-700-normal.woff2", "700", "normal"],
  ["Instrument Serif", "fonts/instrument-serif-latin-400-italic.woff2", "400", "italic"],
];

export const FontsGate: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [handle] = useState(() => delayRender("brand fonts"));
  useEffect(() => {
    Promise.all(
      faces.map(([family, path, weight, style]) =>
        new FontFace(family, `url(${staticFile(path)})`, { weight, style }).load().then((f) => document.fonts.add(f)),
      ),
    )
      .catch((e) => console.error("font load failed", e))
      .finally(() => continueRender(handle));
  }, [handle]);
  return <>{children}</>;
};
