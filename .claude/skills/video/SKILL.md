---
name: video
description: Add a video to the wiki. Captures a YouTube (or any yt-dlp-supported) video into raw/ as a timestamped transcript plus key frames, curates the frames, then ingests it. Use when the user shares a video link (youtube.com, youtu.be, vimeo, conference talk pages) and wants it added, saved, captured or ingested, or runs /video.
argument-hint: "<url> [line] [marks: 12:34=slide 20:10=quote 30:00=note:text]"
---

Capture a video as a raw source with the `video2raw` tool (in `tools/video2raw/`), then run the **Ingest** workflow from CLAUDE.md on it.

Arguments: `$ARGUMENTS` (when triggered from a message instead of `/video`, take the URL, line and marks from the user's message).

## 1. Parse the arguments

- **URL**: required. If missing, ask for it.
- **Line**: the `raw/<line>/` folder. If not given, list `raw/` (excluding `assets/`), pick the existing line that fits the video's topic, and tell the user which one you picked. If none fits, propose a new line name and ask before creating it.
- **Whisper**: if the user asks for Whisper or a better transcript, add `--whisper`.
- **Marks**: the user's highlights, in any wording ("slide at 12:34", "quote 20:10", "note at 30:00: compare with X"). Convert each to `--mark TIME=slide`, `--mark TIME=quote` or `--mark "TIME=note:text"`. A marks JSON file goes to `--marks PATH`.

## Many videos

For more than a couple of videos, do not loop `add` yourself and never run captures in parallel (YouTube blocks bursts). Write the URLs to a list file and run `uv run --project tools/video2raw video2raw batch <list> --line <line>` in the background; it paces requests, backs off on blocks and resumes from its state file. Then curate and ingest each captured source (steps 3–4), one at a time, because ingests edit shared pages.

## Watch first (optional)

If the user wants to watch and mark the video before it is captured ("let me watch it first", "open the player"), start the watch UI in the background:

```
uv run --project tools/video2raw video2raw watch "<url>"
```

It opens a local page in the browser with the player, the transcript and these keys: `H` highlight text, `S` pick an exact frame, `N` note, then `1` "This is important", `2` "Ignore this" or a typed note. Marks autosave to `marks/<video-id>.json`. Tell the user to press **Done** when finished; the command then exits and prints the marks file. Continue with step 2: capture loads the marks file automatically.

## 2. Capture

From the vault root:

```
uv run --project tools/video2raw video2raw add "<url>" --line <line> [--mark ...]
```

The tool prints progress on stderr and a JSON summary on stdout (`source`, `frames_dir`, `frames`, `transcript_source`, ...).

If it fails:
- yt-dlp extraction errors (YouTube changes often): run `uv lock --upgrade-package yt-dlp --project tools/video2raw` and retry once.
- "no captions": run `uv sync --project tools/video2raw --extra whisper` and retry.
- Age-restricted or members-only: retry with `--cookies-from-browser chrome` (or the user's browser), and tell the user.
- "Already captured": the video is already in `raw/`. Ask the user before passing `--force`.

## 3. Curate the frames

The tool keeps one frame per distinct view and already drops camera shots of people (one per camera angle stays, as context), so what is left is mostly content plus some near-duplicates. Before the source counts as added to `raw/`, review the frames as contact sheets, not one by one:

```
uv run --project tools/video2raw video2raw sheet <source.md>
```

It prints the paths of labeled sheets (12 frames each, labeled HH-MM-SS). Look at the sheets; open a single frame from `frames_dir` only when a sheet is too small to judge. Drop the frames that add nothing:

- the speaker or audience only, title cards, sponsor or event branding, blank or transition frames;
- near-duplicates: the same slide as an earlier kept frame, differing only in a banner, the speaker's pose or a cursor. Keep the most complete version of a slide that builds up step by step, and one frame of a scrolled page unless the scroll reveals new content;
- more than one or two camera shots of people (keep one that shows who is talking).

Keep slides, diagrams, code, charts, demos and on-screen text. Never drop a frame inside a `Marked slide` callout. Slides the user marked "Ignore this" are already removed.

Remove frames with:

```
uv run --project tools/video2raw video2raw prune <source.md> 00-12-34 00-15-02 ...
```

This deletes the images and their embeds. After this step the capture is a raw source and is immutable, like everything in `raw/`.

## 4. Ingest

Run the Ingest workflow from CLAUDE.md on the `source` file, following the **Video sources** rules there. Then report: line, frames kept and dropped, transcript source, and the usual ingest report.
