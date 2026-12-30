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


def dedupe(frames: list[Frame], threshold: float, blockers: list[np.ndarray] | None = None) -> list[Frame]:
    """Keep frames unlike every kept frame.

    Marked frames go first and always stay, so an automatic frame of the same view is dropped
    in their favour. Blank frames go, and so does any automatic frame that looks like a
    blocker (a slide the user marked "ignore").
    """
    blockers = blockers or []
    kept: list[Frame] = []
    for f in sorted(frames, key=lambda x: (x.reason != "mark", x.t)):
        if f.reason != "mark":
            if f.thumb is None or is_blank(f.thumb):
                continue
            if any(changed(f.thumb, b) <= threshold for b in blockers):
                continue
            if any(k.thumb is not None and changed(f.thumb, k.thumb) <= threshold for k in kept):
                continue
        kept.append(f)
    return sorted(kept, key=lambda x: x.t)


def coarse(thumbs: np.ndarray) -> np.ndarray:
    """256x144 thumbnails -> 32x18 block means. Small movements (people talking) vanish at this scale."""
    n = thumbs.shape[0]
    return thumbs.reshape(n, H // 8, 8, W // 8, 8).mean(axis=(2, 4))


FACE_MODEL = Path(__file__).parent / "models" / "face_detection_yunet_2023mar.onnx"  # YuNet, MIT (opencv_zoo)


def largest_face(path: Path, t: float, detector) -> float:
    """Height of the largest face in the frame at t, as a fraction of the frame height."""
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(path), "-frames:v", "1",
           "-vf", "scale=640:360", "-pix_fmt", "bgr24", "-f", "rawvideo", "-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    if len(raw) != 640 * 360 * 3:
        return 0.0
    _, faces = detector.detect(np.frombuffer(raw, np.uint8).reshape(360, 640, 3).copy())
    return max((float(f[3]) for f in faces), default=0.0) / 360 if faces is not None else 0.0


def filter_people_shots(low_res: Path, frames: list[Frame], min_face: float = 0.17, max_diff: float = 8.0) -> tuple[list[Frame], int]:
    """Drop camera shots of people (podcasts, interviews), keeping one frame per camera angle.

    A frame is a people shot when its largest face is at least `min_face` of the frame height.
    Measured on a conference talk and a podcast (2026-12-29): slides with a speaker inset and
    screen shares with a picture-in-picture have faces of 0.06-0.13; camera shots 0.20-0.24.
    Of similar people shots (same angle, compared at 32x18) only the first is kept, as context
    for who is talking (reason "shot"). Marked frames are never touched.
    Returns the filtered frames and how many were dropped.
    """
    import cv2

    detector = cv2.FaceDetectorYN.create(str(FACE_MODEL), "", (640, 360), 0.7)
    out: list[Frame] = []
    reps: list[np.ndarray] = []
    dropped = 0
    for f in frames:
        if f.reason == "mark" or f.thumb is None:
            out.append(f)
            continue
        if largest_face(low_res, f.t, detector) < min_face:
            out.append(f)
            continue
        c = coarse(f.thumb[None])[0]
        if any(np.abs(c - r).mean() < max_diff for r in reps):
            dropped += 1
            continue
        reps.append(c)
        f.reason = "shot"
        out.append(f)
    return out, dropped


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
    if src.startswith("http"):
        cmd += ["-rw_timeout", "30000000"]  # 30 s without data: give up instead of hanging
        if headers:
            cmd += ["-headers", "".join(f"{k}: {v}\r\n" for k, v in headers.items())]
    cmd += [
        "-ss", f"{t:.2f}", "-i", src, "-frames:v", "1",
        "-vf", "scale=out_range=full,format=yuvj420p", "-q:v", "2", str(out),
    ]
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        return False
    return res.returncode == 0 and out.exists() and out.stat().st_size > 0
