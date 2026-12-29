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

The tool keeps one frame per distinct view, so it still includes some low-value frames. Before the source counts as added to `raw/`, look at every frame in `frames_dir` and drop the ones that add nothing:

- the speaker or audience only, title cards, sponsor or event branding, blank or transition frames;
- near-duplicates: the same slide as an earlier kept frame, differing only in a banner, the speaker's pose or a cursor. Keep the most complete version of a slide that builds up step by step.

Keep slides, diagrams, code, charts, demos and on-screen text. Never drop a frame inside a `Marked slide` callout.

Remove frames with:

```
uv run --project tools/video2raw video2raw prune <source.md> 00-12-34 00-15-02 ...
```

This deletes the images and their embeds. After this step the capture is a raw source and is immutable, like everything in `raw/`.

## 4. Ingest

Run the Ingest workflow from CLAUDE.md on the `source` file, following the **Video sources** rules there. Then report: line, frames kept and dropped, transcript source, and the usual ingest report.
