# video2raw

Turns a video URL into a raw wiki source: one markdown file with a timestamped transcript and key frames embedded where they appear. It works with YouTube and the other sites yt-dlp supports.

Normally you run it through the `/video` slash command, which also picks out the useful frames and ingests the source. It can also run by itself.

## Setup

Requires [uv](https://docs.astral.sh/uv/) and ffmpeg (`brew install ffmpeg`). For YouTube, yt-dlp also needs a JavaScript runtime: Node or Deno.

```
uv sync --project tools/video2raw                   # first run does this automatically
uv sync --project tools/video2raw --extra whisper   # optional: transcribe videos without captions
```

## Usage

Run from the vault root:

```
uv run --project tools/video2raw video2raw add URL --line software-factories
uv run --project tools/video2raw video2raw add URL --line x --mark 12:34=slide --mark 20:10=quote --mark "30:00=note:compare with Warp"
uv run --project tools/video2raw video2raw prune raw/<line>/<channel>/<file>.md 00-02-32 00-02-36
uv run --project tools/video2raw video2raw watch URL      # watch and mark in the browser
uv run --project tools/video2raw video2raw sheet raw/<line>/<channel>/<file>.md   # contact sheets for curation
uv run --project tools/video2raw video2raw batch videos.txt --line software-factories   # many videos, one at a time
uv run --project tools/video2raw video2raw add --help
```

Output:

```
raw/<line>/<channel>/<published>-<title>.md            frontmatter (url, channel, dates, transcript source) + description + chapters + transcript
raw/assets/<line>/<channel>/<published>-<title>/HH-MM-SS.jpg
```

## Batch capture

`video2raw batch LIST` captures many videos one at a time. The list has one `URL [line]` per line (`#` comments allowed); `--line` sets the default. Options after the list that `batch` does not know (for example `--no-frames`, `--max-frames 40`) are passed to every `add`.

YouTube blocks bursts of requests ("Sign in to confirm you're not a bot"): 8 parallel metadata requests (about 60 videos a minute) triggered it on 2026-12-29. The batch stays far below that:

- one video at a time, `--pause` 90 s plus up to 50% random jitter between videos, and `--request-sleep` 1 s between yt-dlp requests;
- on a block: wait `--backoff` (30 min, doubling), retry the same video, and stop with exit code 2 after `--max-blocks` (3) blocks in a row, so a run never makes a block worse;
- progress goes to `LIST.state.json` after every video (done, skipped, failed, blocked); rerunning the same command resumes, skips what is done and retries failures (`--skip-failed` to not retry);
- `--limit N` caps how many videos one run captures.

Expect about 3 minutes per video plus the pause: roughly 6–8 hours for 100 videos. A capture that fails half-way removes its partial frames so the retry starts clean. Batch only captures; frame curation and ingest still happen per video through `/video` steps 3–4.

## Watch UI

`video2raw watch URL` serves a local page (http://localhost:8765) with the YouTube player, a transcript that follows playback, a timeline with chapters and your marks, and a list of marks.

| Key | While watching |
|---|---|
| `Space` / `K` | play / pause |
| `←` `→` | back / forward 5 s (`J` `L`: 10 s) |
| `H` | highlight text: the video pauses and you select the passage in the transcript (`←` `→` move 5 s). Selecting text with the mouse does the same. `Enter` confirms |
| `S` | pick a frame: the video pauses and the page shows the exact frame capture will save. `←` `→` 1 frame, `Shift` 1 s, `Alt` 5 s, or drag the timeline. `Enter` confirms |
| `N` | note at the current moment |
| after `Enter` | `1` This is important · `2` Ignore this · type a note · `Enter` no note · `Esc` back |

Click a word or timestamp in the transcript to jump there. Marks autosave to `marks/<video-id>.json`, and `add` loads that file automatically. Press **Done** to stop the server. Supports YouTube only for now. Marks made after a video was captured need a re-capture (`add --force`), because `raw/` is immutable.

Marks in the capture:
- Text highlight: a `Marked quote` callout with the exact selected text and your note, placed before that passage.
- Frame: always kept, replacing the automatic frame of the same view.
- "Ignore this" on a frame drops every automatic frame that looks like it. On text, it becomes a `Marked to ignore` callout that ingest skips.
- Note: a `My note` callout at its timestamp.

## How it works

1. **Metadata**: yt-dlp gets the title, channel, publish date, description and chapters. Nothing is downloaded at this step.
2. **Transcript**: uses the creator's captions if there are any, otherwise YouTube's auto-generated captions. If the video has neither, it runs Whisper locally (`--extra whisper`). Pieces of text are grouped into paragraphs of about 25 to 60 seconds. Paragraphs also break at every chapter and frame, so each paragraph sits next to the slide it talks about.
3. **Frame detection**: downloads a temporary 360p copy, a few MB per hour for a slide talk. It samples a frame every 2 s at 256x144 grayscale and keeps a sample as a new *view* when:
   - more than `--threshold` (default 5%) of its pixels changed compared with the current view, and
   - the picture is stable, meaning it is not mid-transition.

   Views that match an earlier view are dropped, because slides come back after cuts to the speaker. Then **camera shots of people** are dropped, keeping one per camera angle: a frame counts as one when its largest face is at least 17% of the frame height (YuNet face detector, model vendored in `src/video2raw/models/`, MIT license from opencv_zoo). Slides with a speaker inset and screen shares with a picture-in-picture have faces of 6–13%, camera shots 20–24%. On a 1h33 podcast this took 125 views to 42 (all diagrams, tweets and lists kept); on a slide talk it removed nothing. `--keep-people-shots` turns it off. If no view was found for `--max-gap` seconds (default 180), it adds a frame anyway, which covers talking-head videos.
4. **Extraction**: grabs each kept frame at 1080p by seeking inside the remote stream. If that fails, it downloads a temporary high-res copy. It never keeps a video file.
5. **Marks**: from `marks/<video-id>.json` (watch UI) and `--mark`/`--marks`. See Watch UI above.

## Tuning

- `--threshold 0.03` gives more frames: subtle slide builds, dark slides. `0.08` gives fewer.
- `--max-frames` (default 60) limits frames on very long videos.
- `--max-gap 0` turns off gap filling.
- `--no-frames` saves the transcript only.
- `--whisper` transcribes locally even when captions exist (useful for bad captions: strong accents, crosstalk, non-English). The default model is `large-v3-turbo`: a 1.6 GB download on first use, then about 3.5 min per 30 min of video on Apple Silicon (Metal). `--whisper-model small` is faster but less accurate than YouTube's captions.

On a 32 min English conference talk (2026-12-29), YouTube auto-captions and `large-v3-turbo` were about equally accurate: same counts for names and jargon, with different small errors in each. `small` was clearly worse. Captions stay the default because they are instant.
