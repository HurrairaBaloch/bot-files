# EP-001: She Heard a Heartbeat Under the Frozen Lake
**Channel:** Umbrafable (proposed) · **Strand:** Dark Fables · **Target length:** ~5:00 (narration ≈ 660 words at a slow cinematic ~150 wpm with pauses (measured 4:18 of speech), plus music beats)
**Logline:** In a village trapped in a 300-year winter, 17-year-old Mara hears a colossal heartbeat beneath the ice: the beast the elders swear once ate the sun. Her little brother is freezing from the inside, so she secretly thaws it while the village sharpens its spears.
**Twist:** The beast never ate the sun. It was the sun-keeper. The founders chained it and stole its fire-scales, and the winter is the price. The elder's hearth still burns with a stolen scale.
**Rating intent:** eerie, emotional, no gore. No blood, no on-screen deaths. Advertiser-friendly.
**Thumbnail:** golden eye beneath ice + girl's hand on the ice → text **"IT'S STILL / ALIVE"** (alt: "DON'T / BREAK IT")
**Titles to test:** She Heard a Heartbeat Under the Frozen Lake · Something Was Alive Under the Ice · The Village Froze It for 300 Years
**AI disclosure:** clearly fantastical animation → "altered/synthetic" = **No** (re-check if any shot looks photoreal).

---

## Prompt tokens (paste in place of {TOKENS}; keep them identical across all shots for consistency)
- **{STYLE}** = `cinematic dark fantasy animated film still, painterly 2.5D illustration, soft volumetric light, teal and ember color grade, film grain, anamorphic 2.39:1 framing inside 16:9, highly detailed, not photorealistic, no text`
- **{NEG}** = `photorealistic, photo, gore, blood, text, watermark, logo, extra fingers, deformed hands, cartoonish chibi, low quality`
- **{MARA}** = `Mara, 17-year-old girl, dark brown hair in a single thick braid, faint freckles, small scar through left eyebrow, amber eyes, crimson wool hooded cloak with grey fox-fur trim, dark leather mittens`
- **{TOBI}** = `Tobi, 8-year-old boy, pale skin, messy blond curls, oversized grey knitted cap, patched brown coat, frost on his eyelashes`
- **{BRANNOCH}** = `Elder Brannoch, tall old man in his sixties, long white beard braided with small iron rings, heavy bearskin mantle, carved staff with a hanging brass lantern, stern grey eyes`
- **{WYRM}** = `the Hearthwyrm, colossal serpentine dragon, obsidian-black scales with glowing molten-gold seams, huge golden eyes with vertical pupils, antler-like horns, warm light pulsing under its scales`
- **{MERE}** = `Hollow Mere, a small village of snow-buried timber longhouses with turf roofs beside a vast frozen lake, ringed by black pine forest, endless grey overcast sky, blue-grey snow`

**Consistency plan:** first make a reference sheet for each character (front, 3/4, profile) and the Wyrm (head close-up and full body). Then generate every keyframe with those references (Qwen-Image-Edit-2509 multi-image, or a small character LoRA). Store them in `refs/`. See PIPELINE_CINEMATIC_AI.md §Stage 2.

---

## Full narration + shot list
Timecodes are targets. **VO** = narrator (Kokoro `bm_lewis` or `am_michael`; see voice notes). Character lines are spoken by separate voices. Each shot = one keyframe (image prompt) → one I2V clip (motion prompt), 4–6 s, 16:9 1280×720 (upscale to 1920×1080).

### COLD OPEN (0:00–0:14): hook
| # | TC | Dur | Shot | Image prompt (keyframe) | Motion prompt (I2V) | Audio / VO |
|---|---|---|---|---|---|---|
| 1 | 0:00 | 4s | ECU, top-down | {STYLE}, extreme close-up of a mittened hand pressed flat on thick dark lake ice, fine cracks, faint golden glow deep below | slow push-in, glow pulses once like a heartbeat | SFX: deep heartbeat thump ×2, wind. VO: "The winter had lasted three hundred years." |
| 2 | 0:04 | 5s | Wide | {STYLE}, {MERE} at night, a lone figure in a crimson cloak kneeling in the middle of the frozen lake, tiny under a huge sky | very slow crane down, snow drifting | VO: "No one in Hollow Mere remembered the color green." |
| 3 | 0:09 | 5s | ECU under ice | {STYLE}, view from beneath the ice looking up into darkness, an enormous golden reptilian eye slowly opening in the black water, {WYRM} | the eye opens, vertical pupil contracts, bubbles rise | Heartbeat stops. Silence. Eclipse sting → **UMBRAFABLE** logo 1s → title card: *She Heard a Heartbeat Under the Frozen Lake* |

### ACT I: THE WORLD AND THE WOUND (0:14–1:20)
| # | TC | Dur | Shot | Image prompt | Motion prompt | Audio / VO |
|---|---|---|---|---|---|---|
| 4 | 0:14 | 5s | Establishing | {STYLE}, {MERE} at grey dawn, chimney smoke, villagers dragging sledges of firewood, snow up to the windows | slow pan left to right | VO: "Hollow Mere was a village built on a promise: that winter would end." |
| 5 | 0:19 | 5s | Interior, firelight | {STYLE}, inside a longhouse, villagers gathered around a small fire, {BRANNOCH} standing, telling a story with his staff raised | fire flickers, subtle camera drift | VO: "Every winter-eve, Elder Brannoch told the same story." |
| 6 | 0:24 | 6s | Stylised flashback (ink look) | {STYLE}, ancient mural style, a giant dragon swallowing a golden sun above a village while tiny people run, woodcut texture, gold leaf on black | parallax layers drift, sun dims | BRANNOCH (V.O., gravelly): "Long ago, a beast crawled out of the lake… and swallowed the sun." |
| 7 | 0:30 | 6s | Flashback | {STYLE}, mural style, robed founders driving iron stakes into the ice around a coiled dragon, chains glowing | chains tighten, ice spreads | BRANNOCH: "Our founders chained it beneath the ice. And as long as it sleeps, we live." |
| 8 | 0:36 | 5s | MCU | {STYLE}, {MARA} sitting at the back of the longhouse, arms crossed, sceptical, firelight on her face | she glances away toward a coughing sound | VO: "Mara had heard it a hundred times. She had other things to fear." |
| 9 | 0:41 | 5s | Interior, night | {STYLE}, {TOBI} lying in a small wooden bed under furs, breath visible, frost creeping across the blanket, {MARA} kneeling beside him | frost crawls slowly, candle flickers | SFX: small cough. VO: "Her little brother Tobi had the frost-lung." |
| 10 | 0:46 | 5s | ECU | {STYLE}, close-up of a small child's hand in an older girl's mitten, the child's fingertips pale blue with frost patterns | Mara's thumb rubs his hand; frost doesn't fade | VO: "The cold wasn't around him anymore. It was inside him." |
| 11 | 0:51 | 5s | 2-shot | {STYLE}, {TOBI} in bed smiling weakly at {MARA}, holding a carved wooden fish toy | tiny smile, slow blink | TOBI (small, hoarse): "Is it true there used to be a sun?" |
| 12 | 0:56 | 5s | CU | {STYLE}, {MARA} forcing a smile, eyes wet, candlelight | she nods, looks down | MARA: "I'll show you one. I promise." |
| 13 | 1:01 | 6s | Wide, lake | {STYLE}, {MARA} alone on the frozen lake at dusk, ice-fishing hole, spear and small lantern, black pines behind | wind blows her cloak; she freezes, head tilting | VO: "That night, fishing for anything the lake would give her, she heard it." |
| 14 | 1:07 | 5s | ECU ear / ice | {STYLE}, close-up of {MARA}'s face lowered to the ice, ear almost touching it, eyes wide | frost vapour, faint golden light from below reflects on her face | SFX: **THUMP… THUMP…**, very slow and enormous. |
| 15 | 1:12 | 8s | Top-down reveal | {STYLE}, top-down view: tiny girl with lantern on dark ice, and far below a colossal coiled dragon silhouette outlined in faint gold, {WYRM} | slow zoom out revealing the scale | VO: "A heartbeat. Slow. Enormous. Alive." Music: first low swell. |

### ACT II: THE BOND (1:20–2:55)
| # | TC | Dur | Shot | Image prompt | Motion prompt | Audio / VO |
|---|---|---|---|---|---|---|
| 16 | 1:20 | 5s | MS | {STYLE}, {MARA} hacking at the ice with a small hand-axe by lantern light, chips flying | repetitive chopping, breath clouds | VO: "She should have told the elder. Instead, she came back. Every night." |
| 17 | 1:25 | 5s | CU | {STYLE}, a shallow hollow carved in thick ice, faint gold glow inside, {MARA}'s bare hand hovering above it | hand lowers slowly onto the ice; the glow brightens | VO: "And every night, the ice under her palm grew a little warmer." |
| 18 | 1:30 | 6s | Under-ice POV | {STYLE}, golden eye of {WYRM} beneath the ice, looking up at the silhouette of a girl, calm, curious | pupil widens softly, light pulses | MARA (whisper): "You're not sleeping. You're listening." |
| 19 | 1:36 | 6s | MCU | {STYLE}, {MARA} lying on her side on the ice, talking to the glow below, lantern beside her, stars faint behind clouds | she laughs softly, breath rising | VO: "She told it about Tobi. About the carved fish. About the promise she couldn't keep." |
| 20 | 1:42 | 5s | Under-ice | {STYLE}, the dragon's huge claw slowly rising toward the underside of the ice, matching the position of a small hand above | claw touches the ice from below | SFX: soft crystalline hum. Music: tender motif. |
| 21 | 1:47 | 6s | Night, village | {STYLE}, {MARA} carrying {TOBI} wrapped in furs through deep snow toward the lake, lantern swinging | trudging, snow blowing | VO: "Then Tobi stopped coughing. And started going still." |
| 22 | 1:53 | 6s | CU | {STYLE}, {MARA} pressing {TOBI}'s small blue hand onto the glowing ice, both kneeling | gold light climbs from the ice into his fingers, frost melts off his hand | MARA: "Please. Just a little. He's all I have." |
| 23 | 1:59 | 5s | ECU | {STYLE}, {TOBI}'s face, colour returning to his cheeks, frost melting from his eyelashes, eyes opening | eyes open, faint smile | TOBI: "…It's warm." |
| 24 | 2:04 | 6s | Wide | {STYLE}, the two children on the ice, a thin golden crack spreading outward from their hands like veins of sunlight | crack spreads, steam rises | VO: "Warm. For the first time in his life." Music lifts. |
| 25 | 2:10 | 5s | Morning, village | {STYLE}, villagers pointing at the lake where thin steam rises in a long line, murmuring | steam drifts | VO: "But warmth leaves marks." |
| 26 | 2:15 | 5s | Low angle | {STYLE}, {BRANNOCH} crouched on the ice, examining small footprints and a chopped hollow glowing faint gold | he touches the ice and snatches his hand back | SFX: sizzle. |
| 27 | 2:20 | 6s | Interior | {STYLE}, {BRANNOCH} looming over {MARA} in the longhouse doorway, villagers behind him with torches | he slams his staff down | BRANNOCH: "You're waking it. Do you want it to swallow what little light we have left?" |
| 28 | 2:26 | 5s | CU | {STYLE}, {MARA} defiant, jaw set, tears held back | she steps forward | MARA: "It saved him. It's not what you said." |
| 29 | 2:31 | 6s | Wide, village square | {STYLE}, villagers hauling barrels of black lamp-oil and long iron spears onto sledges, torches, grim faces | slow dolly past the preparations | BRANNOCH: "At moonrise, we break the ice. And we finish what our founders began." |
| 30 | 2:37 | 6s | Night, window | {STYLE}, {MARA} locked in a small room, looking through frosted window at torch lights moving toward the lake | torchlights move; her breath fogs the glass | VO: "They locked her in. They forgot the window." |
| 31 | 2:43 | 6s | Action | {STYLE}, {MARA} climbing out of a window into deep snow, crimson cloak against moonlit blue snow | she drops and runs | Music: pulse begins. SFX: running on snow. |
| 32 | 2:49 | 6s | ECU | {STYLE}, {TOBI} in bed, frost racing back over his skin, breath slowing, wooden fish slipping from his fingers | frost spreads; toy falls | VO: "Without the warmth, Tobi's frost came back. Faster." |

### ACT III: THE BREAKING AND THE TWIST (2:55–4:35)
| # | TC | Dur | Shot | Image prompt | Motion prompt | Audio / VO |
|---|---|---|---|---|---|---|
| 33 | 2:55 | 6s | Wide, lake, moonrise | {STYLE}, dozens of villagers with torches in a ring on the frozen lake around a glowing golden patch, barrels of oil stacked, full moon | torches flicker, slow push | SFX: crowd murmur, ice groaning. |
| 34 | 3:01 | 5s | MS | {STYLE}, {MARA} bursting through the ring of villagers and standing on the glowing ice, arms spread, cloak whipping | she plants her feet | MARA: "Stop! Please! Listen to it!" |
| 35 | 3:06 | 6s | CU | {STYLE}, {BRANNOCH} reaching into his bearskin mantle and pulling out a glowing black-and-gold scale that burns like an ember | the scale glows brighter in the night | BRANNOCH: "Stand aside, child. Fire answers fire." |
| 36 | 3:12 | 5s | ECU insert | {STYLE}, extreme close-up of the scale in his hand: obsidian with molten gold seams, identical to the dragon's scales | slow rotate, gold seams pulse | Music drops out. Heartbeat, once. |
| 37 | 3:17 | 6s | CU | {STYLE}, {MARA} staring at the scale, realization dawning, golden light on her face | her eyes widen, look down at the ice, back to the scale | VO: "Mara had seen that light every night for a month. Beneath her hands." |
| 38 | 3:23 | 7s | Flashback (true version, ink style) | {STYLE}, mural style, robed founders prying glowing scales from a chained, weeping dragon while their hearths blaze with its light, the sun fading above | parallax, scales carried away, sky greys | VO: "The beast had never swallowed the sun. It carried it. And the founders had chained it, scale by scale, to keep the fire for themselves." |
| 39 | 3:30 | 6s | Flashback | {STYLE}, mural style, the first winter falling over the village as the chained dragon curls up in grief beneath the freezing lake | snow begins, ice closes over | VO: "The winter wasn't a curse. It was grief. Three hundred years of it." |
| 40 | 3:36 | 5s | 2-shot | {STYLE}, {MARA} facing {BRANNOCH} on the ice, the elder's face guilty, the scale trembling in his hand | he lowers his eyes | MARA: "You knew." BRANNOCH (quiet): "…Every elder knows." |
| 41 | 3:41 | 5s | Action | {STYLE}, a villager hurling a torch onto the oil barrels on the ice, flames erupting orange against blue night | flame bursts, crowd recoils | SFX: whoosh. Music: surge. |
| 42 | 3:46 | 6s | Action | {STYLE}, {MARA} grabbing an iron hand-axe and striking one of the ancient iron stakes frozen into the ice, sparks flying | she swings, the chain on the stake snaps | VO: "Mara didn't run from the fire. She ran to the last iron stake." |
| 43 | 3:52 | 7s | Epic wide | {STYLE}, the frozen lake exploding upward in shards of glowing ice as {WYRM} rises, gold light bursting from its seams, villagers falling back | the dragon rises, ice shards float slowly | SFX: massive crack, roar that becomes a deep warm tone (not violent). |
| 44 | 3:59 | 6s | Low angle | {STYLE}, {WYRM} towering above {MARA}, head lowered close to her, golden eyes gentle, steam and embers swirling | the dragon breathes out slowly; warm golden light washes over her | VO: "It could have taken its revenge. It looked at the girl who had kept it company in the dark." |
| 45 | 4:05 | 7s | Aerial | {STYLE}, {WYRM} spiralling up into the clouds above Hollow Mere, clouds tearing open, first shafts of golden sunlight falling on the village | clouds part, light sweeps across snow | VO: "…and gave back the sun." Music: full theme. |
| 46 | 4:12 | 6s | Interior | {STYLE}, sunlight pouring through a longhouse window onto {TOBI} in bed, frost melting, he sits up blinking at the light | sunbeam crawls onto his face, he shields his eyes and smiles | TOBI: "Mara… is that…?" |
| 47 | 4:18 | 6s | Exterior | {STYLE}, snow melting off turf roofs, the first green shoots through snow, villagers stepping outside in awe, faces lit gold | melt-water drips, children run out | VO: "For the first time in three hundred years, Hollow Mere saw green." |

### RESOLUTION + STING (4:35–5:05)
| # | TC | Dur | Shot | Image prompt | Motion prompt | Audio / VO |
|---|---|---|---|---|---|---|
| 48 | 4:24 | 6s | MS | {STYLE}, {BRANNOCH} standing at the lake shore at sunrise, placing the glowing scale into {MARA}'s hands | hands transfer the scale | VO: "The elder gave up the last stolen scale. Mara carried it out onto the thawing lake…" |
| 49 | 4:30 | 6s | Wide | {STYLE}, {MARA} setting the scale on the thin ice, sunlight, it sinks slowly with a golden trail into clear water | scale sinks, light ripples | VO: "…and gave it back." |
| 50 | 4:36 | 6s | 2-shot | {STYLE}, {MARA} and {TOBI} sitting on the lake shore in spring light, green grass, he holds the carved fish up to the sun | gentle breeze, hair moving | TOBI: "You promised me a sun." MARA: "I did." |
| 51 | 4:42 | 6s | CU | {STYLE}, {TOBI} lying with his ear against the thin shoreline ice, puzzled, a tiny golden glow deep below | he lifts his head slowly | SFX: tiny, fast heartbeat, *thump-thump-thump*. Music cuts. |
| 52 | 4:48 | 6s | Under-ice | {STYLE}, beneath the ice, a small golden-seamed dragon egg glowing in dark water near the lakebed, one crack forming | the crack spreads; light pulses | VO: "The founders had chained more than one." (beat) "…and this one had been waiting three hundred years for someone to listen." |
| 53 | 4:55 | 5s | End card | {STYLE}, black screen with a thin golden eclipse ring | eclipse corona ignites | VO: "Some things were never meant to stay buried." Text: UMBRAFABLE. End screen 20 s: next episode + subscribe. |

**Estimated runtime:** 53 shots ≈ 4:55–5:10 before the end screen, ≈ 5:25 with the end screen. ✅ within 4–6 min.

---

## Clean narration + dialogue (for TTS)
Use `[pause 0.6]` markers when assembling. Narrator = VO. Character voices: Mara (young female), Tobi (child; pitch-shifted young voice, or a light female voice +3 semitones), Brannoch (deep old male).

> VO: The winter had lasted three hundred years. No one in Hollow Mere remembered the color green.
> *(title)*
> VO: Hollow Mere was a village built on a promise: that winter would end. Every winter-eve, Elder Brannoch told the same story.
> BRANNOCH: Long ago, a beast crawled out of the lake… and swallowed the sun. Our founders chained it beneath the ice. And as long as it sleeps, we live.
> VO: Mara had heard it a hundred times. She had other things to fear. Her little brother Tobi had the frost-lung. The cold wasn't around him anymore. It was inside him.
> VO: The healer had stopped coming. There was nothing left to burn but hope, and Hollow Mere was running out of that too.
> TOBI: Is it true there used to be a sun?
> MARA: I'll show you one. I promise.
> VO: It was the kind of promise you make when you have nothing else to give.
> VO: That night, fishing for anything the lake would give her, she heard it. A heartbeat. Slow. Enormous. Alive.
> VO: Every child in Hollow Mere knew what slept beneath the lake. Every child had been told never to walk on the black ice at the center. Mara was standing right on top of it.
> VO: She should have told the elder. Instead, she came back. Every night. And every night, the ice under her palm grew a little warmer.
> VO: She brought it the only things she had: stories, and company. She talked until her lips went numb. And far below, something that had been alone for three hundred years listened to every word.
> MARA: You're not sleeping. You're listening.
> VO: She told it about Tobi. About the carved fish. About the promise she couldn't keep.
> VO: Sometimes, when she stopped talking, the heartbeat quickened, as if it were asking her to go on.
> VO: Then Tobi stopped coughing. And started going still.
> MARA: Please. Just a little. He's all I have.
> TOBI: …It's warm.
> VO: Warm. For the first time in his life. But warmth leaves marks.
> VO: By morning, a line of steam rose from the lake like breath from a sleeping mouth. And Elder Brannoch followed it straight to the hollow she had carved.
> BRANNOCH: You're waking it. Do you want it to swallow what little light we have left?
> MARA: It saved him. It's not what you said.
> BRANNOCH: At moonrise, we break the ice. And we finish what our founders began.
> VO: They locked her in. They forgot the window. Without the warmth, Tobi's frost came back. Faster.
> VO: She could hear the ice groaning as she ran. Behind her, her brother's breathing was growing slower. Ahead of her, the torches were closing into a ring.
> MARA: Stop! Please! Listen to it!
> BRANNOCH: Stand aside, child. Fire answers fire.
> VO: Mara had seen that light every night for a month. Beneath her hands. The beast had never swallowed the sun. It carried it. And the founders had chained it, scale by scale, to keep the fire for themselves. The winter wasn't a curse. It was grief. Three hundred years of it.
> VO: Every hearth in Hollow Mere had been warmed by something stolen. Every winter had been the price.
> MARA: You knew.
> BRANNOCH: …Every elder knows.
> VO: Mara didn't run from the fire. She ran to the last iron stake. It could have taken its revenge. It looked at the girl who had kept it company in the dark… and gave back the sun.
> VO: The light fell on the snow, and the snow did something no one alive had ever seen. It melted.
> TOBI: Mara… is that…?
> VO: For the first time in three hundred years, Hollow Mere saw green. The elder gave up the last stolen scale. Mara carried it out onto the thawing lake… and gave it back.
> TOBI: You promised me a sun.
> MARA: I did.
> VO: That spring, Tobi learned the color green. He learned the sound of rain. And he learned to listen, the way his sister had.
> VO: The founders had chained more than one… and this one had been waiting three hundred years for someone to listen.
> VO: Some things were never meant to stay buried.

(≈ 660 spoken words. **Timing test 2026-09-26:** the first draft (≈470 words) rendered with Kokoro to only 2:50 of speech, which is too thin for 5:00, so an expansion pass added 10 narration beats (in the clean VO below). After expansion the scratch VO measures **4:18 of speech** (`audio/vo/EP001_VO_full_scratch.wav`, Kokoro, with pauses). Add ~35–50 s of music-only beats (title, twist drop, dragon rise, sting) and the cut lands at **≈4:55–5:10**. Extend the shots under the new lines (7–9, 12–13, 15–17, 19, 25–26, 31–32, 39, 45–47, 50) by 1–3 s each. The 'wow' shots 15, 24, 43 and 45 can hold longer on music.)

---

## Music & SFX cue sheet
| TC | Cue |
|---|---|
| 0:00–0:14 | drone + heartbeat; silence at the eye; eclipse sting (low boom + shimmer) |
| 0:14–1:12 | sparse cello/pad motif (sad, cold) |
| 1:12 | first swell (reveal) |
| 1:36–2:10 | tender motif (bond), soft chimes |
| 2:15–2:55 | tension pulse, low strings, crowd murmurs |
| 3:12 | music drops to a single heartbeat (twist) |
| 3:41–4:12 | full orchestral surge → warm major resolution |
| 4:42 | hard cut to silence + tiny fast heartbeat (sting) |
| 4:55 | eclipse sting, end-screen bed |

Sources: CC0 / YouTube Audio Library / self-generated (see PIPELINE_CINEMATIC_AI.md §Stage 7). Keep a licence log in `audio/LICENSES.md`.

## Originality notes (for the YPP review trail)
Original world (Hollow Mere), cast (Mara, Tobi, Brannoch, the Hearthwyrm) and twist (the stolen sun-keeper, winter as grief, a second egg). Script written by the channel. No borrowed plot from MYTHRA's dragon film or any other video.
