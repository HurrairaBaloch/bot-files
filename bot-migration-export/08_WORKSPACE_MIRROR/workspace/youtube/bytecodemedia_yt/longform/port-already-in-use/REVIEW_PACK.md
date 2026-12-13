# REVIEW PACK: Port Already in Use long video (planned Nov 6 2026). NOT uploaded.

- **mp4:** /workspace/youtube/bytecodemedia_yt/longform/port-already-in-use/video.mp4
- **sha256:** `031a0c0519668c00c666e06017202be2b56e66d68993fc5f94ecdec97e6cb5d2`
- **Duration:** 335.00 s = **5:35.0**, 1920x1080, 60 fps
- **Planned slot:** Fri Nov 6 2026, 18:00 PKT
- **Thumbnail:** thumb.png (1280x720, vs layout: old server node PID 4812 vs you / npm run dev / EADDRINUSE, title "PORT 3000 ALREADY IN USE?"), plus thumb_preview_168x94.png
- **Contact sheet:** contact_sheet.png. Single frames are in frames/. They include the hook at 0, 3, 6.7 (Wrong.) and 8 s, the why title card at 50.8 / 51.5 / 53.5, then every 15 s, multi-chip overlap frames, plus last.png (end card).
- **Source:** Remotion composition `PortInUse` at /workspace/research/smooth_ref/pilot/app/src/port/PortInUse.tsx. Only one import line and one Composition were added to Root.tsx. MG.tsx was not edited; it was copied to MG_toolkit_ref.tsx.

## ffprobe
```
codec_name=h264
width=1920
height=1080
r_frame_rate=60/1
duration=335.000000
bit_rate=1237734
codec_name=aac
sample_rate=48000
channels=1
r_frame_rate=0/0
duration=335.018000
bit_rate=165213
duration=335.018000
size=59275989
bit_rate=1415469
```

## ebur128 (final mp4)
```
[Parsed_ebur128_0 @ 0x7f7bb0002f00] Summary:

  Integrated loudness:
    I:         -14.8 LUFS
    Threshold: -25.0 LUFS

  Loudness range:
    LRA:         2.7 LU
    Threshold: -35.0 LUFS
    LRA low:   -16.5 LUFS
    LRA high:  -13.8 LUFS

  True peak:
    Peak:       -1.4 dBFS
[out#0/null @ 0x557f3cc55880] video:8637KiB audio:31408KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: unknown
frame=20100 fps=1118 q=-0.0 Lsize=N/A time=00:05:35.00 bitrate=N/A speed=18.6x
```
Voice only, two-pass loudnorm to -14 / TP -1.5 (ln1.json) written to public/port/vo.wav. Remotion embeds that voice, then the final mux copies the video and re-encodes AAC as mono 192k. The final AAC reads -14.8 LUFS, TP -1.4 dBFS.

## blackdetect (d=0.5, pix_th=0.05) + freezedetect (n=-60dB, d=3)
No events.

## Hold scan (content area, caption excluded)
```
hold_scan: /workspace/youtube/bytecodemedia_yt/longform/port-already-in-use/video.mp4
method: ffmpeg crop=1920:900:0:150 (y150-1050, caption excluded), scale 240x112 gray, 60fps; frame counts as changed when >0.3% of pixels differ by >12/255 from the span's first frame
frames 20100, duration 335.00s
static spans > 2.0s:
  5:07.60 - 5:10.18  2.58s
count >2s: 1; count >3s: 0
MAX content hold: 2.58s at 5:07.60
```
Every span is 3 s or less; the longest is 2.58 s at 5:07.60 (outro start, before the three takeaway cards pop). A first render had a 3.43 s empty hold at 0:50.55, when the why scene opened on a blank background until "An old copy..." A title card, "So who is behind the door?", now fades in at 50.75 s and fades out as the first why card appears. Frames: frames/f_0050.8.png, f_0051.5.png, f_0052.5.png, f_0053.5.png, f_0054.2.png.

## Overlap check (multi-chip frames)
No overlaps. Chip boxes were measured with Inter ExtraBold 800 and checked on extracted frames:
- Hook 8.0s: terminal plus WRONG FIX card; the real-fix card and "something still owns :3000" chip come in without covering each other (f_0008.0.png).
- Port ~23.6s: "IP address = the building" fades out as "port = the door number" arrives; gap 318px when both would show (f_0023.6.png).
- Find 91.6s: three y=620 chips ("lsof = list open files", "a socket counts as a file", "PID = process id: 4812"), gaps about 150px (f_0091.6.png).
- Windows 135.6s: "last column = PID 4812" and "tasklist names it: node.exe", gap 70px (f_0135.6.png).
- Kill 165.2s: "/PID 4812 -> which process" and "/F -> force it", gap 128px (f_0165.2.png).
- TIME_WAIT 186.4s: two bottom chips, gap 245px (f_0186.4.png).
- PORT env 238.5s: Next.js / Vite / default trio on one row, gaps 51px and 101px (f_0238.5.png).

## Scene cuts
ffmpeg scene>0.12 found no hard cuts. All 12 scenes use crossfade/opacity transitions. Scene starts (s):
- hook: 0.30
- agenda: 11.07
- port: 21.43
- why: 50.75
- find: 78.14
- win: 113.24
- kill: 138.50
- timewait: 173.31
- env: 217.08
- docker: 244.86
- recap: 284.80
- outro: 307.79
- end card: 314.50 (20.5 s, with a spoken subscribe)

## Voice
Kokoro af_heart, per-sentence synthesis, aligned with faster-whisper at word level. 869 words in 5:35 (about 166 wpm when the 20.5 s end card is excluded). voice.log reports 226 words marked as proportional-align fallback on short sentence clips; the composition reads the finished timeline.json (no scene was left without timestamps). A spoken like/subscribe ask comes at about 3:37 (65% of the runtime), at the end of the TIME_WAIT scene. Hook: "Wrong." at about 0:06.7, with the restart-laptop card labelled WRONG FIX (no struck icon card and no red x on an icon).

## Transcript (timestamped)
[0:00] You run npm run dev, and boom. Address already in use, port 3000. Restart the laptop? Wrong. Something still owns that port, and one command tells you who.

[0:11] In the next six minutes: One: what a port really is. Two: how to find the process holding it on Mac, Linux and Windows. Three: how to free it safely, Docker included.

[0:21] Think of a port as a door number on one building. The IP address is the building, and the port is the door. Your dev server asks the operating system to listen on door 3000. Here is the rule behind this whole error: only one listening socket can own a port on the same address. When a second process asks for door 3000, the system says no, and Node reports EADDRINUSE, address in use. The Node docs call it one of the most common errors raised when listening.

[0:50] So who is behind the door? Usually, it is you. An old copy of the same server is still running in another terminal tab. Or you closed the terminal, but a background watcher kept running. People call it a zombie, but it is really an orphan that is still alive. Or a Docker container is publishing port 3000. Or another app simply got there first. A restart kills all of these, but it also kills your whole session. Let's find the exact process instead.

[1:18] On Mac or Linux, run lsof -i :3000. lsof lists open files, and on Unix a network socket counts as a file. The output shows the command, here node, and its PID, the process id. Add -sTCP:LISTEN to see only the listener. On Linux you can also run ss -ltnp. -l for listening sockets, -t for TCP, -n for numeric ports, and -p to show the process. If the process belongs to another user, add sudo, or the process column stays empty.

[1:53] On Windows, run netstat -ano, and pipe it into findstr :3000. -a shows all connections and listening ports, -n keeps the numbers numeric, and -o adds the owning process id in the last column. Look for the line that says LISTENING. Then run tasklist with a filter on that PID, and Windows tells you the program name. Here, it is node.exe.

[2:18] Now free the door, politely first. On Mac and Linux, run kill and the PID. By default, that sends SIGTERM, which asks the process to shut down, so it can close files and finish requests. Give it a second, then check again. Only if it ignores you, use kill -9. That sends SIGKILL, which cannot be caught, so the process gets no chance to clean up. On Windows, taskkill /PID with the number ends it, and /F forces it. Before you kill anything, read the command name. If it is a database or a system service, stop it the proper way instead.

[2:53] Sometimes you stop the server, start it again, and the error still flashes for a moment. That can be TIME_WAIT. After a TCP connection closes, the side that closed first keeps a small record of it for a while, so late packets cannot land in a new connection. Servers set a socket option called SO_REUSEADDR, so they can bind again while old connections sit in TIME_WAIT. Node already does this on Mac and Linux, through libuv. But here is what it does not do. The Linux socket manual says a socket may bind, except when there is an active listening socket bound to the address. So SO_REUSEADDR never steals a port from a server that is still running. If this saved you a reboot, hit like and subscribe.

[3:37] Or skip the fight, and use another door. Many tools read a PORT environment variable. On Mac or Linux, run PORT=3001 npm run dev. In PowerShell, set $env:PORT first. In your own Node code, read process.env.PORT, and fall back to 3000. Next.js reads PORT too. Vite ignores PORT. It uses its own --port flag, and by default it simply tries the next free port.

[4:04] Docker adds one more twist. When you run docker run -p 3000:3000, the first number is the port on your machine, and the second is the port inside the container. The host side is the one that clashes. If something already holds 3000, Docker refuses to start the container, with port is already allocated, or address already in use. And if a container holds the port, lsof may only show Docker itself, not your app. Run docker ps, read the PORTS column, and stop that container. Or map a different host port, like 3001:3000. The app inside still listens on 3000.

[4:44] Quick recap. One port, one listener per address. Find it with lsof or ss on Mac and Linux, or netstat and tasklist on Windows. Free it with kill, then kill -9 only if it ignores you, or taskkill on Windows. Docker? Check docker ps and the host side of -p. Or just pick another port with PORT. You never need to restart the laptop.

[5:07] So next time you see address already in use, don't reboot. Find the PID, end it politely, and get back to coding. If you want the next deep dive, subscribe, so you never miss one.

## Sources (all fetched and read during the original build)
Node.js net docs (server.listen, EADDRINUSE): https://nodejs.org/api/net.html
lsof(8) man page: https://man7.org/linux/man-pages/man8/lsof.8.html
ss(8) man page: https://man7.org/linux/man-pages/man8/ss.8.html
kill(1) man page: https://man7.org/linux/man-pages/man1/kill.1.html
socket(7) man page, SO_REUSEADDR: https://man7.org/linux/man-pages/man7/socket.7.html
tcp(7) man page, TIME_WAIT: https://man7.org/linux/man-pages/man7/tcp.7.html
libuv uv__tcp_bind sets SO_REUSEADDR on Unix: https://github.com/libuv/libuv/blob/v1.x/src/unix/tcp.c
Microsoft netstat: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat
Microsoft tasklist: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/tasklist
Microsoft taskkill: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/taskkill
Docker port publishing: https://docs.docker.com/engine/network/port-publishing/
Next.js CLI (env: PORT): https://nextjs.org/docs/app/api-reference/cli/next
Vite server.port and strictPort: https://vite.dev/config/server-options

Node docs quote on screen: "One of the most common errors raised when listening is EADDRINUSE."
Linux socket(7) quote on screen: a socket may bind, except when there is an active listening socket bound to the address.
libuv uv__tcp_bind sets SO_REUSEADDR on Unix (shown as libuv · src/unix/tcp.c · uv__tcp_bind()).
Example PID 4812 and the shop-api app are a running example, not a captured process dump.

## Metadata
- **Title:** Port 3000 Already in Use? Fix EADDRINUSE in One Command
- **Playlist:** Linux & DevOps Basics (same playlist as jYN2qNkGYO0 / Short #68)
- **Settings:** Not made for kids. Altered content: No. Category Education, English, captions.srt.
- **End screen:** End screen (from 5:14 to end, 20.5s): Video element 1 = jYN2qNkGYO0 (Linux Folders Finally Make Sense) over top WATCH NEXT box; Video element 2 = TFPWzC7DbWU (UUID vs Auto-Increment) over lower box; Subscribe element over/near the left SUBSCRIBE button.
- **Later Related-video change (terminal/Linux/DevOps Shorts):** #68 QHKDDpo0HBw (Port, live Nov 6 15:00), #52 LiK1_YWZ4Fc (Linux file system), #51 0eNm_CZ2od0 (CI/CD), #46 t7I9EbzEmlM (.env in Node.js), #47 NlDQ3zAqyzw (Git vs GitHub), #44 bG45lhLqm9g (nginx). Log old values; #51/#52 currently point at jYN2/long Linux, so switching them is a judgement call for tech expert.
- **Tags (15):** port already in use, eaddrinuse, address already in use, port 3000 already in use, lsof -i, ss -ltnp, netstat -ano, taskkill, kill process on port, kill -9, time_wait, so_reuseaddr, docker port already allocated, node.js, linux commands
- **Pinned comment:** What was holding your port the last time: an old dev server, a Docker container, or something you never expected? And which terminal error should I break down next?

### Description
```
You run npm run dev and Node stops with "Error: listen EADDRINUSE: address already in use :::3000". Restarting the laptop works, but it is the slowest fix there is. Something is still listening on port 3000, and one command tells you what.

In this video, ByteCode Media follows one dev server from the error to the fix. We cover what a port is (one door number on one IP address, one listener per port and address), why the port is busy (an old server, an orphaned background watcher, a Docker container, another app), how to find the process with lsof -i :3000 and ss -ltnp on Mac and Linux, or netstat -ano with findstr and tasklist on Windows, how to stop it safely with kill, kill -9 only if needed, and taskkill /PID /F, what TIME_WAIT and SO_REUSEADDR really do, how to pick another port with the PORT environment variable, and how Docker -p host:container conflicts work.

CHAPTERS
0:00 Error: listen EADDRINUSE on port 3000
0:21 What a port is: one door, one listener
0:50 Why the port is busy
1:18 Find the process on Mac and Linux: lsof, ss
1:53 Find it on Windows: netstat and tasklist
2:18 Kill it safely: kill, kill -9, taskkill
2:53 TIME_WAIT and SO_REUSEADDR
3:37 Use another port: the PORT env var
4:04 Docker -p port conflicts
4:44 Recap: the port fix cheat sheet

WHO THIS IS FOR
Developers and students who run local dev servers with Node.js, Docker or any web framework. A terminal is all you need.

Sources:
Node.js net docs (server.listen, EADDRINUSE): https://nodejs.org/api/net.html
lsof(8) man page: https://man7.org/linux/man-pages/man8/lsof.8.html
ss(8) man page: https://man7.org/linux/man-pages/man8/ss.8.html
kill(1) man page: https://man7.org/linux/man-pages/man1/kill.1.html
socket(7) man page, SO_REUSEADDR: https://man7.org/linux/man-pages/man7/socket.7.html
tcp(7) man page, TIME_WAIT: https://man7.org/linux/man-pages/man7/tcp.7.html
libuv uv__tcp_bind sets SO_REUSEADDR on Unix: https://github.com/libuv/libuv/blob/v1.x/src/unix/tcp.c
Microsoft netstat: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat
Microsoft tasklist: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/tasklist
Microsoft taskkill: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/taskkill
Docker port publishing: https://docs.docker.com/engine/network/port-publishing/
Next.js CLI (env: PORT): https://nextjs.org/docs/app/api-reference/cli/next
Vite server.port and strictPort: https://vite.dev/config/server-options

Watch next, Linux folders finally make sense: https://youtu.be/jYN2qNkGYO0
UUID vs Auto-Increment, the database ID choice that leaks your data: https://youtu.be/TFPWzC7DbWU

Subscribe for more: https://www.youtube.com/@bytecodemedia?sub_confirmation=1

#coding #programming #developer #softwareengineer #tech
```

## Rule-compliance checklist
- 60fps, Inter + JetBrains Mono, soft cards, static camera (there is a small 1.4% beat pulse on clause starts)
- Dark slate + amber / cyan look, which differs from UUID (mint/emerald), Linux (dark green) and CPU/GPU (black/orange/cyan)
- The hook is a real EADDRINUSE terminal (error visible by 0:03) plus a WRONG FIX vs the one-command fix. There is no struck icon card with a red x.
- One top caption with word reveal; no bottom subtitles
- Code / terminal cards stay in the 4 to 8 line range
- Chapter pill plus progress bar
- Recap table last, before the outro
- Animated logo + SUBSCRIBE end card of at least 20 s
- Everything inside the safe area
- The description has no angle brackets, keeps the subscribe link, and has no Instagram/Facebook line
- Hashtags: #coding #programming #developer #softwareengineer #tech

## Known limits
- Loudness is -14.8 LUFS, 0.8 LU under target, because the voice stays under TP -1.5.
- The audio is mono AAC.
- Some sentence clips used proportional word-align fallback (226 marks in voice.log). Cue times still come from timeline.json.
- Longest remaining hold is 2.58 s at 5:07.6, under the 3.0 s cap.

Please review and write APPROVE.json with sha256 031a0c0519668c00c666e06017202be2b56e66d68993fc5f94ecdec97e6cb5d2 (or REVISE with notes).
