#!/usr/bin/env python3
"""Rendert wachtzaal/slides.html naar één video (1920x1080, 30 fps) en voegt het filmpje in.

Vereist: Google Chrome (headless screenshots) en ffmpeg (brew install ffmpeg).
Gebruik:  python3 scripts/render-wachtzaal.py [film.mp4] [uitvoer.mov]

- Elke <section class="slide"> wordt een still met de duur uit data-duur.
- De slide met data-film-na="true" wordt gevolgd door het filmpje (met geluid).
- Tussen alle onderdelen is er een crossfade van 1 s.
- Tussenbestanden komen in wachtzaal/video/ (gitignored).
"""
import re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HTML = ROOT / "wachtzaal" / "slides.html"
OUT_DIR = ROOT / "wachtzaal" / "video"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FADE = 1.0
FPS = 30

film = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "images" / "2026-11-30_Werking handchirurgie Wilrijk_1080p.mp4"
uit = Path(sys.argv[2]) if len(sys.argv) > 2 else OUT_DIR / "Presentatie Handcentrum Putte Wachtzaal.mov"

html = HTML.read_text()
slides = re.findall(r'<section class="slide"([^>]*)>', html)
duren = [float(re.search(r'data-duur="([\d.]+)"', a).group(1)) for a in slides]
film_na = next((i for i, a in enumerate(slides) if 'data-film-na="true"' in a), None)

stills = OUT_DIR / "stills"
stills.mkdir(parents=True, exist_ok=True)
for i in range(len(slides)):
    png = stills / f"slide-{i + 1:02d}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--window-size=1920,1080", f"--screenshot={png}",
                    f"file://{HTML}?slide={i + 1}"], check=True, capture_output=True)

# Onderdelen in volgorde: (type, pad, lengte)
items = []
for i, d in enumerate(duren):
    items.append(("still", stills / f"slide-{i + 1:02d}.png", d + FADE))
    if i == film_na and film.exists():
        dur = float(subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(film)]).decode())
        items.append(("film", film, dur))

cmd = ["ffmpeg", "-y", "-loglevel", "error"]
filters = []
for n, (soort, pad, lengte) in enumerate(items):
    if soort == "still":
        cmd += ["-loop", "1", "-framerate", str(FPS), "-t", f"{lengte}", "-i", str(pad)]
    else:
        cmd += ["-i", str(pad)]
    filters.append(f"[{n}:v]scale=1920:1080,fps={FPS},format=yuv420p,setsar=1[v{n}]")

cur, film_start, prev = items[0][2], None, "v0"
for n in range(1, len(items)):
    offset = cur - FADE
    if items[n][0] == "film":
        film_start = offset
    filters.append(f"[{prev}][v{n}]xfade=transition=fade:duration={FADE}:offset={offset}[x{n}]")
    prev = f"x{n}"
    cur += items[n][2] - FADE
totaal = cur - FADE  # laatste still draagt 1 s extra
filters.append(f"[{prev}]trim=duration={totaal},setpts=PTS-STARTPTS[vout]")

if film_start is not None:
    fi = next(n for n, it in enumerate(items) if it[0] == "film")
    ms = int(film_start * 1000)
    filters.append(f"[{fi}:a]afade=t=in:d={FADE},adelay={ms}|{ms},apad=whole_dur={totaal}[aout]")
    audio_map = ["-map", "[aout]"]
else:
    cmd += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
    audio_map = ["-map", f"{len(items)}:a"]

uit.parent.mkdir(parents=True, exist_ok=True)
cmd += ["-filter_complex", ";".join(filters), "-map", "[vout]", *audio_map,
        "-t", f"{totaal}", "-c:v", "libx264", "-crf", "18", "-preset", "slow", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(uit)]
subprocess.run(cmd, check=True)
print(f"Klaar: {uit} ({totaal:.1f} s)")
