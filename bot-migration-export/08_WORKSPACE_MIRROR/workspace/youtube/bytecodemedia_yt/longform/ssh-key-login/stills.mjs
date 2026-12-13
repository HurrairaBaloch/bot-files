import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition} from '@remotion/renderer';
import path from 'path';
const times = process.argv.slice(3).map(Number); const outDir = process.argv[2];
const serveUrl = await bundle({entryPoint: path.resolve('src/index.ts'), publicDir: path.resolve('public')});
const comp = await selectComposition({serveUrl, id: 'SshLogin'});
for (const t of times) { const frame = Math.min(comp.durationInFrames - 1, Math.round(t * 60));
  await renderStill({composition: comp, serveUrl, output: `${outDir}/f_${t.toFixed(1).padStart(6, '0')}.png`, frame}); console.log('ok', t); }
