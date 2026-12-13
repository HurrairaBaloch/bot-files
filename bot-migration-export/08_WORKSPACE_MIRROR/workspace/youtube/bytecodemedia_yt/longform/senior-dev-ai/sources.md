# Sources & verification: How Senior Developers Use AI in 2026: 7 Rules

## Format reference (structure only)
- Cloud X Berry, "8 API Laws of Senior Backend Developer": https://www.youtube.com/watch?v=-40xErgJIBg
  We used only the format idea (a numbered "N laws/rules of a senior dev" listicle with a strong hook). No content, wording, code or visuals were copied.

## Factual claims in the narration
| Claim | Source |
|---|---|
| OWASP Top 10 for LLM apps lists Sensitive Information Disclosure (LLM02:2025) as a core risk; recommends sanitization/redaction | https://genai.owasp.org/llmrisk/llm02-insecure-output-handling/ (LLM02:2025 page) · https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/main/2_0_vulns/LLM02_SensitiveInformationDisclosure.md |
| USENIX Security 2025 study: "nearly one in five" package names suggested by code models didn't exist (paper: 19.7% of recommended packages hallucinated, 16 models); attackers can register those names | Spracklen et al., "We Have a Package for You!": https://arxiv.org/abs/2406.10279 · https://www.usenix.org/system/files/usenixsecurity25-spracklen.pdf · term "slopsquatting": https://socket.dev/blog/slopsquatting-how-ai-hallucinations-are-fueling-a-new-class-of-supply-chain-attacks |
| `requests.get(url, retries=3)` raises `TypeError: Session.request() got an unexpected keyword argument 'retries'` | Reproduced locally (requests 2.32.3, Python 3.13) |
| Retries are configured with urllib3 `Retry` mounted on an `HTTPAdapter` | https://urllib3.readthedocs.io/en/stable/reference/urllib3.util.html · https://requests.readthedocs.io/en/latest/user/advanced/#transport-adapters |

No statistics other than the study above are stated. Everything else is presented as practice/opinion.

## Code verification (all examples are original)
Files in `verify/`. Each on-screen output was produced by actually running the code:
- `hook.py` → `page 1 starts at id: 11` (builder code check PASS)
- `reviewed.py` → `page 1: 1 to 10` / `page 3: [21, 22, 23, 24, 25]` (PASS)
- `test_paginate.py` with pytest 9.1.1: against the AI draft → 3 failed (exact summary lines shown on screen); against the reviewed version → `3 passed` (run in `verify/ai`, `verify/fixed`)
- `redact.py` → `charge failed [API_KEY] [EMAIL]` (PASS); the key `sk_live_9f2Kx` and `ana@shop.io` are fake
- `bucket.py` → `IndexError: string index out of range` (PASS)
- `fetch.py` → the TypeError above (real run; traceback middle lines elided as "...")
- `retry.py` → `3` (PASS, urllib3 2.3.0)

## Whiteboard version (video.mp4) on-screen code
The whiteboard restyle shows the same verified examples as 2–4 handwritten-style lines (shortened, same behavior):
- Hook `paginate` with `start = page * size` → sticky "page 1 starts at id 11 ?!" (= `hook.py` output)
- Fix: `if page < 1: raise ValueError(...)` / `start = (page - 1) * size` (= `reviewed.py`)
- Pytest stickies "3 failed / assert 11 == 1" vs "3 passed" (= real pytest runs above)
- `redact()` with `re.sub(r"sk_live_\w+", "[API_KEY]", ...)` and `re.sub(r"\S+@\S+", "[EMAIL]", ...)` → "charge failed [API_KEY] [EMAIL]" (re-run, same output)
- `requests.get(url, retries=3)` → TypeError sticky; `Retry`/`HTTPAdapter` fix → "max_retries.total -> 3" (= `fetch.py`, `retry.py`)
The dark code-window version is kept as `video_dark.mp4`.

## Assets
- Voice: Kokoro-82M v1.0 (kokoro-onnx), voice `af_heart`, speed 0.98. Apache-2.0 model.
- Video visuals (video.mp4): whiteboard doodles drawn in code (Pillow): paper background, marker strokes, sticky notes, a doodle robot. Brand-original. No third-party logos, memes or stock images inside the video.
- Dark version (video_dark.mp4, *_dark.png thumbnails): brand-original robot mascot and code windows drawn in code.
- Fonts: Permanent Marker, Kalam, Anton, Bangers, Montserrat, Inter, JetBrains Mono (SIL Open Font License / Apache-2.0, Google Fonts).
- Audio: `lofi_chill_86bpm.wav` music bed and `sfx_v4/paper` + `sfx_v4/digital` SFX, self-generated with numpy, CC0 (see `pipeline/assets/LICENSES.md`).

## Thumbnail photos (thumbnail_A.png, thumbnail_B.png)
Both are stock photos from Pexels, under the Pexels License (https://www.pexels.com/license/): free for commercial use, attribution not required, editing allowed. The license does NOT allow implying that the person endorses a product or service, or showing them in an offensive way. A reaction shot next to a code bug is neither. Neither is a real or famous public figure; both are stock models.
| File | Photo | Photographer | Source URL |
|---|---|---|---|
| thumbnail_A.png ("YOU'RE USING AI WRONG") | "Photo of a Man with a Shocked Facial Expression" (Pexels ID 13581712) | JJY Media | https://www.pexels.com/photo/photo-of-a-man-with-a-shocked-facial-expression-13581712/ |
| thumbnail_B.png ("AI WROTE THIS BUG") | "Shocked Man Looking at the Computer Monitor" (Pexels ID 5621971) | Gustavo Fring | https://www.pexels.com/photo/shocked-man-looking-at-the-computer-monitor-5621971/ |
Originals are in `thumb_src/` (`pexels_*_hi.jpg`). The person was cut out with rembg (`u2net_human_seg`, MIT) → `thumb_src/cut_*.png`, then composited by `pipeline/make_photo_thumbs.py` with a code-drawn laptop showing the hook's off-by-one bug, a red circle, a red X and an arrow. Attribution is optional; a courtesy credit could go in the description ("Thumbnail photos: JJY Media, Gustavo Fring / Pexels").
