// Recipe A checklist Reel (CHANNEL STUDY RULES 2026-11-11). One typography system: the headline IS the caption.
// Built for reels/remotion-login-security-checklist (test, not posted). Safe box x 40-940, y 285-1635.
import React,{useEffect,useState} from 'react';
import {Composition,registerRoot,AbsoluteFill,Audio,staticFile,useCurrentFrame,interpolate,Easing,delayRender,continueRender} from 'remotion';
import {EndCard} from './Reel';
const ease=Easing.bezier(.22,1,.36,1);
const p=(t:number,s:number,d=.5)=>interpolate(t,[s,s+d],[0,1],{extrapolateLeft:'clamp',extrapolateRight:'clamp',easing:ease});
const MONO="'DejaVu Sans Mono',monospace";
const XF=0.3; // crossfade length
type T={bg:string;ink:string;sub:string;accent:string;bad:string;line:string;card:string;shadow:string;bgGrid:string};
let TH:T;
const G=()=>TH.accent, R=()=>TH.bad;
// ---------- small building blocks ----------
const Card:React.FC<{x:number;y:number;w:number;h?:number;dark?:boolean;o?:number;style?:any;children?:any;sc?:string}>=({x,y,w,h,dark,o=1,style,children,sc})=>
 <div data-scan-obstacle={sc} style={{position:'absolute',left:x,top:y,width:w,height:h,background:dark?'#15171C':TH.card,color:dark?'#E8EAED':TH.ink,borderRadius:26,boxShadow:TH.shadow,border:`2px solid ${dark?'#2A2D35':TH.line}`,boxSizing:'border-box',padding:'22px 28px',opacity:o,...style}}>{children}</div>;
const Mono:React.FC<{c?:string;s?:number;w?:number;children:any;style?:any}>=({c,s=48,w=700,children,style})=><div style={{fontFamily:MONO,fontSize:s,fontWeight:w,color:c,lineHeight:1.22,whiteSpace:'pre',...style}}>{children}</div>;
const Label:React.FC<{c?:string;s?:number;children:any;style?:any}>=({c,s=36,children,style})=><div style={{fontSize:s,fontWeight:800,color:c||TH.sub,letterSpacing:-0.5,...style}}>{children}</div>;
const Strike:React.FC<{q:number;c?:string;top?:string}>=({q,c,top='50%'})=><div style={{position:'absolute',left:-8,right:-8,top,height:9,borderRadius:5,background:c||R(),transform:`scaleX(${q})`,transformOrigin:'left'}}/>;
const Check:React.FC<{q:number;s?:number;x?:number;y?:number;bad?:boolean}>=({q,s=92,x,y,bad})=>{const c=bad?R():G();return <svg width={s} height={s} viewBox="0 0 100 100" style={{position:x===undefined?'relative':'absolute',left:x,top:y,flex:'none',transform:`scale(${0.6+0.4*q})`,opacity:q}}>
 <circle cx="50" cy="50" r="46" fill={c}/>{bad?<path d="M32 32 L68 68 M68 32 L32 68" stroke="#fff" strokeWidth="11" strokeLinecap="round" strokeDasharray="110" strokeDashoffset={110*(1-q)}/>:<path d="M27 52 L44 68 L74 35" stroke="#fff" strokeWidth="11" fill="none" strokeLinecap="round" strokeLinejoin="round" strokeDasharray="80" strokeDashoffset={80*(1-q)}/>}</svg>};
const Pill:React.FC<{c:string;children:any;style?:any;s?:number}>=({c,children,style,s=38})=><div style={{display:'inline-flex',alignItems:'center',gap:12,padding:'12px 26px',borderRadius:40,background:c+'1F',color:c,border:`3px solid ${c}`,fontSize:s,fontWeight:800,...style}}>{children}</div>;
const Type=(s:string,dt:number,at:number,cps=22)=>s.slice(0,Math.max(0,Math.min(s.length,Math.floor((dt-at)*cps))));
const Lock:React.FC<{open?:boolean;c:string;s?:number}>=({open,c,s=60})=><svg width={s} height={s} viewBox="0 0 60 60"><path d={open?"M18 27 V18 a12 12 0 0 1 23 -4":"M18 27 V18 a12 12 0 0 1 24 0 V27"} stroke={c} strokeWidth="6" fill="none"/><rect x="10" y="26" width="40" height="28" rx="6" fill={c}/></svg>;
const DB:React.FC<{w:number;fill:number;leak:number;t:number}>=({w,fill,leak,t})=>{const h=w*1.12,e=w*0.22;return <svg width={w} height={h} viewBox={`0 0 ${w} ${h}`} style={{overflow:'visible'}}>
 <defs><clipPath id={'dbc'+w}><path d={`M0 ${e/2} V${h-e/2} A${w/2} ${e/2} 0 0 0 ${w} ${h-e/2} V${e/2} Z`}/></clipPath></defs>
 <path d={`M0 ${e/2} V${h-e/2} A${w/2} ${e/2} 0 0 0 ${w} ${h-e/2} V${e/2} Z`} fill="#FFFFFF" stroke={TH.ink} strokeWidth={Math.max(4,w/40)}/>
 <g clipPath={`url(#dbc${w})`}><rect x="0" y={h-(h)*fill} width={w} height={h*fill} fill={G()} opacity="0.85"/></g>
 {[0.36,0.62].map(k=><path key={k} d={`M0 ${h*k} A${w/2} ${e/2} 0 0 0 ${w} ${h*k}`} fill="none" stroke={TH.ink} strokeWidth={Math.max(3,w/55)}/>)}
 <ellipse cx={w/2} cy={e/2} rx={w/2} ry={e/2} fill="#F7F7F4" stroke={TH.ink} strokeWidth={Math.max(4,w/40)}/>
 {leak>0&&<path d={`M${w*0.97} ${h*0.40} l${-w*0.06} ${h*0.07} l${w*0.05} ${h*0.05} l${-w*0.04} ${h*0.06}`} stroke={R()} strokeWidth={Math.max(3,w/70)} fill="none" strokeLinecap="round" opacity={leak}/>}
 {leak>0&&[0,1,2,3].map(k=>{const ph=((t*0.7+k*0.25)%1);return <rect key={k} x={w*0.92+ph*w*0.1} y={h*0.45+ph*h*0.42} width={w*0.13} height={w*0.045} rx={w*0.02} fill={R()} opacity={leak*Math.min(1,(1-ph)*1.6)} transform={`rotate(${20+ph*30} ${w*0.98+ph*w*0.1} ${h*0.47+ph*h*0.42})`}/>})}
 </svg>};
// ---------- 25 props (+hook, hook2, list). Stage: 860 x 760, origin (60,640) ----------
const P:Record<string,React.FC<{dt:number;d:number;t:number}>>={
 hook:({t})=>{const b=1;return <>
  <div data-hero="db" style={{position:'absolute',left:300,top:20,width:500}}><DB w={500} fill={0} leak={b} t={t}/></div>
  <Card sc="hook-login" x={0} y={60} w={420} h={420} style={{padding:'30px 30px'}}>
   <Label s={34} c={TH.ink}>vibe-coded login</Label>
   <div style={{marginTop:26,height:72,borderRadius:14,border:`3px solid ${TH.line}`,fontSize:32,display:'flex',alignItems:'center',paddingLeft:18,color:TH.sub}}>alice@mail.com</div>
   <div style={{marginTop:18,height:72,borderRadius:14,border:`3px solid ${TH.line}`,fontSize:40,display:'flex',alignItems:'center',paddingLeft:18,color:TH.sub}}>••••••••</div>
   <div style={{marginTop:24,height:84,borderRadius:16,background:TH.ink,color:'#fff',fontSize:38,fontWeight:800,display:'flex',alignItems:'center',justifyContent:'center'}}>Log in</div>
  </Card>
  <div style={{position:'absolute',left:0,top:700,width:860,textAlign:'center'}}><Pill c={G()} s={42}>25 checks before you ship</Pill></div>
 </>},
 hook2:({dt})=><>
  <div data-scan-obstacle="grid" style={{position:'absolute',left:110,top:20,width:640,display:'grid',gridTemplateColumns:'repeat(5,104px)',gap:30}}>
   {Array.from({length:25}).map((_,k)=>{const q=p(dt,0.1+k*0.06,.35);return <div key={k} style={{width:104,height:104,borderRadius:20,border:`6px solid ${TH.ink}`,background:'#fff',opacity:q,transform:`scale(${0.7+0.3*q})`,boxSizing:'border-box'}}/>})}
  </div>
  <div style={{position:'absolute',left:0,top:690,width:860,textAlign:'center',fontSize:38,fontWeight:800,color:TH.sub,opacity:p(dt,1.4)}}>Not a pentest. A pre-ship checklist.</div>
 </>,
 hash:({dt})=><>
  <Card x={0} y={10} w={860} h={250}><Label>users.password</Label><div style={{position:'relative',display:'inline-block',marginTop:20}}><Mono c={R()} s={64}>"hunter2"</Mono><Strike q={p(dt,.9,.35)}/></div><div style={{position:'absolute',right:30,top:90}}><Check bad q={p(dt,1.1,.3)}/></div></Card>
  <svg style={{position:'absolute',left:400,top:270}} width="60" height="80"><path d="M30 0 V60 M10 42 L30 66 L50 42" stroke={TH.ink} strokeWidth="8" fill="none" strokeLinecap="round" opacity={p(dt,.3)}/></svg>
  <Card x={0} y={360} w={860} h={390} o={p(dt,.35)}><Label>argon2id (salted, slow)</Label>
   <Mono c={G()} s={48} style={{marginTop:16}}>{Type('$argon2id$v=19$\nm=19456,t=2,p=1$\nc2FsdHlzYWx0$Qm9i...',dt,.5,30)}</Mono></Card></>,
 salt:({dt})=>{const s=p(dt,.8,.4);const row=(u:string,h1:string,h2:string,y:number,salt:string)=><Card x={0} y={y} w={860} h={300}>
   <Label c={TH.ink} s={42}>{u}: "hunter2"</Label>
   <div style={{display:'flex',alignItems:'center',gap:16,marginTop:14,opacity:s}}><Pill c={G()} s={34}>+ salt {salt}</Pill></div>
   <div style={{position:'relative',marginTop:18,height:60}}><Mono c={R()} s={48} style={{position:'absolute',opacity:1-s}}>{h1}</Mono><Mono c={G()} s={48} style={{position:'absolute',opacity:s}}>{h2}</Mono></div></Card>;
  return <>{row('alice','hash: 9b1e7c...','hash: 4fa20d...',0,'Qm9i')}{row('bob','hash: 9b1e7c...','hash: e81c55...',340,'Zx7T')}
  <div style={{position:'absolute',left:0,top:670,width:860,textAlign:'center'}}><Pill c={s>0.5?G():R()} s={36}>{s>0.5?'same password, different hash':'same password, same hash'}</Pill></div></>},
 https:({dt})=>{const s=p(dt,.7,.4);return <>
  <Card x={0} y={20} w={860} h={150} style={{display:'flex',alignItems:'center',gap:20}}>
   <div style={{position:'relative',width:60,height:60}}><div style={{position:'absolute',opacity:1-s}}><Lock open c={R()}/></div><div style={{position:'absolute',opacity:s}}><Lock c={G()}/></div></div>
   <Mono s={50} c={TH.ink}><span style={{color:s>0.5?G():R()}}>{s>0.5?'https':'http'}</span>://shop.app/login</Mono></Card>
  <div style={{position:'absolute',left:0,top:240,width:860,height:200}}>
   <div style={{position:'absolute',left:0,top:60,width:860,height:10,background:TH.line,borderRadius:5}}/>
   <div style={{position:'absolute',left:40+560*p(dt,0,1.6),top:0}}><Card x={-30} y={0} w={240} h={130} style={{display:'flex',alignItems:'center',justifyContent:'center',padding:0}}><Mono s={48} c={s>0.5?G():R()}>{s>0.5?'█▓▒░▓█':'pass=hunter2'.slice(0,8)}</Mono></Card></div>
  </div>
  <div style={{position:'absolute',left:0,top:520,width:860,display:'flex',justifyContent:'space-between'}}>
   <Pill c={R()} s={36} style={{opacity:1-s*0.6}}>readable on public Wi-Fi</Pill><Pill c={G()} s={36} style={{opacity:s}}>TLS encrypted</Pill></div></>},
 hsts:({dt})=><>
  <Card x={0} y={0} w={860} h={180} style={{display:'flex',alignItems:'center',gap:24}}>
   <Mono s={50} c={R()} style={{position:'relative'}}>http://<Strike q={p(dt,.8,.3)}/></Mono>
   <svg width="90" height="40"><path d="M0 20 H80 M62 4 L82 20 L62 36" stroke={TH.ink} strokeWidth="7" fill="none" opacity={p(dt,.9)}/></svg>
   <Mono s={50} c={G()} style={{opacity:p(dt,1.0)}}>https://</Mono></Card>
  <Card dark x={0} y={230} w={860} h={420}><Label c="#9AA0A6">response header</Label>
   <Mono c="#7EE2B8" s={48} style={{marginTop:14}}>{Type('Strict-Transport-\nSecurity:\n max-age=31536000;\n includeSubDomains',dt,.2,34)}</Mono></Card>
  <div style={{position:'absolute',left:0,top:690,width:860,textAlign:'center'}}><Label s={36}>browser upgrades to HTTPS by itself</Label></div></>,
 httponly:({dt})=><>
  <Card x={0} y={0} w={860} h={170}><Label>Set-Cookie</Label><Mono s={48} c={TH.ink} style={{marginTop:8}}>sid=7f3a; <span style={{color:G()}}>HttpOnly</span></Mono></Card>
  <Card dark x={0} y={220} w={860} h={330}><Label c="#9AA0A6">injected script</Label>
   <Mono s={48} c="#FFB4B4" style={{marginTop:12}}>{'> document.cookie'}</Mono>
   <Mono s={48} c="#7EE2B8" style={{marginTop:10,opacity:p(dt,1.0,.3)}}>{"''   // sid hidden"}</Mono></Card>
  <div style={{position:'absolute',left:0,top:600,width:860,display:'flex',alignItems:'center',justifyContent:'center',gap:24,opacity:p(dt,1.3)}}><Check q={p(dt,1.3,.3)} s={84}/><Label s={40} c={TH.ink}>JavaScript can't read it</Label></div></>,
 secure:({dt})=>{const lane=(y:number,lbl:string,ok:boolean)=>{const x=ok?640*p(dt,.3,1.2):Math.min(300,640*p(dt,.3,1.2));return <div style={{position:'absolute',left:0,top:y,width:860,height:260}}>
   <Card x={0} y={0} w={860} h={240}><Mono s={48} c={ok?G():R()}>{lbl}</Mono>
    <div style={{position:'absolute',left:28,right:28,top:150,height:8,background:TH.line,borderRadius:4}}/>
    <div style={{position:'absolute',left:28+x,top:118,width:150,height:70,borderRadius:35,background:'#C9A26B',color:'#fff',fontSize:32,fontWeight:800,display:'flex',alignItems:'center',justifyContent:'center'}}>cookie</div>
    {!ok&&<div style={{position:'absolute',left:500,top:104}}><Check bad q={p(dt,1.1,.3)}/></div>}{ok&&<div style={{position:'absolute',right:28,top:30}}><Check q={p(dt,1.4,.3)}/></div>}</Card></div>};
  return <>{lane(0,'over http://',false)}{lane(290,'over https://',true)}<div style={{position:'absolute',left:0,top:610,width:860}}><Mono s={48} c={TH.ink} style={{textAlign:'center'}}>Set-Cookie: ...; <span style={{color:G()}}>Secure</span></Mono></div></>},
 samesite:({dt})=>{const q=p(dt,.3,1.0);return <>
  <Card x={0} y={0} w={360} h={220} style={{borderColor:R()}}><Label c={R()} s={40}>evil.site</Label><Mono s={48} c={TH.ink} style={{marginTop:24}}>POST /pay</Mono></Card>
  <Card x={500} y={0} w={360} h={220}><Label c={TH.ink} s={40}>your.app</Label><div style={{marginTop:30,display:'flex',gap:12,alignItems:'center'}}><div style={{width:120,height:60,borderRadius:30,background:'#C9A26B',color:'#fff',fontSize:28,fontWeight:800,display:'flex',alignItems:'center',justifyContent:'center'}}>cookie</div><Label s={30}>stays home</Label></div></Card>
  <svg style={{position:'absolute',left:368,top:90}} width="124" height="40"><path d={`M0 20 H${8+108*q}`} stroke={R()} strokeWidth="7" fill="none"/><path d={`M${-10+108*q} 4 L${10+108*q} 20 L${-10+108*q} 36`} stroke={R()} strokeWidth="7" fill="none" opacity={q}/></svg>
  <Card x={0} y={300} w={860} h={200}><Mono s={50} c={TH.ink}>SameSite=<span style={{color:G()}}>Lax</span></Mono><Label s={34} style={{marginTop:14}}>cross-site POST arrives with no session</Label></Card>
  <div style={{position:'absolute',left:0,top:560,width:860,display:'flex',justifyContent:'center',gap:20,alignItems:'center',opacity:p(dt,1.3)}}><Check q={p(dt,1.3,.3)} s={84}/><Label s={40} c={TH.ink}>forged request fails</Label></div></>},
 rotate_sid:({dt})=>{const r=p(dt,.6,.8);return <>
  <Card x={0} y={0} w={860} h={210}><Label>before login</Label><div style={{position:'relative',display:'inline-block',marginTop:14}}><Mono s={56} c={R()}>sid=7f3a9c</Mono><Strike q={p(dt,1.2,.3)}/></div></Card>
  <svg style={{position:'absolute',left:370,top:230}} width="120" height="120" viewBox="0 0 120 120"><g transform={`rotate(${r*360} 60 60)`}><path d="M60 14 A46 46 0 1 1 18 42" stroke={TH.ink} strokeWidth="10" fill="none" strokeLinecap="round"/><path d="M8 24 L18 46 L40 36" stroke={TH.ink} strokeWidth="10" fill="none" strokeLinecap="round"/></g></svg>
  <Card x={0} y={370} w={860} h={210} o={p(dt,.9)}><Label>after login</Label><Mono s={56} c={G()} style={{marginTop:14}}>sid=d41e08</Mono></Card>
  <div style={{position:'absolute',left:0,top:640,width:860,textAlign:'center'}}><Label s={36}>a planted session ID stops working</Label></div></>},
 idle:({dt})=>{const k=p(dt,0,1.5),mins=Math.round(15*(1-k));const done=dt>1.55;return <>
  <svg style={{position:'absolute',left:250,top:0}} width="360" height="360" viewBox="0 0 360 360"><circle cx="180" cy="180" r="150" stroke={TH.line} strokeWidth="26" fill="none"/>
   <circle cx="180" cy="180" r="150" stroke={done?R():G()} strokeWidth="26" fill="none" strokeDasharray={942} strokeDashoffset={942*k} transform="rotate(-90 180 180)" strokeLinecap="round"/>
   <text x="180" y="200" textAnchor="middle" fontSize="80" fontWeight="900" fill={TH.ink} fontFamily="Inter">{mins}:00</text><text x="180" y="250" textAnchor="middle" fontSize="30" fontWeight="700" fill={TH.sub} fontFamily="Inter">idle</text></svg>
  <Card x={80} y={430} w={700} h={170} o={p(dt,1.55,.3)} style={{display:'flex',alignItems:'center',gap:24}}><Lock c={G()} s={70}/><div><Label c={TH.ink} s={40}>Session expired</Label><Label s={32}>Log in again</Label></div></Card></>},
 authz:({dt})=><>
  <Card x={0} y={0} w={860} h={200}><Label>UI hides the button</Label><div style={{marginTop:18,width:300,height:80,borderRadius:16,border:`4px dashed ${TH.line}`,display:'flex',alignItems:'center',justifyContent:'center',fontSize:34,fontWeight:800,color:TH.line}}>Delete user</div></Card>
  <Card dark x={0} y={240} w={860} h={330}><Label c="#9AA0A6">attacker sends it anyway</Label>
   <Mono s={48} c="#FFB4B4" style={{marginTop:12}}>{Type('DELETE /api/users/9',dt,.3,26)}</Mono>
   <Mono s={52} c="#7EE2B8" style={{marginTop:22,opacity:p(dt,1.2,.3)}}>403 Forbidden</Mono></Card>
  <div style={{position:'absolute',left:0,top:610,width:860,display:'flex',justifyContent:'center',gap:20,alignItems:'center',opacity:p(dt,1.4)}}><Check q={p(dt,1.4,.3)} s={84}/><Label s={40} c={TH.ink}>server checks the role</Label></div></>,
 idor:({dt})=>{const sw=dt>.8;return <>
  <Card x={0} y={0} w={860} h={190}><Label>logged in as user 7</Label><Mono s={52} c={TH.ink} style={{marginTop:14}}>GET /invoices/<span style={{color:sw?R():TH.ink}}>{sw?'1043':'1042'}</span></Mono></Card>
  <Card dark x={0} y={240} w={860} h={250}><Label c="#9AA0A6">server</Label><Mono s={48} c="#7EE2B8" style={{marginTop:12}}>inv.ownerId === user.id</Mono><Mono s={48} c="#7EE2B8" style={{marginTop:12,opacity:p(dt,1.1,.3)}}>{'→ 403, not yours'}</Mono></Card>
  <div style={{position:'absolute',left:0,top:560,width:860,display:'flex',justifyContent:'center',gap:20,alignItems:'center',opacity:p(dt,1.3)}}><Check q={p(dt,1.3,.3)} s={84}/><Label s={40} c={TH.ink}>no peeking at ID 1043</Label></div></>},
 sql:({dt})=>{const s=p(dt,.8,.35);return <>
  <Card dark x={0} y={0} w={860} h={290}><Label c="#9AA0A6">string concat</Label><div style={{position:'relative',marginTop:10}}><Mono s={48} c="#FFB4B4">{'"...WHERE email=\'"\n + email + "\'"'}</Mono><Strike q={s} top="40%"/></div>
   <div style={{position:'absolute',right:26,top:24}}><Pill c={R()} s={32}>{"' OR 1=1 --"}</Pill></div></Card>
  <Card dark x={0} y={330} w={860} h={330} o={p(dt,.9,.35)}><Label c="#9AA0A6">parameterized</Label><Mono s={48} c="#7EE2B8" style={{marginTop:10}}>{'db.query(\n "...WHERE email=$1",\n [email])'}</Mono></Card>
  <div style={{position:'absolute',left:0,top:690,width:860,textAlign:'center'}}><Label s={34}>input stays data, never SQL</Label></div></>},
 validate:({dt})=>{const sh=dt>.4&&dt<.9?Math.sin(dt*60)*10:0;return <>
  <Card x={0} y={0} w={860} h={220} style={{transform:`translateX(${sh}px)`,borderColor:dt>.4?R():TH.line}}><Label>email</Label><Mono s={48} c={R()} style={{marginTop:12}}>{'<script>alert(1)'}</Mono>
   <div style={{position:'absolute',right:24,top:24}}><Check bad q={p(dt,.5,.3)} s={80}/></div></Card>
  <Card dark x={0} y={270} w={860} h={330} o={p(dt,.8,.35)}><Label c="#9AA0A6">server-side schema</Label><Mono s={48} c="#7EE2B8" style={{marginTop:12}}>{'email: string\n  .email()\n  .max(254)'}</Mono></Card>
  <div style={{position:'absolute',left:0,top:650,width:860,textAlign:'center'}}><Label s={34}>the client can be skipped; the server can't</Label></div></>},
 leastpriv:({dt})=>{const rows:[string,boolean][]=[['SUPERUSER',false],['DROP TABLE',false],['SELECT, INSERT',true],['UPDATE (app tables)',true]];return <>
  <Card x={0} y={0} w={860} h={650}><Label c={TH.ink} s={42}>role: app_user</Label>
   {rows.map(([r,ok],k)=>{const q=p(dt,.2+k*.3,.3);return <div key={k} style={{display:'flex',alignItems:'center',gap:24,marginTop:34,opacity:q}}><Check bad={!ok} q={q} s={76}/><div style={{position:'relative'}}><Mono s={48} c={ok?G():R()}>{r}</Mono>{!ok&&<Strike q={p(dt,.4+k*.3,.3)}/>}</div></div>})}</Card></>},
 ratelimit:({dt})=><>
  <Card x={0} y={0} w={860} h={560}><Label>login attempts / minute, one IP</Label>
   <div style={{position:'absolute',left:40,right:40,top:150,height:8,borderTop:`5px dashed ${TH.ink}`}}/><div style={{position:'absolute',right:40,top:110,fontSize:30,fontWeight:800,color:TH.ink}}>limit 5</div>
   {Array.from({length:10}).map((_,k)=>{const q=p(dt,.1+k*.13,.25);const ok=k<5;return <div key={k} style={{position:'absolute',left:50+k*76,bottom:30,width:56,height:(300)*q,borderRadius:10,background:ok?G():R()}}/>})}</Card>
  <div style={{position:'absolute',left:0,top:610,width:860,textAlign:'center',opacity:p(dt,1.1)}}><Pill c={R()} s={44}>429 Too Many Requests</Pill></div></>,
 backoff:({dt})=><>
  <Card x={0} y={0} w={860} h={620}><Label>wrong password again?</Label>
   {[1,2,4,8,16].map((s,k)=>{const q=p(dt,.15+k*.28,.35);return <div key={k} style={{display:'flex',alignItems:'center',gap:20,marginTop:28,opacity:q}}>
    <div style={{width:150,fontSize:34,fontWeight:800,color:TH.sub}}>try {k+1}</div><div style={{height:62,width:Math.max(70,s*36)*q,background:k<2?G():R(),borderRadius:12}}/><div style={{fontSize:36,fontWeight:900,color:TH.ink}}>{s}s</div></div>})}</Card>
  <div style={{position:'absolute',left:0,top:670,width:860,textAlign:'center'}}><Label s={36}>each failure doubles the wait</Label></div></>,
 generic:({dt})=><>
  <Card x={0} y={20} w={860} h={200}><div style={{position:'relative',display:'inline-block'}}><Label c={R()} s={44}>"No account with that email"</Label><Strike q={p(dt,.6,.3)}/></div><Label s={32} style={{marginTop:16}}>tells attackers which emails exist</Label></Card>
  <Card x={0} y={290} w={860} h={200} o={p(dt,.7,.35)} style={{borderColor:G()}}><div style={{display:'flex',alignItems:'center',gap:20}}><Check q={p(dt,.9,.3)} s={80}/><Label c={G()} s={44}>"Invalid email or password"</Label></div><Label s={32} style={{marginTop:16}}>same message either way</Label></Card></>,
 csrf:({dt})=><>
  <Card dark x={0} y={0} w={860} h={360}><Label c="#9AA0A6">your form</Label><Mono s={48} c="#E8EAED" style={{marginTop:10}}>{'<input type="hidden"\n name="csrf"\n value="'}<span style={{color:'#7EE2B8'}}>{Type('9f2c41ab',dt,.3,14)}</span>{'">'}</Mono></Card>
  <Card x={0} y={400} w={860} h={200} o={p(dt,.9,.3)} style={{borderColor:R()}}><Label c={R()} s={40}>forged POST from evil.site</Label><div style={{display:'flex',alignItems:'center',gap:20,marginTop:16}}><Mono s={48} c={TH.ink}>no token → 403</Mono><Check q={p(dt,1.3,.3)} s={76}/></div></Card></>,
 mfa:({dt})=>{const code='482913';const n=Math.min(6,Math.floor(Math.max(0,dt-.5)*7));return <>
  <div style={{position:'absolute',left:20,top:0,width:370,height:620,borderRadius:50,border:`10px solid ${TH.ink}`,background:'#fff',boxSizing:'border-box',padding:'60px 24px'}}>
   <Label s={30} c={TH.ink} style={{textAlign:'center'}}>Authenticator</Label>
   <div style={{marginTop:60,textAlign:'center',fontSize:62,fontWeight:900,color:G(),whiteSpace:'nowrap',fontVariantNumeric:'tabular-nums'}}>482 913</div>
   <svg style={{display:'block',margin:'50px auto 0'}} width="110" height="110" viewBox="0 0 110 110"><circle cx="55" cy="55" r="44" stroke={TH.line} strokeWidth="12" fill="none"/><circle cx="55" cy="55" r="44" stroke={G()} strokeWidth="12" fill="none" strokeDasharray="276" strokeDashoffset={276*p(dt,0,2.4)} transform="rotate(-90 55 55)"/></svg>
   <Label s={26} style={{textAlign:'center',marginTop:10}}>new code every 30s</Label></div>
  <Card x={420} y={120} w={440} h={330}><Label c={TH.ink} s={36}>Enter code</Label>
   <div style={{display:'flex',gap:8,marginTop:30}}>{code.split('').map((c,k)=><div key={k} style={{width:58,height:84,borderRadius:12,border:`3px solid ${k<n?G():TH.line}`,fontSize:50,fontWeight:900,display:'flex',alignItems:'center',justifyContent:'center',color:TH.ink}}>{k<n?c:''}</div>)}</div>
   <div style={{marginTop:28,opacity:p(dt,1.5,.3),display:'flex',alignItems:'center',gap:14}}><Check q={p(dt,1.5,.3)} s={60}/><Label c={G()} s={34}>verified</Label></div></Card></>},
 reset:({dt})=><>
  <Card x={0} y={0} w={860} h={220}><Label c={TH.ink} s={40}>Reset your password</Label><Mono s={48} c={TH.accent} style={{marginTop:16,textDecoration:'underline'}}>/reset?t=8Kq2vX9p</Mono><div style={{position:'absolute',right:24,top:24}}><Pill c={TH.sub} s={30}>expires in 15 min</Pill></div></Card>
  <Card x={0} y={260} w={860} h={150} o={p(dt,.5,.3)} style={{display:'flex',alignItems:'center',gap:20}}><Check q={p(dt,.6,.3)} s={80}/><Label c={G()} s={40}>1st click: password updated</Label></Card>
  <Card x={0} y={440} w={860} h={150} o={p(dt,1.1,.3)} style={{display:'flex',alignItems:'center',gap:20}}><Check bad q={p(dt,1.2,.3)} s={80}/><Label c={R()} s={40}>2nd click: link already used</Label></Card></>,
 secrets:({dt})=><>
  <Card dark x={0} y={0} w={860} h={300}><Label c="#9AA0A6">git diff --staged</Label><div style={{position:'relative',display:'inline-block',marginTop:14}}><Mono s={48} c="#FFB4B4">{'+ STRIPE_KEY=sk_live_'}</Mono><Strike q={p(dt,.8,.3)}/></div>
   <Mono s={48} c="#FFB4B4" style={{marginTop:22,opacity:p(dt,.9,.3)}}>✗ pre-commit: secret!</Mono></Card>
  <Card x={0} y={340} w={860} h={250} o={p(dt,1.0,.35)}><Label>.gitignore</Label><Mono s={52} c={G()} style={{marginTop:10}}>.env</Mono><Label s={32} style={{marginTop:14}}>keys live in env vars or a secret manager</Label></Card></>,
 rotatekey:({dt})=>{const s=p(dt,.7,.45);return <>
  <Card x={20} y={0} w={820} h={240} style={{transform:`rotate(${-2*s}deg)`,opacity:1-0.45*s}}><Label c={R()} s={40}>API key v1 · leaked</Label><Mono s={48} c={TH.ink} style={{marginTop:16}}>ak_1a9f....</Mono>
   <div style={{position:'absolute',right:30,top:70,transform:`rotate(-12deg) scale(${0.6+0.4*s})`,opacity:s,border:`6px solid ${R()}`,color:R(),fontSize:52,fontWeight:900,padding:'4px 18px',borderRadius:12}}>REVOKED</div></Card>
  <Card x={0} y={290} w={860} h={240} o={p(dt,1.0,.35)} style={{borderColor:G()}}><Label c={G()} s={40}>API key v2 · active</Label><Mono s={48} c={TH.ink} style={{marginTop:16}}>ak_7c2e....</Mono></Card>
  <div style={{position:'absolute',left:0,top:600,width:860,textAlign:'center'}}><Label s={36}>revoke → reissue → redeploy</Label></div></>},
 csp:({dt})=><>
  <Card dark x={0} y={0} w={860} h={250}><Label c="#9AA0A6">response header</Label><Mono s={48} c="#7EE2B8" style={{marginTop:12}}>{"Content-Security-\nPolicy: script-src 'self'"}</Mono></Card>
  <Card x={0} y={300} w={860} h={200} style={{borderColor:R()}}><Label>injected into a comment</Label><div style={{position:'relative',display:'inline-block',marginTop:12}}><Mono s={48} c={R()}>{'<script src=evil.js>'}</Mono><Strike q={p(dt,.9,.3)}/></div></Card>
  <div style={{position:'absolute',left:0,top:570,width:860,display:'flex',justifyContent:'center',gap:20,alignItems:'center',opacity:p(dt,1.1)}}><Check q={p(dt,1.1,.3)} s={84}/><Label s={40} c={TH.ink}>browser refuses to run it</Label></div></>,
 deps:({dt})=>{const s=p(dt,.6,.4);return <>
  <Card x={0} y={0} w={860} h={240}><Label>package.json</Label><Mono s={52} c={TH.ink} style={{marginTop:14}}>lodash <span style={{color:s>.5?G():R()}}>{s>.5?'4.17.21':'4.17.15'}</span></Mono><Label s={30} c={R()} style={{marginTop:10,opacity:1-s}}>known prototype pollution CVE</Label></Card>
  <Card dark x={0} y={290} w={860} h={250} o={p(dt,.9,.3)}><Mono s={48} c="#E8EAED">$ npm audit</Mono><Mono s={48} c="#7EE2B8" style={{marginTop:18,opacity:p(dt,1.4,.3)}}>found 0 vulnerabilities</Mono></Card>
  <div style={{position:'absolute',left:0,top:610,width:860,textAlign:'center'}}><Label s={36}>patch, then audit on every build</Label></div></>},
 logs:({dt})=><>
  <Card dark x={0} y={0} w={860} h={470}><Label c="#9AA0A6">auth.log</Label>
   <Mono s={48} c="#E8EAED" style={{marginTop:14}}>{'login_failed\n user=alice\n ip=203.0.113.7'}</Mono>
   <div style={{position:'relative',display:'inline-block',marginTop:4,opacity:1-p(dt,1.4,.4)}}><Mono s={48} c="#FFB4B4">{' password=hunter2'}</Mono><Strike q={p(dt,.8,.35)}/></div></Card>
  <div style={{position:'absolute',left:0,top:540,width:860,display:'flex',justifyContent:'center',gap:20,alignItems:'center',opacity:p(dt,1.3)}}><Check q={p(dt,1.3,.3)} s={84}/><Label s={40} c={TH.ink}>who and when, never the secret</Label></div></>,
};
const LIST=['Argon2 / bcrypt hashes','Unique salts','HTTPS everywhere','HSTS header','HttpOnly cookies','Secure cookies','SameSite=Lax/Strict','New session ID on login','Idle timeout','Server-side authz','Ownership checks','Parameterized SQL','Server-side validation','Least-privilege DB user','Login rate limit','Backoff on failures','Generic login errors','CSRF tokens','MFA option','Single-use reset tokens','No secrets in repo','Rotate leaked keys','CSP header','Updated deps + audit','No passwords in logs'];
P.list=({dt})=><>
 <div data-scan-obstacle="full-list" style={{position:'absolute',left:-10,top:-10,width:880,display:'grid',gridTemplateColumns:'1fr 1fr',columnGap:16,rowGap:4,gridAutoFlow:'column',gridTemplateRows:'repeat(13,auto)'}}>
  {LIST.map((s,k)=>{const q=p(dt,.2+k*.1,.25);return <div key={k} style={{display:'flex',alignItems:'center',gap:10,height:47,fontSize:28,fontWeight:700,color:TH.ink,whiteSpace:'nowrap'}}>
   <svg width="40" height="40" viewBox="0 0 40 40" style={{flex:'none'}}><rect x="2" y="2" width="36" height="36" rx="9" fill={q>.05?G():'#fff'} stroke={q>.05?G():TH.ink} strokeWidth="4"/><path d="M10 21 L17 28 L30 13" stroke="#fff" strokeWidth="5" fill="none" strokeLinecap="round" strokeDasharray="30" strokeDashoffset={30*(1-q)}/></svg>
   <span style={{fontVariantNumeric:'tabular-nums',color:TH.sub,width:38}}>{k+1}.</span>{s}</div>})}
 </div>
 <div data-note style={{position:'absolute',left:0,top:690,width:860,textAlign:'center',fontSize:36,fontWeight:800,color:TH.ink,opacity:p(dt,3.0)}}>Not a pentest. A pre-ship checklist.</div>
</>;
// ---------- headline (the only caption) ----------
const Headline:React.FC<{seg:any;t:number;o:number;y:number}>=({seg,t,o,y})=>
 <div data-headline style={{position:'absolute',left:60,top:310,width:860,height:300,display:'flex',alignItems:'center',opacity:o,transform:`translateY(${y}px)`}}>
  <div data-headline-text style={{fontSize:104,lineHeight:1.02,fontWeight:900,letterSpacing:-3.5,color:TH.ink}}>
   {seg.head.map(([w,acc,at]:[string,boolean,number],j:number)=>{const q=seg.id==='hook'?1:(t>=at?p(t,at,.22):0);return <span key={j} style={{display:'inline-block',marginRight:26,color:acc?(seg.id==='hook'?R():G()):TH.ink,opacity:q,transform:`translateY(${(1-q)*26}px) scale(${0.92+0.08*q})`}}>{w}</span>})}
  </div></div>;
const Reel:React.FC<any>=(S)=>{
 TH=S.theme; const t=useCurrentFrame()/60; const segs=S.segments; let i=0; while(i<segs.length-1&&t>=segs[i+1].at)i++;
 const [h]=useState(()=>S.scanLayout?delayRender('scan'):null);
 useEffect(()=>{if(h===null)return;document.fonts.ready.then(()=>requestAnimationFrame(()=>requestAnimationFrame(()=>{
  const rect=(el:any)=>{if(!el)return null;const r=el.getBoundingClientRect();return {x:r.left,y:r.top,w:r.width,h:r.height}};
  const ht=document.querySelector('[data-cur] [data-headline-text]') as any; let lines=0, tops:number[]=[], words=0;
  if(ht){const spans=Array.from(ht.querySelectorAll('span')) as any[]; words=spans.length; spans.forEach(s=>{const y=s.offsetTop;if(!tops.some(v=>Math.abs(v-y)<4))tops.push(y)}); lines=tops.length;}
  const fs=ht?parseFloat(getComputedStyle(ht).fontSize):0;
  const textBox=ht?(()=>{const r=document.createRange();r.selectNodeContents(ht);const rs=Array.from(r.getClientRects()).filter((x:any)=>x.width>0);return rs.length?{x:Math.min(...rs.map((x:any)=>x.left)),y:Math.min(...rs.map((x:any)=>x.top)),w:Math.max(...rs.map((x:any)=>x.right))-Math.min(...rs.map((x:any)=>x.left)),h:Math.max(...rs.map((x:any)=>x.bottom))-Math.min(...rs.map((x:any)=>x.top))}:null})():null;
  const stage=document.querySelector('[data-cur] [data-stage]') as any; let sb:any=null;
  if(stage){const all=Array.from(stage.querySelectorAll('*')) as any[];const rs=all.map(e=>e.getBoundingClientRect()).filter((r:any)=>r.width>0&&r.height>0);if(rs.length)sb={x:Math.min(...rs.map((r:any)=>r.left)),y:Math.min(...rs.map((r:any)=>r.top)),x2:Math.max(...rs.map((r:any)=>r.right)),y2:Math.max(...rs.map((r:any)=>r.bottom))};}
  const hero=rect(document.querySelector('[data-hero]')); const counter=rect(document.querySelector('[data-counter]')); const bar=rect(document.querySelector('[data-bottom]'));
  const textCount=Array.from(document.querySelectorAll('[data-headline-text]')).length;
  console.log('RA_SCAN:'+JSON.stringify({seg:segs[i].id,t,lines,words,fontSize:fs,capHeight:fs*0.727,textBox,stage:sb,hero,counter,bottom:bar,headlineTracks:textCount,captionTracks:document.querySelectorAll('[data-bottom-caption],[data-caption-text]').length}));continueRender(h);})));},[h]);
 const n=Math.max(0,Math.min(25,i-1)); const listMode=segs[i].id==='outro';
 // DB hero: big in hook, shrinks to the lower-right guardian during hook2
 const mv=p(t,segs[1].at+0.1,0.8);
 const dbW=interpolate(mv,[0,1],[500,120]), dbX=interpolate(mv,[0,1],[360,800]), dbY=interpolate(mv,[0,1],[660,1455]);
 const fill=listMode?1:n/25; const leak=1-mv;
 const vis=(k:number)=>{const s=segs[k];const nx=segs[k+1]?.at??S.dur+5;return Math.min(k===0?1:p(t,s.at,XF),1-p(t,nx,XF))};
 const cur=[i-1,i].filter(k=>k>=0&&vis(k)>0.001);
 return <AbsoluteFill style={{background:TH.bg,fontFamily:'Inter',overflow:'hidden'}}>
  <style>{`@font-face{font-family:Inter;src:url(${staticFile('Inter.ttf')}) format('truetype');font-weight:100 900;}`}</style>
  <Audio src={staticFile(S.audio)}/>
  {t<S.dur&&<>
   {cur.map(k=>{const s=segs[k],o=vis(k),out=t>=(segs[k+1]?.at??1e9);const Prop=P[s.prop];return <div key={k} {...(k===i?{'data-cur':1}:{})} style={{position:'absolute',inset:0}}>
     <Headline seg={s} t={t} o={o} y={out?-30*(1-o):0}/>
     <div data-stage style={{position:'absolute',left:60,top:640,width:860,height:760,opacity:o,transform:`translateY(${(1-o)*(out?-20:30)}px) scale(${0.97+0.03*o})`}}>{s.prop!=='hook'&&Prop&&<Prop dt={t-s.at} d={s.end-s.at} t={t}/>}{s.prop==='hook'&&<P.hook dt={t} d={0} t={t}/>}</div></div>})}
   {/* persistent DB guardian (moves from hero to corner) */}
   {t>=segs[1].at&&<div style={{position:'absolute',left:dbX,top:dbY,width:dbW,opacity:t<segs[1].at+0.05?0:1}}><DB w={dbW} fill={fill} leak={leak} t={t}/></div>}
   {/* bottom bar: counter + progress */}
   <div data-bottom style={{position:'absolute',left:60,top:1460,width:720,height:150,opacity:segs[i].id==='hook'?1:1}}>
    <div data-counter style={{position:'absolute',left:0,top:10,height:120,width:250,borderRadius:60,background:listMode&&t-segs[i].at>4.3?G():TH.ink,transition:'none',color:'#fff',display:'flex',alignItems:'center',justifyContent:'center',fontSize:62,fontWeight:900,letterSpacing:-1,fontVariantNumeric:'tabular-nums'}}>
     <span key={n} style={{display:'inline-block',transform:`translateY(${(1-p(t,segs[Math.min(segs.length-1,n+1)].at,.3))*-10}px)`}}>{String(listMode?25:n).padStart(2,'0')}</span><span style={{color:'#9AA0A6',fontSize:46,marginLeft:6}}>/25</span></div>
    <div style={{position:'absolute',left:280,top:52,width:420,height:36,display:'flex',gap:4}}>{Array.from({length:25}).map((_,k)=><div key={k} style={{flex:1,borderRadius:4,background:k<(listMode?25:n)?G():TH.line}}/>)}</div>
   </div>
  </>}
  {t>=S.dur&&<EndCard T={{...TH,bgGrid:'transparent'} as any} t={t-S.dur}/>}
 </AbsoluteFill>};
registerRoot(()=><Composition id="ChecklistReel" component={Reel} width={1080} height={1920} fps={60} durationInFrames={600} defaultProps={{}} calculateMetadata={({props}:any)=>({durationInFrames:Math.ceil((props.dur+1.8)*60)})}/>);
