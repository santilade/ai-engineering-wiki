"""Key-frame detection and extraction with ffmpeg + numpy.

Detection: sample a low-res copy every few seconds as tiny grayscale images and keep a
sample when (a) enough pixels differ from the current "view" and (b) the picture is stable
(not mid-transition or mid-animation). Then drop views that match an earlier kept view,
because slides often reappear after a cut to the speaker.

This beats ffmpeg's global scene score on conference recordings, where the slide is an
inset next to a speaker cam and a slide change moves only a fraction of the frame.

Extraction: final frames are grabbed at high resolution by seeking into the remote stream,
with a temporary high-res download as fallback.
"""

from __future__ import annotations

import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path

import numpy as np

W, H = 256, 144
PIXEL_DELTA = 24  # grey levels a pixel must change by to count as changed


@dataclass
class Frame:
    t: float
    reason: str  # scene | gap | mark
    thumb: np.ndarray | None = None
    path: Path | None = None


def require_ffmpeg() -> None:
    if not shutil.which("ffmpeg"):
        raise SystemExit("ffmpeg not found. Install it (macOS: brew install ffmpeg).")


def sample(low_res: Path, every_s: float) -> np.ndarray:
    """All samples as an (n, H, W) int16 array, one per `every_s` seconds."""
    cmd = [
        "ffmpeg", "-v", "error", "-i", str(low_res),
        "-vf", f"fps=1/{every_s},scale={W}:{H},format=gray", "-f", "rawvideo", "-",
    ]
    res = subprocess.run(cmd, capture_output=True)
    if res.returncode != 0:
        raise RuntimeError(f"ffmpeg sampling failed:\n{res.stderr.decode()[-2000:]}")
    return np.frombuffer(res.stdout, np.uint8).reshape(-1, H, W).astype(np.int16)


def changed(a: np.ndarray, b: np.ndarray) -> float:
    """Fraction of pixels that changed noticeably between two thumbnails."""
    return float((np.abs(a - b) > PIXEL_DELTA).mean())


def is_blank(thumb: np.ndarray) -> bool:
    return float(thumb.std()) < 6


def detect_views(samples: np.ndarray, every_s: float, threshold: float) -> list[Frame]:
    out: list[Frame] = []
    if len(samples) == 0:
        return out
    rep = samples[0]
    out.append(Frame(t=0.0, reason="scene", thumb=rep))
    for i in range(1, len(samples) - 1):
        cur = samples[i]
        if changed(cur, rep) > threshold and changed(cur, samples[i + 1]) < threshold / 2:
            rep = cur
            out.append(Frame(t=i * every_s, reason="scene", thumb=cur))
    return out


def dedupe(frames: list[Frame], threshold: float) -> list[Frame]:
    """Keep frames unlike every kept frame. Blank frames go; marked frames always stay."""
    kept: list[Frame] = []
    for f in sorted(frames, key=lambda x: x.t):
        if f.reason != "mark":
            if f.thumb is None or is_blank(f.thumb):
                continue
            if any(k.thumb is not None and changed(f.thumb, k.thumb) <= threshold for k in kept):
                continue
        kept.append(f)
    return kept


def thumb_at(samples: np.ndarray, t: float, every_s: float) -> np.ndarray:
    return samples[min(len(samples) - 1, max(0, round(t / every_s)))]


def gap_fill_times(times: list[float], duration: float, max_gap: float) -> list[float]:
    """Extra sample times so no stretch longer than max_gap has zero frames (talking heads, whiteboards)."""
    if max_gap <= 0 or duration <= 0:
        return []
    anchors = sorted([0.0, *times, duration])
    extra = []
    for a, b in zip(anchors, anchors[1:]):
        n = int((b - a) // max_gap)
        extra += [a + (i + 1) * (b - a) / (n + 1) for i in range(n)]
    return [t for t in extra if 2 < t < duration - 2]


def grab_frame(src: str, t: float, out: Path, headers: dict | None = None) -> bool:
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]
    if headers and src.startswith("http"):
        cmd += ["-headers", "".join(f"{k}: {v}\r\n" for k, v in headers.items())]
    cmd += [
        "-ss", f"{t:.2f}", "-i", src, "-frames:v", "1",
        "-vf", "scale=out_range=full,format=yuvj420p", "-q:v", "2", str(out),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    return res.returncode == 0 and out.exists() and out.stat().st_size > 0
