# Motion toolkit (approved Oct 31 2026 20:00 PKT)
Logic copied from /workspace/scratch/mg_test/src/MG.tsx (that folder is untouched). Font Inter (public/Inter.ttf, render `<FontFace/>` once), easing = `ease` from ../patterns/common, springs as in MG test.

Every component takes `startFrame`, `durationFrames` (absolute timeline frames, 60fps) and `theme?: Partial<ToolkitTheme>` ({bg, ink, sub, accent, accent2, muted, card}). Each hides itself outside its window and fades out over its last 12 frames. Defaults sit inside the safe box x40–940, y285–1635.
Narration pace: `framesPerWord(60)` ≈ 23 frames/word at 155 wpm. Set startFrame from words.json timestamps × fps.

```tsx
import {FontFace, SpringWords, DrawGraph, TypingTerminal, DotGridWave, RollingCounter, ShineText, DotSphere3D, SliceZoomTransition} from './toolkit';
const T = {accent: '#14B8A6', bg: '#0B1B2B'}; // security: navy/teal
<SpringWords startFrame={0} durationFrames={120} text="HOW GIT WORKS" stacked highlight={[1]} theme={T}/>
<DrawGraph startFrame={120} durationFrames={150} lines={[{points: [[140,1400],[140,680]], label: 'main'}]} theme={T}/>
<TypingTerminal startFrame={270} durationFrames={180} lines={[{text: 'git commit -m "x"'}, {text: '[main a1b2] x', kind: 'out'}]} cps={18}/>
<DotGridWave startFrame={450} durationFrames={120}/>
<RollingCounter startFrame={570} durationFrames={120} to={40} label="hex characters"/>
<DotSphere3D startFrame={690} durationFrames={120} radius={300}/>
<ShineText startFrame={810} durationFrames={120} text="GIT" keywords={['commit','branch','merge']}/>
<SliceZoomTransition startFrame={120} durationFrames={150} type="slice">{/* scene */}</SliceZoomTransition>
```
Rules: 2–3 motions per Short, more across a long video; SliceZoom sparingly; DrawGraph/DotGrid points are absolute coords — keep in safe box. Demo: `ToolkitDemo` composition (src/ToolkitDemo.tsx).
