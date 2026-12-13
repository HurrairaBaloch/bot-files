# REVIEW PACK: UUID vs Auto-Increment long video (planned Nov 5 2026). NOT uploaded.

- **mp4:** /workspace/youtube/bytecodemedia_yt/longform/uuid-vs-auto-increment/video.mp4
- **sha256:** `288e640a973a0a4c08c47b3a6f4c32588cca76f973be63f97d6e7a5f317c62ce`
- **Duration:** 310.95 s = **5:11.0**, 1920x1080, 60 fps
- **Planned slot:** Thu Nov 5 2026, 18:00 PKT
- **Thumbnail:** thumb.png (1280x720, the vs layout from 58znTaYTDqE: INT 1/2/3 vs UUID v7, "YOUR IDs LEAK DATA?"), plus thumb_preview_168x94.png
- **Contact sheet:** contact_sheet.png. Single frames are in frames/. They include the hook at 0, 3, 6.6 (WRONG stamp) and 8 s, then every 15 s, plus last.png (end card).
- **Source:** Remotion composition `UuidIds` at /workspace/research/smooth_ref/pilot/app/src/uuid/UuidIds.tsx. Only one import line and one Composition were added to Root.tsx. MG.tsx was not edited; it was copied to MG_toolkit_ref.tsx.

## ffprobe
```
codec_name=h264
width=1920
height=1080
r_frame_rate=60/1
codec_name=aac
sample_rate=48000
channels=1
r_frame_rate=0/0
duration=310.950000
size=48352870
bit_rate=1244003
```

## ebur128 (final mp4)
```
[Parsed_ebur128_0 @ 0x7efd30002f00] Summary:

  Integrated loudness:
    I:         -14.6 LUFS
    Threshold: -25.0 LUFS

  Loudness range:
    LRA:         2.9 LU
    Threshold: -35.1 LUFS
    LRA low:   -16.5 LUFS
    LRA high:  -13.6 LUFS

  True peak:
    Peak:       -1.4 dBFS
[out#0/null @ 0x56388dd88e80] video:8017KiB audio:29150KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: unknown
frame=18657 fps=3036 q=-0.0 Lsize=N/A time=00:05:10.93 bitrate=N/A speed=50.6x    
```
Voice only, two-pass linear loudnorm to -14 / TP -1.5 (ln1.json). The final AAC reads -14.6 LUFS, TP -1.4 dBFS.

## blackdetect (d=0.5, pix_th=0.05) + freezedetect (n=-60dB, d=3)
No events.

## Hold scan (content area, caption excluded)
```
hold_scan: video.mp4
method: ffmpeg crop=1920:900:0:150 (y150-1050, caption excluded), scale 240x112 gray, 60fps; frame counts as changed when >0.3% of pixels differ by >12/255 from the span's first frame
frames 18657, duration 310.95s
static spans > 2.0s:
  4:44.80 - 4:46.92  2.12s
count >2s: 1; count >3s: 0
MAX content hold: 2.12s at 4:44.80
```
Every span is 3 s or less; the longest is 2.12 s at 4:44.8 (rev 2). Speech-paced beat emphasis was added to fix 19 earlier holds of more than 3 s.

## Scene cuts
ffmpeg scene>0.12 found no hard cuts. All 13 scenes use crossfade/slide transitions. Scene starts (s):
- hook: 0.30
- agenda: 11.40
- leak: 22.73
- merge: 55.29
- guid: 78.44
- v4: 102.35
- split: 123.77
- v7: 154.77
- trade: 189.01
- size: 214.95
- ulid: 237.61
- recap: 262.25
- outro: 284.95
- end card: 290.45 (20.5 s, with a spoken subscribe)

## Voice
Kokoro af_heart at speed 0.97. 749 words in 5:11 (about 155 wpm when the 20 s end card is excluded). Aligned with faster-whisper small.en, word level, and no scene fell back to proportional timing. A spoken like/subscribe ask comes at about 3:33 (68% of the runtime). Hook: "Wrong." at about 0:06.4, with a red strike over 1/2/3 by 0:08.

## Transcript (timestamped)
[0:00] (hook) Your orders table needs an id. Auto-increment? One, two, three? Safe, right? Wrong. Those numbers leak your sales, and they clash the day two databases merge.

[0:11] (agenda) By the end you'll know three things. One: why counting ids leak and clash. Two: why random UUIDs slow your index. Three: which id to pick today.

[0:22] (leak) Meet ShopLane, a small online store, and its orders table. Every new order takes the next number. On Monday a customer places order 1040. On the next Monday they order again and get order 1900. Subtract, and anyone can tell you sold about 860 orders that week. Your competitor can do this math too. Worse, the order link ends in 1040, so a curious user tries 1041, then 1042. If one endpoint forgets an access check, that is someone else's order.

[0:55] (merge) Now ShopLane buys a rival store. Both databases started counting at one, so both have an order 500. Merge the tables, and the primary keys collide. Shards have the same problem. Two servers counting on their own will hand out the same number, unless something coordinates them. RFC 9562 calls that kind of coordination a burden.

[1:18] (guid) So we want an id that nobody has to coordinate. That is a UUID, a 128-bit value, usually written as 36 characters of hex and dashes. And GUID? It is the same thing. RFC 9562, the current UUID standard, says UUIDs are also known as GUIDs. GUID is simply the name you see in Microsoft tools.

[1:42] (v4) The classic pick is UUID version 4. It has 122 random bits. Every server makes its own ids, collisions are so unlikely that you can ignore them, and an id tells nobody how many orders came before it. Switch the orders table to a version 4 default, and the leak and the merge clash are both gone.

[2:03] (split) But there is a catch. Your primary key lives in a B-tree index, kept in sorted order. Random ids land on random pages. A full page has to split in two, and the very next insert hits some other page far away. RFC 9562 itself says version 4 has poor database index locality, and the effect on B-trees can be dramatic. Your database keeps pulling cold pages into memory instead of writing to one hot page at the end.

[2:34] (v7) The fix is UUID version 7, defined in the same RFC. The first 48 bits are a Unix timestamp in milliseconds. The remaining bits are mostly random. So new ids sort in time order, and every insert lands near the end of the index, just like auto-increment did. No coordination, and no counter to subtract. The RFC says this locality difference can be one order of magnitude or more. Postgres 18 even ships a built-in uuidv7 function.

[3:09] (trade) One honest trade-off. A version 7 id reveals when the row was created. For orders that is usually fine. But the RFC is clear: never treat any UUID as a secret or an access token. Always check permissions. And if a link must never reveal time, show the public a separate random id, and keep version 7 as the internal key. If this is clearing up your ids, hit like and subscribe.

[3:34] (size) There is one more cost to know. In Postgres, a bigint takes 8 bytes, and a uuid takes 16. Every index on that key, and every foreign key that points at it, carries those extra bytes. So store it in the native uuid type, never as a 36 character string. In MySQL, convert it to 16 binary bytes with UUID_TO_BIN.

[3:57] (ulid) What about ULID? Same idea, from a community spec. 48 bits of millisecond time, plus 80 random bits, 128 bits in total, written as 26 characters in Crockford base 32, so it even sorts as plain text. CUID2 goes the other way. It hashes everything, so the id reveals nothing, not even the time, and it is not meant to sort. Use it for public ids, not for index speed.

[4:22] (recap) Quick recap. Auto-increment is fast and ordered, but it leaks your count and clashes on merge. Version 4 fixes both, but it scatters your index. Version 7 keeps the order and drops the leak. ULID is the same idea as text. CUID2 hides everything, but it will not sort. For ShopLane's orders table, the answer is UUID version 7.

[4:44] (outro) So next time you create a table, don't count and don't scatter. Pick a time-ordered id. If you want the next deep dive, subscribe, so you never miss one.

## Sources (all fetched and read during the build)
RFC 9562, Universally Unique IDentifiers (UUIDs), 2024: https://www.rfc-editor.org/rfc/rfc9562
ULID spec: https://github.com/ulid/spec
Cuid2: https://github.com/paralleldrive/cuid2
PostgreSQL 18 UUID functions: https://www.postgresql.org/docs/18/functions-uuid.html
PostgreSQL UUID type: https://www.postgresql.org/docs/current/datatype-uuid.html
MySQL 8.4 UUID_TO_BIN: https://dev.mysql.com/doc/refman/8.4/en/miscellaneous-functions.html
Every number on screen comes from these sources:
- 128 bits, 122 random bits in v4 (RFC 9562)
- 48-bit unix_ts_ms in v7 (RFC 9562 §5.7)
- "one order of magnitude or more" (RFC 9562 §6.11)
- "also known as GUIDs" (RFC 9562)
- ULID: 48-bit time, 80 random bits, 26 chars
- bigint 8 bytes, uuid 16 bytes
There are no invented benchmarks. The ShopLane counts (1040, 1900) are labelled as an example scenario.

## Metadata
- **Title:** UUID vs Auto-Increment: The Database ID Choice That Leaks Your Data
- **Playlist:** System Design & Backend, Explained (playlists.md has no database playlist)
- **Settings:** Not made for kids. Altered content: No. Category Education, English, captions.srt.
- **End screen:** End screen (from 4:50 to end, 20.5s): Video element 1 = jYN2qNkGYO0 (Linux Folders Finally Make Sense) over top WATCH NEXT box; Video element 2 = 58znTaYTDqE (Which chip runs AI) over lower box; Subscribe element over/near the left SUBSCRIBE button.
- **Later Related-video change (database Shorts):** #62 GNQDs-Rw0Xw, #34 RztyIESxQ-c (sql-left-join-where-inner), #37 byYhKrsHvPE (sql-count-star-vs-column)
- **Tags (15):** uuid vs auto increment, uuid v7, uuid vs guid, uuid vs int, auto increment id, database primary key, uuid v4 vs v7, ulid, cuid2, rfc 9562, postgres uuid, b-tree index, database design, system design, backend development
- **Pinned comment:** What do your tables use today: auto-increment, UUID v4, UUID v7 or ULID? And which database topic should I break down next?

### Description
```
Your orders table numbers every order 1, 2, 3. That feels safe, but anyone who places two orders a week apart can subtract the ids and learn your sales, and anyone can change /orders/1042 to /orders/1043. Counting ids also clash when you merge databases or shard.

In this video, ByteCode Media follows one ShopLane orders table from auto-increment INT ids to UUIDs. We cover UUID vs GUID (the same thing), why random UUID v4 ids scatter inserts across B-tree index pages, how UUID v7 from RFC 9562 puts a millisecond timestamp first so new ids land at the end of the index, what v7 gives away, how much storage each id costs, and where ULID and CUID2 fit.

CHAPTERS
0:00 Why 1, 2, 3 is the wrong default
0:23 Auto-increment ids leak your order count
0:55 Merges and shards: duplicate keys
1:18 UUID vs GUID: the same thing
1:42 UUID vs INT: UUID v4, random ids
2:04 Why random UUIDs split B-tree pages
2:35 UUID v4 vs v7: time-ordered ids
3:09 v7 trade-off: it reveals creation time
3:35 Storage: bigint vs uuid vs text
3:58 ULID and CUID2
4:22 Recap: which id to pick

WHO THIS IS FOR
Backend developers, students and anyone designing a database table. Basic SQL helps.

Sources:
RFC 9562, Universally Unique IDentifiers (UUIDs), 2024: https://www.rfc-editor.org/rfc/rfc9562
ULID spec: https://github.com/ulid/spec
Cuid2: https://github.com/paralleldrive/cuid2
PostgreSQL 18 UUID functions: https://www.postgresql.org/docs/18/functions-uuid.html
PostgreSQL UUID type: https://www.postgresql.org/docs/current/datatype-uuid.html
MySQL 8.4 UUID_TO_BIN: https://dev.mysql.com/doc/refman/8.4/en/miscellaneous-functions.html

Watch next, Linux folders finally make sense: https://youtu.be/jYN2qNkGYO0
Which chip runs AI, CPU vs GPU vs TPU vs NPU: https://youtu.be/58znTaYTDqE

Subscribe for more: https://www.youtube.com/@bytecodemedia?sub_confirmation=1

Follow ByteCode Media: Instagram https://www.instagram.com/bytecodemedia/ | Facebook https://www.facebook.com/profile.php?id=61594163806336

#coding #programming #developer #softwareengineer #tech
```

## Rule-compliance checklist
- 60fps, Inter + JetBrains Mono, soft cards, static camera (there is a small 1.4% beat pulse on clause starts)
- Light mint/emerald database theme, which differs from Linux (dark green), CPU/GPU (black/orange/cyan) and Short #62 (teal/yellow)
- The hook strikes the wrong idea by 0:08
- One top caption with word reveal; no bottom subtitles
- Code cards are 4 to 8 lines
- Chapter pill plus progress bar
- Recap table last, before the outro
- Animated logo + SUBSCRIBE end card of at least 20 s
- Everything inside the safe area
- The description has no angle brackets and links to subscribe, IG and FB
- Hashtags: #coding #programming #developer #softwareengineer #tech

## Known limits
- Loudness is -14.6 LUFS, 0.6 LU under target, because the voice stays under TP -1.5.
- The audio is mono AAC.

Please review and write APPROVE.json with sha256 288e640a973a0a4c08c47b3a6f4c32588cca76f973be63f97d6e7a5f317c62ce (or REVISE with notes).

## Revision 2 (2026-11-04, after tech expert REVISE 84 on 3542fabf…2fae)
- **New sha256:** `288e640a973a0a4c08c47b3a6f4c32588cca76f973be63f97d6e7a5f317c62ce`. Length is unchanged at 310.95 s (5:11.0). Audio, title, thumbnail, chapters, end screen, playlist and facts are unchanged.
- **Fix 1, the hold at 3:34.8:** the size scene used to open on an empty screen. Now a title card, "How many bytes is one id?", fades in at 3:34.95 (214.95 s) and fades out as the bigint bytes appear. There is also a beat pulse at the scene start. Hold scan: 0 spans over 3 s, max 2.12 s at 4:44.8. Frames: frames/rev2/f_214.png, f_214.95.png, f_215.5.png, f_216.png, f_217.png, f_218.png
- **Fix 2, chip overlap at about 1:56 (v4 servers):** the "collisions: negligible" and "orders before it: ?" chips moved down one row, below "122 random bits" and "6 fixed". They no longer overlap. Frame: frames/rev2/f_116.png
- **Re-checks:**
  - ebur128: I -14.6 LUFS, TP -1.4 dBFS
  - blackdetect/freezedetect: no events
  - ffprobe: 1920x1080, 60 fps, 310.95 s
