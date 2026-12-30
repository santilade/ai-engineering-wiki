"""Capture many videos one at a time, politely.

YouTube's bot protection blocks bursts of requests ("Sign in to confirm you're not a bot").
A capture is already slow (1.5-3 min), so running videos one after another with a pause
between them stays far below what triggers it. If a block happens anyway, the batch backs
off (30 min, then 60, ...), retries the same video, and stops cleanly after repeated blocks
instead of making it worse. Progress is saved after every video, so a stopped batch resumes.

List file: one video per line, `URL [line]`; blank lines and `#` comments are ignored.
State file: `<list>.state.json` next to the list (or --state).
"""

from __future__ import annotations

import json
import random
import re
import time
from datetime import datetime
from pathlib import Path

BLOCK_MARKERS = (
    "confirm you’re not a bot",
    "confirm you're not a bot",
    "http error 429",
    "too many requests",
    "rate-limit",
    "rate limit",
)


def is_blocked(message: str) -> bool:
    m = message.lower()
    return any(k in m for k in BLOCK_MARKERS)


def video_key(url: str) -> str:
    m = re.search(r"(?:v=|youtu\.be/|shorts/|live/|embed/)([A-Za-z0-9_-]{11})", url)
    return m.group(1) if m else url.strip()


def read_list(path: Path, default_line: str | None) -> list[tuple[str, str]]:
    items = []
    for n, raw in enumerate(path.read_text().splitlines(), 1):
        if raw.strip().startswith("#"):
            continue
        text = re.sub(r"\s+#.*$", "", raw).strip()  # trailing comment
        if not text:
            continue
        parts = text.split()
        url = parts[0]
        line = parts[1] if len(parts) > 1 else default_line
        if not line:
            raise SystemExit(f"{path}:{n}: no line given for {url} (add it after the URL or pass --line)")
        items.append((url, line))
    return items


def fmt_dur(s: float) -> str:
    s = int(s)
    return f"{s // 3600}h{(s % 3600) // 60:02d}m" if s >= 3600 else f"{s // 60}m{s % 60:02d}s"


def run_batch(a, add_parser, cmd_add, log) -> int:
    """Returns the process exit code: 0 done, 2 stopped because of repeated blocks, 130 interrupted."""
    from . import source

    source.REQUEST_SLEEP = a.request_sleep
    list_path = Path(a.list)
    state_path = Path(a.state) if a.state else list_path.with_name(list_path.name + ".state.json")
    state: dict = json.loads(state_path.read_text()) if state_path.exists() else {}

    def save():
        state_path.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n")

    def mark(key, url, line, status, **extra):
        state[key] = {"url": url, "line": line, "status": status, "at": datetime.now().isoformat(timespec="seconds"), **extra}
        save()

    items = read_list(list_path, a.line)
    pending = [(u, l) for u, l in items if state.get(video_key(u), {}).get("status") not in ("done", "skipped")]
    if a.skip_failed:
        pending = [(u, l) for u, l in pending if state.get(video_key(u), {}).get("status") != "failed"]
    if a.limit:
        pending = pending[: a.limit]
    log(f"batch: {len(items)} in list, {len(items) - len(pending)} already handled, {len(pending)} to capture "
        f"(pause {a.pause:g}s + jitter, backoff {a.backoff:g}s, stop after {a.max_blocks} blocks in a row)")

    started = time.time()
    blocks = 0
    i = 0
    try:
        while i < len(pending):
            url, line = pending[i]
            key = video_key(url)
            log(f"[{i + 1}/{len(pending)}] {url} -> raw/{line}/")
            argv = ["add", url, "--line", line, *(["--vault", a.vault] if a.vault else []), *a.passthrough]
            t0 = time.time()
            status, info = "failed", {}
            try:
                result = cmd_add(add_parser.parse_args(argv[1:]))
                status, info = "done", {"source": result["source"], "frames": result["frames"], "title": result["title"]}
            except SystemExit as e:
                msg = str(e)
                if msg.startswith("Already captured"):
                    status, info = "skipped", {"reason": msg}
                elif is_blocked(msg):
                    status, info = "blocked", {"error": msg[:300]}
                else:
                    status, info = "failed", {"error": msg[:300]}
            except Exception as e:  # yt-dlp DownloadError and friends
                msg = f"{type(e).__name__}: {e}"
                status, info = ("blocked" if is_blocked(msg) else "failed"), {"error": msg[:300]}

            if status == "blocked":
                blocks += 1
                mark(key, url, line, "blocked", **info)
                if blocks >= a.max_blocks:
                    log(f"blocked by YouTube {blocks} times in a row: stopping. Resume later with the same command.")
                    return 2
                wait = min(a.backoff * 2 ** (blocks - 1), 4 * 3600)
                log(f"blocked by YouTube ({blocks}/{a.max_blocks}); waiting {fmt_dur(wait)} before retrying the same video")
                time.sleep(wait)
                continue  # retry same item

            blocks = 0
            mark(key, url, line, status, seconds=round(time.time() - t0), **info)
            log(f"  {status} in {fmt_dur(time.time() - t0)}" + (f": {info.get('error') or info.get('reason')}" if status != "done" else f": {info['source']}"))
            i += 1
            if status == "done" and i < len(pending):
                wait = a.pause + random.uniform(0, a.pause * 0.5)
                log(f"  pausing {fmt_dur(wait)}")
                time.sleep(wait)
    except KeyboardInterrupt:
        log("interrupted; progress saved, run the same command to resume")
        return 130
    finally:
        counts: dict[str, int] = {}
        for v in state.values():
            counts[v["status"]] = counts.get(v["status"], 0) + 1
        print(json.dumps({
            "state_file": str(state_path),
            "elapsed": fmt_dur(time.time() - started),
            "counts": counts,
            "captured": [v["source"] for v in state.values() if v["status"] == "done"],
            "failed": {k: v.get("error") for k, v in state.items() if v["status"] == "failed"},
        }, indent=2, ensure_ascii=False))
    log("batch finished")
    return 0
