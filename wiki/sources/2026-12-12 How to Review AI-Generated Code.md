---
type: source
created: 2026-12-21
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]", "[[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-00-26.jpg]]", "[[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-01-12.jpg]]", "[[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-01-42.jpg]]", "[[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-02-28.jpg]]", "[[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-03-48.jpg]]", "[[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-05-46.jpg]]", "[[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-06-08.jpg]]", "[[raw/software-factories/yk-sugi/transcript.txt]]", "[[raw/assets/software-factories/yk-sugi/01-scope-triage-200k-line-pr.png]]", "[[raw/assets/software-factories/yk-sugi/02-small-prs-vs-autonomous-loops.png]]", "[[raw/assets/software-factories/yk-sugi/03-slicing-the-watermelon.png]]", "[[raw/assets/software-factories/yk-sugi/04-pr-1567-files-changed.png]]", "[[raw/assets/software-factories/yk-sugi/05-gemini-one-shot-review-summary.png]]", "[[raw/assets/software-factories/yk-sugi/06-gemini-inline-review-comment.png]]", "[[raw/assets/software-factories/yk-sugi/07-interactive-review-file-summaries.png]]", "[[raw/assets/software-factories/yk-sugi/08-interactive-review-ranking-answer.png]]", "[[raw/assets/software-factories/yk-sugi/09-testing-md-suites.png]]", "[[raw/assets/software-factories/yk-sugi/10-testing-md-ui-e2e-suite.png]]", "[[raw/assets/software-factories/yk-sugi/11-repo-walkthrough-overview.png]]", "[[raw/assets/software-factories/yk-sugi/12-repo-walkthrough-layer-step.png]]", "[[raw/assets/software-factories/yk-sugi/13-automated-visual-qa-concept.png]]", "[[raw/assets/software-factories/yk-sugi/14-visual-qa-parallel-recording.png]]", "[[raw/assets/software-factories/yk-sugi/15-visual-qa-six-critics.png]]", "[[raw/assets/software-factories/yk-sugi/16-visual-qa-merged-bug-reports.png]]", "[[raw/assets/software-factories/yk-sugi/17-visual-qa-fix-1-top-bar-covers-score.png]]", "[[raw/assets/software-factories/yk-sugi/18-visual-qa-fix-2-dock-covers-radar.png]]", "[[raw/assets/software-factories/yk-sugi/19-visual-qa-fix-3-top-bar-blocks-text.png]]", "[[raw/assets/software-factories/yk-sugi/20-hydrogen-vs-flash-ui-bugs.png]]", "[[raw/assets/software-factories/yk-sugi/21-audio-review-site.png]]", "[[raw/assets/software-factories/yk-sugi/22-slice-from-different-angles.png]]", "[[raw/assets/software-factories/yk-sugi/23-match-verification-to-application.png]]", "[[raw/assets/software-factories/yk-sugi/24-speaker-name-card.png]]", "[[raw/assets/software-factories/yk-sugi/25-audio-review-site-summary.png]]"]
related: ["[[YK Sugi]]", "[[repo-walkthrough]]", "[[Multimodal Code Review]]", "[[Code Review Agents]]", "[[Agent Verification]]", "[[Multi-Agent Systems]]", "[[Agent Skills]]", "[[Gemini]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-review, verification, visual-communication, agent-skills]
aliases: [2026-12-21 How to Review AI-Generated Code, How to review AI-generated code (6-Step Guide)]
---

A 9-minute Google Cloud Tech video by [[YK Sugi]] (CS Dojo; Sr. DevRel Engineer, Google Cloud), "How to review AI-generated code (6-Step Guide)", published 12 Dec 2026, on how a person can review a pull request that is too large to read line by line: question the size first, then slice the review into six steps and several formats ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]). Video: https://www.youtube.com/watch?v=otF2zoef_b4

## Summary

- Sources: the video capture (manual captions, 13 frames) and the earlier supplied transcript with 25 screenshots. The screenshots show many slides the captured frames do not (the visual QA pipeline, the Hydrogen vs Flash chart, the audio site, the closing layers), so they stay embedded ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]; [[raw/software-factories/yk-sugi/transcript.txt]]).
- The six steps, from the video's chapters: (1) one-shot AI code review with Gemini PR comments (01:08), (2) interactive code review in Antigravity (02:02), (3) reviewing test suites with a TESTING.md (03:07), (4) multimodal review with the repo-walkthrough skill (04:27), (5) automated visual QA with Gemini 4 Hydrogen critics (06:08), (6) PRs as audio reviews (07:02); before them a "Step 0" on scope, after them tests matched to the project (08:14) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]).
- Date: published 12 Dec 2026 ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]). The demo PR was merged "on Oct 9" ([[raw/assets/software-factories/yk-sugi/04-pr-1567-files-changed.png]]), and the menu bar clock in the recording reads "Mon Nov 16" ([[raw/assets/software-factories/yk-sugi/07-interactive-review-file-summaries.png]]). Inference: recorded around 16 Nov 2026. The old page used the ingest date (21 Dec) because the publication date was unknown.
- The description names the products: Gemini, Gemini 4 Hydrogen, Gemini Code Assist, Google Antigravity, Agent Development Kit, GitHub pull requests; it links the Gemini 4 Hydrogen launch blog ("Gemini 4 agentic workflows") and codelabs on Antigravity and Antigravity skills ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]).

## Key Points

### Step 0: is the PR valid at this size

- First question for a 200,000-line PR: does it need to be that long? It could be 10 PRs of 20,000 lines, or 50,000 lines with the same result (00:04–00:18; slide "Step 0 · Scope Triage: Is a 200,000-Line PR Valid?", a single monolithic PR, "hard to verify") ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]; [[raw/assets/software-factories/yk-sugi/01-scope-triage-200k-line-pr.png]]).
- Small PRs were the best practice before AI and "it is still the best practice", no matter if a person or a loop wrote the code (00:18–00:29). Slide "Step 0 · Small PRs vs. Agent Loops: Small PRs Are Still Best Practice": three files, +92 / −30 lines, "easy to verify" (00:26) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]).

![[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-00-26.jpg]]

- The reality: it is sometimes not feasible to keep PRs small (00:29) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]). The slide names "The Reality of Autonomous Loops": "Hard to Split", "High review friction" ([[raw/assets/software-factories/yk-sugi/02-small-prs-vs-autonomous-loops.png]]).

![[raw/assets/software-factories/yk-sugi/01-scope-triage-200k-line-pr.png]]

### The watermelon

- Code review is like eating a watermelon: a small PR can be eaten whole (read line by line); with a large PR "the best you can do is slice it in a few different ways" (00:49–00:54) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]).
- The four slices on the slide "Reviewing Massive PRs: Slicing the Watermelon" ("Large PRs: slice the review across 4 angles"): architecture graph, short summary and audio, what was tested, interactive and diff review (01:12) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]). The closing slide "Slice Your PR From Different Angles" words them as architecture diagram, walkthrough and QA video, podcast audio summary, interactive diff and test slices, with "Pick the Format That Works Best for You" (07:56) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]; [[raw/assets/software-factories/yk-sugi/22-slice-from-different-angles.png]]).

![[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-01-12.jpg]]

### Step 1: one-shot review

- Demo PR: `GoogleCloudPlatform/devrel-demos` number 1567, "Add repo-walkthrough", 24 files, +11,150 lines, merged (01:13, 04:50) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]; [[raw/assets/software-factories/yk-sugi/04-pr-1567-files-changed.png]]).
- One-shot review: Gemini reviews every open PR and comments on specific parts; the author or reviewer resolves the comments. "A great first step", but such systems are "often not sufficient by themselves" (01:13–01:54) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]).
- Example comment by `gemini-code-assist`: "Medium Priority", URL-encode the branch name so that names with slashes do not break the GitHub API path, with a suggested change (01:42) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]; [[raw/assets/software-factories/yk-sugi/06-gemini-inline-review-comment.png]]). Its summary also names API rate limits, `.env` parsing and a Local File Inclusion risk ([[raw/assets/software-factories/yk-sugi/05-gemini-one-shot-review-summary.png]]).

![[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-01-42.jpg]]

### Step 2: interactive review

- Give a coding agent the PR link ("I'm in the process of reviewing this PR. Can you give me a summary of each file, just a quick one-sentence summary"), then ask about any file for as many rounds as needed (02:02–03:03) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]). The demo uses Antigravity CLI (1.3.5 on the launch screen, which also announces "Introducing Gemini 4 Hydrogen") with Gemini 4 Carbon (Low) and returns 24 one-line summaries (02:08–02:28) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]; [[raw/assets/software-factories/yk-sugi/07-interactive-review-file-summaries.png]]).

![[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-02-28.jpg]]

- Follow-up example: how does `fetch_repo.py` rank files? The answer gives the rule: path score `50 - min(depth*3.5, 25)` plus keyword bonuses and minus size penalties; diffs sort by added plus deleted lines, top 24; nothing is ranked inside a file ([[raw/assets/software-factories/yk-sugi/08-interactive-review-ranking-answer.png]]).

![[raw/assets/software-factories/yk-sugi/08-interactive-review-ranking-answer.png]]

### Step 3: review the tests with a TESTING.md

- Reading tests file by file is valid. The alternative is a generated `TESTING.md` ("you don't have to call it exactly this name"): how everything was tested, how to run it yourself, and what each suite verifies (03:07–03:42) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]).
- It gives an overview; you open single tests, or ask the agent about them, when you want detail (03:52) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]).
- The demo file has "Quick Run (All Tests)" and "What Each Suite Verifies": a repository analyzer (`tests/test_fetch_repo.py`: GitHub URL normalization, architectural file ranking, grouping into layers, local analysis and `--diff` mode, Markdown export), a build pipeline with validator and TTS (`tests/test_pipeline.mjs`), and browser UI, geometry and video end to end through Playwright (03:48) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]; [[raw/assets/software-factories/yk-sugi/09-testing-md-suites.png]]; [[raw/assets/software-factories/yk-sugi/10-testing-md-ui-e2e-suite.png]]).

![[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-03-48.jpg]]

### Step 4: multimodal review, architecture walkthrough

- [[repo-walkthrough]] is a skill "for turning any code, diff, PR, or repo into an interactive visualizer and a video"; the demo PR is the one that added it (04:27–04:52) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]).
- Prompt: "Can you turn this PR, just this entire PR, into a walkthrough visualizer website and video so I can check it that way?" (05:02) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]])
- Result for the demo PR: five layers (skill and docs entry, diff and build engine, interactive graph UI, TTS audio and MP4 video, examples and test suite), six steps, and a side panel with the diff of the selected file; the top layer is README (for the human) and SKILL.md (for the agent), then the SVG graph and diff visualizer (step 2 of 6 on the frame: "Repo & Git Diff Analyzer + Cue Validator") and the `data-adk` file (05:28–05:51) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]; [[raw/assets/software-factories/yk-sugi/11-repo-walkthrough-overview.png]]; [[raw/assets/software-factories/yk-sugi/12-repo-walkthrough-layer-step.png]]).

![[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-05-46.jpg]]

### Step 5: automated visual QA

- Slide "05 · Automated Visual QA; Multimodal Code Review · Concept 2: Automate Visual QA Testing": one codebase, three human-friendly views (01 interactive architecture graph, "covered"; 02 automated visual QA, "catch layout bugs across screen sizes automatically": record screens, AI visual critics, auto-fix UI bugs; 03 podcast audio review, "up next") (06:08) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]).

![[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-06-08.jpg]]

- Pipeline: record the website in different screen sizes with Gemini 4 Hydrogen, let Hydrogen critics watch the videos and the screenshots, and send issues to the main thread, which reports or fixes them (06:08–06:36) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]).
- The slides show phone, tablet and desktop recorded in parallel; six Gemini 4 Hydrogen critics, one for video and one for stills per screen size; Gemini 4 Carbon merges the six reports ([[raw/assets/software-factories/yk-sugi/14-visual-qa-parallel-recording.png]]; [[raw/assets/software-factories/yk-sugi/15-visual-qa-six-critics.png]]; [[raw/assets/software-factories/yk-sugi/16-visual-qa-merged-bug-reports.png]]).
- Three layout bugs found and fixed in the demo: a top bar over the score, a dock over the radar, a top bar over UI text; a "Before / After" frame shows the overlapping elements fixed (06:36–06:52) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]; [[raw/assets/software-factories/yk-sugi/17-visual-qa-fix-1-top-bar-covers-score.png]]; [[raw/assets/software-factories/yk-sugi/18-visual-qa-fix-2-dock-covers-radar.png]]; [[raw/assets/software-factories/yk-sugi/19-visual-qa-fix-3-top-bar-blocks-text.png]]).

![[raw/assets/software-factories/yk-sugi/16-visual-qa-merged-bug-reports.png]]

- Vendor figure: Gemini 4 Hydrogen caught 26 of 33 UI bugs (79%) against 23 of 33 (70%) for Gemini 3.8 Flash. Footnote: "Internal test: 33 real UI bug checks on internal apps, median of 3 runs, scored by 3 blinded judges. Results may vary." ([[raw/assets/software-factories/yk-sugi/20-hydrogen-vs-flash-ui-bugs.png]])
- It does not replace the person: "You still need to click around and make sure everything is good" (06:54) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]).

### Step 6: audio

- A private skill turns a PR into a few paragraphs of summary and an audio review site with several playback speeds, for "a podcast person" (07:04–07:40) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]). The result also embedded the repo-walkthrough video, which he had not asked for (07:40) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]; [[raw/assets/software-factories/yk-sugi/21-audio-review-site.png]]).
- "Whether it's a diagram, whether it's a video, whether it's a podcast, whatever format that works best for you, find that" (08:00) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]).

### Match the tests to the project

- UI-intensive app: browser end-to-end tests. CLI app: end-to-end tests with something like tmux. Data-intensive app: tests with different types and volumes of data (08:14–09:04) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]; [[raw/assets/software-factories/yk-sugi/23-match-verification-to-application.png]]).

![[raw/assets/software-factories/yk-sugi/23-match-verification-to-application.png]]

## Entities

- [[YK Sugi]]: speaker, "Sr. DevRel Engineer, Google Cloud" ([[raw/assets/software-factories/yk-sugi/24-speaker-name-card.png]]); the description calls him "YK Sugi (CS Dojo)" and links the CS Dojo YouTube channel and the `ykdojo` accounts ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]).
- [[repo-walkthrough]]: the skill, and also the subject of the demo PR. The audio page calls it "compatible with Antigravity, Claude Code, and other agentskills.io tools" ([[raw/assets/software-factories/yk-sugi/25-audio-review-site-summary.png]]).
- [[Gemini]]: Gemini Code Assist, Gemini 4 Carbon, Gemini 4 Hydrogen, Gemini 3.8 Flash.
- Passing mentions: Google Antigravity (CLI), Agent Development Kit, Playwright, tmux, Google Cloud Tech (channel).

## Concepts

- [[Multimodal Code Review]]: the main idea of the video (steps 4 to 6).
- [[Code Review Agents]]: one-shot against interactive AI review.
- [[Agent Verification]]: visual QA and tests matched to the project.
- [[Multi-Agent Systems]]: six parallel critics and one merger.
- [[Agent Skills]]: repo-walkthrough and the private audio skill.

## Notable Quotes

- "With a large PR, the best you can do is slice it in a few different ways." (00:54)
- "These one-shot AI code review systems are great, they're often not sufficient by themselves." (01:54)
- "Whatever format that works best for you, find that." (08:00)

## Transcript Corrections

_None._ The captions are manual; only casing differs from the slides (for example "testing.md" and `TESTING.md`).

## Open Questions

- Resolved: the six steps are numbered in the video's chapters (one-shot review, interactive review, tests, repo-walkthrough, visual QA, audio); the slides also show "Step 0", "05 · Automated Visual QA" and "Layer 7" ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]; [[raw/assets/software-factories/yk-sugi/23-match-verification-to-application.png]]).
- No evidence that the walkthrough, `TESTING.md` or audio views help a person find more bugs. The only measurement is the vendor's visual QA test ([[raw/assets/software-factories/yk-sugi/20-hydrogen-vs-flash-ui-bugs.png]]).
- PR size: the split example still has 20,000 lines per PR (00:04) ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]). See [[Code Review Agents#Open Questions]].
- The spoken prompt for `fetch_repo.py` differs from the prompt on the screen with the answer, so the answer comes from another session ([[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]; [[raw/assets/software-factories/yk-sugi/08-interactive-review-ranking-answer.png]]).
