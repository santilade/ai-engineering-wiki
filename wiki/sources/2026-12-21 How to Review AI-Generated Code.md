---
type: source
created: 2026-12-21
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/yk-sugi/transcript.txt]]", "[[raw/assets/software-factories/yk-sugi/01-scope-triage-200k-line-pr.png]]", "[[raw/assets/software-factories/yk-sugi/02-small-prs-vs-autonomous-loops.png]]", "[[raw/assets/software-factories/yk-sugi/03-slicing-the-watermelon.png]]", "[[raw/assets/software-factories/yk-sugi/04-pr-1567-files-changed.png]]", "[[raw/assets/software-factories/yk-sugi/05-gemini-one-shot-review-summary.png]]", "[[raw/assets/software-factories/yk-sugi/06-gemini-inline-review-comment.png]]", "[[raw/assets/software-factories/yk-sugi/07-interactive-review-file-summaries.png]]", "[[raw/assets/software-factories/yk-sugi/08-interactive-review-ranking-answer.png]]", "[[raw/assets/software-factories/yk-sugi/09-testing-md-suites.png]]", "[[raw/assets/software-factories/yk-sugi/10-testing-md-ui-e2e-suite.png]]", "[[raw/assets/software-factories/yk-sugi/11-repo-walkthrough-overview.png]]", "[[raw/assets/software-factories/yk-sugi/12-repo-walkthrough-layer-step.png]]", "[[raw/assets/software-factories/yk-sugi/13-automated-visual-qa-concept.png]]", "[[raw/assets/software-factories/yk-sugi/14-visual-qa-parallel-recording.png]]", "[[raw/assets/software-factories/yk-sugi/15-visual-qa-six-critics.png]]", "[[raw/assets/software-factories/yk-sugi/16-visual-qa-merged-bug-reports.png]]", "[[raw/assets/software-factories/yk-sugi/17-visual-qa-fix-1-top-bar-covers-score.png]]", "[[raw/assets/software-factories/yk-sugi/18-visual-qa-fix-2-dock-covers-radar.png]]", "[[raw/assets/software-factories/yk-sugi/19-visual-qa-fix-3-top-bar-blocks-text.png]]", "[[raw/assets/software-factories/yk-sugi/20-hydrogen-vs-flash-ui-bugs.png]]", "[[raw/assets/software-factories/yk-sugi/21-audio-review-site.png]]", "[[raw/assets/software-factories/yk-sugi/22-slice-from-different-angles.png]]", "[[raw/assets/software-factories/yk-sugi/23-match-verification-to-application.png]]", "[[raw/assets/software-factories/yk-sugi/24-speaker-name-card.png]]", "[[raw/assets/software-factories/yk-sugi/25-audio-review-site-summary.png]]"]
related: ["[[YK Sugi]]", "[[repo-walkthrough]]", "[[Multimodal Code Review]]", "[[Code Review Agents]]", "[[Agent Verification]]", "[[Multi-Agent Systems]]", "[[Agent Skills]]", "[[Gemini]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-review, verification, visual-communication, agent-skills]
aliases: [How to review AI-generated code (6-Step Guide)]
---

Video by [[YK Sugi]] (Google Cloud), "How to review AI-generated code (6-Step Guide)", 9:15 long, on how a person can review a pull request that is too large to read line by line: question the size first, then slice the review into several angles and formats. The raw files are the transcript the vault owner supplied and 25 screenshots taken from the video ([[raw/software-factories/yk-sugi/transcript.txt]]).

## Summary

- Order of the video: scope triage, one-shot AI review, interactive review, test review, then three "multimodal" views (architecture walkthrough, automated visual QA, audio), and last a reminder to match the tests to the project ([[raw/software-factories/yk-sugi/transcript.txt]]).
- Date: the publication date is not in the raw files, so this page uses the ingest date. The demo PR was merged "on Oct 9" ([[raw/assets/software-factories/yk-sugi/04-pr-1567-files-changed.png]]). Inference: the video is from November 2026 or later, because the menu bar clock in the recording reads "Mon Nov 16" ([[raw/assets/software-factories/yk-sugi/07-interactive-review-file-summaries.png]]).

## Key Points

### Step 0: is the PR valid at this size

- First question for a 200,000-line PR: does it need to be that long? It could be 10 PRs of 20,000 lines, or 50,000 lines with the same result ([[raw/software-factories/yk-sugi/transcript.txt]], [[raw/assets/software-factories/yk-sugi/01-scope-triage-200k-line-pr.png]]).
- Small PRs were the best practice before AI and "it is still the best practice", no matter if a person or a loop wrote the code ([[raw/software-factories/yk-sugi/transcript.txt]]).
- The reality: it is sometimes not feasible to keep PRs small ([[raw/software-factories/yk-sugi/transcript.txt]]). The slide names "The Reality of Autonomous Loops": "Hard to Split", "High review friction" ([[raw/assets/software-factories/yk-sugi/02-small-prs-vs-autonomous-loops.png]]).

![[raw/assets/software-factories/yk-sugi/01-scope-triage-200k-line-pr.png]]

### The watermelon

- Code review is like eating a watermelon: a small PR can be eaten whole (read line by line); with a large PR "the best you can do is slice it in a few different ways" ([[raw/software-factories/yk-sugi/transcript.txt]]).
- The four slices on the slide: architecture graph, short summary and audio, what was tested, interactive and diff review ([[raw/assets/software-factories/yk-sugi/03-slicing-the-watermelon.png]]). The closing slide words them as architecture diagram, walkthrough and QA video, podcast audio summary, interactive diff and test slices, with "Pick the Format That Works Best for You" ([[raw/assets/software-factories/yk-sugi/22-slice-from-different-angles.png]]).

![[raw/assets/software-factories/yk-sugi/03-slicing-the-watermelon.png]]

### One-shot review, then interactive review

- Demo PR: `GoogleCloudPlatform/devrel-demos` number 1567, "Add repo-walkthrough", 24 files, +11,150 lines, merged ([[raw/assets/software-factories/yk-sugi/04-pr-1567-files-changed.png]]).
- One-shot review: Gemini reviews every open PR and comments on specific parts; the author or reviewer resolves the comments. "A great first step", but such systems are "often not sufficient by themselves" ([[raw/software-factories/yk-sugi/transcript.txt]]).
- Example comment by `gemini-code-assist`: "Medium Priority", URL-encode the branch name so that names with slashes do not break the GitHub API path, with a suggested change ([[raw/assets/software-factories/yk-sugi/06-gemini-inline-review-comment.png]]). Its summary also names API rate limits, `.env` parsing and a Local File Inclusion risk ([[raw/assets/software-factories/yk-sugi/05-gemini-one-shot-review-summary.png]]).
- Interactive review: give a coding agent the PR link and ask for a one-sentence summary of each file, then ask about any file for as many rounds as needed ([[raw/software-factories/yk-sugi/transcript.txt]]). The demo uses Antigravity CLI with Gemini 4 Carbon (Low) and returns 24 one-line summaries ([[raw/assets/software-factories/yk-sugi/07-interactive-review-file-summaries.png]]).
- Follow-up example: how does `fetch_repo.py` rank files? The answer gives the rule: path score `50 - min(depth*3.5, 25)` plus keyword bonuses and minus size penalties; diffs sort by added plus deleted lines, top 24; nothing is ranked inside a file ([[raw/assets/software-factories/yk-sugi/08-interactive-review-ranking-answer.png]]).

![[raw/assets/software-factories/yk-sugi/08-interactive-review-ranking-answer.png]]

### Review the tests with a TESTING.md

- Reading tests file by file is valid. The alternative is a generated `testing.md`: how everything was tested, how to run it yourself, and what each suite verifies ([[raw/software-factories/yk-sugi/transcript.txt]]).
- It gives an overview; you open single tests, or ask the agent about them, when you want detail ([[raw/software-factories/yk-sugi/transcript.txt]]).
- The demo file lists three suites: repository analyzer, build pipeline with validator and TTS, and browser UI, geometry and video end to end through Playwright ([[raw/assets/software-factories/yk-sugi/09-testing-md-suites.png]], [[raw/assets/software-factories/yk-sugi/10-testing-md-ui-e2e-suite.png]]).

![[raw/assets/software-factories/yk-sugi/09-testing-md-suites.png]]

### Multimodal review 1: architecture walkthrough

- [[repo-walkthrough]] is a skill that turns code, a diff, a PR or a repository into an interactive visualizer and a video ([[raw/software-factories/yk-sugi/transcript.txt]]).
- Prompt: "Can you turn this PR, just this entire PR, into a walkthrough visualizer website and video so I can check it that way?" ([[raw/software-factories/yk-sugi/transcript.txt]])
- Result for the demo PR: five layers (skill and docs entry, diff and build engine, interactive graph UI, TTS audio and MP4 video, examples and test suite), six steps, and a side panel with the diff of the selected file ([[raw/assets/software-factories/yk-sugi/11-repo-walkthrough-overview.png]], [[raw/assets/software-factories/yk-sugi/12-repo-walkthrough-layer-step.png]]).

![[raw/assets/software-factories/yk-sugi/11-repo-walkthrough-overview.png]]

### Multimodal review 2: automated visual QA

- Pipeline: record the website in different screen sizes, let critic agents watch the videos and the screenshots, and send issues to the main thread, which reports or fixes them ([[raw/software-factories/yk-sugi/transcript.txt]]).
- The slides show phone, tablet and desktop recorded in parallel; six Gemini 4 Hydrogen critics, one for video and one for stills per screen size; Gemini 4 Carbon merges the six reports ([[raw/assets/software-factories/yk-sugi/14-visual-qa-parallel-recording.png]], [[raw/assets/software-factories/yk-sugi/15-visual-qa-six-critics.png]], [[raw/assets/software-factories/yk-sugi/16-visual-qa-merged-bug-reports.png]]).
- Three layout bugs found and fixed in the demo: a top bar over the score, a dock over the radar, a top bar over UI text ([[raw/assets/software-factories/yk-sugi/17-visual-qa-fix-1-top-bar-covers-score.png]], [[raw/assets/software-factories/yk-sugi/18-visual-qa-fix-2-dock-covers-radar.png]], [[raw/assets/software-factories/yk-sugi/19-visual-qa-fix-3-top-bar-blocks-text.png]]).
- Vendor figure: Gemini 4 Hydrogen caught 26 of 33 UI bugs (79%) against 23 of 33 (70%) for Gemini 3.8 Flash. Footnote: "Internal test: 33 real UI bug checks on internal apps, median of 3 runs, scored by 3 blinded judges. Results may vary." ([[raw/assets/software-factories/yk-sugi/20-hydrogen-vs-flash-ui-bugs.png]])
- It does not replace the person: "You still need to click around and make sure everything is good" ([[raw/software-factories/yk-sugi/transcript.txt]]).

![[raw/assets/software-factories/yk-sugi/16-visual-qa-merged-bug-reports.png]]

### Multimodal review 3: audio

- A private skill of the speaker turns a PR into a few paragraphs of summary and an audio review site with several playback speeds ([[raw/software-factories/yk-sugi/transcript.txt]]). The result also embedded the repo-walkthrough video, which the speaker had not asked for ([[raw/software-factories/yk-sugi/transcript.txt]], [[raw/assets/software-factories/yk-sugi/21-audio-review-site.png]]).

### Match the tests to the project

- UI-intensive app: browser end-to-end tests. CLI app: end-to-end tests with something like tmux. Data-intensive app: tests with different types and volumes of data ([[raw/software-factories/yk-sugi/transcript.txt]], [[raw/assets/software-factories/yk-sugi/23-match-verification-to-application.png]]).

![[raw/assets/software-factories/yk-sugi/23-match-verification-to-application.png]]

## Entities

- [[YK Sugi]]: speaker, "Sr. DevRel Engineer, Google Cloud" ([[raw/assets/software-factories/yk-sugi/24-speaker-name-card.png]]).
- [[repo-walkthrough]]: the skill, and also the subject of the demo PR. The audio page calls it "compatible with Antigravity, Claude Code, and other agentskills.io tools" ([[raw/assets/software-factories/yk-sugi/25-audio-review-site-summary.png]]).
- Passing mentions: Gemini Code Assist, Antigravity CLI, Gemini 4 Carbon, Gemini 4 Hydrogen, Gemini 3.8 Flash, Playwright, tmux.

## Concepts

- [[Multimodal Code Review]]: the main idea of the video.
- [[Code Review Agents]]: one-shot against interactive AI review.
- [[Agent Verification]]: visual QA and tests matched to the project.
- [[Multi-Agent Systems]]: six parallel critics and one merger.
- [[Agent Skills]]: repo-walkthrough and the private audio skill.

## Notable Quotes

- "With a large PR, the best you can do is slice it in a few different ways." ([[raw/software-factories/yk-sugi/transcript.txt]])
- "These one-shot AI code review systems are great, they're often not sufficient by themselves." ([[raw/software-factories/yk-sugi/transcript.txt]])
- "Whatever format that works best for you, find that." ([[raw/software-factories/yk-sugi/transcript.txt]])

## Open Questions

- The title says six steps, but the video does not number them. The slides show "Step 0" and "Layer 7" ([[raw/assets/software-factories/yk-sugi/01-scope-triage-200k-line-pr.png]], [[raw/assets/software-factories/yk-sugi/23-match-verification-to-application.png]]).
- No evidence that the walkthrough, `testing.md` or audio views help a person find more bugs. The only measurement is the vendor's visual QA test ([[raw/assets/software-factories/yk-sugi/20-hydrogen-vs-flash-ui-bugs.png]]).
- PR size: the split example still has 20,000 lines per PR ([[raw/software-factories/yk-sugi/transcript.txt]]). See [[Code Review Agents#Open Questions]].
- The spoken prompt for `fetch_repo.py` differs from the prompt on the screen with the answer, so the answer comes from another session ([[raw/software-factories/yk-sugi/transcript.txt]], [[raw/assets/software-factories/yk-sugi/08-interactive-review-ranking-answer.png]]).
