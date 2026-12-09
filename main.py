"""Astral Age Sprint entrypoint.

The video (video.mp4) was made before entry by the program in
build_video.py, run on the entrant's own machine: 8 AI-generated stills
of an original hooded traveller, animated with slow Ken Burns zooms into
a 48-second vertical video with an original synthesised pad soundtrack.
keyframes.jpg is the sheet of 8 stills from that video, made with the
exact ffmpeg/ffprobe commands in the bounty rules.

This program only copies keyframes.jpg to /output/entry.png and prints
that path, as the rules require. Standard library only, no network.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")
SRC = os.path.join(HERE, "keyframes.jpg")

shutil.copyfile(SRC, OUT)
# The gate refuses an empty or oversized sheet: fail loudly here rather
# than handing the grader a bad file.
size = os.path.getsize(OUT)
if size == 0 or size > 1_048_576:
    raise SystemExit(f"entry.png is {size} bytes, outside the 1-byte..1MiB gate")
print(OUT)
