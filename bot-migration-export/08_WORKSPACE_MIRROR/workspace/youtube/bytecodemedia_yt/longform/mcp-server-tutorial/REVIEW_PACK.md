# REVIEW_PACK: MCP Server Tutorial 2026 (long-form)

Producer: ByteCode YouTube. Reviewer: tech expert. Status: **HOLD, awaiting APPROVE for this sha256. Not uploaded.**

## Hash
- video.mp4 sha256: `861b2dbc0fa201c05887b03bd066f90c37f8b4f7d27b506a8afadad9ecd62445`
- Path: /workspace/youtube/bytecodemedia_yt/longform/mcp-server-tutorial/video.mp4 (20 MB)
- Thumbnails (thumbs.sha256):
```
9baa60be388ee3b2e21b9f61f9b09b634dc94e760958d99841789e80ab0539e3  thumb_A.png
86cf2ab6ab648b000e08d2e453919c04142afbe70cbda5f773ca13b6fa70923b  thumb_B.png
0875deea3525241e4a6a3c0c2730defedf0eb0589723572c46bf58c365d7abc7  thumb_C.png
```
- Demo code hashes: evidence/demo_code.sha256

## ffprobe (evidence/ffprobe.txt)
1920x1080, 30 fps, H.264 + AAC 48 kHz mono. Duration **425.52 s (7:05.5)**. 25 scenes, 1,127 words.

## Checklist
| Item | Status | Notes |
|---|---|---|
| Hook (0-15s, no intro) | PASS | 0s: "MCP SERVER IN PYTHON / YOUR AI CAN'T SEE YOUR DATA. FIX IT." + real output strip. Voice: "Your AI can't see your data. Forty lines of Python fix that." (server.py is 39 lines). |
| Real terminal output by 15s | PASS | Real `search_notes` output line is on screen from frame 0; full real run (seed, tools list, add_note, search rows) at 9-20s (frame 15s). FastMCP ModuleNotFoundError (real) at 0:20. |
| First frame (0-1s) | PASS | Fully drawn at frame 0: topic (MCP SERVER IN PYTHON) + problem (AI can't see your data) + `mcp 2.3.0 / SDK 2.x` badge. No caption until 1s. |
| SDK version on screen | PASS | `mcp 2.3.0` badge in hook and the persistent top bar on every non-hook scene; terminal tab "(.venv, mcp 2.3.0)"; `Version: 2.3.0` at 1:16. Also in description. |
| Ligatures off | PASS | All code/terminal text drawn with DejaVu Sans Mono (no programming ligatures) via PIL `Layout.BASIC` (no OpenType shaping), so `->`, `!=`, `==` render as separate glyphs. |
| Distinct visual structure | PASS | New persistent "IDE split" layout: editor (real server.py/client.py with line numbers and highlighted lines) + live terminal + top pipeline strip (CLIENT, stdio/JSON-RPC, SERVER, SQLite) that lights the active part; plus raw JSON-RPC "wire" scenes, a 1.x vs 2.x table, card triplets. No whiteboard/robot/flow scenes from the JWT/system-design builds. |
| Diagrams finish before point lands | PASS | Arch boxes draw on cues at 15/45/60/85% of narration; cards at 8/35/62%. |
| Demo DB labelled | PASS | Tag "DEMO DB: local SQLite"; top bar "SQLite (demo)"; code comment `# DEMO DB`. |
| Cover/thumbnail | PASS | 3 options (below), one subject each, 3-4 big topic words, calm sd-turbo photo backgrounds, no vendor logos. |
| Title | PASS | "MCP Server Tutorial 2026: Build One in Python and Connect a Client (SDK 2.x)" (77 chars), starts with search keyword "mcp server tutorial" (autocomplete-verified in docs/ai_coding_series_2026-10-20.md). |
| Tags | PASS | 15 tags, 232 chars (upload_tags.txt). |
| Description | PASS | Chapters from 0:00 (22, all >= 10s), watch-next x2, subscribe link, Follow line, 5 hashtags, SDK 2.3.0 stated, no `<` or `>` (checked). |
| Pacing | PASS | ~159 wpm; scene change every 14-20 s; terminal lines reveal in the first ~40% of each scene; 0.3 s lead / 0.8 s tail per scene; no freeze >= 8 s, no black. |
| CTA | PASS | End card 6:48-7:05 "BUILD YOUR FIRST TOOL" + comment prompt; WATCH NEXT / SUBSCRIBE boxes for the end screen (17 s, end-screen elements fit). Spoken CTA to the AI-bugs video + subscribe. |
| Related / watch next | PASS | Watch next: 5 Bugs AI Coding Agents Ship (https://youtu.be/NS1a8GLcyao), JWT vs Session (https://youtu.be/j757KujtgXM). Suggested end screen: NS1a8GLcyao + Subscribe. Card suggestion at ~0:40 (What is MCP) -> NS1a8GLcyao. |
| Code accuracy | PASS | See "Code verification". |
| Audio | PASS* | Kokoro af_heart (kokoro-onnx v1.0, speed 0.98) via /workspace/.venv-ig/bin/python. Integrated **-14.5 LUFS**, true peak **-1.3 dBTP**, LRA 3.9 (evidence/loudness.txt). *0.5 LU under the -14 target; raising it would push TP past -1 dBTP. Voice only, no music. |
| Captions | PASS | captions.srt (word-aligned via faster-whisper, acronyms merged: MCP, SDK, JSON, RPC, SQL, URI, HTTP, AI, ID). Also burned-in captions on screen. transcript.txt + transcript_timestamped.txt. |
| Black / freeze / silence | PASS | blackdetect 0, freezedetect (8 s) 0, silencedetect (-45 dB, 2 s) only at 421.7 s = intended end-card hold (evidence/black_freeze_silence.txt). |
| Hash | see top |

## Frames (extracted from THIS mp4) -> frames_sheet.png
- 0s `frames/f_0.png`: hook card fully drawn (topic + problem + mcp 2.3.0 + real output strip).
- 1s `frames/f_1.png`: same card, captions start.
- 6s `frames/f_6.png`: same hook card, caption "Python fix that. A real MCP server, on the".
- 15s `frames/f_15.png`: IDE split: server.py search_notes highlighted, terminal shows real `python client.py` output with rows "Redis eviction", "Redis TTL". Tag "REAL OUTPUT, mcp 2.3.0".
- midpoint 212.76s `frames/f_212.76.png`: resource scene `@mcp.resource("notes://count")`, terminal `notes://count -> 4`.
- end 425.3s `frames/f_425.3.png`: end card "BUILD YOUR FIRST TOOL" + WATCH NEXT / SUBSCRIBE boxes.

## Demo (real, run on the box 2026-10-20 ~18:19 PKT)
- demo/server.py (39 lines): `MCPServer("notes")`, tools `search_notes(query, limit=5)` and `add_note(title, body)`, resource `notes://count`, `mcp.run()` (stdio).
- demo/client.py: `StdioServerParameters` + `stdio_client` + `ClientSession`, `initialize`, `list_tools`, `call_tool`, `read_resource`.
- demo/client_errors.py: missing-argument call -> `is_error: True`; no-match search -> `{'result': []}`.
- demo/seed.py seeds 3 notes. Venv demo/.venv, `pip install mcp==2.3.0`, Python 3.13.5.
- Evidence: evidence/terminal_run.txt (version, real FastMCP ModuleNotFoundError, full client run), evidence/client_errors_run.txt, evidence/raw_jsonrpc.txt (raw initialize + tools/call replies).
- On-screen terminal text is the real output; long JSON lines are wrapped/trimmed with "..." to fit (add_note's pretty-printed JSON shown on one line in the 0:09 scene; full multi-line form at 2:40).

## Code verification (vs current docs, https://py.sdk.modelcontextprotocol.io/v2/migration/, fetched today)
- `from mcp.server.mcpserver import MCPServer`: matches "FastMCP renamed to MCPServer"; `mcp.server.fastmcp` raises ModuleNotFoundError (also reproduced on the box).
- `@mcp.tool()`, `@mcp.resource()` unchanged in 2.x ("What is unchanged on MCPServer").
- snake_case fields (`input_schema`, `structured_content`, `is_error`): matches "Fields renamed from camelCase to snake_case". Wire JSON stays camelCase (shown in the raw JSON-RPC scenes: `isError`, `structuredContent`).
- `McpError` -> `MCPError`; transport params (`host`, `port`) moved from constructor to `run()`: both in guide.
- "Sync def handlers run on a worker thread" in 2.x: in guide. Fresh SQLite connection per call (sqlite3 default check_same_thread=True).
- Resource URIs plain `str` in 2.x, so `read_resource("notes://count")` with a string is correct.
- Negotiated protocolVersion in the real reply: 2025-11-25 (we offered it; the SDK's LATEST_HANDSHAKE_VERSION).
- Uses `ClientSession` + `stdio_client` (still valid in 2.x); did NOT use the new `Client` class (defaults to mode='auto'), to keep the tested path.

## Thumbnails
- **thumb_A.png (RECOMMENDED)**: realistic plug on a dark slate desk (one subject), "BUILD AN / MCP / SERVER" (4 words).
- thumb_B.png: one terminal window on a calm purple backdrop showing the real tools list, "MCP / SERVER IN / PYTHON" (4 words).
- thumb_C.png: one code card `from mcp.server.mcpserver import MCPServer  # was FastMCP` on calm concrete, "MCP / SDK 2.x / CHANGED" (4 words). Good A/B test if A's CTR is under 3% at 300 impressions.
- thumb_preview.png shows all 3 at full and mobile size.

## Upload metadata
- upload_title.txt, upload_description.txt, upload_tags.txt, captions.srt.
- Not made for kids. Altered content: No. Suggested playlist: a new "AI Coding 2026" playlist (or "System Design & Backend, Explained" if no new playlist).

## Risks
1. Staleness: SDK 2.x is moving (2.3.0 today). The rename and snake_case changes are stable, but minor APIs may shift. Version is pinned on screen and in the description.
2. "Not every client supports resources" and "config differs per app" are stated, not demonstrated; no third-party AI app is shown connecting (no app/API key on the box). The client shown is the SDK's own Python client.
3. "Forty lines" = server.py is 39 lines including comments/blank lines.
4. Loudness -14.5 LUFS (0.5 LU under target) to keep TP under -1 dBTP.
5. Caption timing comes from faster-whisper alignment. Spot-checked, not reviewed line by line.
6. Thumbnail backgrounds are sd-turbo generated (realistic but synthetic).
7. A stderr log line from the server ("Tool 'search_notes' rejected arguments") appears in the raw error run. It's not shown on screen, but it's in evidence.
