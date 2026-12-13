import pathlib,json,wave,math
base=pathlib.Path('/workspace/instagram/reels')
quiz=[
('One language or five?',['A  Five shallow starts','B  One language deeply'],'Pick the skill, not the collection.'),
('What proves real depth?',['A  Remembering syntax','B  Finishing an app'],'One language wins when you build.'),
('Who finishes the app?',['A  Switch every week','B  Know one tool well'],'Choose A or B.'),
('What should you practice?',['A  Collecting tutorials','B  Debug • test • explain'],'The winning habit is depth.'),
('Cooking works the same way',['A  Five recipe books','B  Finish one meal'],'Learn the process, not the shelf.'),
('What is your next step?',['A  Another new language','B  One small project'],'Build it. Fix it. Explain it.'),
('What transfers later?',['A  Syntax alone','B  Loops • data • debugging'],'Your problem-solving habits travel.'),
('Deep or shallow?',['A  Five unfinished starts','B  One working project'],'One language wins. Breadth later.')]
terms=[
('cat 00-verdict.txt',['Java is NOT dead.','Check the ecosystem.'],'Source-backed notes; actual cat output.'),
('cat 01-tiobe.txt',['Java: #3','November 2026','TIOBE popularity index','NOT a job-openings count'],'Source: www.tiobe.com/tiobe-index/'),
('cat 02-android.txt',['Android: Java supported','New apps: Kotlin-first','Java APIs still supported','Kotlin != Java removed'],'Source: developer.android.com/kotlin/first'),
('cat 03-spring-bank.txt',['Spring: Java backends','Deutsche Bank: Java','Java 21 + Spring Boot','Private Bank systems'],'Sources: spring.io / Deutsche Bank careers'),
('cat 04-minecraft.txt',['Minecraft: Java Edition','PC / Mac / Linux','A distinct edition','Not all Minecraft = Java'],'Source: minecraft.net — edition comparison'),
('cat 05-context.txt',['Older != obsolete','Systems need maintenance','Requirements first','Ecosystems matter'],'Advice, not a market-size or jobs claim.'),
('cat 06-verdict.txt',['Do not pick from a meme.','Check the ecosystem.','Java is NOT dead.','Dead or alive?'],'No invented adoption / salary numbers.')]
for slug,frames in [('one-language-deeply',quiz),('is-java-dead',terms)]:
 p=base/('remotion-'+slug);pr=json.load(open(p/'work/props.json'));sc=json.load(open(p/'script.json'));ts=.15;scenes=[]
 for i,(x,(title,lines,note)) in enumerate(zip(sc,frames)):
  with wave.open(str(p/f'work/seg{i}.wav')) as w:dur=w.getnframes()/w.getframerate()
  scenes.append(dict(at=0 if i==0 else round(ts,3),title=title,lines=lines,note=note));ts+=dur+.35
 pr['productionScenes']=scenes;pr['frame0Verdict']='One language wins' if slug.startswith('one') else 'Java is NOT dead';pr['revealAt']=15.77
 # Background grid removed: unique grammar, not a dotted icon-card template.
 pr['theme']['bgGrid']='transparent'
 json.dump(pr,open(p/'work/props.json','w'),indent=2)
 cap=('Why learning one language deeply beats learning five.\nBuild, debug and explain one small project before collecting another syntax.\nSend this to a friend who keeps restarting tutorials.\nDeep or shallow?\n#coding #programming #developer #softwareengineer #learningtocode\nFull deep dive on YouTube: https://youtu.be/t_uXaF6orNk\n' if slug.startswith('one') else 'Is Java dead — dead or alive?\nAndroid support, Spring backends, banking systems and Minecraft Java Edition say the ecosystem is still here. TIOBE: #3, November 2026; popularity is not job demand.\nSend this to a friend who calls Java dead.\nDead or alive?\n#coding #programming #developer #softwareengineer #java\nFull deep dive on YouTube: https://youtu.be/0YzZpwNnViw\n')
 for name in ['caption.txt','caption_seo.txt']: (p/'out'/name).write_text(cap)
 f0=[pr['frame0Verdict'],('PYTHON / JAVA / JAVASCRIPT' if slug.startswith('one') else 'JAVA / EVIDENCE SESSION')]+list(frames[0][1])
 json.dump({'frame0':f0,'frame0_broken_output':'5 shallow starts vs 1 language deeply' if slug.startswith('one') else 'Java is NOT dead','payoff':{'t':0,'text':pr['frame0Verdict']},'all':[f0,frames]},open(p/'onscreen.json','w'),indent=2)
 if slug=='is-java-dead':
  d=p/'out/evidence-files';d.mkdir(exist_ok=True)
  for title,lines,note in frames:
   (d/title.split()[1]).write_text('\n'.join(lines)+'\n')
