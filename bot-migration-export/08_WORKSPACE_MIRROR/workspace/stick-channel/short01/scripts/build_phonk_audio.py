"""
MindFrame-Style Viral Short: WHO REACHES THE TOP?
Upgraded Studio-Grade Motivational Slowed Brazilian Funk / Dark Phonk Engine
- Real Brazilian Funk ("Tamborzao / Montagem") syncopated kick/rim/snare groove
- Massive saturated 808 + Reese sub-bass glides with sidechain kick pumping
- Real slowed + pitched-down rhythmic vocal-chant chops (via edge-tts + hall reverb)
- Iconic dark phonk distorted cowbell + soaring motivational dark brass/strings climax
- 0.7s silence drop right at the 13.5s ROPE SNAP -> massive cinematic sub-boom -> Beat Drop #2!
- Lush stereo Schroeder/FFmpeg reverb + warm saturation + -13.5 LUFS mobile mastering
"""

import asyncio
import math
import random
import struct
import subprocess
import wave
from pathlib import Path

import edge_tts

BASE_DIR = Path(__file__).resolve().parent.parent
AUDIO_DIR = BASE_DIR / "audio"
VIDEO_PUBLIC_AUDIO = BASE_DIR / "public" / "audio"

SR = 48000
DURATION = 42.0
# Classic Slowed Brazilian Funk / Dark Phonk BPM (104 BPM slowed feel -> 1 beat = 0.5769s)
BPM = 104.0
BEAT = 60.0 / BPM


def write_stereo_wav(path: Path, left: list[float], right: list[float]):
    path.parent.mkdir(parents=True, exist_ok=True)
    peak = max(max((abs(x) for x in left), default=1.0), max((abs(x) for x in right), default=1.0))
    scale = 0.95 / peak if peak > 0.95 else 1.0
    data = bytearray()
    for l, r in zip(left, right):
        vl = max(-1.0, min(1.0, l * scale))
        vr = max(-1.0, min(1.0, r * scale))
        data.extend(struct.pack("<hh", int(vl * 32767), int(vr * 32767)))
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(bytes(data))


def decode_mono_pcm(path: Path) -> list[float]:
    raw = subprocess.check_output(
        [
            "ffmpeg", "-v", "error", "-i", str(path),
            "-f", "s16le", "-acodec", "pcm_s16le", "-ar", str(SR), "-ac", "1", "pipe:1",
        ]
    )
    cnt = len(raw) // 2
    if cnt == 0:
        return []
    return [v / 32768.0 for v in struct.unpack(f"<{cnt}h", raw)]


def sat(x: float, drive: float = 1.5) -> float:
    return math.tanh(x * drive)


def add_stereo(
    buf_l: list[float],
    buf_r: list[float],
    start_s: float,
    sig_l: list[float],
    sig_r: list[float] | None = None,
    gain: float = 1.0,
):
    if sig_r is None:
        sig_r = sig_l
    i0 = int(round(start_s * SR))
    n = len(buf_l)
    for k in range(len(sig_l)):
        idx = i0 + k
        if 0 <= idx < n:
            buf_l[idx] += sig_l[k] * gain
            buf_r[idx] += sig_r[k] * gain


async def build_vocal_chops() -> list[list[float]]:
    """
    Creates iconic slowed/reverb Brazilian Phonk / Montagem dark vocal-chant chops
    using open-source edge-tts pitched deep down and sliced tightly!
    """
    chops_dir = AUDIO_DIR / "chops"
    chops_dir.mkdir(parents=True, exist_ok=True)
    phrases = [
        ("chop_1", "Hey!"),
        ("chop_2", "Go!"),
        ("chop_3", "Oh!"),
        ("chop_4", "Rise!"),
    ]
    chops: list[list[float]] = []
    for name, txt in phrases:
        mp3_p = chops_dir / f"{name}.mp3"
        wav_p = chops_dir / f"{name}_dark.wav"
        if not mp3_p.exists():
            comm = edge_tts.Communicate(txt, voice="en-US-ChristopherNeural", rate="-18%", pitch="-22Hz")
            await comm.save(str(mp3_p))
        # Pitch-shift down & darken like a classic slowed Brazilian Phonk vocal sample!
        subprocess.run(
            [
                "ffmpeg", "-y", "-i", str(mp3_p),
                "-af",
                "asetrate=48000*0.76,aresample=48000,highpass=f=220,lowpass=f=2800,"
                "aecho=0.8:0.75:65|140:0.45|0.3,afade=t=in:st=0:d=0.015,afade=t=out:st=0.35:d=0.18",
                "-t", "0.55", "-ar", str(SR), "-ac", "1", str(wav_p),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
        )
        chops.append(decode_mono_pcm(wav_p))
    return chops


def synth_funk_kick() -> list[float]:
    """Heavy chest-thumping Brazilian Funk / Phonk kick."""
    dur = 0.28
    n = int(dur * SR)
    out = []
    ph = 0.0
    for i in range(n):
        t = i / SR
        f = 46.0 + 175.0 * math.exp(-t * 38.0)
        ph += 2 * math.pi * f / SR
        punch = math.sin(2 * math.pi * 2200 * t) * math.exp(-t * 150) * 0.42
        env = math.exp(-t * 12.5)
        out.append(sat((math.sin(ph) * 1.35 * env + punch), 2.1) * 0.98)
    return out


def synth_funk_rim() -> list[float]:
    """Signature Brazilian Funk (Tamborzao / Mandelao) wooden-metallic rim/clap hit!"""
    dur = 0.16
    n = int(dur * SR)
    out = []
    lp = 0.0
    for i in range(n):
        t = i / SR
        noise = random.random() * 2 - 1
        lp = 0.5 * lp + 0.5 * noise
        hp = noise - 0.6 * lp
        knock = (
            0.75 * math.sin(2 * math.pi * (420 * math.exp(-t * 16) + 210) * t)
            + 0.45 * math.sin(2 * math.pi * 880 * t) * math.exp(-t * 45)
        ) * math.exp(-t * 28)
        snap = hp * math.exp(-t * 24) * 0.85
        out.append(sat(knock + snap, 1.8) * 0.88)
    return out


def synth_funk_snare() -> list[float]:
    """Thick layered phonk clap-snare with crisp tail."""
    dur = 0.28
    n = int(dur * SR)
    out = []
    lp = 0.0
    for i in range(n):
        t = i / SR
        noise = random.random() * 2 - 1
        lp = 0.45 * lp + 0.55 * noise
        hp = noise - 0.55 * lp
        body = math.sin(2 * math.pi * (215 - 65 * t) * t) * math.exp(-t * 22) * 0.65
        multi_clap = (
            math.exp(-((t - 0.000) / 0.008) ** 2)
            + 0.85 * math.exp(-((t - 0.011) / 0.009) ** 2)
            + 0.70 * math.exp(-((t - 0.022) / 0.010) ** 2)
            + 0.65 * math.exp(-t * 14)
        )
        out.append(sat(body + hp * multi_clap * 0.55, 1.6) * 0.86)
    return out


def synth_hat(open_hat: bool = False) -> list[float]:
    dur = 0.20 if open_hat else 0.048
    n = int(dur * SR)
    out = []
    prev = 0.0
    for i in range(n):
        t = i / SR
        noise = random.random() * 2 - 1
        hp = noise - 0.88 * prev
        prev = noise
        shimmer = 0.25 * math.sin(2 * math.pi * 7200 * t) + 0.2 * math.sin(2 * math.pi * 10400 * t)
        env = math.exp(-t * (15 if open_hat else 65))
        out.append((hp * 0.75 + shimmer) * env * 0.40)
    return out


def synth_reese_808(freq: float, dur: float, slide_to: float | None = None, heavy: bool = False) -> tuple[list[float], list[float]]:
    """Massive distorted Phonk 808 + stereo detuned Reese bass layer."""
    n = int(dur * SR)
    out_l = [0.0] * n
    out_r = [0.0] * n
    ph_sub = 0.0
    ph1 = 0.0
    ph2 = 0.0
    for i in range(n):
        t = i / SR
        f = freq
        if slide_to is not None and t < 0.14:
            u = t / 0.14
            f = freq + (slide_to - freq) * u
        ph_sub += 2 * math.pi * f / SR
        ph1 += 2 * math.pi * (f * 2.008) / SR
        ph2 += 2 * math.pi * (f * 1.992) / SR
        env = min(1.0, t / 0.010) * math.exp(-t * 1.65) * max(0.0, min(1.0, (dur - t) / 0.035))
        sub = math.sin(ph_sub) + 0.30 * math.sin(2 * ph_sub)
        # Warm growling Reese overtone
        saw_l = (math.sin(ph1) + 0.45 * math.sin(2 * ph1) + 0.22 * math.sin(3 * ph1)) * (0.45 if heavy else 0.25)
        saw_r = (math.sin(ph2) + 0.45 * math.sin(2 * ph2) + 0.22 * math.sin(3 * ph2)) * (0.45 if heavy else 0.25)
        drive = 2.3 if heavy else 1.85
        out_l[i] = sat((sub * 1.2 + saw_l), drive) * env * 0.76
        out_r[i] = sat((sub * 1.2 + saw_r), drive) * env * 0.76
    return out_l, out_r


def synth_phonk_cowbell(freq: float, dur: float = 0.38, dirty: bool = True) -> tuple[list[float], list[float]]:
    """Gritty, saturated viral Memphis/Brazilian Phonk cowbell with slight stereo spread."""
    n = int(dur * SR)
    out_l = [0.0] * n
    out_r = [0.0] * n
    f1 = freq
    f2 = freq * 1.498
    for i in range(n):
        t = i / SR
        a = math.tanh(3.2 * math.sin(2 * math.pi * f1 * t))
        b = math.tanh(3.2 * math.sin(2 * math.pi * f2 * t))
        # Subtle sub-octave grit for heavier motivational punch
        c = 0.28 * math.sin(2 * math.pi * (f1 * 0.5) * t) if dirty else 0.0
        env = min(1.0, t / 0.003) * math.exp(-t * 6.8)
        sig = sat((0.58 * a + 0.44 * b + c), 1.65) * env * 0.54
        # Slight stereo comb feel
        out_l[i] = sig
        out_r[i] = sig * (0.94 + 0.06 * math.sin(2 * math.pi * 6 * t))
    return out_l, out_r


def synth_epic_brass_strings(freqs: list[float], dur: float, bright: float = 0.7) -> tuple[list[float], list[float]]:
    """Soaring dark-motivational cinematic synth brass / string anthem swell!"""
    n = int(dur * SR)
    out_l = [0.0] * n
    out_r = [0.0] * n
    for i in range(n):
        t = i / SR
        env = min(1.0, t / 0.35) * max(0.0, min(1.0, (dur - t) / 0.65))
        vl = 0.0
        vr = 0.0
        for idx, f in enumerate(freqs):
            # Rich supersaw-like detuned harmonic stack
            for det_idx, det in enumerate((-0.006, 0.0, 0.006)):
                ff = f * (1.0 + det)
                w = (
                    0.60 * math.sin(2 * math.pi * ff * t)
                    + 0.30 * bright * math.sin(4 * math.pi * ff * t)
                    + 0.16 * bright * math.sin(6 * math.pi * ff * t)
                    + 0.08 * bright * math.sin(8 * math.pi * ff * t)
                )
                if det_idx == 0:
                    vl += w
                    vr += w * 0.55
                elif det_idx == 2:
                    vr += w
                    vl += w * 0.55
                else:
                    vl += w * 0.75
                    vr += w * 0.75
        out_l[i] = sat(vl * 0.075, 1.3) * env
        out_r[i] = sat(vr * 0.075, 1.3) * env
    return out_l, out_r


def synth_sub_boom() -> list[float]:
    """Cinematic deep impact boom right after the rope snaps!"""
    dur = 1.6
    n = int(dur * SR)
    out = []
    ph = 0.0
    for i in range(n):
        t = i / SR
        f = 34.0 + 75.0 * math.exp(-t * 9.0)
        ph += 2 * math.pi * f / SR
        env = min(1.0, t / 0.006) * math.exp(-t * 2.4)
        out.append(sat(math.sin(ph) * 1.8, 1.8) * env * 0.95)
    return out


def synth_rope_snap() -> list[float]:
    dur = 0.65
    n = int(dur * SR)
    out = []
    for i in range(n):
        t = i / SR
        noise = random.random() * 2 - 1
        if t < 0.14:
            out.append(math.sin(2 * math.pi * (440 + 950 * t) * t) * 0.38 * (t / 0.14))
        else:
            dt = t - 0.14
            crack = (noise * 0.95 + math.sin(2 * math.pi * (1350 * math.exp(-dt * 18) + 95) * dt) * 0.8) * math.exp(-dt * 13)
            twang = math.sin(2 * math.pi * (250 * math.exp(-dt * 3)) * dt) * math.exp(-dt * 7) * 0.45
            out.append(sat(crack + twang, 2.0) * 0.96)
    return out


def synth_lantern_chime() -> tuple[list[float], list[float]]:
    dur = 3.4
    n = int(dur * SR)
    out_l = [0.0] * n
    out_r = [0.0] * n
    chimes = [(293.66, 1.0), (440.00, 0.82), (587.33, 0.65), (739.99, 0.48), (880.00, 0.38)]
    for i in range(n):
        t = i / SR
        thud = math.sin(2 * math.pi * (58 * math.exp(-t * 14) + 34) * t) * math.exp(-t * 7.0) * 0.92
        cl, cr = 0.0, 0.0
        if t >= 0.04:
            dt = t - 0.04
            env = min(1.0, dt / 0.025) * math.exp(-dt * 1.05)
            for idx, (f, amp) in enumerate(chimes):
                cl += amp * math.sin(2 * math.pi * f * dt) * env
                cr += amp * math.sin(2 * math.pi * (f * (1.0 + 0.0025 * (idx + 1))) * dt) * env
        out_l[i] = sat(thud + cl * 0.30, 1.25)
        out_r[i] = sat(thud + cr * 0.30, 1.25)
    return out_l, out_r


def synth_spark_crackle() -> list[float]:
    dur = 0.42
    n = int(dur * SR)
    out = []
    prev = 0.0
    for i in range(n):
        t = i / SR
        noise = random.random() * 2 - 1
        hp = noise - 0.92 * prev
        prev = noise
        burst = 1.0 if random.random() > 0.80 else 0.22
        out.append(hp * burst * math.exp(-t * 7.5) * 0.46)
    return out


async def build_all():
    random.seed(909)
    print("1/4 Generating slowed dark Brazilian Phonk vocal-chant chops...")
    chops = await build_vocal_chops()

    n_total = int(DURATION * SR)
    # Separate buses so we can apply punchy sidechain pumping to melodic/pad/vocal buses!
    drum_l = [0.0] * n_total
    drum_r = [0.0] * n_total
    bass_l = [0.0] * n_total
    bass_r = [0.0] * n_total
    mel_l = [0.0] * n_total
    mel_r = [0.0] * n_total
    sfx_l = [0.0] * n_total
    sfx_r = [0.0] * n_total

    kick = synth_funk_kick()
    rim = synth_funk_rim()
    snare = synth_funk_snare()
    hat_c = synth_hat(False)
    hat_o = synth_hat(True)

    # Dark Phrygian D-minor / Brazilian Funk scale
    D1, Eb1, F1, G1, A1, Bb1 = 36.71, 38.89, 43.65, 49.00, 55.00, 58.27
    D4, Eb4, F4, G4, A4, Bb4, C5, D5 = 293.66, 311.13, 349.23, 392.00, 440.00, 466.16, 523.25, 587.33

    print("2/4 Sequencing Brazilian Funk / Slowed Phonk rhythm, Reese 808 & motivational climax...")

    # Iconic hypnotic 2-bar (8-beat) dark motivational phonk cowbell riff
    # High energy, catchy, instantly captures attention!
    cowbell_riff = [
        (0.0, D4, 1.0), (0.75, F4, 0.92), (1.5, Eb4, 0.90),
        (2.0, D4, 1.0), (2.5, A4, 0.88), (3.0, Bb4, 0.95), (3.5, A4, 0.85),
        (4.0, F4, 0.95), (4.75, G4, 0.92), (5.5, F4, 0.88),
        (6.0, Eb4, 0.96), (6.5, D4, 0.90), (7.0, A4, 1.0), (7.5, Bb4, 0.90),
    ]

    # Second-half (post rope-snap 14.3s+) higher octave motivational lead counter-melody!
    anthem_riff = [
        (0.0, D5, 0.85), (1.5, C5, 0.78), (2.0, Bb4, 0.85), (3.0, A4, 0.90),
        (4.0, F4, 0.82), (5.5, G4, 0.80), (6.0, A4, 0.92), (7.0, D5, 0.95),
    ]

    bass_bars = [D1, D1, Bb1, A1, D1, F1, Eb1, A1]
    kick_times: list[float] = []

    total_beats = int(DURATION / BEAT)

    for b in range(total_beats):
        t = b * BEAT
        in_bar = b % 4
        bar_idx = (b // 4) % len(bass_bars)

        # SECTION MAP synced 1:1 to animation drama:
        # 0.0s - 2.3s (beats 0..3): Haunting motivational intro hook (cowbell + vocal chop + riser kick)
        # 2.3s - 13.1s: DROP 1 â€” Full Brazilian Funk Tamborzao groove + 808 + cowbell + vocal chops!
        # 13.1s - 14.2s: DEAD SILENCE TENSION BREAK right for the 13.5s ROPE SNAP!
        # 14.2s - 37.5s: DROP 2 â€” MAXIMUM MOTIVATIONAL PHONK POWER (heavy Reese 808 + double hats + epic brass!)
        # 37.5s - 42.0s: Chilling slowed half-time outro as "THE LIGHT ONLY TURNS ON FOR THOSE WHO ARRIVE." hits!

        if t < 2.3:
            # Instant 0-second attention hook: hypnotic echoing cowbell + rising dark kick pulse!
            if in_bar == 0:
                cb_l, cb_r = synth_phonk_cowbell(D4, 0.45)
                add_stereo(mel_l, mel_r, t, cb_l, cb_r, gain=0.68)
                add_stereo(mel_l, mel_r, t + BEAT * 0.75, *synth_phonk_cowbell(F4, 0.40), gain=0.62)
                add_stereo(mel_l, mel_r, t + BEAT * 1.5, *synth_phonk_cowbell(Eb4, 0.40), gain=0.60)
                add_stereo(mel_l, mel_r, t + BEAT * 2.0, *synth_phonk_cowbell(A4, 0.45), gain=0.68)
                add_stereo(mel_l, mel_r, t + BEAT * 3.0, chops[0], chops[0], gain=0.85)
            if in_bar in (0, 2, 3):
                add_stereo(drum_l, drum_r, t, kick, gain=0.65 + in_bar * 0.1)
                kick_times.append(t)
            continue

        # Silence right before & during the 13.5s Rope Snap!
        if 13.1 <= t < 14.25:
            continue

        # Chilling slowed outro after 37.5s
        if t >= 37.5:
            if in_bar == 0:
                add_stereo(drum_l, drum_r, t, kick, gain=0.88)
                kick_times.append(t)
                bl, br = synth_reese_808(D1, BEAT * 3.5, heavy=True)
                add_stereo(bass_l, bass_r, t, bl, br, gain=0.85)
                add_stereo(mel_l, mel_r, t, chops[3], chops[3], gain=0.72)
            continue

        heavy = t >= 14.25

        # ---- BRAZILIAN FUNK ("TAMBORZAO / MONTAGEM") SYNCOPATED DRUM PATTERN ----
        # Classic Funk pulse: Kick on 1 & 2.75 (the signature bounce!), Rim/Clap on 1.75 & 3.5, Big Snare on 2 & 4!
        if in_bar == 0:
            add_stereo(drum_l, drum_r, t, kick, gain=1.0)
            kick_times.append(t)
            # Signature Brazilian Funk syncopated rim hit (at +0.75 beat -> "BOOM... ch-TAK!")
            add_stereo(drum_l, drum_r, t + BEAT * 0.75, rim, gain=0.92)
            # Heavy 808 + Reese Bass
            bl, br = synth_reese_808(bass_bars[bar_idx], BEAT * 1.7, heavy=heavy)
            add_stereo(bass_l, bass_r, t, bl, br, gain=0.96 if heavy else 0.84)

        elif in_bar == 1:
            # Big Snare/Clap on beat 2 + syncopated Funk bounce kick on +0.5!
            add_stereo(drum_l, drum_r, t, snare, gain=0.88)
            add_stereo(drum_l, drum_r, t + BEAT * 0.5, kick, gain=0.90)
            kick_times.append(t + BEAT * 0.5)
            bl, br = synth_reese_808(bass_bars[bar_idx], BEAT * 1.15, heavy=heavy)
            add_stereo(bass_l, bass_r, t + BEAT * 0.5, bl, br, gain=0.85 if heavy else 0.74)

        elif in_bar == 2:
            # Signature Funk double-syncopation: Rim on +0.25, Kick on +0.75!
            add_stereo(drum_l, drum_r, t + BEAT * 0.25, rim, gain=0.88)
            add_stereo(drum_l, drum_r, t + BEAT * 0.75, kick, gain=0.92)
            kick_times.append(t + BEAT * 0.75)
            nxt = bass_bars[(bar_idx + 1) % len(bass_bars)]
            bl, br = synth_reese_808(bass_bars[bar_idx], BEAT * 1.2, slide_to=nxt, heavy=heavy)
            add_stereo(bass_l, bass_r, t + BEAT * 0.75, bl, br, gain=0.90 if heavy else 0.78)

        elif in_bar == 3:
            add_stereo(drum_l, drum_r, t, snare, gain=0.90)
            if heavy:
                add_stereo(drum_l, drum_r, t + BEAT * 0.5, rim, gain=0.72)
                add_stereo(drum_l, drum_r, t + BEAT * 0.75, kick, gain=0.76)
                kick_times.append(t + BEAT * 0.75)

        # Crispy Phonk Hi-Hat Groove (double-time rolls in Drop 2!)
        add_stereo(drum_l, drum_r, t, hat_c, gain=0.56)
        add_stereo(drum_l, drum_r, t + BEAT * 0.5, hat_o if in_bar == 3 else hat_c, gain=0.62)
        if heavy and in_bar in (1, 2):
            for sub in (0.25, 0.75):
                add_stereo(drum_l, drum_r, t + BEAT * sub, hat_c, gain=0.44)

        # ---- RHYTHMIC BRAZILIAN PHONK VOCAL CHOPS ("HEY! / GO! / OH! / RISE!") ----
        if in_bar == 0:
            ch = chops[(bar_idx) % len(chops)]
            add_stereo(mel_l, mel_r, t, ch, ch, gain=0.72 if heavy else 0.58)
        elif in_bar == 2:
            ch = chops[(bar_idx + 2) % len(chops)]
            add_stereo(mel_l, mel_r, t + BEAT * 0.5, ch, ch, gain=0.68 if heavy else 0.52)

        # ---- HYPNOTIC DARK PHONK COWBELL RIFF (every 8 beats) ----
        if b % 8 == 4 or (heavy and b % 8 == 0):
            for off, freq, vel in cowbell_riff:
                ct = t + off * BEAT
                if 2.3 <= ct < 13.0 or 14.25 <= ct < 37.3:
                    cbl, cbr = synth_phonk_cowbell(freq, 0.36, dirty=heavy)
                    add_stereo(mel_l, mel_r, ct, cbl, cbr, gain=0.64 * vel)
                    # Stereo rhythmic ping-pong echo
                    add_stereo(mel_l, mel_r, ct + BEAT * 0.375, cbl, [x * 0.35 for x in cbr], gain=0.22 * vel)

            # Soaring Motivational Counter-Lead during Drop 2 (14.25s - 37.3s)!
            if heavy:
                for off, freq, vel in anthem_riff:
                    ct = t + off * BEAT
                    if 14.25 <= ct < 37.3:
                        cbl, cbr = synth_phonk_cowbell(freq, 0.42, dirty=False)
                        add_stereo(mel_l, mel_r, ct, [x * 0.6 for x in cbl], cbr, gain=0.38 * vel)

    # ---- EPIC MOTIVATIONAL DARK BRASS / STRING CHORD SWELLS ----
    # Builds massive emotional gravity during Drop 2 & erupts into triumphant D-major glow on the 31s golden lantern!
    epic_chords = [
        ([146.83, 220.00, 293.66, 349.23], 0.0, 4.8, 0.45),    # Intro dark Dm atmosphere
        ([146.83, 220.00, 293.66, 349.23], 14.25, 4.6, 0.85),  # Drop 2: Obsession pushing bare-handed!
        ([116.54, 174.61, 233.08, 293.66], 18.85, 4.6, 0.88),  # Bb heroic swell
        ([130.81, 196.00, 261.63, 311.13], 23.45, 4.6, 0.92),  # Cm tension climb
        ([110.00, 164.81, 220.00, 293.66], 28.05, 3.0, 0.95),  # Asus4 pre-summit riser
        ([146.83, 220.00, 293.66, 369.99, 440.00], 31.0, 6.8, 1.0),  # D MAJOR GOLDEN LANTERN TRIUMPH!
        ([146.83, 220.00, 293.66, 349.23], 37.8, 4.2, 0.55),   # Deep dark outro resolve
    ]
    for freqs, st, dur, br in epic_chords:
        el, er = synth_epic_brass_strings(freqs, dur, bright=br)
        add_stereo(mel_l, mel_r, st, el, er, gain=1.05)

    # ---- SIDECHAIN PUMPING (makes the beat BREATHE & SLAM like real Brazilian Phonk!) ----
    pump = [1.0] * n_total
    pump_len = int(0.18 * SR)
    for kt in kick_times:
        i0 = int(round(kt * SR))
        for k in range(pump_len):
            idx = i0 + k
            if 0 <= idx < n_total:
                u = k / pump_len
                # Ducks melody/pads to 38% on the kick hit and snaps back smoothly!
                g = 0.38 + 0.62 * (u ** 0.7)
                if g < pump[idx]:
                    pump[idx] = g

    for i in range(n_total):
        mel_l[i] *= pump[i]
        mel_r[i] *= pump[i]

    # ---- 3. FRAME-SYNCED DIEGETIC SFX ----
    print("3/4 Layering frame-synced rope snap, sub-boom, sparks & golden lantern chimes...")
    # 13.4s: Violent ROPE SNAP + 14.2s Massive Sub-Boom launching Drop 2!
    add_stereo(sfx_l, sfx_r, 13.38, synth_rope_snap(), gain=1.18)
    add_stereo(sfx_l, sfx_r, 14.22, synth_sub_boom(), gain=1.15)

    # Spark bursts while Obsession pushes bare-handed (14.8s - 30.2s)
    for st in [14.8, 16.6, 18.7, 20.9, 23.0, 25.1, 27.3, 29.4]:
        add_stereo(sfx_l, sfx_r, st, synth_spark_crackle(), gain=0.45)

    # 31.0s & 36.0s: Golden Lantern Ignition Chimes!
    c1l, c1r = synth_lantern_chime()
    add_stereo(sfx_l, sfx_r, 31.0, c1l, c1r, gain=1.10)
    c2l, c2r = synth_lantern_chime()
    add_stereo(sfx_l, sfx_r, 36.0, c2l, c2r, gain=0.98)

    # Sum stems with clean balance
    mix_l = [0.0] * n_total
    mix_r = [0.0] * n_total
    fade_n = int(1.6 * SR)
    for i in range(n_total):
        g_out = max(0.0, (n_total - i) / fade_n) if i > n_total - fade_n else 1.0
        mix_l[i] = (drum_l[i] * 0.92 + bass_l[i] * 0.88 + mel_l[i] * 0.76 + sfx_l[i] * 0.90) * g_out
        mix_r[i] = (drum_r[i] * 0.92 + bass_r[i] * 0.88 + mel_r[i] * 0.76 + sfx_r[i] * 0.90) * g_out

    raw_wav = AUDIO_DIR / "mindframe_phonk_v2_raw.wav"
    master_wav = AUDIO_DIR / "mindframe_phonk_master.wav"
    master_m4a = VIDEO_PUBLIC_AUDIO / "mindframe_phonk_master.m4a"
    master_m4a.parent.mkdir(parents=True, exist_ok=True)

    write_stereo_wav(raw_wav, mix_l, mix_r)

    print("4/4 Applying cavernous slowed-reverb sheen, punchy bass EQ & -13.5 LUFS mastering...")
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", str(raw_wav),
            "-af",
            # Subtle cavernous dark reverb tail + chest-rattling low-end boost + crisp air + mobile loudness!
            "aecho=0.88:0.78:48|96:0.18|0.12,"
            "equalizer=f=55:t=q:w=1.1:g=3.2,"
            "equalizer=f=240:t=q:w=1.2:g=-1.8,"
            "equalizer=f=2400:t=q:w=1.3:g=1.6,"
            "loudnorm=I=-13.5:TP=-1.0:LRA=8",
            "-ar", str(SR), "-ac", "2", str(master_wav),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
    )

    subprocess.run(
        [
            "ffmpeg", "-y", "-i", str(master_wav),
            "-c:a", "aac", "-b:a", "256k", str(master_m4a),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
    )

    print(f"SUCCESS: Mastered motivational Brazilian Phonk audio -> {master_wav} & {master_m4a}")


if __name__ == "__main__":
    asyncio.run(build_all())

