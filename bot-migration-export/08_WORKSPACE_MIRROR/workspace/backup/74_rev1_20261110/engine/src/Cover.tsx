import React from 'react';
import {AbsoluteFill, staticFile} from 'remotion';
import * as L from 'lucide-react';
export const Cover: React.FC<any> = ({theme: T, cover: C}) => { const I = (L as any)[C.icon];
  return (<AbsoluteFill style={{background: T.bg, fontFamily: 'Inter', alignItems: 'center'}}>
    <style>{`@font-face{font-family:Inter;src:url(${staticFile('Inter.ttf')}) format('truetype');font-weight:100 900;}`}</style>
    <AbsoluteFill style={{backgroundImage: `radial-gradient(${T.bgGrid} 2.4px, transparent 2.4px)`, backgroundSize: '44px 44px'}}/>
    <div style={{marginTop: 270, fontSize: C.topicSize ?? 150, fontWeight: 900, letterSpacing: -4, color: T.accent, textAlign: 'center', lineHeight: 1, position: 'relative'}}>{C.topic}</div>
    <div style={{marginTop: 34, width: 200, height: 16, borderRadius: 8, background: T.accent2, position: 'relative'}}/>
    <div style={{marginTop: 150, width: 480, height: 400, borderRadius: 24, background: T.card, boxShadow: T.shadow, display: 'flex', alignItems: 'center', justifyContent: 'center', position: 'relative'}}>
      <div style={{width: 280, height: 280, borderRadius: 24, background: C.iconColor + '1A', display: 'flex', alignItems: 'center', justifyContent: 'center'}}><I size={190} color={C.iconColor} strokeWidth={1.8}/></div></div>
    <div style={{marginTop: 110, fontSize: 124, fontWeight: 850, letterSpacing: -3, color: T.ink, position: 'relative', textAlign: 'center', lineHeight: 1.05}}>{C.h1}</div>
    <div style={{marginTop: 30, fontSize: 78, fontWeight: 800, color: T.accent2, position: 'relative'}}>{C.h2}</div>
    <div style={{marginTop: 40, fontSize: 46, fontWeight: 600, color: T.sub, position: 'relative'}}>{C.small}</div>
  </AbsoluteFill>); };
