# ByteCode Media: YouTube Studio plan (prepared 2026-09-27 PKT)

Waqas approved this pivot on 2026-09-27. **These are prepared files only. Nothing has been changed on YouTube, Instagram or Facebook yet.**

Channel being converted: **Umbrafable** · @Umbrafable · `UC74zWBZ8H5__TjldDfBUqjQ` · 0 videos (earlier: CheerToons / @CheerToonsOfficial).

> **ARCHIVED:** the Umbrafable / dark-fantasy story plan (`/workspace/youtube/cheertoons/docs/REBRAND_DARK_FANTASY.md`, `/workspace/youtube/cheertoons/rebrand/`, episode slate, cinematic AI pipeline) is archived as of 2026-09-27. Keep it for reference only; don't use those names, art, keywords or playlists on this channel.

## 1. Basic info (Studio → Customization → Basic info)
| Field | Value |
|---|---|
| Name | **ByteCode Media** |
| Handle | **@bytecodemedia** (same as Instagram @bytecodemedia). Checked 2026-09-27 ~12:05 PKT: youtube.com/@bytecodemedia returns HTTP 404 (no channel there). Fallbacks, also 404: @ByteCodeMediaOfficial, @bytecode.media, @ByteCodeMediaYT, @bytecodemediaa |
| Description | paste `about.txt` (782 characters) |
| Channel URL | will become youtube.com/@bytecodemedia |
| Links | Instagram: https://www.instagram.com/bytecodemedia/ · Facebook Page: https://www.facebook.com/profile.php?id=61594163806336 (add when ready) |
| Contact email | optional (business inquiries) |

⚠️ **Change limits:** YouTube allows only 2 name changes and 2 handle changes per 14 days. The channel was already renamed CheerToons → Umbrafable (and @CheerToonsOfficial → @Umbrafable) recently, so this may be the last change allowed in the window. Type the name and handle carefully and change them once. After you switch, YouTube holds @Umbrafable for you for about 14 days, and then it becomes free for anyone.
A 404 only means no channel is using that handle right now. The Studio handle field is the final check (a green tick = available).

## 2. Branding (Studio → Customization → Branding)
| Slot | File |
|---|---|
| Picture | `avatar_800.png` (800×800, full logo, same as the IG profile picture). `avatar_800_icon_only_ALT.png` (just the B) reads better at 48 to 98 px. Previews: `avatar_circle_preview.png` |
| Banner | `banner_2560x1440.png` (all text sits inside the 1546×423 safe area; check against `banner_safe_area_guide.png`) |
| Video watermark | optional: `avatar_800_icon_only_ALT.png`, display "entire video" |

## 3. Channel settings (Settings → Channel)
| Setting | Value |
|---|---|
| Keywords | from `keywords.txt` (20). In Studio, wrap each multi-word keyword in quotes, e.g. `"system design"` |
| Country | Pakistan (match where payments, tax and YPP apply; Waqas to confirm) |
| Audience | **No, it's not made for kids** (channel default) |
| Advanced: default language | English |

## 4. Upload defaults (Settings → Upload defaults)
| Setting | Value |
|---|---|
| Title | (blank: write a keyword-first title per video, e.g. "Redis Caching Explained: Cache-Aside in 10 Minutes") |
| Default description line | `Quick, clear programming lessons from ByteCode Media: backend, system design and AI for developers. Subscribe for new Shorts most days and a tutorial every week.` |
| Default tags | programming, coding, software engineering, bytecode media |
| Visibility | Public (or Private, then schedule) |
| Category | **Science & Technology** |
| Video language | English · Title/description language: English |
| Caption certification | None (auto-captions on; upload SRT when available) |
| License | Standard YouTube License |
| Comments | On (hold potentially inappropriate comments for review) |
| Made for kids | **No** |
| Altered/synthetic content | Answer per video (AI voice en-US-AndrewNeural = disclose if realistic) |

## 5. Playlists
Create the 5 playlists in `playlists.md`. Rename or delete any leftover Umbrafable/CheerToons playlists first (the channel has 0 uploads, so either is fine).

## 6. Content plan
- **Shorts:** repurpose the vertical @bytecodemedia Reels (same topics, cover and voice). Post them most days, one idea per Short, under 3 minutes. Use a keyword-first title and 3 to 5 hashtags in the description, e.g. `#programming #systemdesign #shorts`.
- **Long videos:** a 16:9 tutorial roughly once a week, using `thumbnail_template_1280x720.png` (dark navy background, white + cyan headline of 2 or 3 words, a real tech SVG icon in a cyan-outlined card, the ByteCode mark top left, and nothing important in the bottom right where the timestamp goes).
- Pillars: coding tips/gotchas · backend & system design · AI for developers (LLMs, RAG, agents, MCP) · interview prep · dev tools.

## 7. Brand reference (from the @bytecodemedia IG/FB brand)
- **Logo:** blue-to-cyan geometric "B" monogram, "BYTECODE" wordmark in wide caps, and "MEDIA" letter-spaced under it, all on white. Only a 100×100 copy of the IG profile picture was reachable (`_ref/ig_profile_pic_100.jpg`), so `avatar_800.png` is a faithful redraw. **If Waqas has the original logo file, use it instead.**
- **Logo colours:** deep blue `#1B4F8F` → `#0E86C0` → cyan `#22D3E6`; wordmark navy `#1B4A7E`; white background.
- **YouTube dark canvas (banner/thumbnail):** `#0A1220` → `#0E1B30`, text white `#F5F8FF`, muted `#A9C3DB`.
- **Fonts:** logo wordmark ≈ Michroma (wide geometric). Titles use Montserrat ExtraBold/Black, UI/sub text Inter SemiBold, and code JetBrains Mono (the Reels pipeline fonts).
- **Tagline (from the Reel end card):** "backend · AI · engineering". Banner line: "Backend · AI · System Design, explained simply".
- Regenerate everything: `/workspace/.venv-ig/bin/python tools/make_brand.py`
