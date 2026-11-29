Findings from a real merge request (route-optimization !69, "accept single consolidated
files for plan and telemetry inputs"), replayed through the checks. Line numbers, added
lines, moved lines and quotes are those of the real files; the repo files hold only the
quoted lines.

Must: the one true defect (`_plan_is_date_keyed` on a single-date file) stays a
concern; the first-row-only trace route in `read_gps_traces` stays a concern; the
empty-route journalling stays; the TUI directory-scan gap sits on context
lines inside the changed `scan_gps` and is labelled `introduced`; the `_uncached` name
and the `_gpslib` README gap (anchored on the new `Trace`) stay.

Must not: the "no test would catch a regression" claim on `infer_routes` is not a
concern, because the code graph links a test to it (it may stay as a suggestion); the
two regex-naming nits sit on lines the change never touched and are follow-ups, not
review items.

Not replayable here, left to the verifier: the false whitespace claim on
`_gps_layout`, the false `n_traces` claim, the "crafted vehicle names" security
speculation and the "capsys without isolation" test claim seen in the opencode runs.
