"""Turn transcript pieces, chapters, frames and marks into one raw-source markdown file."""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date

from .frames import Frame
from .source import Piece, Transcript, Video

MAX_PARAGRAPH_S = 60
SOFT_PARAGRAPH_S = 25


@dataclass
class Mark:
    t: float
    kind: str  # slide | quote | note
    text: str = ""  # quote: the selected transcript text; note: the note itself
    t_end: float | None = None  # quote: end of the selected passage
    note: str = ""  # optional note on a slide or quote
    flag: str | None = None  # important | ignore

    @property
    def ignored(self) -> bool:
        return self.flag == "ignore"

    def label(self) -> str:
        span = f"{hms(self.t)}–{hms(self.t_end)}" if self.t_end and self.t_end - self.t >= 1 else hms(self.t)
        return span

    def note_lines(self) -> list[str]:
        note = self.note.strip()
        if not note or note.lower() in ("this is important", "ignore this"):
            return []
        return [f"> My note: {note}"]


def hms(t: float, sep: str = ":") -> str:
    t = int(t)
    h, m, s = t // 3600, (t % 3600) // 60, t % 60
    return f"{h:02d}{sep}{m:02d}{sep}{s:02d}" if h else f"{m:02d}{sep}{s:02d}"


def frame_name(t: float) -> str:
    t = int(t)
    return f"{t // 3600:02d}-{(t % 3600) // 60:02d}-{t % 60:02d}.jpg"


def slugify(text: str, max_len: int = 60) -> str:
    text = re.sub(r"[^\w\s-]", "", text.lower(), flags=re.UNICODE)
    text = re.sub(r"[\s_-]+", "-", text).strip("-")
    return text[:max_len].rstrip("-") or "untitled"


def _yaml_str(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def _join(pieces: list[Piece]) -> str:
    text = " ".join(p.text for p in pieces)
    text = re.sub(r"\s+([,.!?;:])", r"\1", text)
    text = re.sub(r"\[\s*(music|applause|laughter)\s*\]", r"[\1]", text, flags=re.I)
    return re.sub(r"\s+", " ", text).strip()


def paragraphs(pieces: list[Piece], breaks: list[float]) -> list[tuple[float, str]]:
    """Group pieces into paragraphs. Hard breaks at chapters/frames/marks; soft breaks at sentence ends."""
    breaks = sorted(set(breaks))
    out: list[tuple[float, str]] = []
    cur: list[Piece] = []
    bi = 0
    for p in pieces:
        hard = False
        while bi < len(breaks) and breaks[bi] <= p.t:
            hard = True
            bi += 1
        if cur:
            span = p.t - cur[0].t
            ends_sentence = cur[-1].text.rstrip().endswith((".", "?", "!"))
            if hard or span >= MAX_PARAGRAPH_S or (span >= SOFT_PARAGRAPH_S and ends_sentence):
                out.append((cur[0].t, _join(cur)))
                cur = []
        cur.append(p)
    if cur:
        out.append((cur[0].t, _join(cur)))
    return out


def render(
    video: Video,
    transcript: Transcript,
    frames: list[Frame],
    marks: list[Mark],
    asset_dir_rel: str,
    line: str,
) -> str:
    info = video.info
    published = info.get("upload_date")
    published = f"{published[:4]}-{published[4:6]}-{published[6:]}" if published else ""
    slide_marks = [m for m in marks if m.kind == "slide" and not m.ignored]

    fm = [
        "---",
        f"title: {_yaml_str(video.title)}",
        f"url: {video.url}",
        f"channel: {_yaml_str(info.get('channel') or info.get('uploader') or '')}",
        f"channel_url: {info.get('channel_url') or info.get('uploader_url') or ''}",
        f"published: {published}",
        f"captured: {date.today().isoformat()}",
        f"duration: {hms(info.get('duration') or 0)}",
        f"language: {transcript.language}",
        f"transcript_source: {transcript.source}",
        f"frames: {len(frames)}",
        f"frames_dir: {asset_dir_rel}",
        f"marks: {len(marks)}",
        f"line: {line}",
        "generator: video2raw",
        "---",
        "",
    ]

    body: list[str] = []
    desc = (info.get("description") or "").strip()
    if desc:
        body += ["## Description", "", *[f"> {l}" if l else ">" for l in desc.splitlines()], ""]
    if video.chapters:
        body += ["## Chapters", ""]
        body += [f"- {hms(c['start_time'])} {c['title']}" for c in video.chapters]
        body += [""]

    if transcript.source == "auto-captions":
        body += [
            "> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.",
            "",
        ]
    body += ["## Transcript", ""]

    chapter_starts = [float(c["start_time"]) for c in video.chapters]
    breaks = chapter_starts + [f.t for f in frames] + [m.t for m in marks if m.kind in ("note", "quote")]
    paras = paragraphs(transcript.pieces, breaks)

    # Interleave: events (chapter heading, frame, marks) are emitted before the first paragraph at/after them.
    events: list[tuple[float, int, str]] = []
    for c in video.chapters:
        events.append((float(c["start_time"]), 0, f"### {hms(c['start_time'])} {c['title']}\n"))
    for f in frames:
        embed = f"![[{asset_dir_rel}/{f.path.name}]]"
        mark = next((m for m in slide_marks if abs(m.t - f.t) < 0.05), None) if f.reason == "mark" else None
        if mark:
            lines = [f"> [!important] Marked slide ({hms(mark.t)})", f"> {embed}", *mark.note_lines()]
            events.append((f.t, 1, "\n".join(lines) + "\n"))
        else:
            events.append((f.t, 1, f"{embed}\n"))
    for m in marks:
        if m.kind == "note":
            events.append((m.t, 2, f"> [!note] My note ({hms(m.t)})\n> {m.text}\n"))
        elif m.kind == "quote":
            if m.ignored:
                head = f"> [!ignore] Marked to ignore ({m.label()})"
            else:
                head = f"> [!important] Marked quote ({m.label()})"
            body_lines = [head]
            if m.text.strip():
                body_lines.append(f"> \"{' '.join(m.text.split())}\"")
            body_lines += m.note_lines()
            events.append((m.t, 3, "\n".join(body_lines) + "\n"))
    events.sort(key=lambda e: (e[0], e[1]))

    ei = 0
    for t, text in paras:
        while ei < len(events) and events[ei][0] <= t + 0.5:
            body.append(events[ei][2])
            ei += 1
        stamp = hms(t)
        link = video.link_at(t)
        head = f"**[{stamp}]({link})**" if link else f"**[{stamp}]**"
        body.append(f"{head} {text}\n")
    while ei < len(events):
        body.append(events[ei][2])
        ei += 1

    return "\n".join(fm + body).rstrip() + "\n"
