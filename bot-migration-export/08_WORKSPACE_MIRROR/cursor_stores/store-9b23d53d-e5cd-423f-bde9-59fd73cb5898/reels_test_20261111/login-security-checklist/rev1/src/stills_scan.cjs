// usage: node stills_scan.cjs REEL_DIR outdir frames(comma) [--scan]
const fs=require('fs'),path=require('path');const {createRequire}=require('module');
const eng='/workspace/instagram/pipeline/remotion/engine';const req=createRequire(path.join(eng,'package.json'));
const {bundle}=req('@remotion/bundler');const {openBrowser,selectComposition,renderStill}=req('@remotion/renderer');
(async()=>{const dir=path.resolve(process.argv[2]);const out=path.resolve(process.argv[3]);fs.mkdirSync(out,{recursive:true});
 const props=JSON.parse(fs.readFileSync(path.join(dir,'work/props.json')));const scan=process.argv.includes('--scan');const ip={...props,scanLayout:scan};
 let frames=process.argv[4]==='segs'?props.segments.flatMap(s=>[Math.ceil((s.at+0.02)*60),Math.floor((s.at+ (s.end-s.at)*0.6)*60),Math.floor((s.end-0.02)*60)]):process.argv[4].split(',').map(Number);
 const serveUrl=await bundle({entryPoint:path.join(eng,'src/ChecklistReel.tsx'),publicDir:path.join(eng,'public')});
 const browser=await openBrowser('chrome');const rows=[];
 try{const composition=await selectComposition({serveUrl,id:'ChecklistReel',inputProps:ip,puppeteerInstance:browser});
 for(const frame of frames){let r=null;await renderStill({serveUrl,composition,inputProps:ip,frame,output:path.join(out,`f${String(frame).padStart(5,'0')}.png`),puppeteerInstance:browser,onBrowserLog:l=>{const n=l.text.indexOf('RA_SCAN:');if(n>=0)r=JSON.parse(l.text.slice(n+8))}});rows.push({frame,...(r||{})});process.stdout.write('.');}
 }finally{await browser.close({silent:true});}
 fs.writeFileSync(path.join(out,'scan.json'),JSON.stringify(rows,null,1));console.log('\ndone',rows.length);
})().catch(e=>{console.error(e);process.exitCode=2});
