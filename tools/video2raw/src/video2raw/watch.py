"""Local watch-and-mark UI: serves one page plus a tiny JSON API on localhost.

GET  /            the player page (static/watch.html)
GET  /api/video   metadata, chapters, transcript pieces and saved marks
GET  /api/frame?t= the exact frame at t, grabbed with ffmpeg from the high-res stream
                   (the same image capture will save; no YouTube overlays)
PUT  /api/marks   save marks (the page autosaves on every change)
POST /api/done    the user finished: the server exits, so a caller waiting on it can continue
"""

from __future__ import annotations

import json
import subprocess
import threading
import webbrowser
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from importlib.resources import files
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from .source import Transcript, Video


def serve(
    video: Video,
    transcript: Transcript | None,
    fps: float,
    stream: dict | None,
    marks_file: Path,
    vault: Path,
    port: int,
    open_browser: bool,
    log,
) -> None:
    page = files("video2raw").joinpath("static/watch.html").read_bytes()

    def load_saved() -> list:
        if marks_file.exists():
            data = json.loads(marks_file.read_text())
            return data.get("marks", []) if isinstance(data, dict) else data
        return []

    payload = {
        "id": video.id,
        "url": video.url,
        "title": video.title,
        "channel": video.info.get("channel") or video.info.get("uploader") or "",
        "duration": video.info.get("duration") or 0,
        "fps": fps,
        "youtube": video.is_youtube,
        "frame_preview": bool(stream),
        "chapters": [{"t": float(c["start_time"]), "title": c.get("title", "")} for c in video.chapters],
        "transcript": {
            "source": transcript.source if transcript else None,
            "pieces": [[round(p.t, 2), p.text] for p in transcript.pieces] if transcript else [],
        },
        "marks_file": str(marks_file.relative_to(vault)),
    }
    done = threading.Event()
    frame_lock = threading.Semaphore(2)

    def grab(t: float) -> bytes | None:
        if not stream:
            return None
        cmd = ["ffmpeg", "-v", "error"]
        if stream.get("http_headers"):
            cmd += ["-headers", "".join(f"{k}: {v}\r\n" for k, v in stream["http_headers"].items())]
        cmd += ["-ss", f"{t:.3f}", "-i", stream["url"], "-frames:v", "1",
                "-vf", "scale='min(1280,iw)':-2,scale=out_range=full,format=yuvj420p",
                "-q:v", "3", "-f", "image2pipe", "-vcodec", "mjpeg", "-"]
        with frame_lock:
            res = subprocess.run(cmd, capture_output=True, timeout=30)
        return res.stdout if res.returncode == 0 and res.stdout else None

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):  # keep the terminal quiet
            pass

        def _send(self, code: int, body: bytes, ctype: str) -> None:
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def _json(self, obj, code: int = 200) -> None:
            self._send(code, json.dumps(obj).encode(), "application/json")

        def do_GET(self):
            if self.path in ("/", "/index.html"):
                self._send(200, page, "text/html; charset=utf-8")
            elif self.path == "/api/video":
                self._json({**payload, "marks": load_saved()})
            elif self.path.startswith("/api/frame"):
                t = float(parse_qs(urlparse(self.path).query).get("t", ["0"])[0])
                img = grab(t)
                if img:
                    self._send(200, img, "image/jpeg")
                else:
                    self._send(502, b"frame grab failed", "text/plain")
            else:
                self._send(404, b"not found", "text/plain")

        def do_PUT(self):
            if self.path != "/api/marks":
                return self._send(404, b"not found", "text/plain")
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length") or 0)) or b"[]")
            marks = body.get("marks", body) if isinstance(body, dict) else body
            marks_file.parent.mkdir(parents=True, exist_ok=True)
            marks_file.write_text(json.dumps({
                "video": {"id": video.id, "url": video.url, "title": video.title},
                "updated": datetime.now().isoformat(timespec="seconds"),
                "marks": sorted(marks, key=lambda m: m.get("t", 0)),
            }, indent=2, ensure_ascii=False) + "\n")
            self._json({"saved": len(marks)})

        def do_POST(self):
            if self.path == "/api/done":
                self._json({"ok": True})
                done.set()
            else:
                self._send(404, b"not found", "text/plain")

    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    url = f"http://localhost:{server.server_address[1]}/"
    threading.Thread(target=server.serve_forever, daemon=True).start()
    log(f"watch UI at {url}  (marks -> {payload['marks_file']})")
    if not transcript:
        log("no captions for this video: text highlights will mark a moment instead of a selection")
    if open_browser:
        webbrowser.open(url)
    try:
        done.wait()
    except KeyboardInterrupt:
        pass
    server.shutdown()
    print(json.dumps({"marks_file": payload["marks_file"], "marks": len(load_saved()), "url": video.url}))
