#!/usr/bin/env node
// ByteCode Media thumbnail generator: Satori (HTML/CSS->SVG) + resvg (SVG->PNG). 1280x720.
import satori from 'satori';
import { Resvg } from '@resvg/resvg-js';
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const D = path.dirname(fileURLToPath(import.meta.url));
const nm = p => path.join(D, 'node_modules', p);
const args = {}; const av = process.argv.slice(2);
for (let i = 0; i < av.length; i++) if (av[i].startsWith('--')) { const k = av[i].slice(2); const v = av[i+1] && !av[i+1].startsWith('--') ? av[++i] : true; args[k] = v; }
if (!args.layout || !args.text || !args.out) { console.log(`Usage: thumbgen --layout payoff|split|list|photo --text "3-5 WORDS" --out f.png
  [--icon tabler-name|si:brand] [--accent #hex] [--sub "small tag"] [--number 5]
  split: [--left "BEFORE" --right "AFTER" --left-icon x --right-icon check]
  [--highlight WORD]  word drawn in accent color   [--badge "404"] red callout
  photo: --bg image.png [--side left|right] [--size 150] [--text-width 700] [--no-brand]`); process.exit(1); }
const ACC = args.accent || '#FFD400';
function icon(name, color, size) {
  let svg;
  if (name.startsWith('si:')) { const f = nm(`simple-icons/icons/${name.slice(3)}.svg`); svg = fs.readFileSync(f, 'utf8').replace('<svg ', `<svg fill="${color}" `); }
  else { let f = nm(`@tabler/icons/icons/outline/${name}.svg`); const fl = nm(`@tabler/icons/icons/filled/${name.replace(/-filled$/,"")}.svg`); if (name.endsWith("-filled") || !fs.existsSync(f)) f = fl;
    svg = fs.readFileSync(f, 'utf8').replace(/currentColor/g, color).replace(/stroke-width="2"/, 'stroke-width="2.6"'); }
  return { type: 'img', props: { src: 'data:image/svg+xml;base64,' + Buffer.from(svg).toString('base64'), width: size, height: size, style: { width: size, height: size } } };
}
const h = (style, children = [], type = 'div') => ({ type, props: { style: { display: 'flex', ...style }, children } });
const OUT = '#000'; const outline = (w=7) => { const s=[]; for (let a=0;a<16;a++){const r=a*Math.PI/8; s.push(`${(Math.cos(r)*w).toFixed(1)}px ${(Math.sin(r)*w).toFixed(1)}px 1px ${OUT}`);} s.push('0 14px 24px rgba(0,0,0,.8)'); return s.join(','); };
function bigText(text, size, maxW, align='flex-start') {
  const hl = (args.highlight || '').toUpperCase();
  const words = text.toUpperCase().split(/\s+/).map(w => h({ color: hl && w.replace(/[^A-Z0-9]/g,'') === hl.replace(/[^A-Z0-9]/g,'') ? ACC : '#fff', marginRight: size*0.22 }, w, 'span'));
  return h({ flexWrap: 'wrap', maxWidth: maxW, justifyContent: align, fontFamily: 'Anton', fontSize: size, lineHeight: 1.0, textShadow: outline(Math.round(size/16)), letterSpacing: 1 }, words);
}
const bg = (glow) => ({ width: 1280, height: 720, position: 'relative', overflow: 'hidden',
  backgroundColor: '#07090f', backgroundImage: `radial-gradient(circle at 75% 50%, ${glow}55 0%, #07090f00 55%), linear-gradient(135deg, #0b1020 0%, #05060a 100%)` });
const grid = () => process.env.NOGRID ? null : h({ position: 'absolute', left: 0, top: 0, width: 1280, height: 720, opacity: .10,
  backgroundImage: 'linear-gradient(#fff 1px, transparent 1px), linear-gradient(90deg, #fff 1px, transparent 1px)', backgroundSize: '64px 64px' });
const brand = () => h({ position: 'absolute', left: 36, bottom: 28, alignItems: 'center', fontFamily: 'Inter', fontWeight: 800, fontSize: 26, color: '#ffffffcc' }, [h({ width: 14, height: 14, backgroundColor: ACC, borderRadius: 3, marginRight: 10 }), 'BYTECODE']);
const sub = () => args.sub ? h({ position: 'absolute', left: 48, top: 40, backgroundColor: ACC, color: '#000', fontFamily: 'Inter', fontWeight: 900, fontSize: 34, padding: '8px 20px', borderRadius: 8, transform: 'rotate(-2deg)' }, String(args.sub).toUpperCase()) : null;
const glowCircle = (inner, size, col) => h({ width: size+120, height: size+120, borderRadius: size, alignItems: 'center', justifyContent: 'center', backgroundImage: `radial-gradient(circle, ${col}88 0%, ${col}00 70%)` }, [glowCore(inner, size, col)]);
const glowCore = (inner, size, col) => h({ width: size, height: size, borderRadius: size, alignItems: 'center', justifyContent: 'center', backgroundColor: '#0d1426', border: `10px solid ${col}` }, [inner]);
function payoff() {
  const ic = args.icon || 'world-www'; const col = args['icon-color'] || '#4cc9ff';
  return h(bg(col), [grid(),
    h({ position: 'absolute', right: 70, top: 110 }, [glowCircle(icon(ic, col, 300), 480, col)]),
    args.badge ? h({ position: 'absolute', right: 40, top: 70, backgroundColor: '#ff2d3d', color: '#fff', fontFamily: 'Anton', fontSize: 84, padding: '4px 26px', borderRadius: 14, border: '6px solid #fff', transform: 'rotate(8deg)', boxShadow: '0 10px 30px rgba(0,0,0,.7)' }, String(args.badge)) : null,
    h({ position: 'absolute', left: 48, top: 0, height: 720, alignItems: 'center' }, [bigText(args.text, 150, 700)]),
    h({ position: 'absolute', left: 620, top: 470, transform: 'rotate(-25deg)' }, [icon('arrow-big-right-filled', ACC, 170)]),
    sub(), brand()].filter(Boolean));
}
function split() {
  const L = h({ width: 640, height: 720, flexDirection: 'column', alignItems: 'center', justifyContent: 'center', backgroundImage: 'linear-gradient(160deg,#3a0610,#12030a)' },
    [icon(args['left-icon'] || 'x', '#ff2d3d', 260), h({ fontFamily: 'Anton', fontSize: 70, color: '#ff4d5a', textShadow: outline(5), marginTop: 6 }, String(args.left || 'WRONG').toUpperCase())]);
  const R = h({ width: 640, height: 720, flexDirection: 'column', alignItems: 'center', justifyContent: 'center', backgroundImage: 'linear-gradient(200deg,#033a1c,#02120a)' },
    [icon(args['right-icon'] || 'check', '#2dff7a', 260), h({ fontFamily: 'Anton', fontSize: 70, color: '#3dff88', textShadow: outline(5), marginTop: 6 }, String(args.right || 'RIGHT').toUpperCase())]);
  return h({ ...bg('#000000'), flexDirection: 'row' }, [L, R,
    h({ position: 'absolute', left: 628, top: 0, width: 24, height: 720, backgroundColor: ACC, transform: 'skewX(-8deg)' }),
    h({ position: 'absolute', left: 0, top: 26, width: 1280, justifyContent: 'center' }, [bigText(args.text, 120, 1220, 'center')]),
    args.icon ? h({ position: 'absolute', left: 495, top: 235 }, [glowCircle(icon(args.icon, ACC, 120), 170, ACC)]) : null,
    brand()].filter(Boolean));
}
function list() {
  const n = String(args.number || '5'); const col = args['icon-color'] || '#ff2d3d';
  return h(bg(col), [grid(),
    h({ position: 'absolute', left: 30, top: -40, fontFamily: 'Anton', fontSize: 640, lineHeight: 1, color: ACC, textShadow: outline(14) }, n),
    h({ position: 'absolute', left: n.length > 1 ? 560 : 360, top: 0, height: 720, alignItems: 'center' }, [bigText(args.text, 130, n.length > 1 ? 680 : 560)]),
    h({ position: 'absolute', right: -10, bottom: -20 }, [glowCircle(icon(args.icon || "bug", col, 220), 320, col)]),
    sub(), brand()].filter(Boolean));
}
function photo() {
  // photo mode: realistic background image (--bg) + dark gradient behind text on --side left|right (default left)
  const b = fs.readFileSync(args.bg); const ext = args.bg.toLowerCase().endsWith('.jpg') || args.bg.toLowerCase().endsWith('.jpeg') ? 'jpeg' : 'png';
  const right = args.side === 'right'; const tw = Number(args['text-width'] || 700); const fs_ = Number(args.size || 150);
  const grad = right ? 'linear-gradient(270deg, rgba(0,0,0,.88) 0%, rgba(0,0,0,.6) 38%, rgba(0,0,0,0) 62%)' : 'linear-gradient(90deg, rgba(0,0,0,.88) 0%, rgba(0,0,0,.6) 38%, rgba(0,0,0,0) 62%)';
  return h({ width: 1280, height: 720, position: 'relative', overflow: 'hidden', backgroundColor: '#000' }, [
    { type: 'img', props: { src: `data:image/${ext};base64,` + b.toString('base64'), width: 1280, height: 720, style: { position: 'absolute', left: 0, top: 0, width: 1280, height: 720, objectFit: 'cover' } } },
    h({ position: 'absolute', left: 0, top: 0, width: 1280, height: 720, backgroundImage: grad }),
    h({ position: 'absolute', left: 0, bottom: 0, width: 1280, height: 200, backgroundImage: 'linear-gradient(0deg, rgba(0,0,0,.55), rgba(0,0,0,0))' }),
    args.badge ? h({ position: 'absolute', [right ? 'left' : 'right']: 40, top: 40, backgroundColor: '#ff2d3d', color: '#fff', fontFamily: 'Anton', fontSize: 78, padding: '2px 24px', borderRadius: 14, border: '6px solid #fff', transform: right ? 'rotate(-7deg)' : 'rotate(7deg)', boxShadow: '0 10px 30px rgba(0,0,0,.7)' }, String(args.badge)) : null,
    h({ position: 'absolute', [right ? 'right' : 'left']: 48, top: 0, height: 720, alignItems: 'center' }, [bigText(args.text, fs_, tw, right ? 'flex-end' : 'flex-start')]),
    sub(), args['no-brand'] ? null : brand()].filter(Boolean));
}
const tree = { payoff, split, list, photo }[args.layout]();
if (process.env.NOGRID) {}
const fonts = [
  { name: 'Anton', data: fs.readFileSync(nm('@fontsource/anton/files/anton-latin-400-normal.woff')), weight: 400 },
  { name: 'Inter', data: fs.readFileSync(nm('@fontsource/inter/files/inter-latin-800-normal.woff')), weight: 800 },
  { name: 'Inter', data: fs.readFileSync(nm('@fontsource/inter/files/inter-latin-900-normal.woff')), weight: 900 }];
const svg = await satori(tree, { width: 1280, height: 720, fonts });
if (process.env.SVG) fs.writeFileSync(process.env.SVG, svg);
fs.writeFileSync(args.out, new Resvg(svg, { fitTo: { mode: 'width', value: 1280 } }).render().asPng());
console.log('wrote', args.out);
