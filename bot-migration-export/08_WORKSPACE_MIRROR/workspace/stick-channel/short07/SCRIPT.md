# MindStick Animated — Short #07

**Title:** The Rope Was Never Strong #shorts

**Hook (on screen from frame 0):** WHAT'S HOLDING YOU BACK? (4 words)
**Subtitle (0–3.5s):** ONE THIN ROPE.
**CTA:** PULL ONCE. WALK FREE.

**Length:** 45s · 1080×1920 · 30fps

## Story

A stick figure is tied by the ankle to a small wooden peg. Three times they stride out, and three times the rope yanks them back to the same scratched line in the dirt (TRIES 01→03). They slump: "I CAN'T LEAVE." It's the same rope they've had since childhood. Then they kneel and lift it to their eye, and up close it's just a thread. One real pull and it snaps in a burst of gold. They walk past the old limit toward a soft gold dawn, throw both arms up, then turn and wave. Recap: the rope was never strong; only the belief was. CTA: PULL ONCE. WALK FREE.

This is a new parable (the tethered-elephant lesson, told with a stick figure), not a remake of the four-lane gap (#01), the 100-strike rock (#02), the 30-day seed (#03), the hidden-door staircase (#04), the dropped stones (#05) or the kintsugi pot (#06). The lesson is different too: the limit you keep hitting may be an old belief, not a real wall.

## Beats

| Time (s) | Beat |
| ---: | --- |
| 0.0–2.0 | Hook up from frame 0, audio hit on frame 0. Figure already striding right from the peg; the rope trails slack. Subtitle ONE THIN ROPE. TRIES counter fades in at 0.6 (00). |
| 2.0 | Rope snaps taut, figure yanked back (counter 01, dust, camera bump). |
| 2.3–4.4 | Caption: TRY 1 — YANKED BACK. Figure trudges back toward the peg. |
| 4.4–6.4 | Walks out again. 6.4 yank (counter 02). |
| 6.7–8.6 | Caption: TRY 2 — SAME SPOT. Trudge back. |
| 8.6–10.6 | Walks out a third time. 10.6 yank (counter 03). |
| 10.9–12.4 | Caption: TRY 3 — STUCK. |
| 11.3–17.0 | Slump with breath and sway, slow camera push. Bubble 12.4–14.6: I CAN'T LEAVE. |
| 14.8–17.0 | Caption: SAME ROPE SINCE CHILDHOOD. |
| 17.0–22.2 | Kneels, picks up the rope, lifts it to the eye. Camera pushes in on the thread. Captions: BUT LOOK CLOSER. / IT'S JUST A THREAD. |
| 22.2–24.6 | Stands into a lunge and strains forward, arms pumping, rope trembling. Caption: ONE REAL PULL. |
| 24.6 | SNAP: gold spark burst, camera shake, the peg end recoils to the ground. |
| 24.7–27.0 | Caption: SNAP. YOU'RE FREE. Lurches into a steady walk. |
| 27.2–30.6 | Caption: PAST THE OLD LIMIT. Walks past the scratch marks; camera follows. |
| 30.8–36.0 | Recap: THE ROPE WAS NEVER STRONG. Still walking toward the gold dawn. |
| 35.0–39.2 | Recap: ONLY THE BELIEF WAS. At 36.0 both arms rise (bent elbows), sway and bounce. |
| 39.4–45.0 | CTA: PULL ONCE. WALK FREE. Figure turns back and waves, weight-shifting, camera drift to the last frame. |

## Recap (on screen)

THE ROPE WAS NEVER STRONG.
ONLY THE BELIEF WAS.

## CTA

PULL ONCE. WALK FREE.

## Thumbnail wording

WHAT'S HOLDING / YOU BACK? with IT'S JUST A THREAD. Picture: the figure lunging against the taut thread, peg behind. Matches the on-screen hook and the title.

## Counter rule

TRIES counts the times the rope yanks the figure back (00→03). The only numbered captions are TRY 1–3, and each appears 0.3s after the counter reaches that number and ends before the next increment (validated in sim.ts `validateCaptions`).

## Gold highlighting rule

Gold words: TRY + its number (every try caption), ROPE (gold every time it appears), CLOSER, THREAD, PULL, FREE, LIMIT, BELIEF. Repeated words are treated the same everywhere. The counter label (TRIES) and digits stay white/grey throughout; there are no other labels.

## Fixes carried from #05/#06 reviews

- Opens on action: figure is mid-stride at frame 0 (not a slow walk-in), first yank at 2.0s.
- Kneel: the back leg is short and tucked (shin shorter than thigh), not an over-long kneeling leg.
- Arms: every reach and hold uses bent elbows (walk arms bend forward, thread held with a bent arm, arms-up is a bent V).
- Last 15s: walking (30–36), arms up with bounce (36–39.4), turn and wave with weight shift (39.4–45).
- No back-to-back ~1s holds: walks are linear in x (no ease-out stops), and every phase change blends in 0.1–0.8s.
- Captions 450px+ off the bottom; CTA box sits ~530px above the bottom.
