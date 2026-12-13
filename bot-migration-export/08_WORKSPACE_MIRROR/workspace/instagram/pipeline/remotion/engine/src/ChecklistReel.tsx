// Recipe A checklist Reel (CHANNEL STUDY RULES 2026-11-11), rev2 (tech expert REVISE 83).
// One typography system: the headline IS the caption. Stage 740x820 at x120..860, y630..1450 (fills the old empty 1300-1450 band).
import React,{useEffect,useState} from 'react';
import {Composition,registerRoot,AbsoluteFill,Audio,staticFile,useCurrentFrame,interpolate,Easing,delayRender,continueRender} from 'remotion';
import {EndCard} from './Reel';
const ease=Easing.bezier(.22,1,.36,1);
const p=(t:number,s:number,d=.5)=>interpolate(t,[s,s+d],[0,1],{extrapolateLeft:'clamp',extrapolateRight:'clamp',easing:ease});
const MONO="'DejaVu Sans Mono',monospace";
const XF=0.3, STX=120, STY=630, STW=740, STH=820;
type T={bg:string;ink:string;sub:string;accent:string;bad:string;line:string;card:string;shadow:string;bgGrid:string};
let TH:T;
const G=()=>TH.accent, R=()=>TH.bad, DK='#15171C', DG='#7EE2B8', DR='#FFB4B4', DS='#A8AEB6';
// ---------- building blocks (flow layout, full stage width) ----------
const Card:React.FC<{dark?:boolean;o?:number;style?:any;children?:any;b?:string}>=({dark,o=1,style,children,b})=>
 <div data-card style={{position:'relative',width:STW,background:dark?DK:TH.card,color:dark?'#E8EAED':TH.ink,borderRadius:28,boxShadow:TH.shadow,border:`3px solid ${b||(dark?'#2A2D35':TH.line)}`,boxSizing:'border-box',padding:'26px 32px',opacity:o,flex:'none',...style}}>{children}</div>;
const Mono:React.FC<{c?:string;s?:number;children:any;style?:any}>=({c,s=50,children,style})=><div style={{fontFamily:MONO,fontSize:s,fontWeight:700,color:c,lineHeight:1.24,whiteSpace:'pre',...style}}>{children}</div>;
const Label:React.FC<{c?:string;s?:number;children:any;style?:any}>=({c,s=38,children,style})=><div style={{fontSize:s,fontWeight:800,color:c||TH.sub,letterSpacing:-0.5,lineHeight:1.18,...style}}>{children}</div>;
const Strike:React.FC<{q:number;c?:string;top?:string}>=({q,c,top='50%'})=><div style={{position:'absolute',left:-8,right:-8,top,height:10,borderRadius:5,background:c||R(),transform:`scaleX(${q})`,transformOrigin:'left'}}/>;
const Check:React.FC<{q:number;s?:number;bad?:boolean}>=({q,s=92,bad})=>{const c=bad?R():G();return <svg width={s} height={s} viewBox="0 0 100 100" style={{flex:'none',transform:`scale(${0.6+0.4*q})`,opacity:q}}>
 <circle cx="50" cy="50" r="46" fill={c}/>{bad?<path d="M32 32 L68 68 M68 32 L32 68" stroke="#fff" strokeWidth="11" strokeLinecap="round" strokeDasharray="110" strokeDashoffset={110*(1-q)}/>:<path d="M27 52 L44 68 L74 35" stroke="#fff" strokeWidth="11" fill="none" strokeLinecap="round" strokeLinejoin="round" strokeDasharray="80" strokeDashoffset={80*(1-q)}/>}</svg>};
const Pill:React.FC<{c:string;children:any;style?:any;s?:number}>=({c,children,style,s=40})=><div style={{display:'inline-flex',alignItems:'center',gap:12,padding:'14px 30px',borderRadius:44,background:c+'1F',color:c,border:`4px solid ${c}`,fontSize:s,fontWeight:800,whiteSpace:'nowrap',...style}}>{children}</div>;
const Row:React.FC<{children:any;style?:any;gap?:number}>=({children,style,gap=22})=><div style={{display:'flex',alignItems:'center',gap,...style}}>{children}</div>;
const Foot:React.FC<{q:number;children:any;bad?:boolean;c?:string}>=({q,children,bad,c})=><Row style={{justifyContent:'center',opacity:q,width:STW}}><Check q={q} s={88} bad={bad}/><Label s={42} c={c||TH.ink}>{children}</Label></Row>;
const Note:React.FC<{children:any;o?:number}>=({children,o=1})=><Label s={38} style={{textAlign:'center',width:STW,opacity:o}}>{children}</Label>;
const Type=(s:string,dt:number,at:number,cps=22)=>s.slice(0,Math.max(0,Math.min(s.length,Math.floor((dt-at)*cps))));
const Lock:React.FC<{open?:boolean;c:string;s?:number}>=({open,c,s=64})=><svg width={s} height={s} viewBox="0 0 60 60" style={{flex:'none'}}><path d={open?"M18 27 V18 a12 12 0 0 1 23 -4":"M18 27 V18 a12 12 0 0 1 24 0 V27"} stroke={c} strokeWidth="6" fill="none"/><rect x="10" y="26" width="40" height="28" rx="6" fill={c}/></svg>;
const Cookie:React.FC<{w?:number}>=({w=160})=><div style={{width:w,height:72,borderRadius:36,background:'#B8864B',color:'#fff',fontSize:36,fontWeight:800,display:'flex',alignItems:'center',justifyContent:'center',flex:'none'}}>cookie</div>;
const DB:React.FC<{w:number;fill:number;leak:number;t:number}>=({w,fill,leak,t})=>{const h=w*1.12,e=w*0.22;return <svg width={w} height={h} viewBox={`0 0 ${w} ${h}`} style={{overflow:'visible',display:'block'}}>
 <defs><clipPath id={'dbc'+Math.round(w)}><path d={`M0 ${e/2} V${h-e/2} A${w/2} ${e/2} 0 0 0 ${w} ${h-e/2} V${e/2} Z`}/></clipPath></defs>
 <path d={`M0 ${e/2} V${h-e/2} A${w/2} ${e/2} 0 0 0 ${w} ${h-e/2} V${e/2} Z`} fill="#FFFFFF" stroke={TH.ink} strokeWidth={Math.max(4,w/40)}/>
 <g clipPath={`url(#dbc${Math.round(w)})`}><rect x="0" y={h-h*fill} width={w} height={h*fill} fill={G()} opacity="0.85"/></g>
 {[0.36,0.62].map(k=><path key={k} d={`M0 ${h*k} A${w/2} ${e/2} 0 0 0 ${w} ${h*k}`} fill="none" stroke={TH.ink} strokeWidth={Math.max(3,w/55)}/>)}
 <ellipse cx={w/2} cy={e/2} rx={w/2} ry={e/2} fill="#F7F7F4" stroke={TH.ink} strokeWidth={Math.max(4,w/40)}/>
 {leak>0&&<path d={`M${w*0.97} ${h*0.40} l${-w*0.06} ${h*0.07} l${w*0.05} ${h*0.05} l${-w*0.04} ${h*0.06}`} stroke={R()} strokeWidth={Math.max(3,w/70)} fill="none" strokeLinecap="round" opacity={leak}/>}
 {leak>0&&[0,1,2,3].map(k=>{const ph=((t*0.7+k*0.25)%1);return <rect key={k} x={w*0.80+ph*w*0.06} y={h*0.50+ph*h*0.40} width={w*0.13} height={w*0.045} rx={w*0.02} fill={R()} opacity={leak*Math.min(1,(1-ph)*1.6)} transform={`rotate(${20+ph*30} ${w*0.86} ${h*0.52+ph*h*0.4})`}/>})}
 </svg>};
// ---------- props: each returns flow children; the stage spreads them over 740x820 ----------
const P:Record<string,React.FC<{dt:number;t:number}>>={
 hook:({t})=><>
  <div style={{position:'relative',width:STW,height:640,flex:'none'}}>
   <div data-hero="db" style={{position:'absolute',left:STW-560,top:0,width:560}}><DB w={560} fill={0} leak={1} t={t}/></div>
   <div data-card style={{position:'absolute',left:0,top:90,width:400,background:TH.card,borderRadius:28,boxShadow:TH.shadow,border:`3px solid ${TH.line}`,padding:'30px 30px',boxSizing:'border-box'}}>
    <Label s={38} c={TH.ink}>vibe-coded login</Label>
    <div style={{marginTop:24,height:76,borderRadius:14,border:`3px solid ${TH.line}`,fontSize:36,display:'flex',alignItems:'center',paddingLeft:18,color:TH.sub}}>alice@mail.com</div>
    <div style={{marginTop:18,height:76,borderRadius:14,border:`3px solid ${TH.line}`,fontSize:42,display:'flex',alignItems:'center',paddingLeft:18,color:TH.sub}}>••••••••</div>
    <div style={{marginTop:24,height:88,borderRadius:16,background:TH.ink,color:'#fff',fontSize:40,fontWeight:800,display:'flex',alignItems:'center',justifyContent:'center'}}>Log in</div>
   </div></div>
  <div data-payoff style={{width:STW,textAlign:'center'}}><Pill c={G()} s={46}>25 checks before you ship</Pill></div></>,
 hash:({dt})=><>
  <Card><Label>users.password</Label><Row style={{justifyContent:'space-between',marginTop:14}}><div style={{position:'relative'}}><Mono c={R()} s={66}>"hunter2"</Mono><Strike q={p(dt,.9,.35)}/></div><Check bad q={p(dt,1.1,.3)}/></Row></Card>
  <svg width="70" height="70" style={{alignSelf:'center'}}><path d="M35 0 V54 M12 34 L35 60 L58 34" stroke={TH.ink} strokeWidth="9" fill="none" strokeLinecap="round" opacity={p(dt,.3)}/></svg>
  <Card o={p(dt,.35)} style={{minHeight:330}}><Label>argon2id (salted, slow)</Label><Mono c={G()} s={50} style={{marginTop:14}}>{Type('$argon2id$v=19$\nm=19456,t=2,p=1$\nc2FsdHlzYWx0$Qm9i...',dt,.5,30)}</Mono></Card>
  <Note o={p(dt,1.2)}>the plain password is never stored</Note></>,
 salt:({dt})=>{const s=p(dt,.8,.4);const row=(u:string,h1:string,h2:string,salt:string)=><Card>
   <Row style={{justifyContent:'space-between'}}><Label c={TH.ink} s={44}>{u}: "hunter2"</Label><div style={{opacity:s}}><Pill c={G()} s={38}>+ salt {salt}</Pill></div></Row>
   <div style={{position:'relative',marginTop:20,height:66}}><Mono c={R()} style={{position:'absolute',opacity:1-s}}>{h1}</Mono><Mono c={G()} style={{position:'absolute',opacity:s}}>{h2}</Mono></div></Card>;
  return <>{row('alice','hash: 9b1e7c...','hash: 4fa20d...','Qm9i')}{row('bob','hash: 9b1e7c...','hash: e81c55...','Zx7T')}
  <div style={{width:STW,textAlign:'center'}}><Pill c={s>0.5?G():R()} s={40}>{s>0.5?'same password, new hash':'same password, same hash'}</Pill></div></>},
 https:({dt})=>{const s=p(dt,.7,.4);return <>
  <Card style={{padding:'34px 32px'}}><Row><div style={{position:'relative',width:64,height:64}}><div style={{position:'absolute',opacity:1-s}}><Lock open c={R()}/></div><div style={{position:'absolute',opacity:s}}><Lock c={G()}/></div></div>
   <Mono s={54} c={TH.ink}><span style={{color:s>0.5?G():R()}}>{s>0.5?'https':'http'}</span>://shop.app</Mono></Row></Card>
  <Card style={{height:230}}><Label>password on its way</Label><div style={{position:'absolute',left:32,right:32,top:150,height:10,background:TH.line,borderRadius:5}}/>
   <div style={{position:'absolute',left:32+380*p(dt,0,1.6),top:110,width:290,height:88,borderRadius:18,background:s>0.5?G():R(),color:'#fff',display:'flex',alignItems:'center',justifyContent:'center'}}><Mono s={48} c="#fff">{s>0.5?'▓▒░▓▒░▓':'pass=hun'}</Mono></div></Card>
  <div style={{width:STW,textAlign:'center'}}><Pill c={s>0.5?G():R()} s={42}>{s>0.5?'TLS encrypted':'readable on public Wi-Fi'}</Pill></div></>},
 hsts:({dt})=><>
  <Card><Row><div style={{position:'relative'}}><Mono s={54} c={R()}>http://</Mono><Strike q={p(dt,.8,.3)}/></div>
   <svg width="90" height="40"><path d="M0 20 H80 M62 4 L82 20 L62 36" stroke={TH.ink} strokeWidth="7" fill="none" opacity={p(dt,.9)}/></svg><Mono s={54} c={G()} style={{opacity:p(dt,1.0)}}>https://</Mono></Row></Card>
  <Card dark style={{minHeight:380}}><Label c={DS}>response header</Label><Mono c={DG} s={50} style={{marginTop:14}}>{Type('Strict-Transport-\nSecurity:\n max-age=31536000;\n includeSubDomains',dt,.2,34)}</Mono></Card>
  <Note>the browser upgrades to HTTPS itself</Note></>,
 httponly:({dt})=><>
  <Card><Label>Set-Cookie</Label><Mono s={52} c={TH.ink} style={{marginTop:10}}>sid=7f3a; <span style={{color:G()}}>HttpOnly</span></Mono></Card>
  <Card dark style={{minHeight:300}}><Label c={DS}>injected script</Label><Mono s={52} c={DR} style={{marginTop:14}}>{'> document.cookie'}</Mono><Mono s={52} c={DG} style={{marginTop:12,opacity:p(dt,1.0,.3)}}>{"''  // sid hidden"}</Mono></Card>
  <Foot q={p(dt,1.3)}>JavaScript can't read it</Foot></>,
 secure:({dt})=>{const lane=(lbl:string,ok:boolean)=>{const x=ok?440*p(dt,.3,1.2):Math.min(170,440*p(dt,.3,1.2));return <Card style={{height:250}}>
   <Mono s={52} c={ok?G():R()}>{lbl}</Mono><div style={{position:'absolute',left:32,right:32,top:170,height:10,background:TH.line,borderRadius:5}}/>
   <div style={{position:'absolute',left:32+x,top:140}}><Cookie/></div>
   <div style={{position:'absolute',left:ok?600:380,top:ok?24:128}}><Check bad={!ok} q={p(dt,ok?1.4:1.1,.3)} s={88}/></div></Card>};
  return <>{lane('over http://',false)}{lane('over https://',true)}<Mono s={50} c={TH.ink} style={{textAlign:'center',width:STW}}>{'Set-Cookie: '}<span style={{color:G()}}>Secure</span></Mono></>},
 samesite:({dt})=>{const q=p(dt,.3,1.0);return <>
  <Card b={R()} style={{height:250}}><Label c={R()} s={42}>evil.site</Label><Mono s={52} c={TH.ink} style={{marginTop:14}}>POST /pay</Mono>
   <svg style={{position:'absolute',left:330,top:120}} width="150" height="40"><path d={`M0 20 H${10+128*q}`} stroke={R()} strokeWidth="8" fill="none"/><path d={`M${-12+128*q} 3 L${12+128*q} 20 L${-12+128*q} 37`} stroke={R()} strokeWidth="8" fill="none" opacity={q}/></svg>
   <div style={{position:'absolute',left:490,top:30}}><Label c={TH.ink} s={42}>your.app</Label><div style={{marginTop:22}}><Cookie w={180}/></div></div></Card>
  <Card style={{minHeight:230}}><Mono s={56} c={TH.ink}>SameSite=<span style={{color:G()}}>Lax</span></Mono><Label s={38} style={{marginTop:14}}>the cookie stays home on cross-site POSTs</Label></Card>
  <Foot q={p(dt,1.3)}>forged request fails</Foot></>},
 rotate_sid:({dt})=>{const r=p(dt,.6,.8);return <>
  <Card><Label>before login</Label><div style={{position:'relative',display:'inline-block',marginTop:12}}><Mono s={60} c={R()}>sid=7f3a9c</Mono><Strike q={p(dt,1.2,.3)}/></div></Card>
  <svg width="130" height="130" viewBox="0 0 120 120" style={{alignSelf:'center'}}><g transform={`rotate(${r*360} 60 60)`}><path d="M60 14 A46 46 0 1 1 18 42" stroke={TH.ink} strokeWidth="10" fill="none" strokeLinecap="round"/><path d="M8 24 L18 46 L40 36" stroke={TH.ink} strokeWidth="10" fill="none" strokeLinecap="round"/></g></svg>
  <Card o={p(dt,.9)} b={G()}><Label>after login</Label><Mono s={60} c={G()} style={{marginTop:12}}>sid=d41e08</Mono></Card>
  <Note>a planted session ID stops working</Note></>},
 idle:({dt})=>{const k=p(dt,0,1.5),mins=Math.round(15*(1-k));const done=dt>1.55;return <>
  <Card style={{height:440,display:'flex',alignItems:'center',justifyContent:'center'}}><svg width="380" height="380" viewBox="0 0 360 360"><circle cx="180" cy="180" r="150" stroke={TH.line} strokeWidth="28" fill="none"/>
   <circle cx="180" cy="180" r="150" stroke={done?R():G()} strokeWidth="28" fill="none" strokeDasharray={942} strokeDashoffset={942*k} transform="rotate(-90 180 180)" strokeLinecap="round"/>
   <text x="180" y="200" textAnchor="middle" fontSize="88" fontWeight="900" fill={TH.ink} fontFamily="Inter">{mins}:00</text><text x="180" y="258" textAnchor="middle" fontSize="38" fontWeight="800" fill={TH.sub} fontFamily="Inter">idle</text></svg></Card>
  <Card o={p(dt,1.55,.3)} b={G()}><Row><Lock c={G()} s={80}/><div><Label c={TH.ink} s={46}>Session expired</Label><Label s={38}>log in again</Label></div></Row></Card></>},
 authz:({dt})=><>
  <Card><Label>the UI hides the button</Label><div style={{marginTop:18,width:340,height:86,borderRadius:16,border:`4px dashed ${TH.line}`,display:'flex',alignItems:'center',justifyContent:'center',fontSize:38,fontWeight:800,color:TH.line}}>Delete user</div></Card>
  <Card dark style={{minHeight:300}}><Label c={DS}>attacker sends it anyway</Label><Mono s={50} c={DR} style={{marginTop:14}}>{Type('DELETE /api/users/9',dt,.3,26)}</Mono><Mono s={56} c={DG} style={{marginTop:24,opacity:p(dt,1.2,.3)}}>403 Forbidden</Mono></Card>
  <Foot q={p(dt,1.4)}>the server checks the role</Foot></>,
 idor:({dt})=>{const sw=dt>.8;return <>
  <Card><Label>logged in as user 7</Label><Mono s={54} c={TH.ink} style={{marginTop:12}}>GET /invoices/<span style={{color:sw?R():TH.ink}}>{sw?'1043':'1042'}</span></Mono></Card>
  <Card dark style={{minHeight:280}}><Label c={DS}>server</Label><Mono s={48} c={DG} style={{marginTop:14}}>inv.ownerId === user.id</Mono><Mono s={52} c={DG} style={{marginTop:18,opacity:p(dt,1.1,.3)}}>{'→ 403, not yours'}</Mono></Card>
  <Foot q={p(dt,1.3)}>no peeking at invoice 1043</Foot></>},
 sql:({dt})=>{const s=p(dt,.8,.35);return <>
  <Card dark><Label c={DS}>string concat</Label><div style={{position:'relative',marginTop:12}}><Mono s={50} c={DR}>{'"...WHERE email=\'"\n + email + "\'"'}</Mono><Strike q={s} top="40%"/></div><div style={{marginTop:16}}><Pill c={R()} s={38}>{"input: ' OR 1=1 --"}</Pill></div></Card>
  <Card dark o={p(dt,.9,.35)} b={G()}><Label c={DS}>parameterized</Label><Mono s={50} c={DG} style={{marginTop:12}}>{'db.query(\n "...WHERE email=$1",\n [email])'}</Mono></Card>
  <Note>input stays data, never SQL</Note></>},
 validate:({dt})=>{const sh=dt>.4&&dt<.9?Math.sin(dt*60)*10:0;return <>
  <Card b={dt>.4?R():undefined} style={{transform:`translateX(${sh}px)`}}><Label>email field</Label><Row style={{justifyContent:'space-between',marginTop:12}}><Mono s={52} c={R()}>{'<script>alert(1)'}</Mono><Check bad q={p(dt,.5,.3)} s={84}/></Row></Card>
  <Card dark o={p(dt,.8,.35)} style={{minHeight:310}}><Label c={DS}>server-side schema</Label><Mono s={52} c={DG} style={{marginTop:14}}>{'email: string\n  .email()\n  .max(254)'}</Mono></Card>
  <Note>the client can be skipped. The server can't.</Note></>},
 leastpriv:({dt})=>{const rows:[string,boolean][]=[['SUPERUSER',false],['DROP TABLE',false],['SELECT, INSERT',true],['UPDATE app tables',true]];return <>
  <Card style={{minHeight:700}}><Label c={TH.ink} s={46}>role: app_user</Label>
   {rows.map(([r,ok],k)=>{const q=p(dt,.2+k*.3,.3);return <Row key={k} style={{marginTop:44,opacity:q}}><Check bad={!ok} q={q} s={84}/><div style={{position:'relative'}}><Mono s={52} c={ok?G():R()}>{r}</Mono>{!ok&&<Strike q={p(dt,.4+k*.3,.3)}/>}</div></Row>})}</Card>
  <Note>it can read and write, never drop</Note></>},
 ratelimit:({dt})=><>
  <Card style={{height:580}}><Label>login attempts / minute, one IP</Label>
   <div style={{position:'absolute',left:32,right:32,top:200,borderTop:`5px dashed ${TH.ink}`}}/><div style={{position:'absolute',right:32,top:146,fontSize:38,fontWeight:900,color:TH.ink}}>limit 5</div>
   {Array.from({length:10}).map((_,k)=>{const q=p(dt,.1+k*.13,.25);return <div key={k} style={{position:'absolute',left:44+k*66,bottom:34,width:50,height:330*q,borderRadius:10,background:k<5?G():R()}}/>})}</Card>
  <div style={{width:STW,textAlign:'center',opacity:p(dt,1.1)}}><Pill c={R()} s={46}>429 Too Many Requests</Pill></div></>,
 backoff:({dt})=><>
  <Card style={{minHeight:620}}><Label>wrong password again?</Label>
   {[1,2,4,8,16].map((s,k)=>{const q=p(dt,.15+k*.28,.35);return <Row key={k} style={{marginTop:30,opacity:q}}>
    <div style={{width:140,fontSize:38,fontWeight:800,color:TH.sub}}>try {k+1}</div><div style={{height:70,width:Math.max(60,s*24)*q,background:k<2?G():R(),borderRadius:12}}/><div style={{fontSize:40,fontWeight:900,color:TH.ink}}>{s}s</div></Row>})}</Card>
  <Note>each failure doubles the wait</Note></>,
 generic:({dt})=><>
  <Card b={R()} style={{minHeight:250}}><div style={{position:'relative',display:'inline-block'}}><Label c={R()} s={46}>"No account with that email"</Label><Strike q={p(dt,.6,.3)}/></div><Label s={38} style={{marginTop:18}}>tells attackers which emails exist</Label></Card>
  <Card o={p(dt,.7,.35)} b={G()} style={{minHeight:250}}><Row><Check q={p(dt,.9,.3)} s={84}/><Label c={G()} s={46}>"Invalid email or password"</Label></Row><Label s={38} style={{marginTop:18}}>same message either way</Label></Card>
  <Foot q={p(dt,1.2)}>no user enumeration</Foot></>,
 csrf:({dt})=><>
  <Card dark style={{minHeight:330}}><Label c={DS}>your form</Label><Mono s={50} c="#E8EAED" style={{marginTop:12}}>{'<input type="hidden"\n name="csrf"\n value="'}<span style={{color:DG}}>{Type('9f2c41ab',dt,.3,14)}</span>{'">'}</Mono></Card>
  <Card o={p(dt,.9,.3)} b={R()}><Label c={R()} s={42}>forged POST from evil.site</Label><Row style={{marginTop:16}}><Mono s={52} c={TH.ink}>no token → 403</Mono><Check q={p(dt,1.3,.3)} s={80}/></Row></Card>
  <Note>the server checks the token on every POST</Note></>,
 mfa:({dt})=>{const code='482913';const n=Math.min(6,Math.floor(Math.max(0,dt-.5)*7));return <>
  <Card style={{minHeight:280}}><Row style={{justifyContent:'space-between'}}><div><Label c={TH.ink} s={40}>Authenticator app</Label><div style={{marginTop:14,fontSize:84,fontWeight:900,color:G(),fontVariantNumeric:'tabular-nums',whiteSpace:'nowrap'}}>482 913</div><Label s={36}>new code every 30s</Label></div>
   <svg width="150" height="150" viewBox="0 0 110 110"><circle cx="55" cy="55" r="44" stroke={TH.line} strokeWidth="12" fill="none"/><circle cx="55" cy="55" r="44" stroke={G()} strokeWidth="12" fill="none" strokeDasharray="276" strokeDashoffset={276*p(dt,0,2.4)} transform="rotate(-90 55 55)"/></svg></Row></Card>
  <Card style={{minHeight:300}}><Label c={TH.ink} s={40}>Enter code</Label>
   <Row gap={14} style={{marginTop:24}}>{code.split('').map((c,k)=><div key={k} style={{width:96,height:116,borderRadius:16,border:`4px solid ${k<n?G():TH.line}`,fontSize:66,fontWeight:900,display:'flex',alignItems:'center',justifyContent:'center',color:TH.ink}}>{k<n?c:''}</div>)}</Row></Card>
  <Foot q={p(dt,1.5,.3)} c={G()}>verified: password + code</Foot></>},
 reset:({dt})=><>
  <Card><Label c={TH.ink} s={44}>Reset your password</Label><Mono s={52} c={TH.accent} style={{marginTop:14,textDecoration:'underline'}}>/reset?t=8Kq2vX9p</Mono><div style={{marginTop:16}}><Pill c={TH.sub} s={36}>expires in 15 min</Pill></div></Card>
  <Card o={p(dt,.5,.3)} b={G()}><Row><Check q={p(dt,.6,.3)} s={84}/><Label c={G()} s={44}>1st click: password updated</Label></Row></Card>
  <Card o={p(dt,1.1,.3)} b={R()}><Row><Check bad q={p(dt,1.2,.3)} s={84}/><Label c={R()} s={44}>2nd click: link already used</Label></Row></Card></>,
 secrets:({dt})=><>
  <Card dark style={{minHeight:290}}><Label c={DS}>git diff --staged</Label><div style={{position:'relative',display:'inline-block',marginTop:14}}><Mono s={50} c={DR}>{'+ STRIPE_KEY=sk_live_'}</Mono><Strike q={p(dt,.8,.3)}/></div>
   <Mono s={50} c={DR} style={{marginTop:20,opacity:p(dt,.9,.3)}}>✗ pre-commit: secret!</Mono></Card>
  <Card o={p(dt,1.0,.35)} b={G()}><Label>.gitignore</Label><Mono s={56} c={G()} style={{marginTop:10}}>.env</Mono><Label s={38} style={{marginTop:14}}>keys live in env vars or a secret manager, never in client code</Label></Card></>,
 rotatekey:({dt})=>{const s=p(dt,.7,.45);return <>
  <Card b={R()} style={{transform:`rotate(${-2*s}deg) scale(${1-0.04*s})`,opacity:1-0.45*s,minHeight:240}}><Label c={R()} s={44}>API key v1 · leaked</Label><Mono s={52} c={TH.ink} style={{marginTop:18}}>ak_1a9f....</Mono>
   <div style={{position:'absolute',right:34,top:90,transform:`rotate(-12deg) scale(${0.6+0.4*s})`,opacity:s,border:`6px solid ${R()}`,color:R(),fontSize:54,fontWeight:900,padding:'4px 18px',borderRadius:12}}>REVOKED</div></Card>
  <Card o={p(dt,1.0,.35)} b={G()} style={{minHeight:240}}><Label c={G()} s={44}>API key v2 · active</Label><Mono s={52} c={TH.ink} style={{marginTop:18}}>ak_7c2e....</Mono></Card>
  <Note>revoke → reissue → redeploy</Note></>},
 csp:({dt})=><>
  <Card dark style={{minHeight:300}}><Label c={DS}>response header</Label><Mono s={50} c={DG} style={{marginTop:12}}>{"Content-Security-\nPolicy:\n script-src 'self'"}</Mono></Card>
  <Card b={R()}><Label>injected into a comment</Label><div style={{position:'relative',display:'inline-block',marginTop:12}}><Mono s={50} c={R()}>{'<script src=evil.js>'}</Mono><Strike q={p(dt,.9,.3)}/></div></Card>
  <Foot q={p(dt,1.1)}>the browser refuses to run it</Foot></>,
 deps:({dt})=>{const s=p(dt,.6,.4);return <>
  <Card style={{minHeight:250}}><Label>package.json</Label><Mono s={58} c={TH.ink} style={{marginTop:14}}>lodash <span style={{color:s>.5?G():R()}}>{s>.5?'4.17.21':'4.17.15'}</span></Mono><Label s={38} c={s>.5?G():R()} style={{marginTop:12}}>{s>.5?'patched':'known prototype pollution CVE'}</Label></Card>
  <Card dark o={p(dt,.9,.3)} style={{minHeight:250}}><Mono s={50} c="#E8EAED">$ npm audit</Mono><Mono s={48} c={DG} style={{marginTop:22,opacity:p(dt,1.4,.3)}}>found 0 vulnerabilities</Mono></Card>
  <Note>patch, then audit on every build</Note></>},
 logs:({dt})=><>
  <Card dark style={{minHeight:480}}><Label c={DS}>auth.log</Label><Mono s={52} c="#E8EAED" style={{marginTop:14}}>{'login_failed\n user=alice\n ip=203.0.113.7'}</Mono>
   <div style={{position:'relative',display:'inline-block',marginTop:4,opacity:1-p(dt,1.4,.4)}}><Mono s={52} c={DR}>{' password=hunter2'}</Mono><Strike q={p(dt,.8,.35)}/></div></Card>
  <Foot q={p(dt,1.3)}>who and when, never the secret</Foot></>,
};
const LIST=['Argon2 / bcrypt','Unique salts','HTTPS everywhere','HSTS header','HttpOnly cookies','Secure cookies','SameSite cookies','Rotate sessions','Idle timeout','Server authz','Ownership checks','Parameterized SQL','Input validation','Least-privilege DB','Login rate limit','Backoff','Generic errors','CSRF tokens','MFA','Single-use resets','No secrets in repo','Rotate leaked keys','CSP header','Patched deps','No passwords in logs'];
P.list=({dt})=><>
 <Card style={{padding:'20px 18px'}}><div data-full-list style={{display:'grid',gridTemplateColumns:'1fr 1fr',columnGap:10,rowGap:2,gridAutoFlow:'column',gridTemplateRows:'repeat(13,auto)'}}>
  {LIST.map((s,k)=>{const q=p(dt,.2+k*.1,.25);return <div key={k} data-list-item style={{display:'flex',alignItems:'center',gap:8,height:50,fontSize:28,fontWeight:700,color:TH.ink,whiteSpace:'nowrap'}}>
   <svg width="36" height="36" viewBox="0 0 40 40" style={{flex:'none'}}><rect x="2" y="2" width="36" height="36" rx="9" fill={q>.05?G():'#fff'} stroke={q>.05?G():TH.ink} strokeWidth="4"/><path d="M10 21 L17 28 L30 13" stroke="#fff" strokeWidth="5" fill="none" strokeLinecap="round" strokeDasharray="30" strokeDashoffset={30*(1-q)}/></svg>
   <span style={{fontVariantNumeric:'tabular-nums',color:TH.sub,width:38,flex:'none'}}>{k+1}.</span>{s}</div>})}
 </div></Card>
 <Note o={p(dt,3.0)}><span style={{color:TH.ink}}>Not a pentest. A pre-ship checklist.</span></Note></>;
// ---------- headline (the only caption) ----------
const Headline:React.FC<{seg:any;t:number;o:number;y:number}>=({seg,t,o,y})=>
 <div data-headline style={{position:'absolute',left:60,top:300,width:860,height:310,display:'flex',alignItems:'center',opacity:o,transform:`translateY(${y}px)`}}>
  <div data-headline-text style={{fontSize:104,lineHeight:1.02,fontWeight:900,letterSpacing:-3.5,color:TH.ink}}>
   {seg.head.map(([w,acc,at]:[string,boolean,number],j:number)=>{const q=seg.id==='hook'?1:(t>=at?p(t,at,.22):0);return <span key={j} data-at={at} style={{display:'inline-block',marginRight:26,color:acc?(seg.id==='hook'?R():G()):TH.ink,opacity:q,transform:`translateY(${(1-q)*26}px) scale(${0.92+0.08*q})`}}>{w}</span>})}
  </div></div>;
const Reel:React.FC<any>=(S)=>{
 TH=S.theme; const t=useCurrentFrame()/60; const segs=S.segments; let i=0; while(i<segs.length-1&&t>=segs[i+1].at)i++;
 const [h]=useState(()=>S.scanLayout?delayRender('scan'):null);
 useEffect(()=>{if(h===null)return;document.fonts.ready.then(()=>requestAnimationFrame(()=>requestAnimationFrame(()=>{
  const rect=(el:any)=>{if(!el)return null;const r=el.getBoundingClientRect();return {x:r.left,y:r.top,w:r.width,h:r.height}};
  const cur=document.querySelector('[data-cur]') as any;
  const ht=cur?.querySelector('[data-headline-text]') as any; let tops:number[]=[], words=0;
  if(ht){const spans=Array.from(ht.querySelectorAll('span')) as any[]; words=spans.length; spans.forEach(s=>{const y=s.offsetTop;if(!tops.some(v=>Math.abs(v-y)<4))tops.push(y)});}
  const fs=ht?parseFloat(getComputedStyle(ht).fontSize):0;
  const textBox=ht?(()=>{const r=document.createRange();r.selectNodeContents(ht);const rs=Array.from(r.getClientRects()).filter((x:any)=>x.width>0);return rs.length?{x:Math.min(...rs.map((x:any)=>x.left)),y:Math.min(...rs.map((x:any)=>x.top)),w:Math.max(...rs.map((x:any)=>x.right))-Math.min(...rs.map((x:any)=>x.left)),h:Math.max(...rs.map((x:any)=>x.bottom))-Math.min(...rs.map((x:any)=>x.top))}:null})():null;
  const stage=cur?.querySelector('[data-stage]') as any; let sb:any=null, heroW=0, minFont=999, minFontText='', listMin=999;
  if(stage){const all=Array.from(stage.querySelectorAll('*')) as any[];const rs=all.map(e=>e.getBoundingClientRect()).filter((r:any)=>r.width>0&&r.height>0);if(rs.length)sb={x:Math.min(...rs.map((r:any)=>r.left)),y:Math.min(...rs.map((r:any)=>r.top)),x2:Math.max(...rs.map((r:any)=>r.right)),y2:Math.max(...rs.map((r:any)=>r.bottom))};
   (Array.from(stage.querySelectorAll('[data-card],[data-hero]')) as any[]).forEach(e=>{const w=e.getBoundingClientRect().width/ (e.closest('[data-stage]').getBoundingClientRect().width/STW);heroW=Math.max(heroW,w)});
   all.forEach(e=>{const own=Array.from(e.childNodes).some((n:any)=>n.nodeType===3&&n.textContent.trim().length>0);if(!own||e.closest('svg'))return;const f=parseFloat(getComputedStyle(e).fontSize);if(e.closest('[data-full-list]')){listMin=Math.min(listMin,f);return;}if(f<minFont){minFont=f;minFontText=e.textContent.slice(0,40)}});}
  const hero=rect(document.querySelector('[data-hero]')); const counter=rect(document.querySelector('[data-counter]')); const payoff=rect(cur?.querySelector('[data-payoff]'));
  console.log('RA_SCAN:'+JSON.stringify({seg:segs[i].id,t,lines:tops.length,words,fontSize:fs,capHeight:fs*0.727,textBox,stage:sb,heroCardW:heroW,minFont,minFontText,listMin,hero,counter,payoff,headlineTracks:document.querySelectorAll('[data-headline-text]').length,captionTracks:document.querySelectorAll('[data-bottom-caption],[data-caption-text]').length}));continueRender(h);})));},[h]);
 const n=Math.min(25,i); const listMode=segs[i].id==='outro';
 const mv=p(t,segs[1].at+0.1,0.8);
 const dbW=interpolate(mv,[0,1],[560,120]), dbX=interpolate(mv,[0,1],[STX+STW-560,800]), dbY=interpolate(mv,[0,1],[STY,1455]);
 const fill=listMode?1:n/25; const leak=1-mv;
 const vis=(k:number)=>{const s=segs[k];const nx=segs[k+1]?.at??S.dur+5;return Math.min(k===0?1:p(t,s.at,XF),1-p(t,nx,XF))};
 const cur=[i-1,i].filter(k=>k>=0&&vis(k)>0.001);
 return <AbsoluteFill style={{background:TH.bg,fontFamily:'Inter',overflow:'hidden'}}>
  <style>{`@font-face{font-family:Inter;src:url(${staticFile('Inter.ttf')}) format('truetype');font-weight:100 900;}`}</style>
  <Audio src={staticFile(S.audio)}/>
  {t<S.dur&&<>
   {cur.map(k=>{const s=segs[k],o=vis(k),out=t>=(segs[k+1]?.at??1e9);const Prop=P[s.prop];return <div key={k} {...(k===i?{'data-cur':1}:{})} style={{position:'absolute',inset:0}}>
     <Headline seg={s} t={t} o={o} y={out?-30*(1-o):0}/>
     <div data-stage style={{position:'absolute',left:STX,top:STY,width:STW,height:STH,display:'flex',flexDirection:'column',justifyContent:'space-between',alignItems:'flex-start',opacity:o,transform:`translateY(${(1-o)*(out?-20:30)}px) scale(${0.97+0.03*o})`,transformOrigin:'50% 50%'}}>{Prop&&<Prop dt={s.prop==='hook'?t:t-s.at} t={t}/>}</div></div>})}
   {t>=segs[1].at&&<div style={{position:'absolute',left:dbX,top:dbY,width:dbW}}><DB w={dbW} fill={fill} leak={leak} t={t}/></div>}
   <div data-bottom style={{position:'absolute',left:60,top:1470,width:720,height:140}}>
    <div data-counter style={{position:'absolute',left:0,top:4,height:124,width:256,borderRadius:62,background:listMode&&t-segs[i].at>4.3?G():TH.ink,color:'#fff',display:'flex',alignItems:'center',justifyContent:'center',fontSize:64,fontWeight:900,letterSpacing:-1,fontVariantNumeric:'tabular-nums'}}>
     <span>{String(listMode?25:n).padStart(2,'0')}</span><span style={{color:'#9AA0A6',fontSize:46,marginLeft:6}}>/25</span></div>
    <div style={{position:'absolute',left:286,top:48,width:420,height:36,display:'flex',gap:4}}>{Array.from({length:25}).map((_,k)=><div key={k} style={{flex:1,borderRadius:4,background:k<(listMode?25:n)?G():TH.line}}/>)}</div>
   </div>
  </>}
  {t>=S.dur&&<EndCard T={{...TH,bgGrid:'transparent'} as any} t={t-S.dur}/>}
 </AbsoluteFill>};
registerRoot(()=><Composition id="ChecklistReel" component={Reel} width={1080} height={1920} fps={60} durationInFrames={600} defaultProps={{}} calculateMetadata={({props}:any)=>({durationInFrames:Math.ceil((props.dur+1.8)*60)})}/>);
