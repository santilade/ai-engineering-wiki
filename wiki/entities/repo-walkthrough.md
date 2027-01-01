---
type: entity
created: 2026-12-21
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/yk-sugi/transcript.txt]]", "[[raw/assets/software-factories/yk-sugi/04-pr-1567-files-changed.png]]", "[[raw/assets/software-factories/yk-sugi/07-interactive-review-file-summaries.png]]", "[[raw/assets/software-factories/yk-sugi/08-interactive-review-ranking-answer.png]]", "[[raw/assets/software-factories/yk-sugi/09-testing-md-suites.png]]", "[[raw/assets/software-factories/yk-sugi/10-testing-md-ui-e2e-suite.png]]", "[[raw/assets/software-factories/yk-sugi/11-repo-walkthrough-overview.png]]", "[[raw/assets/software-factories/yk-sugi/12-repo-walkthrough-layer-step.png]]", "[[raw/assets/software-factories/yk-sugi/25-audio-review-site-summary.png]]"]
related: ["[[YK Sugi]]", "[[Multimodal Code Review]]", "[[Agent Skills]]", "[[2026-12-12 How to Review AI-Generated Code]]", "[[Code Explainers]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, code-review, visual-communication]
aliases: [Repo Walkthrough]
---

repo-walkthrough is an agent skill in `GoogleCloudPlatform/devrel-demos` that turns code, a diff, a PR or a repository into an interactive architecture website and an optional narrated video, so a person can review it from another angle ([[2026-12-12 How to Review AI-Generated Code]]). The repository itself is not in the raw files; all facts come from the video.

## Details

- Location: `agents/repo-walkthrough`, added by PR 1567 (24 files, +11,150 lines, merged on Oct 9) ([[2026-12-12 How to Review AI-Generated Code]]).
- Output: a graph with 3 to 6 architecture layers (5 by default), a step-by-step tour, a side panel with code or diff, and playback controls ([[2026-12-12 How to Review AI-Generated Code]]).
- Pipeline ([[2026-12-12 How to Review AI-Generated Code]]):
  - `fetch_repo.py` reads a local folder, a git diff or a GitHub repository, ranks files and suggests layers.
  - `build_walkthrough.mjs` validates the data and builds the website or the video.
  - `generate_live_audio.mjs` makes the narration with Gemini TTS; `render_video.mjs` records the page in headless Chromium and merges the audio with ffmpeg.
- File ranking, as an agent explained it: shallow paths and entrypoint or layer keywords score higher; very small and very large files lose points; a diff sorts by changed lines and keeps the top 24 ([[2026-12-12 How to Review AI-Generated Code]]).
- Its `TESTING.md` describes three suites and what each verifies, including a Playwright check for zero overlaps in the graph ([[2026-12-12 How to Review AI-Generated Code]]).
- The on-screen summary calls it compatible with Antigravity, Claude Code and other agentskills.io tools ([[2026-12-12 How to Review AI-Generated Code]]).

## Relationships

- Demonstrated by [[YK Sugi]], who is probably its author (Inference, from the account that merged the PR); an example of [[Multimodal Code Review]] and of [[Agent Skills]] ([[2026-12-12 How to Review AI-Generated Code]]).

## Open Questions

- Inference: a diff ranking by changed lines, cut at 24 files, can hide a small but risky change in a large PR. The video does not discuss this.
