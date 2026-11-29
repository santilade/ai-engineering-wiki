The ledger holds a dismissed `design` finding whose stored `anchor_hash` was taken over lines
13-14 of `src/app.py` before they were rewritten; `repo/` holds the rewritten lines. The
reviewer raises the same finding at the same place. Because the lines changed since the
dismissal, the finding must survive as a new open finding (`must`).
