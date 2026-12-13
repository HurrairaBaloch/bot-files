# Sources & verification: 5 System Design Mistakes That Fail Interviews

## Style references (inspiration only, nothing copied)
The user supplied two screenshots: a "JavaScript Object Structure" infographic and a grid of system design thumbnails. We took only general ideas from them: a dark navy canvas, gradient headlines, colored callout pills with leader lines, and architecture flows with dashed arrows. Every layout, icon, diagram and word in this video is original.

## Technical claims in the narration
| Claim | Source |
|---|---|
| Cache-aside: read the cache; on a miss, load from the DB and store the result | https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside |
| Read replicas serve reads and writes go to the primary. Async replicas can lag, so a user may not see their own write right away | Standard replication behavior, e.g. PostgreSQL docs on hot standby / async replication: https://www.postgresql.org/docs/current/warm-standby.html |
| Cache stampede fixes: let one request rebuild (lock), serve the stale copy, add jitter to expiry | Common practice. Background: https://en.wikipedia.org/wiki/Cache_stampede |
| Queue + background workers with retries + dead-letter queue | Common practice, e.g. AWS SQS dead-letter queues: https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html |
| Idempotency key per request; a retry with the same key returns the saved result. "Stripe's API works exactly this way" | https://docs.stripe.com/api/idempotent_requests |
| HTTP 429 Too Many Requests, may include Retry-After | RFC 6585 §4: https://www.rfc-editor.org/rfc/rfc6585 |
| Clients should use exponential backoff with jitter | https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/ |
| The four golden signals (latency, traffic, errors, saturation) come from Google's SRE book | https://sre.google/sre-book/monitoring-distributed-systems/ |

**Numbers.** Every number in the video is a stated example or simple arithmetic. None is a statistic or benchmark.
- 2,000 visitors/s × 3 queries = 6,000 queries/s
- 2,000 reads/s × 0.2 s rebuild ≈ 400 identical queries
- 300 + 800 + 1,200 + 200 ms = 2.5 s
- The rest are scenario details: 60 s TTL, 80% disk alert, 2 a.m. / 9 a.m., and "four minutes" in the hook story.

All URLs above returned HTTP 200 on 2026-10-09, except the PostgreSQL, Wikipedia and AWS SQS links, which are cited as background and weren't fetched.

## Assets
- **Voice:** Kokoro-82M v1.0 (kokoro-onnx, Apache-2.0), voice `af_heart`, speed 0.98.
- **Visuals:** all icons are brand-original vector shapes drawn in code (`pipeline/v5/info.py`, Pillow): users, server, database, cache, load balancer, queue, worker, card, mail, doc, chart, shield, key, bell, monitor, clock and lock. No third-party icon set and no vendor logos (e.g. "Redis" and "Postgres" appear as text labels only, not logos).
- **Fonts (SIL Open Font License, Google Fonts):** Plus Jakarta Sans, Inter, JetBrains Mono, Anton.
- **Audio:** `synth_pulse_118bpm.wav` music bed and `sfx_v4/digital` SFX, self-generated with numpy, CC0 (see `pipeline/assets/LICENSES.md`).

## Thumbnail photos (thumbnail_A.png, thumbnail_B.png)
Both are stock photos from Pexels, under the Pexels License (https://www.pexels.com/license/):
- Free for commercial use.
- Attribution not required.
- Editing allowed.

The license does not allow implying that the person endorses a product or service, or showing them in an offensive way. A reaction shot next to a broken diagram does neither. Both people are stock models, not famous people.

| File | Photo | Photographer | Source URL |
|---|---|---|---|
| thumbnail_A.png ("DON'T DO THIS") | "Photo Of Woman Wearing Eyeglasses" (Pexels ID 3762371) | Andrea Piacquadio | https://www.pexels.com/photo/photo-of-woman-wearing-eyeglasses-3762371/ |
| thumbnail_B.png ("DOWN IN 4 MIN") | "Photo of Shocked Man in Blue Blazer Standing In Front of White Background" (Pexels ID 3209639) | Dima Valkov | https://www.pexels.com/photo/photo-of-shocked-man-in-blue-blazer-standing-in-front-of-white-background-3209639/ |

- The originals are in `thumb_src/`.
- People were cut out with rembg (`u2net_human_seg`, MIT) into `thumb_src/cut_*.png`.
- `pipeline/make_photo_thumbs.py` composites them with the video's own icons: a server on fire, a DB with a red X, and a 503 badge.
- Optional courtesy credit for the description: "Thumbnail photos: Andrea Piacquadio, Dima Valkov / Pexels".
