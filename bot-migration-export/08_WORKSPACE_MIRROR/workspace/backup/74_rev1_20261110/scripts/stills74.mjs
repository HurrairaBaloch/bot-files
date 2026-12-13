import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition} from '@remotion/renderer';
import fs from 'fs';
const [props, outdir, ...times] = process.argv.slice(2);
const inputProps = JSON.parse(fs.readFileSync(props, 'utf8'));
const serveUrl = await bundle({entryPoint: './src/index.ts'});
const comp = await selectComposition({serveUrl, id: 'Beats', inputProps});
fs.mkdirSync(outdir, {recursive: true});
for (const t of times) { const frame = Math.min(comp.durationInFrames - 1, Math.round(parseFloat(t) * 60));
  await renderStill({composition: comp, serveUrl, output: `${outdir}/s_${t}.png`, frame, inputProps}); console.log('still', t); }
