# REVIEW PACK: Linux file system long video (Nov 3 2026). NOT uploaded.

- **mp4:** /workspace/youtube/bytecodemedia_yt/longform/linux-file-system/video.mp4
- **sha256:** `52c23f296aa25965313a09d576d06faf18a63ebfa35e911de73bc50bc6df613d`
- **Duration:** 323.75 s = **5:23.8**
- **Thumbnail:** thumb.png (1280x720), plus thumb_preview_168x94.png
- **Contact sheet:** contact_sheet.png (frames at 0, 8, 20 s, then every 15 s to 5:15, and 5:22). Single frames are in frames/.
- **Source:** Remotion composition `LinuxFS` at /workspace/research/smooth_ref/pilot/app/src/linuxfs/LinuxFS.tsx. Only one line was added to Root.tsx, so existing compositions are untouched.

## ffprobe
```
stream|codec_name=h264|width=1920|height=1080|r_frame_rate=60/1
stream|codec_name=aac|sample_rate=48000|channels=2|r_frame_rate=0/0
format|duration=323.754000|size=22524100|bit_rate=556573
```
## ebur128 (final mp4)
```
[Parsed_ebur128_0 @ 0x7f1fd4002f00] Summary:

  Integrated loudness:
    I:         -14.0 LUFS
    Threshold: -24.3 LUFS

  Loudness range:
    LRA:         3.4 LU
    Threshold: -34.4 LUFS
    LRA low:   -16.3 LUFS
    LRA high:  -12.9 LUFS

  True peak:
    Peak:       -3.2 dBFS
[out#0/null @ 0x5585d00aad80] video:0KiB audio:60704KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: unknown
size=N/A time=00:05:23.75 bitrate=N/A speed= 216x
```
- Loudness was normalised with a two-pass linear loudnorm to I=-14 and TP=-1.5.
## blackdetect (d=0.5, pix_th=0.05) + freezedetect (n=-60dB, d=3)
- **Result:** no events (detect.txt is empty).
- An earlier render had two near-freezes, at 2:26 and 3:58, each about 3.6 s. These were fixed by revealing long paths one segment at a time in the caption and by speech-paced typing. The other change in this render: stop banners and a "web-01 DOWN" hook card now fill the empty openings of scenes.

## Voice
- Kokoro-82M af_heart via kokoro-onnx, speed 1.0, with faster-whisper small.en word alignment.
- **Pace:** 771 on-screen words in 307 s of speech = **151 wpm** (about 175 wpm counting spoken expansions such as "slash", which keeps it near the 155 wpm target).

## Transcript (timestamped)
```
[0:00] Your web app is down on a fresh Ubuntu server.
[0:03] So where is its folder?
[0:04] One folder per app, right?
[0:06] Wrong.
[0:07] Linux sorts files by what they are, not by which app owns them.
[0:11] We'll fix this app in three stops.
[0:13] One: where programs live.
[0:15] Two: where config and changing data live.
[0:18] Three: where you and the kernel live.
[0:20] Everything starts at one folder, called root, written as a single slash.
[0:25] There is no C drive and no D drive.
[0:28] Every disk, every file and every device hangs somewhere under this one tree.
[0:33] The layout follows a standard called the Filesystem Hierarchy Standard, published by the Linux Foundation.
[0:39] Let's walk it the way you'd fix a real server.
[0:42] Stop one: programs.
[0:44] Our site is served by nginx.
[0:46] So where does the nginx program actually live?
[0:49] Ask the shell.
[0:50] Type which nginx, and it prints /usr/sbin/nginx.
[0:55] On Ubuntu, /usr/bin holds the everyday commands everyone runs, like ls and cat.
[1:02] /usr/sbin holds system admin programs, like nginx.
[1:07] And /usr itself holds shared, read only program files, not your personal stuff.
[1:13] So what is /bin?
[1:14] On Ubuntu and most modern distros, /bin is not a real folder anymore.
[1:19] It is a symlink, a shortcut that points to /usr/bin.
[1:24] This change is called the usr merge.
[1:27] Old scripts that call /bin/bash still work, because the shortcut sends them to the same file.
[1:33] Stop two: configuration.
[1:33] Settings for the whole machine live in /etc, as plain text files you can read and edit.
[1:40] Let's look inside.
[1:42] Type ls /etc/nginx.
[1:43] There is nginx.conf, the main config file, and sites-available, where your site's settings sit.
[1:51] Your app's port, its domain and its web root are all text in here.
[1:55] Edit a file here, reload the service, and the change takes effect.
[1:59] Here is the rule in action.
[2:00] The nginx program drops into /usr/sbin.
[2:05] Its config file drops into /etc.
[2:08] And its error log drops somewhere else entirely.
[2:11] One app, split up by type, not kept in one box.
[2:15] That somewhere else is /var, short for variable data: things that grow and change while the system runs, like logs and caches.
[2:23] On Ubuntu, nginx writes its errors to /var/log/nginx/error.log by default.
[2:31] Let's read the last lines.
[2:33] Type tail /var/log/nginx/error.log.
[2:37] And there's our bug.
[2:39] Binding to port 80 failed, because the address is already in use.
[2:43] Something else grabbed the port first.
[2:46] Run sudo ss -ltnp to see which program is holding port 80.
[2:50] Logs only grow.
[2:52] Every request to a busy site can add a new line, again and again, all day long.
[2:57] That's why a full disk on a server so often turns out to be a full /var/log.
[3:02] Many services also log to the systemd journal, which you read with journalctl.
[3:07] Same idea, different tool.
[3:09] Next door is /tmp, for temporary files.
[3:12] Don't keep anything there, because it can be wiped on reboot.
[3:15] Stop three: where you live.
[3:17] Your own files go in /home, in a folder with your username.
[3:21] Your projects, your shell settings and your SSH keys sit there.
[3:25] The admin account, root, is the exception.
[3:28] Its home is /root, not a folder inside /home.
[3:31] Type cd with nothing after it, and the shell takes you straight home.
[3:36] Now the strange one.
[3:38] /proc looks like a folder, but nothing in it is stored on disk.
[3:42] It is a virtual file system that the kernel creates on the fly.
[3:46] Every running process gets a folder named after its process ID.
[3:50] We freed port 80 and restarted nginx, and its main process is 2387.
[3:57] Type cat /proc/2387/status, and the kernel answers live: its name, its state, its parent and how much memory it uses.
[4:08] /dev is provided by the kernel too.
[4:11] It holds device files, not ordinary files on disk.
[4:15] Your first disk may show up as /dev/sda, and /dev/null swallows anything you write to it.
[4:22] Reading these talks straight to the kernel and its drivers.
[4:25] Like /proc, nothing in here is your data.
[4:28] It's a doorway to the hardware.
[4:30] Quick recap.
[4:32] /usr/bin and /usr/sbin hold programs, like nginx.
[4:36] /bin is a shortcut to /usr/bin on Ubuntu.
[4:41] /etc holds config, like nginx.conf.
[4:45] /var holds changing data, like the error log.
[4:48] /home holds your files.
[4:50] And /proc and /dev are live views from the kernel.
[4:53] Three stops, one rule: sort by type.
[4:56] So next time a server breaks, don't hunt for the app's folder.
[5:00] Ask what kind of file you need, and you'll know where it lives.
[5:03] If this made Linux click, hit like and subscribe for more.
[5:07] Want to see how a whole backend fits together, or what happens inside ChatGPT?
[5:12] Those videos are on screen now.
```
- An SRT file is in captions.srt.

## Sources (each returned HTTP 200 on Nov 2)
- https://refspecs.linuxfoundation.org/FHS_3.0/fhs/index.html
- https://man7.org/linux/man-pages/man7/hier.7.html
- https://man7.org/linux/man-pages/man5/proc.5.html
- https://docs.kernel.org/filesystems/proc.html
- https://www.freedesktop.org/wiki/Software/systemd/TheCaseForTheUsrMerge/

## Metadata
- **Title (79 chars):** Linux Folders Finally Make Sense: What /etc, /bin, /home and /var Actually Hold
- **Tags (14):** linux file system, linux folders explained, linux directory structure, linux for beginners, what is /etc in linux, /usr/bin vs /bin, /var/log, /proc filesystem, linux filesystem hierarchy standard, ubuntu server, nginx error log, linux tutorial, devops basics, bytecode media
- **Playlist suggestion:** a new "Linux & DevOps Basics" playlist; fallback is Coding Interview Prep.
- **Planned slot:** Tue Nov 3, 16:00 PKT (UTC+5), with the Studio picker set to GMT+0500.
- **Upload settings:** not made for kids; altered content No; Education category.
- **End screen:** End screen (from 5:03 to end, 20.5s): Video element 1 = 52Esovl-QW4 (How ChatGPT Actually Works) over top WATCH NEXT box; Video element 2 = _VLi0aG-BO4 (Backend map) over lower box; Subscribe element over/near the left SUBSCRIBE button.
- **Pinned comment:** pinned_comment.txt (chapters, then the question "Which Linux folder confused you the most before today: /etc, /var, /usr or /proc? And what should I break down next?")
- **Description (description.txt):**
```
Your web app is down on a fresh Ubuntu server, and you go looking for its folder. There isn't one. Linux doesn't give each app its own folder. It sorts files by what they are: programs, config, changing data and your own files.

In this video, ByteCode Media walks the Linux file system in plain English by fixing one broken nginx server, step by step. We find the program with which nginx, read its config with ls /etc/nginx, find the real bug in /var/log/nginx/error.log, and ask the kernel about the running process with cat /proc/PID/status.

You'll learn what /usr/bin, /usr/sbin and /bin hold (and why /bin is only a shortcut to /usr/bin on Ubuntu and most modern distros), why /etc is all plain text, why /var/log is so often what fills a server's disk, what /tmp, /home and /root are for, and why /proc and /dev aren't real files on disk at all.

CHAPTERS
0:00 Where is the app's folder? (wrong guess)
0:20 Everything starts at /
0:42 Stop 1: where programs live (which nginx)
1:13 Why /bin is a shortcut on Ubuntu (usr merge)
1:33 Stop 2: config lives in /etc
1:59 One app, split up by type
2:15 /var/log and the real bug
2:50 Why /var/log fills disks, journalctl, /tmp
3:15 Stop 3: /home and /root
3:36 /proc: a virtual folder from the kernel
4:08 /dev: device files
4:30 Recap table

WHO THIS IS FOR
Students, junior developers and anyone who has just SSHed into a Linux server and felt lost. No Linux background needed.

Sources:
Filesystem Hierarchy Standard 3.0 (Linux Foundation): https://refspecs.linuxfoundation.org/FHS_3.0/fhs/index.html
hier(7), Linux man-pages: https://man7.org/linux/man-pages/man7/hier.7.html
proc(5), Linux man-pages: https://man7.org/linux/man-pages/man5/proc.5.html
The /proc filesystem, Linux kernel docs: https://docs.kernel.org/filesystems/proc.html
The Case for the /usr Merge (freedesktop.org): https://www.freedesktop.org/wiki/Software/systemd/TheCaseForTheUsrMerge/

Watch next, the whole backend in one map: https://youtu.be/_VLi0aG-BO4
How ChatGPT actually works: https://youtu.be/52Esovl-QW4

Subscribe for more: https://www.youtube.com/@bytecodemedia?sub_confirmation=1

Follow ByteCode Media: Instagram https://www.instagram.com/bytecodemedia/ | Facebook https://www.facebook.com/profile.php?id=61594163806336

#coding #programming #developer #softwareengineer #tech
```

## Rule-compliance checklist (each item checked on the final render, contact sheet and source)
| Rule | Status | Evidence |
|---|---|---|
| Length 5:00–6:00 | PASS | ffprobe 323.75 s |
| 1920x1080, 60 fps | PASS | ffprobe |
| -14 LUFS integrated | PASS | ebur128 I -14.0, TP -3.2 dBFS |
| No black or freeze over 3 s | PASS | detect.txt empty |
| One running scenario (down web app on a fresh Ubuntu server) | PASS | web-01 and nginx throughout; the bug is found at 2:45 (port 80 in use), then nginx is restarted (pid 2387) |
| Wrong idea struck out by 0:08 | PASS | "Wrong." at 0:06.5, with the amber strike and WRONG stamp at the 0:08 frame |
| 3-item agenda on screen by 0:20 | PASS | Item 3 appears at about 0:18.7; all 3 cards show in the 0:20 frame |
| One top caption, 4–7 words, synced reveal, accent key terms, no bottom subtitles | PASS | Chunks of at most 7 words, revealed per word from whisper timestamps; paths in green, warning words in amber; no other caption layer |
| Static camera | PASS | No pan or zoom; the grid is fixed |
| 2–4 layout patterns, arrow flow at most once | PASS | 4 patterns: card grid (hook, agenda, outro), tree map (root, drop, count, home), terminal + context panel (which, symlink, etc, var, proc, dev), recap table. No arrow-flow layout; the only arrow is the single symlink arrow |
| Concept-literal motions only | PASS | Tree grows from `/`; nginx, nginx.conf and error.log drop into usr/sbin, etc/nginx and var/log/nginx; typing terminal; glowing /var/log line counter; symlink arrow from /bin to /usr/bin. Also concept-literal: /tmp files wiped, "junk" swallowed by /dev/null, and a "not on disk" badge |
| Code/terminal cards 4–8 lines at 48 px or more | PASS | Mono 48 px; cards have 5/5/7/7/7/6 lines |
| Look: #0F1410 with a faint grid, #22C55E, #F59E0B, off-white | PASS | theme constants in LinuxFS.tsx; contact sheet |
| Differs from recent videos | PASS | ChatGPT used violet/magenta/lime and CPU/GPU used orange/cyan on black |
| Holds of 3 s or less | PASS | freezedetect at 3 s finds nothing |
| Recap table near the end, no chapter pill | PASS | 4:30–4:56, columns folder / what it holds / in our fix |
| Spoken like/subscribe ask, end card about 20 s | PASS | "hit like and subscribe" at about 5:03; end card runs 5:03.3–5:23.8 (20.5 s) with the right side left free for 2 video elements |
| End screens include 52Esovl-QW4 | PASS (plan) | end_screen.txt: 52Esovl-QW4, _VLi0aG-BO4, subscribe |
| Fix: usr-merge wording | PASS | "On Ubuntu and most modern distros, /bin is not a real folder anymore"; recap says "on Ubuntu"; never "all Linux" |
| Fix: /proc and /dev are virtual / kernel-provided | PASS | "nothing in it is stored on disk... a virtual file system that the kernel creates"; "/dev is provided by the kernel too... not ordinary files on disk" |
| Fix: logs | PASS | "/var/log/nginx/error.log by default" on Ubuntu; journalctl gets one sentence |
| Fix: real commands | PASS | `which nginx` gives /usr/sbin/nginx; `ls /etc/nginx` shows the stock Ubuntu file list; `tail /var/log/nginx/error.log` shows the real nginx bind() emerg format; `cat /proc/2387/status` shows Name/State/Pid/PPid/.../VmRSS (trimmed with "..."); plus `ls -l /bin`, `readlink -f /bin/bash`, `ls -l /dev/sda /dev/null` |
| Description has no `<` or `>`, plus subscribe/IG/FB links, sources and hashtags | PASS | checked by assert when the file was written |
| 12–15 tags; title 100 chars or fewer | PASS | 14 tags; title is 79 chars |
| Thumbnail 1280x720, same look, no tech logos | PASS | thumb.png |
| Not uploaded or scheduled | PASS | no YouTube or Studio action taken |

## Known limits
- `cat /proc/2387/status` output is trimmed on screen: the real file has about 55 lines, and the "..." marks the gap.
- The 48,210 access-log counter is illustrative; the narration makes no numeric claim.
- The ls/tail outputs are illustrative but realistic (the log date matches the scenario day).

---
## Revision 2 (2026-11-02, after tech expert REVISE 78/100 on 52c23f29…613d)
Theme, font, motions, metadata and end-screen plan are unchanged. Nothing uploaded.
1. **ss output (2:46–2:50):** the error lines clear at "Run". The terminal then shows `sudo ss -ltnp`, the header, `LISTEN 0 511 0.0.0.0:80` and `users:(("apache2",pid=1893,fd=4))`, both highlighted in amber, then `sudo systemctl stop apache2`. A chip changes from "port 80: taken by ?" to "culprit: apache2". Frame: frames/rev2/t_168.5.png
2. **Content holds:** events are now cued to the spoken words:
   - STOP banner chips (Which, Var, Proc)
   - FHS card staged by "published" / "Foundation"
   - root label
   - sbin/bin chips and amber line highlights in the Which scene
   - port/domain/root mini-card (listen 80; server_name; root /var/www/html;) before "Edit"
   - error.log line highlights on "Binding" / "already"
   - /proc status line highlights on name/state/parent/memory
   - staged "/usr = …" and "cd →" text
   - outro "server breaks?" line
   - a small glow pulse on the active card, tree node or recap row on each key term or sentence start

   Hold gate (content area only, crop y150–1050): hold_scan.py was run on video.mp4 and saved to hold_scan.txt. **Max content hold 2.95s at 4:12.50; 0 spans over 3s; 14 spans of 2–3s.**
3. **Caption:** words stay hidden until spoken (opacity 0 until the word starts). The accent glow is kept. Frame: frames/rev2/t_162.5.png
4. **End card:** the green vertical sweep band is removed. The end card stays alive with a breathing logo/frame glow and a bell ring every 2.5s, which gives no content hold over 3s. Frames: frames/rev2/t_310.0.png, t_318.0.png
- **Final checks:**
  - sha256 5f98e35c184e7fd5ff7f636483e906cb5df3b97ce7ec395bc13499699b5982d8
  - 5:23.75
  - -14.0 LUFS, TP -3.2 dBFS
  - blackdetect/freezedetect: none (detect.txt empty)
  - contact_sheet.png rebuilt
