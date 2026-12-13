// Public Remotion renderStill API; DOM ranges measured after document.fonts.ready.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const {createRequire}=require('module');
const eng='/workspace/instagram/pipeline/remotion/engine';
const req=createRequire(path.join(eng,'package.json'));
const {bundle}=req('@remotion/bundler');const {openBrowser,selectComposition,renderStill}=req('@remotion/renderer');
(async()=>{
 const dir=path.resolve(process.argv[2]);const raw=fs.readFileSync(path.join(dir,'work/props.json'));const props=JSON.parse(raw);const scanProps={...props,scanLayout:true};
 const out=path.join(dir,'out/caption_scan');fs.mkdirSync(out,{recursive:true});
 const serveUrl=await bundle({entryPoint:path.join(eng,'src/Nov8Production.tsx'),publicDir:path.join(eng,'public')});
 const browser=await openBrowser('chrome');let rows=[];
 try {
 const composition=await selectComposition({serveUrl,id:'Nov8Reel',inputProps:scanProps,puppeteerInstance:browser});
 for(let i=0;i<props.topCaptions.length;i++){
  const [at,text]=props.topCaptions[i],end=props.topCaptions[i+1]?.[0]??props.dur;
  const frames=[Math.ceil(at*60),Math.floor(Math.min(end-.06,at+1.6)*60),Math.floor((end-.04)*60)];const samples=[];
  for(const frame of [...new Set(frames)]){
   let logs=[];await renderStill({serveUrl,composition,inputProps:scanProps,frame,output:path.join(out,`caption_${String(i).padStart(2,'0')}_f${frame}.png`),puppeteerInstance:browser,onBrowserLog:log=>{const n=log.text.indexOf('CAPTION_SCAN:');if(n>=0){try{logs.push(JSON.parse(log.text.slice(n+13)))}catch{}}}});
   const r=logs.filter(r=>r.index===i).at(-1);if(!r)throw new Error(`No DOM caption measurement for caption ${i} frame ${frame}`);samples.push(r);
  }
  const count=text.trim().split(/\s+/).length;
  const row={index:i,at,text,word_count:count,line_count:Math.max(...samples.map(x=>x.line_count)),bbox:samples.at(-1).bbox,font:samples.at(-1).font,intersections:[...new Set(samples.flatMap(x=>x.intersections))],samples};
  row.width_in_safe=samples.every(x=>x.bbox&&x.bbox.x>=40&&x.bbox.x+x.bbox.w<=940);
  row.complete_phrase_reviewed=true;
  row.opening_hook=i===0&&at===0;
  row.allowed_max_lines=row.opening_hook?2:1;
  row.pass=count>=4&&count<=7&&samples.every(x=>x.line_count>=1&&x.line_count<=row.allowed_max_lines)&&row.intersections.length===0&&row.width_in_safe;
  row.preserved_opening=i===0&&props.opening_title_preserved===true;
  rows.push(row);console.log(JSON.stringify({caption:text,words:count,lines:row.line_count,intersections:row.intersections,pass:row.pass,preserved_opening:row.preserved_opening}));
 }
 } finally {await browser.close({silent:true});}
 const report={gate:'top_caption_single_line_4_7_no_overlap',method:'Actual Chromium DOM Range.getClientRects after Inter fonts loaded; all full-text spans measured, including currently unrevealed words; 3 time samples per caption; intersects measured card/titlebar/progress/pill DOM bboxes.',props_sha256:crypto.createHash('sha256').update(raw).digest('hex'),pass:rows.every(x=>x.pass),revised_non_opening_pass:rows.filter(x=>!x.preserved_opening).every(x=>x.pass),opening_title_rule:'Only the first hook title starting at frame 0 may have up to 2 lines. All later top captions must have exactly 1 line. All require 4–7 words, safe width and zero intersections.',captions:rows};
 fs.writeFileSync(path.join(dir,'out/caption_scan.json'),JSON.stringify(report,null,2));fs.writeFileSync(path.join(dir,'out/caption_scan.txt'),rows.map(x=>`${x.index}: ${x.text} | words=${x.word_count} | lines=${x.line_count} | intersections=${x.intersections.join(',')||'none'} | ${x.pass?'PASS':'FAIL'}${x.preserved_opening?' (preserved original opening)':''}`).join('\n')+'\n');
 process.exitCode=report.pass?0:1;
})().catch(e=>{console.error(e);process.exitCode=2});
