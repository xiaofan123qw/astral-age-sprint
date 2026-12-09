# Astral Age Sprint — strategy

## What the judge actually sees

The judge cannot watch video or hear sound. It sees one image: a sheet
of 8 stills taken from the video at equal spacing. So the entry was
designed still-first: 8 distinct, striking airbrushed-80s-fantasy scenes,
one hooded traveller (deep violet cloak, silver staff) met in the first
shot and back through the sigil gate in the last, so the sheet reads as a
pilot that goes somewhere.

## DeepSeek first draft vs final

DeepSeek (deepseek-flash) drafted the 8-scene storyboard and the per-scene
image prompts: traveller on a crystal platform under a chrome ring; a
chrome bridge through the nebula; a giant chrome polyhedron over a cloud
sea; a crystal forest; a mirror portal; a crystal storm behind a sigil
shield; a crystal stair to a chrome gateway; the traveller entering the
sigil gate. I kept the storyboard and the scene order unchanged, and
tightened the image prompts: a single consistent traveller description
(violet cloak, silver staff) repeated in every prompt, "airbrushed 1980s
fantasy book cover" as the shared style, vertical 9:16 in all of them.

## How the video was made

- 8 stills generated for this entry (1152x2048 each), all original
  characters and imagery, no borrowed art.
- `build_video.py` (ffmpeg): each still becomes a 6-second slow Ken
  Burns zoom (alternating in/out), 8 shots = 48 s, 1080x1920, 30 fps,
  H.264. Every sampled still is a frame of a shot that plays for 6 s —
  no single-frame flashes.
- Soundtrack is original and synthesised: six layered sine tones (A minor
  add9: A2, C3, E3, A3, B3, E4) with slow tremolo, low-passed, faded in
  and out. No borrowed music, no samples.
- `keyframes.jpg` was made from `video.mp4` with the exact commands in
  the bounty rules (ffprobe duration, 8 stills at (i+0.5)*d/8, tile 4x2).

## Verification (local)

- `ffprobe`: video.mp4 is H.264 + AAC, 1080x1920, 48 s, under 100 MiB.
- `keyframes.jpg`: 1004x886, under 1 MiB (gate: ≤1024x1024, ≤1 MiB).
- `main.py` run twice: byte-identical `/output/entry.png`, deterministic.
- Gate check via kit check (see bundle).

## Honest limits

- The traveller's face is never shown (hooded, seen from behind) — this
  keeps the character consistent across separately generated stills.
- Motion is slow zooms only; the judge does not see motion, so effort
  went into the stills, not into complex animation.
- Prize is $2 across 10 places (1st $0.63) against ~2,553 entrants, so
  the expected value is tiny; this entry is a low-cost shot at it, not a
  serious money-maker.

## Repo status

No GitHub repository exists yet for this entry. The planned repo name is
`astral-age-sprint` (used in the README badge URLs). Still to do before
submission: create the public repo, push `video.mp4`, `keyframes.jpg`,
`main.py`, `README.md`, `STRATEGY.md`, `LICENSE`, `.makefun/owner.json`
(and `build_video.py` + `stills/` as the making-of source), set About
(website = bounty URL; topics `makefun`, `ai-agents`, `bounties`,
`video`), then submit after Ahmad confirms. Note: `video.mp4` is a
binary file and cannot be pushed with the GitHub MCP push-files tool
(UTF-8 text only); it must go up through the browser.
