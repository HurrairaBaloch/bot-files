import React,{useEffect,useState} from 'react';
import {Composition,registerRoot,AbsoluteFill,useCurrentFrame,interpolate,Easing,delayRender,continueRender} from 'remotion';
import {Reel} from './Reel';
const ease=Easing.bezier(.22,1,.36,1);
const p=(t:number,s:number,d=.6)=>interpolate(t,[s,s+d],[0,1],{extrapolateLeft:'clamp',extrapolateRight:'clamp',easing:ease});
const Production:React.FC<any>=(S)=>{
 const t=useCurrentFrame()/60,T=S.theme; const scenes=S.productionScenes||[];let i=0;while(i<scenes.length-1&&t>=scenes[i+1].at)i++;
 const b=scenes[i]||{at:0,title:'',lines:[]},dt=t-b.at; const caps=S.topCaptions||[];let ci=0;while(ci<caps.length-1&&t>=caps[ci+1][0])ci++;const cap=caps[ci]||[0,S.frame0Verdict];const norm=(x:string)=>x.toLowerCase().replace(/[^a-z0-9]/g,'');const cw=cap[1].replace(/\*/g,'').split(/\s+/);let wi=-1;for(let k=0;k<=S.words.length-cw.length;k++){if(S.words[k][0]>=cap[0]-.12&&cw.every((x:string,j:number)=>norm(S.words[k+j][2])===norm(x))){wi=k;break;}}
 const [scanHandle]=useState(()=>S.scanLayout?delayRender('Measure actual caption DOM after Inter loads'):null);
 useEffect(()=>{if(scanHandle===null)return;document.fonts.ready.then(()=>requestAnimationFrame(()=>requestAnimationFrame(()=>{
 const inner=document.querySelector('[data-caption-text]');let report:any={caption:cap[1],index:ci,time:t,words:cw.length};
 if(inner){const range=document.createRange();range.selectNodeContents(inner);const rr=Array.from(range.getClientRects()).filter(r=>r.width>0&&r.height>0);const tops:number[]=[];rr.forEach(r=>{if(!tops.some(y=>Math.abs(y-r.top)<2))tops.push(r.top)});const box=(r:any)=>({x:r.left,y:r.top,w:r.width,h:r.height});const bbox=rr.length?{x:Math.min(...rr.map(r=>r.left)),y:Math.min(...rr.map(r=>r.top)),w:Math.max(...rr.map(r=>r.right))-Math.min(...rr.map(r=>r.left)),h:Math.max(...rr.map(r=>r.bottom))-Math.min(...rr.map(r=>r.top))}:null;
 const obstacles=Array.from(document.querySelectorAll('[data-scan-obstacle]')).map((el:any)=>({name:el.getAttribute('data-scan-obstacle'),...box(el.getBoundingClientRect())}));const intersects=bbox?obstacles.filter(b=>bbox.x<b.x+b.w&&bbox.x+bbox.w>b.x&&bbox.y<b.y+b.h&&bbox.y+bbox.h>b.y):[];
 report={...report,line_count:tops.length,line_tops:tops,bbox,obstacles,intersections:intersects.map(x=>x.name),font:getComputedStyle(inner).font,available_width:876};}
 console.log('CAPTION_SCAN:'+JSON.stringify(report));continueRender(scanHandle);
 })));},[scanHandle]);
 return <AbsoluteFill><Reel {...S}/>{t<S.dur&&<div style={{position:'absolute',left:40,top:285,width:900,height:1150,overflow:'hidden',fontFamily:'Inter',color:T.ink,background:T.bgBase||T.bg}}>
 <div data-primary-caption style={{height:205,margin:'8px 12px 8px',fontSize:ci===0&&S.opening_title_preserved?80:(S.topCaptionFonts?.[ci]||56),lineHeight:1.08,fontWeight:900,letterSpacing:-2,color:T.accent,whiteSpace:ci===0&&S.opening_title_preserved?'normal':'nowrap'}}><span data-caption-text>{cw.map((word:string,j:number)=>{const at=S.topCaptionWordTimes?.[ci]?.[j]??(wi>=0?S.words[wi+j][0]:cap[0]+.2*j);return <span key={ci+'-'+j} style={{opacity:ci===0?1:(t>=at?p(t,at,.16):0)}}>{word}{' '}</span>})}</span></div>
 {S.formatId==='quiz'?<>
 <div data-scan-obstacle="quiz-question" style={{fontSize:54,fontWeight:800,lineHeight:1.14,margin:'18px 14px 35px'}}>{b.title}</div>
 {(b.lines||[]).map((line:string,j:number)=>{const q=p(dt,j*.45),rev=dt>=2.1;return <div data-scan-obstacle={'answer-'+j} key={i+'-'+j} style={{position:'relative',margin:'24px 12px',padding:'40px 26px',minHeight:174,boxSizing:'border-box',background:j%2?'#183B56':'#294954',color:'#FFFFFF',borderLeft:`14px solid ${rev&&j===1?T.accent:'#9ED2E1'}`,fontSize:66,lineHeight:1.12,fontWeight:800,transform:`translateX(${(1-q)*24}px)`,opacity:i===0?1:q}}>{line}{rev&&j===0&&<div style={{position:'absolute',top:'50%',left:24,right:24,height:8,background:'#EF4444',transform:`scaleX(${p(dt,2.1)})`,transformOrigin:'left'}}/>}</div>})}
 <div data-scan-obstacle="quiz-note" style={{margin:'25px 14px',fontSize:40,color:T.sub,fontWeight:700}}>{b.note||''}</div><div data-scan-obstacle="quiz-step" key={i+'beat'+Math.floor(dt/1.8)} style={{margin:'35px 14px',fontSize:58,fontWeight:900,color:T.accent,borderBottom:`8px solid ${T.accent}`,paddingBottom:24,opacity:p(dt%1.8,0,.3)}}>{(b.beats||[])[Math.min((b.beats||[]).length-1,Math.floor(dt/1.8))]||''}</div>
 </>:<div data-scan-obstacle="terminal-and-titlebar" style={{margin:'8px 8px',background:'#170F0A',border:'3px solid #886A44',height:875,padding:'24px 28px',boxSizing:'border-box',fontFamily:'Inter',overflow:'hidden'}}>
 <div style={{fontSize:34,color:'#E5B482',borderBottom:'2px solid #886A44',paddingBottom:20}}>● ● ● &nbsp; bytecode — evidence</div>
 <div style={{marginTop:35,fontSize:49,color:'#FFE0A6',fontFamily:'monospace',whiteSpace:'pre-wrap',lineHeight:1.25}}>$ {b.title.slice(0,i===0?b.title.length:Math.floor(Math.max(0,dt)*22)+2)}<span style={{opacity:Math.floor(t*2)%2?0:1}}>▌</span></div>
 {(b.lines||[]).map((line:string,j:number)=>{const at=1.25+j*1.65,q=i===0?1:p(dt,at);return <div key={i+'-'+j} style={{fontSize:52,lineHeight:1.17,marginTop:31,color:j===0?'#FDE6C1':'#ECD7C3',opacity:q,transform:`translateY(${(1-q)*18}px)`,background:dt>at+1?'#3B2918':'transparent',padding:'5px 8px',borderLeft:`5px solid ${dt>at+1?'#FDBA74':'transparent'}`}}>{line}</div>})}
 <div style={{fontSize:32,color:'#D9B99A',marginTop:32,lineHeight:1.25}}>{b.note||''}</div>
 </div>}
 <div data-scan-obstacle="progress-rail" style={{position:'absolute',left:14,right:14,bottom:14,height:8,background:T.line}}><div style={{height:8,width:`${Math.min(100,100*t/S.dur)}%`,background:T.accent}}/></div>
 </div>}</AbsoluteFill>
};
registerRoot(()=> <Composition id="Nov8Reel" component={Production} width={1080} height={1920} fps={60} durationInFrames={3000} defaultProps={{}} calculateMetadata={({props}:any)=>({durationInFrames:Math.ceil((props.dur+1.8)*60)})}/>);
