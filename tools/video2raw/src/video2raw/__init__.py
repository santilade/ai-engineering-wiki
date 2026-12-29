"""video2raw: turn a video URL into a raw wiki source (timestamped transcript + key frames).

Usage (from the vault root):
  uv run --project tools/video2raw video2raw add URL --line software-factories [--mark 12:34=slide ...]
  uv run --project tools/video2raw video2raw prune raw/<line>/.../file.md 00-12-34 00-15-02
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import tempfile
from pathlib import Path

from . import frames as fr
from .render import Mark, frame_name, render, slugify
from .source import (
    PREFERRED_LANGS,
    captions_transcript,
    download_format,
    fetch_video,
    load_vocabulary,
    pick_video_format,
    whisper_transcript,
)


def log(msg: str) -> None:
    print(f"[video2raw] {msg}", file=sys.stderr, flush=True)


def find_vault(start: Path) -> Path:
    for p in [start, *start.parents]:
        if (p / "raw").is_dir() and (p / "wiki").is_dir():
            return p
    raise SystemExit("Could not find the vault (a folder with raw/ and wiki/). Run from the vault or pass --vault.")


def parse_time(s: str) -> float:
    parts = [float(x) for x in s.strip().split(":")]
    t = 0.0
    for x in parts:
        t = t * 60 + x
    return t


def parse_mark(spec: str) -> Mark:
    """'12:34=slide', '1:02:03=quote', '20:00=note:text here'."""
    m = re.match(r"^\s*([\d:.]+)\s*=\s*(slide|quote|note)(?::(.*))?$", spec)
    if not m:
        raise SystemExit(f"Bad --mark '{spec}'. Use TIME=slide, TIME=quote or TIME=note:text")
    return Mark(t=parse_time(m.group(1)), kind=m.group(2), text=(m.group(3) or "").strip())


def load_marks(path: Path) -> list[Mark]:
    data = json.loads(path.read_text())
    items = data.get("marks", data) if isinstance(data, dict) else data
    out = []
    for it in items:
        t = it["t"] if isinstance(it["t"], (int, float)) else parse_time(str(it["t"]))
        out.append(Mark(t=float(t), kind=it.get("type") or it.get("kind") or "quote", text=it.get("text", "")))
    return out


# ---------------------------------------------------------------- add


def cmd_add(a: argparse.Namespace) -> None:
    fr.require_ffmpeg()
    vault = Path(a.vault).resolve() if a.vault else find_vault(Path.cwd())
    line = slugify(a.line)
    marks = [parse_mark(s) for s in a.mark or []]
    if a.marks:
        marks += load_marks(Path(a.marks))

    log("fetching metadata")
    video = fetch_video(a.url, a.cookies_from_browser)
    info = video.info
    channel = slugify(info.get("channel") or info.get("uploader") or info.get("extractor_key") or "unknown", 40)
    published = info.get("upload_date") or ""
    published = f"{published[:4]}-{published[4:6]}-{published[6:]}" if published else "undated"
    stem = f"{published}-{slugify(video.title)}"

    md_path = vault / "raw" / line / channel / f"{stem}.md"
    asset_rel = f"raw/assets/{line}/{channel}/{stem}"
    asset_dir = vault / asset_rel
    if md_path.exists() and not a.force:
        raise SystemExit(f"Already captured: {md_path.relative_to(vault)} (raw/ is immutable; pass --force to redo)")

    # transcript
    transcript = None if a.whisper else captions_transcript(video, a.lang or PREFERRED_LANGS)
    if transcript is None:
        log("no captions found, transcribing with Whisper")
        transcript = whisper_transcript(video, a.whisper_model, a.cookies_from_browser, load_vocabulary(vault))
    log(f"transcript: {transcript.source} ({transcript.language}), {len(transcript.pieces)} pieces")

    # frames
    kept: list[fr.Frame] = []
    if not a.no_frames:
        kept = capture_frames(video, marks, asset_dir, a)
    log(f"frames kept: {len(kept)}")

    md = render(video, transcript, kept, marks, asset_rel, line)
    md_path.parent.mkdir(parents=True, exist_ok=True)
    md_path.write_text(md)

    print(json.dumps({
        "source": str(md_path.relative_to(vault)),
        "frames_dir": asset_rel if kept else None,
        "frames": len(kept),
        "marks": len(marks),
        "transcript_source": transcript.source,
        "title": video.title,
        "channel": info.get("channel") or info.get("uploader"),
        "published": published,
        "duration_s": info.get("duration"),
    }, indent=2))


def capture_frames(video, marks: list[Mark], asset_dir: Path, a: argparse.Namespace) -> list[fr.Frame]:
    duration = float(video.info.get("duration") or 0)
    low = pick_video_format(video, 360)
    hi = pick_video_format(video, a.max_height)
    if not low or not hi:
        log("no video stream found; skipping frames")
        return []

    with tempfile.TemporaryDirectory(prefix="video2raw-") as tmpd:
        tmp = Path(tmpd)
        log(f"downloading low-res copy for detection ({low.get('height')}p, temporary)")
        low_file = download_format(video, low, tmp, a.cookies_from_browser)

        log(f"detecting slide/scene changes (every {a.sample_every:g}s)")
        samples = fr.sample(low_file, a.sample_every)
        views = fr.detect_views(samples, a.sample_every, a.threshold)
        cands = list(views)
        for t in fr.gap_fill_times([v.t for v in views], duration, a.max_gap):
            cands.append(fr.Frame(t=t, reason="gap", thumb=fr.thumb_at(samples, t, a.sample_every)))
        for m in marks:
            if m.kind == "slide":
                cands.append(fr.Frame(t=m.t, reason="mark", thumb=fr.thumb_at(samples, m.t, a.sample_every)))
        kept = fr.dedupe(cands, a.threshold)
        log(f"candidates: {len(views)} views + {len(cands) - len(views)} gap/mark -> {len(kept)} after dedupe")
        if len(kept) > a.max_frames:
            marked = [f for f in kept if f.reason == "mark"]
            rest = [f for f in kept if f.reason != "mark"]
            step = len(rest) / max(1, a.max_frames - len(marked))
            rest = [rest[int(i * step)] for i in range(a.max_frames - len(marked))]
            kept = sorted(marked + rest, key=lambda f: f.t)
            log(f"capped to {len(kept)} frames (--max-frames)")

        # High-res grabs: seek the remote stream; on failure download once and seek locally.
        asset_dir.mkdir(parents=True, exist_ok=True)
        src, headers = hi["url"], hi.get("http_headers")
        log(f"grabbing {len(kept)} frames at {hi.get('height')}p")
        for f in kept:
            out = asset_dir / frame_name(f.t)
            ok = fr.grab_frame(src, f.t, out, headers)
            if not ok and src.startswith("http"):
                log("remote seek failed; downloading high-res copy (temporary)")
                src, headers = str(download_format(video, hi, tmp, a.cookies_from_browser)), None
                ok = fr.grab_frame(src, f.t, out)
            if not ok:
                ok = fr.grab_frame(str(low_file), f.t, out)  # last resort: low-res
            f.path = out if ok else None
        return [f for f in kept if f.path]


# ---------------------------------------------------------------- prune


def cmd_prune(a: argparse.Namespace) -> None:
    """Remove frames (by HH-MM-SS name) from a freshly captured source: deletes images and their embeds."""
    md = Path(a.source)
    text = md.read_text()
    fm = re.search(r"^frames_dir: (.+)$", text, re.M)
    if not fm:
        raise SystemExit("Not a video2raw source (no frames_dir in frontmatter)")
    vault = find_vault(md.resolve().parent)
    removed = 0
    for name in a.frames:
        name = name.removesuffix(".jpg")
        img = vault / fm.group(1).strip() / f"{name}.jpg"
        pat = re.compile(rf"^!\[\[[^\]]*/{re.escape(name)}\.jpg\]\]\n\n?", re.M)
        text, n = pat.subn("", text)
        if img.exists():
            img.unlink()
        removed += bool(n)
    count = len(re.findall(r"!\[\[[^\]]+\.jpg\]\]", text))
    text = re.sub(r"^frames: \d+$", f"frames: {count}", text, count=1, flags=re.M)
    md.write_text(text)
    print(json.dumps({"removed": removed, "frames_left": count}))


# ---------------------------------------------------------------- main


def main() -> None:
    ap = argparse.ArgumentParser(prog="video2raw", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    add = sub.add_parser("add", help="Capture a video into raw/<line>/")
    add.add_argument("url")
    add.add_argument("--line", required=True, help="Line of investigation (raw/<line>/ folder)")
    add.add_argument("--vault", help="Vault root (default: search upward from cwd)")
    add.add_argument("--mark", action="append", help="TIME=slide | TIME=quote | TIME=note:text (repeatable)")
    add.add_argument("--marks", help="JSON file: [{t, type, text}]")
    add.add_argument("--lang", action="append", help="Preferred caption language(s), default: video language, then en")
    add.add_argument("--whisper", action="store_true", help="Ignore captions, always transcribe with Whisper")
    add.add_argument("--whisper-model", default="large-v3-turbo", help="faster-whisper model: large-v3-turbo (default, ~1.6 GB), small, medium, large-v3")
    add.add_argument("--no-frames", action="store_true")
    add.add_argument("--threshold", type=float, default=0.05, help="Fraction of pixels that must change for a new view (lower = more frames)")
    add.add_argument("--sample-every", type=float, default=2.0, help="Seconds between detection samples")
    add.add_argument("--max-gap", type=float, default=180, help="Add a frame if no scene change for this many seconds (0 = off)")
    add.add_argument("--max-frames", type=int, default=60)
    add.add_argument("--max-height", type=int, default=1080)
    add.add_argument("--cookies-from-browser", help="e.g. chrome, firefox, safari (age-restricted/members-only videos)")
    add.add_argument("--force", action="store_true", help="Overwrite an existing capture")
    add.set_defaults(func=cmd_add)

    pr = sub.add_parser("prune", help="Remove low-value frames from a fresh capture")
    pr.add_argument("source", help="Path to the captured .md")
    pr.add_argument("frames", nargs="+", help="Frame names, e.g. 00-12-34")
    pr.set_defaults(func=cmd_prune)

    a = ap.parse_args()
    a.func(a)
