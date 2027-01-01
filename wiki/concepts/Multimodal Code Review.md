---
type: concept
created: 2026-12-21
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/yk-sugi/transcript.txt]]", "[[raw/assets/software-factories/yk-sugi/01-scope-triage-200k-line-pr.png]]", "[[raw/assets/software-factories/yk-sugi/03-slicing-the-watermelon.png]]", "[[raw/assets/software-factories/yk-sugi/15-visual-qa-six-critics.png]]", "[[raw/assets/software-factories/yk-sugi/16-visual-qa-merged-bug-reports.png]]", "[[raw/assets/software-factories/yk-sugi/20-hydrogen-vs-flash-ui-bugs.png]]", "[[raw/assets/software-factories/yk-sugi/21-audio-review-site.png]]", "[[raw/assets/software-factories/yk-sugi/22-slice-from-different-angles.png]]", "[[raw/software-factories/web/humanlayer-show-me-skill]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]", "[[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]", "[[raw/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide]]"]
related: ["[[YK Sugi]]", "[[repo-walkthrough]]", "[[2026-12-12 How to Review AI-Generated Code]]", "[[Code Review Agents]]", "[[Agent Verification]]", "[[Sampled Review]]", "[[pstack]]", "[[Matt Pocock Skills]]", "[[2026-08-12 show-me Skill Post]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[Matt Pocock]]", "[[Prototyping]]", "[[2026-09-26 Fixing the PR Bottleneck]]", "[[Dex Horthy]]", "[[2026-07-10 Understanding Is the New Bottleneck]]", "[[Code Explainers]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-review, visual-communication, verification]
aliases: [Watermelon Review, Slicing the Watermelon, Multimodal Review, Visual Code Review, Audio Code Review, Automated Visual QA]
---

Multimodal code review means a person reviews a change through several formats (diagram, walkthrough, screenshots, video, audio, questions to an agent) and not only as a text diff. [[YK Sugi]] proposes it for PRs that are too large to read line by line ([[2026-12-12 How to Review AI-Generated Code]]).

## Explanation

### Check the size first

- Ask if the PR must be this large. Split it, or simplify it, before you review it; small PRs are still the best practice ([[2026-12-12 How to Review AI-Generated Code]]).

### Slice what stays large

- "With a large PR, the best you can do is slice it in a few different ways" ([[2026-12-12 How to Review AI-Generated Code]]).

| Slice | What the reviewer gets |
| --- | --- |
| One-shot AI review | Comments on specific lines, for each open PR |
| Interactive review | One sentence per file, then questions for as many rounds as needed |
| Test summary (`testing.md`) | What each suite verifies and how to run it |
| Architecture walkthrough | Layers, dependencies and diffs, step by step ([[repo-walkthrough]]) |
| Visual QA | Screen recordings in several sizes, checked by critic agents |
| Audio | A short spoken summary |

- All rows come from the video ([[2026-12-12 How to Review AI-Generated Code]]). The first row is covered in [[Code Review Agents]].
- The reviewer picks the formats that work for them; not every PR needs all of them ([[2026-12-12 How to Review AI-Generated Code]]).
- Automated visual QA does not replace manual QA: "You still need to click around" ([[2026-12-12 How to Review AI-Generated Code]]).
- [[Matt Pocock]] (April 2026) on the same limit: front end "is multimodal", and agents given browser tools are "not very good at that yet"; he QAs by hand to impose taste and uses throwaway [[Prototyping|prototypes]] for front-end choices ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).

## Examples

- Visual QA pipeline (step 5 of the six-step guide, 06:08): phone, tablet and desktop recordings, six critic agents (video and stills for each size), one agent that merges the reports, then a report or a fix ([[2026-12-12 How to Review AI-Generated Code]]).
- Vendor test: Gemini 4 Hydrogen found 26 of 33 UI bugs, Gemini 3.8 Flash 23 of 33, on internal apps ([[2026-12-12 How to Review AI-Generated Code]]).
- [[Dex Horthy]]'s `show-me` skill makes an agent answer with trees, call stacks and diagrams; one use is to explore a large diff and find what to examine ([[2026-08-12 show-me Skill Post]]).
- [[Matt Pocock Skills]]: the `pr` skill opens the PR body with the smallest useful visual and ranks screenshots as "S-tier" evidence ([[2026-11-27 Matt Pocock Skills Repository]]).
- Pocock's talk (September 2026): to understand what a PR does, "the best thing I've come up with is using pseudo code", credited to [[Dex Horthy]]'s `show-me` skill, which "dispenses with most text and shows things to you in images and diagrams" (Mermaid, UML sequence diagrams, or a CLI command list where the new command stands out). Goal: "make understanding the 'why' as fast as possible" ([[2026-09-26 Fixing the PR Bottleneck]]).
- [[poteto]]: code review "has now really shrunk into looking at verification artifacts", such as videos, screenshots and diagrams ([[2026-11-14 All Code Is Slop Except Mine]]). The skill-pack talk also describes [[pstack]] as strong on multimodal review ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).

## Related Ideas

- [[Code Explainers]]: [[Geoffrey Litt]]'s `/explain-diff` writes a background-first explainer with interactive figures, a literate code diff and a quiz, which the author must pass before asking for review ([[2026-07-10 Understanding Is the New Bottleneck]]).
- [[Code Review Agents]]: an agent judges the change; here the agent prepares views so that a person can judge it.
- [[Agent Verification]]: proof from the running app. Visual QA belongs to both ideas.
- [[Sampled Review]]: another answer to too much code. Inference: sampling reviews fewer PRs, slicing reviews one PR in less depth.

## Open Questions

- Inference: summaries, walkthroughs and audio are made by an agent, so a mistake or an omission in them can hide a problem from the reviewer. The video does not say how to check them.
- No source measures if these formats help a person find more defects or review faster ([[2026-12-12 How to Review AI-Generated Code]]; [[2026-08-12 show-me Skill Post]]).
