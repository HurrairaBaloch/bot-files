---
name: youtube-seo-metadata
description: Write the title, description, hashtags, tags, chapters, pinned comment and playlist for every YouTube Short and long video. Use before every upload.
---
# YouTube metadata skill

## What matters most (in this order)
1. TITLE  2. THUMBNAIL (long videos)  3. FIRST 2 LINES OF DESCRIPTION  4. Spoken keywords in the video (YouTube reads audio/captions)  5. Hashtags  6. Tags (tiny effect; 5 minutes max).
Retention and viewer satisfaction beat all metadata. Metadata only earns the click; the video must deliver what it promises.

## Title (max ~60 characters so it is not cut off on mobile)
- Put the search phrase FIRST: "Docker Networking Explained", not "This Will Blow Your Mind".
- Add ONE hook: a number, a result, a contrast, or an open loop ("Docker vs VM: 5 Differences", "Why Your Container Cannot Connect").
- Use how people search: "how to ...", "... explained", "... for beginners", "... vs ...", "... error fix".
- Never promise something the video does not show. No ALL CAPS shouting, max one emoji.
- Generate 5 title options, score each (keyword first? curiosity? <=60 chars? honest?), publish the best, keep the runner-up for a later retest.

## Description
- Lines 1-2 (about 125 characters show before "more"): hook + main keyword + what they learn.
- Then 2-4 natural sentences summarising the video, using the keyword and 2-3 related phrases ONCE each.
- Long videos: chapters ("00:00 Intro"), link to next video/playlist, one line about the channel.
- Hashtags: 3 only, at the end (YouTube shows up to 3 above the title). Shorts: #Shorts plus 2 topic hashtags.
- No keyword stuffing, no unrelated trending hashtags.

## Tags (low impact, do not obsess)
- 8-12 tags, under 500 characters total: exact title phrase, 2-3 variations, "<topic> for beginners", common misspellings, sub-niche, channel name.
- Never add tags for a different topic: wrong-audience viewers swipe away and hurt retention.

## Other fields
- Pinned comment: a question that invites a reply ("Which Docker error cost you the most time?").
- Playlist: put every video in a series playlist (e.g. "Docker in 60 seconds").
- Category: Science & Technology or Education. Set the language. Audience: not made for kids.
- Altered/synthetic content disclosure: tick it when the video contains realistic-looking synthetic people, voices or events.
- Captions: upload the script/SRT so spoken keywords are indexed.

## Output
Return templates/metadata_youtube.json filled in. Always include the 5 title candidates and why the winner won.
