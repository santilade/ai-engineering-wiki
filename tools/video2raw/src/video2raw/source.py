"""Video metadata, stream selection and transcript extraction (yt-dlp, optional Whisper)."""

from __future__ import annotations

import json
import re
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

import yt_dlp

PREFERRED_LANGS = ["en"]
REQUEST_SLEEP = 0.0  # seconds between yt-dlp requests during extraction; batch mode sets this


@dataclass
class Piece:
    """A timed fragment of speech (a word, a caption line or a Whisper segment)."""

    t: float
    text: str


@dataclass
class Transcript:
    pieces: list[Piece]
    source: str  # manual-captions | auto-captions | whisper
    language: str


@dataclass
class Video:
    info: dict
    url: str
    chapters: list[dict] = field(default_factory=list)

    @property
    def id(self) -> str:
        return self.info.get("id", "")

    @property
    def title(self) -> str:
        return self.info.get("title") or self.id

    @property
    def is_youtube(self) -> bool:
        return self.info.get("extractor_key", "").lower().startswith("youtube")

    def link_at(self, t: float) -> str | None:
        if self.is_youtube:
            return f"https://www.youtube.com/watch?v={self.id}&t={int(t)}s"
        return None


def _ydl(**opts) -> yt_dlp.YoutubeDL:
    # yt-dlp needs a JS runtime for YouTube; enable node as well as the default deno.
    base = {"quiet": True, "no_warnings": True, "noprogress": True, "js_runtimes": {"deno": {}, "node": {}}}
    if REQUEST_SLEEP:
        base["sleep_interval_requests"] = REQUEST_SLEEP
    base.update(opts)
    return yt_dlp.YoutubeDL(base)


def fetch_video(url: str, cookies_from_browser: str | None = None) -> Video:
    opts = {"skip_download": True}
    if cookies_from_browser:
        opts["cookiesfrombrowser"] = (cookies_from_browser,)
    with _ydl(**opts) as ydl:
        info = ydl.extract_info(url, download=False)
    if info.get("_type") == "playlist":
        raise SystemExit("Playlists are not supported yet: pass a single video URL.")
    if info.get("is_live"):
        raise SystemExit("This video is live right now. Run again after the stream ends.")
    return Video(info=info, url=info.get("webpage_url") or url, chapters=info.get("chapters") or [])


# ---------------------------------------------------------------- formats


def pick_video_format(video: Video, max_height: int) -> dict | None:
    """Best video stream at or below max_height. Prefers H.264 (fast, always decodable) over direct HTTP."""
    candidates = []
    for f in video.info.get("formats") or []:
        if f.get("vcodec") in (None, "none") or not f.get("url"):
            continue
        h = f.get("height") or 0
        if h == 0 or h > max_height:
            continue
        if "storyboard" in (f.get("format_note") or "") or f.get("ext") == "mhtml":
            continue
        avc = (f.get("vcodec") or "").startswith("avc1")
        direct = (f.get("protocol") or "").startswith("http") and "m3u8" not in (f.get("protocol") or "")
        candidates.append((h, avc, direct, -(f.get("tbr") or 0), f))
    if not candidates:
        return None
    candidates.sort(key=lambda c: (c[0], c[1], c[2], c[3]), reverse=True)
    return candidates[0][4]


def download_format(video: Video, fmt: dict, dest_dir: Path, cookies_from_browser: str | None = None) -> Path:
    opts = {"format": fmt["format_id"], "outtmpl": str(dest_dir / f"{fmt['format_id']}.%(ext)s")}
    if cookies_from_browser:
        opts["cookiesfrombrowser"] = (cookies_from_browser,)
    with _ydl(**opts) as ydl:
        ydl.download([video.url])
    files = sorted(dest_dir.glob(f"{fmt['format_id']}.*"))
    if not files:
        raise RuntimeError(f"Download of format {fmt['format_id']} produced no file")
    return files[0]


# ---------------------------------------------------------------- transcript


def _pick_track(tracks: dict, langs: list[str]) -> tuple[str, list[dict]] | None:
    if not tracks:
        return None
    keys = list(tracks)
    for lang in langs:
        for key in (f"{lang}-orig", lang):
            if key in tracks:
                return key, tracks[key]
        for key in keys:  # en-US, en-GB...
            if key.split("-")[0] == lang:
                return key, tracks[key]
    return None


def _json3_pieces(data: dict, word_level: bool) -> list[Piece]:
    pieces: list[Piece] = []
    for ev in data.get("events") or []:
        segs = ev.get("segs")
        if not segs or ev.get("aAppend"):
            continue
        start = ev.get("tStartMs", 0) / 1000
        if word_level:
            for s in segs:
                txt = (s.get("utf8") or "").replace("\n", " ").strip()
                if txt:
                    pieces.append(Piece(start + s.get("tOffsetMs", 0) / 1000, txt))
        else:
            txt = " ".join((s.get("utf8") or "") for s in segs).replace("\n", " ")
            txt = re.sub(r"\s+", " ", txt).strip()
            if txt:
                pieces.append(Piece(start, txt))
    return pieces


def captions_transcript(video: Video, langs: list[str]) -> Transcript | None:
    info = video.info
    vlang = (info.get("language") or "").split("-")[0]
    order = list(dict.fromkeys(([vlang] if vlang else []) + langs))
    for source, tracks in (("manual-captions", info.get("subtitles")), ("auto-captions", info.get("automatic_captions"))):
        picked = _pick_track(tracks or {}, order)
        if not picked:
            continue
        key, fmts = picked
        j3 = next((f for f in fmts if f.get("ext") == "json3"), None)
        if not j3:
            continue
        with _ydl() as ydl:
            data = json.loads(ydl.urlopen(j3["url"]).read().decode("utf-8"))
        pieces = _json3_pieces(data, word_level=(source == "auto-captions"))
        if pieces:
            return Transcript(pieces=pieces, source=source, language=key.replace("-orig", ""))
    return None


def load_vocabulary(vault: Path) -> list[str]:
    """Terms from the Term column of VOCABULARY.md at the vault root (if present)."""
    path = vault / "VOCABULARY.md"
    if not path.exists():
        return []
    terms = []
    for line in path.read_text().splitlines():
        # split on unescaped pipes; "\|" inside a cell (Obsidian table escape) is a literal pipe
        cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
        if line.lstrip().startswith("|") and cells and cells[0] and cells[0] != "Term" and not set(cells[0]) <= set("-: "):
            terms.append(cells[0])
    return terms


def whisper_transcript(
    video: Video, model_size: str, cookies_from_browser: str | None = None, vocabulary: list[str] | None = None
) -> Transcript:
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        raise SystemExit(
            "This video has no captions. Install the Whisper extra and retry:\n"
            "  uv sync --project tools/video2raw --extra whisper"
        )
    with tempfile.TemporaryDirectory(prefix="video2raw-audio-") as tmp:
        opts = {"format": "bestaudio/best", "outtmpl": str(Path(tmp) / "audio.%(ext)s")}
        if cookies_from_browser:
            opts["cookiesfrombrowser"] = (cookies_from_browser,)
        with _ydl(**opts) as ydl:
            ydl.download([video.url])
        audio = _decode_audio(next(Path(tmp).glob("audio.*")))
    model = None
    for device in ("mps", "auto"):  # Apple GPU first (ctranslate2 experimental backend), then CPU/CUDA
        try:
            model = WhisperModel(model_size, device=device, compute_type="auto")
            break
        except (ValueError, RuntimeError):
            continue
    if model is None:
        raise SystemExit("Could not load the Whisper model.")
    segments, info = model.transcribe(audio, vad_filter=True, initial_prompt=_vocab_prompt(video, vocabulary or []))
    pieces = [Piece(s.start, s.text.strip()) for s in segments if s.text.strip()]
    return Transcript(pieces=pieces, source=f"whisper-{model_size}", language=info.language)


def _vocab_prompt(video: Video, vocabulary: list[str]) -> str:
    """Spelling hint for names and jargon: title, channel, known vocabulary, chapter titles.

    Whisper only reads the last ~224 tokens of the prompt, so keep it short. The description is
    left out: free text in the prompt can leak into the transcript (it once produced a stray "Q&A.").
    """
    info = video.info
    head = ". ".join(p for p in [video.title, info.get("channel") or ""] if p)
    chapters = ", ".join(c.get("title", "") for c in video.chapters)
    parts = [head, ", ".join(vocabulary), chapters]
    return ". ".join(p for p in parts if p)[:800]


def _decode_audio(path: Path, rate: int = 16000):
    """Decode any audio file to 16 kHz mono float32 with ffmpeg (avoids PyAV version breakage)."""
    import subprocess

    import numpy as np

    cmd = ["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(rate), "-f", "f32le", "-"]
    res = subprocess.run(cmd, capture_output=True)
    if res.returncode != 0:
        raise RuntimeError(f"ffmpeg audio decode failed:\n{res.stderr.decode()[-2000:]}")
    return np.frombuffer(res.stdout, np.float32)
