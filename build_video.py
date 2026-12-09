#!/usr/bin/env python3
"""Build Astral Age Sprint video.mp4 from 8 AI-generated stills.

8 scenes x 6s = 48s, vertical 1080x1920, H.264 + AAC synth-pad audio.
Each scene is a slow Ken Burns zoom over the still, so every frame of the
video is a real frame of a shot that plays (no single-frame flashes).
Stills live in stills/, named media-generation-astral-scene-N-*.webp.
"""
import glob
import os
import subprocess
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
STILLS = os.path.join(BASE, "stills")
WORK = os.path.join(BASE, "work")
ENTRY = os.path.join(BASE, "entry")
os.makedirs(WORK, exist_ok=True)
os.makedirs(ENTRY, exist_ok=True)

SCENES = sorted(glob.glob(os.path.join(STILLS, "media-generation-astral-scene-*.webp")))
assert len(SCENES) == 8, f"expected 8 stills, got {len(SCENES)}"
for i, s in enumerate(SCENES, 1):
    assert f"scene-{i}-" in s, f"unexpected still order: {s}"

FPS = 30
SCENE_SEC = 6
FRAMES = FPS * SCENE_SEC
W, H = 1080, 1920


def run(cmd, **kw):
    print("+", " ".join(cmd))
    subprocess.run(cmd, check=True, **kw)


# 1. One 6s zoom clip per scene, alternating zoom in / out.
clips = []
for i, still in enumerate(SCENES):
    clip = os.path.join(WORK, f"scene-{i+1}.mp4")
    clips.append(clip)
    if os.path.exists(clip) and os.path.getsize(clip) > 100000:
        print("skip (exists)", clip)
        continue
    if i % 2 == 0:  # zoom in
        zoom = "min(zoom+0.00045,1.10)"
    else:  # zoom out
        zoom = "max(1.10-0.00045*on,1.0)"
    vf = (
        f"scale=2160:3840,"
        f"zoompan=z='{zoom}':d={FRAMES}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={W}x{H}:fps={FPS},"
        f"format=yuv420p"
    )
    run([
        "ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", still,
        "-vf", vf, "-t", str(SCENE_SEC),
        "-c:v", "libx264", "-preset", "medium", "-crf", "20",
        "-pix_fmt", "yuv420p", "-an", clip,
    ])

# 2. Concatenate the 8 clips.
concat_list = os.path.join(WORK, "concat.txt")
with open(concat_list, "w") as f:
    for c in clips:
        f.write(f"file '{c}'\n")
video_only = os.path.join(WORK, "video_only.mp4")
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0",
     "-i", concat_list, "-c", "copy", video_only])

# 3. Original synth pad: layered sines (A minor add9), slow tremolo, fades.
#    All tones are generated here; no borrowed music.
DUR = 48
freqs = [110.00, 130.81, 164.81, 220.00, 246.94, 329.63]  # A2 C3 E3 A3 B3 E4
inputs = []
filter_parts = []
for j, fq in enumerate(freqs):
    inputs += ["-f", "lavfi", "-i", f"sine=frequency={fq}:duration={DUR}"]
    vol = 0.10 if j < 3 else 0.05
    filter_parts.append(f"[{j}:a]volume={vol},tremolo=f=0.5:d=0.4[a{j}]")
amix = "".join(f"[a{j}]" for j in range(len(freqs)))
filter_parts.append(
    f"{amix}amix=inputs={len(freqs)}:normalize=0,"
    "lowpass=f=1800,afade=t=in:st=0:d=3,afade=t=out:st=45:d=3,volume=0.9[aout]"
)
audio = os.path.join(WORK, "pad.m4a")
run(["ffmpeg", "-v", "error", "-y", *inputs,
     "-filter_complex", ";".join(filter_parts),
     "-map", "[aout]", "-c:a", "aac", "-b:a", "128k", audio])

# 4. Mux picture + sound.
out = os.path.join(ENTRY, "video.mp4")
run(["ffmpeg", "-v", "error", "-y", "-i", video_only, "-i", audio,
     "-c:v", "copy", "-c:a", "aac", "-b:a", "128k",
     "-movflags", "+faststart", "-shortest", out])

print("WROTE", out, os.path.getsize(out), "bytes")
