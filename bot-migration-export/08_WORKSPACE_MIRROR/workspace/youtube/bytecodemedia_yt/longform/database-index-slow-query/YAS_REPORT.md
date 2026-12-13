# YAS_REPORT (youtube-agent-skill checks)

Folder: `/workspace/youtube/bytecodemedia_yt/longform/database-index-slow-query`  kind: **long**  duration: 198.3 s

**Summary:** no flags

_Advisory checks: tech expert's APPROVE is still the gate._

## 1. Title + thumbnail (title.py)
Thumb text: 228ms to 0.08ms

- [main] **Database Indexing Explained: 1 Line, 2,960x Faster Query** — score 98; issues: mobile: a mobile feed shows about "Database Indexing Explained: 1 Line,..." - check the subject survives

## 2. Hook (hookscore.py, first 2 sentences)
- "Your database is wasting 228 milliseconds to find one email in 10 million rows." — **50 WEAK**, formula Unclassified, weakest CURIOSITY (24)
- "Why?" — **29 WEAK**, formula The Question, weakest STAKES (22)
- "Your database is wasting 228 milliseconds to find one email in 10 million rows. Why?" — **69 WORKABLE**, formula The Question, weakest CURIOSITY (59)

## 3. Dead air
- mp4 silencedetect (<-40 dB, ≥0.7 s): 0 gaps, 0.0 s total
- deadair.py on captions.srt: 53 cuts (DEAD 53, FILLER 0, REPEAT 0), 9.67 s removable (caption-gap based; TTS cue gaps overstate it, trust the mp4 line)

## 4. Chapters
- 12 chapters in description: VALID (00:00 first, ≥3, ≥10 s each)

## 5. Outliers (swipe.py)
```
98 videos across 4 channels, outliers at 2.0x or better

    47.14x    231,000  vs     4,900 median   Hussein Nasser         you won't forget how postgres works after this
            Unclassified
    34.07x    954,000  vs    28,000 median   ByteMonk               The Truth About the 700 OpenAI Agents That Attacked 
            Unclassified
    16.12x     79,000  vs     4,900 median   Hussein Nasser         don't let AI rob you
            Unclassified
     9.80x     48,000  vs     4,900 median   Hussein Nasser         LLMs are worthless without this (Linux devmem)
            The Impossible Claim
     8.98x     44,000  vs     4,900 median   Hussein Nasser         Postgres is half as fast in Linux 7.0, and we always
            Unclassified
     7.86x    220,000  vs    28,000 median   ByteMonk               Inside SQLite: The 300KB File That Beat Oracle and P
            Unclassified
     7.35x     36,000  vs     4,900 median   Hussein Nasser         Why nobody watches YouTube tutorials anymore
            The Question
     6.94x    472,000  vs    68,000 median   ByteByteGo             Why Everyone’s Talking About MCP?
            The Question
     6.34x        926  vs       146 median   CockroachDB            Introducing Cockroach Continuum, the Agentic Databas
            Unclassified
     4.67x        682  vs       146 median   CockroachDB            Are your agents on ACID? ft. Mike Stonebraker, creat
            Unclassified
     3.47x     17,000  vs     4,900 median   Hussein Nasser         Socket Management in Backend System Design
            Unclassified
     3.29x     92,000  vs    28,000 median   ByteMonk               Recursive Self-Improvement Is Already Happening?
            The Question
     3.27x     16,000  vs     4,900 median   Hussein Nasser         How a query optimization gave birth to Infinite scro
            The Question
     3.06x     15,000  vs     4,900 median   Hussein Nasser         Why It took Postgres years to do async
            The Question
     2.99x    203,000  vs    68,000 median   ByteByteGo             System Design Was HARD - Until You Knew the Trade-Of
            Unclassified
     2.91x    198,000  vs    68,000 median   ByteByteGo             APIs Explained in 6 Minutes!
            The Clock
     2.85x    194,000  vs    68,000 median   ByteByteGo             How Does a URL Shortener Work?
            The Question
     2.68x        391  vs       146 median   CockroachDB            Cockroach Aegis
            Unclassified
     2.66x        389  vs       146 median   CockroachDB            Cockroach Continuum | Estate Economics
            Unclassified
     2.65x     13,000  vs     4,900 median   Hussein Nasser         Don't let AI rob you critical thinking
            Unclassified
     2.54x     71,000  vs    28,000 median   ByteMonk               The End of the GPU Era? AMD's Helios and OpenAI Stra
            Unclassified
     2.45x     12,000  vs     4,900 median   Hussein Nasser         My New Book: Root Cause, Two Decades of Backend Engi
            Unclassified
     2.43x    165,000  vs    68,000 median   ByteByteGo             7 System Design Concepts Explained in 10 Minutes
            The List
     2.38x        348  vs       146 median   CockroachDB            Introducing Cockroach Continuum | A Big Ideas in App
            Unclassified
     2.36x     66,000  vs    28,000 median   ByteMonk               Cursor Deep Dive: How Senior Engineers Actually Use 
            Unclassified

  formulas among the outliers
    18x  Unclassified
     9x  The Question
     1x  The Impossible Claim
     1x  The Clock
     1x  The List
```

## 6. Retention
- Run at 48h on the Studio retention CSV: `python3 /workspace/youtube/refs/youtube-agent-skill/skills/yt-retention/retention.py retention.csv --transcript captions.srt` (fix ONE leak).
