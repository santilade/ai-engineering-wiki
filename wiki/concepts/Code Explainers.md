---
type: concept
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-08-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-11-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-11-26.jpg]]", "[[raw/software-factories/web/humanlayer-show-me-skill]]", "[[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]", "[[raw/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-12-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-13-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-14-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-18-20.jpg]]", "[[raw/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent]]"]
related: ["[[2026-07-10 Understanding Is the New Bottleneck]]", "[[Geoffrey Litt]]", "[[Notion]]", "[[Cognitive Debt]]", "[[Multimodal Code Review]]", "[[Human-in-the-Loop]]", "[[2026-08-12 show-me Skill Post]]", "[[repo-walkthrough]]", "[[2026-11-22 Build the Workshop Before the Software Factory]]", "[[2026-07-06 Field Guide to Fable]]", "[[Thariq Shihipar]]", "[[Finding Your Unknowns]]", "[[Disposable vs Durable Software]]", "[[Prototyping]]", "[[2026-05-27 Comprehend First Code Later]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-review, agent-skills, visual-communication, cognitive-debt]
aliases: [Code Explainer, Explainer Docs, explain-diff, "/explain-diff", Literate Code Diffs, Literate Code Diff, Code Quizzes, Microworlds, Microworld, Micro-worlds, Micro-world, Mathland, Ephemeral UI]
---

A code explainer is a document an agent writes about a change it made, designed to teach the human how the change works rather than only to show the diff. [[Geoffrey Litt]]'s `/explain-diff` skill is the fullest example in the wiki: background, intuition, interactive figures, a literate code diff and a closing quiz ([[2026-07-10 Understanding Is the New Bottleneck]]).

## Explanation

- Starting question: the naive explanation is the diff; "if you sent a team away for a year to come up with a personalized curriculum just to explain this one code change to you, what would that look like?" (06:56) ([[2026-07-10 Understanding Is the New Bottleneck]]).
- Litt's `/explain-diff` output, in order (08:00–11:20, slides) ([[2026-07-10 Understanding Is the New Bottleneck]]):
  1. **Background**: how the system works (engine, coordinate system, subsystems) before what changed; skipped or personalized when the reader already knows it.
  2. **Intuition before details**: the goal and essence of the change with examples, "like a well-written commit message, a little deeper".
  3. **Interactive figures** where they help: a simulation to drag things around in. "Used tastefully", otherwise "it can just be a crutch" and "kind of slop".
  4. **Literate code diff**: the code in prose, in a reading order, with an explanation before each file.
  5. **Quiz**: five medium-difficulty multiple-choice questions with explanations of each answer.
- The quiz is the check against fooling yourself, after Andy Matuschak's "books don't work" and the spaced-repetition quizzes of Quantum Country ([[2026-07-10 Understanding Is the New Bottleneck]]). Litt's rule: no team review request until he passes it. "A quiz is a speed regulator": the work moves at the speed of understanding, not only of correctness (11:10–11:26) ([[2026-07-10 Understanding Is the New Bottleneck]]).
- Output format: HTML or markdown; Litt puts them in [[Notion]] so the team can comment, and the published skill has an HTML and a Notion version ([[2026-07-10 Understanding Is the New Bottleneck]]).

![[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-08-22.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-11-26.jpg]]

## Examples

- `/explain-diff` on a change that moved a Zen-garden game from top-down to isometric: the doc explains the Phaser engine and coordinate system, then "Trick 1: The Squashed Ellipse", an interactive rock-dragging figure showing depth layers, the literate diff and a quiz (07:30–11:20) ([[2026-07-10 Understanding Is the New Bottleneck]]).
- [[Dex Horthy]]'s `show-me` skill makes agents answer in compact visual forms, including HTML explainers, and credits [[Matt Pocock]]'s `/teach` skill "for the html explainers" ([[2026-08-12 show-me Skill Post]]).
- [[repo-walkthrough]] turns a diff or repository into an interactive architecture tour and narrated video ([[2026-12-12 How to Review AI-Generated Code]]).
- [[Armin Ronacher]] has the agent produce a short executive summary and a typeset HTML page explaining what it did, before verification ([[2026-11-22 Build the Workshop Before the Software Factory]]).
- [[Thariq Shihipar]] ([[Anthropic]], July 2026) uses the same pattern: "Give me a HTML report on the changes for me to read and understand with context, intuition, what was done, etc. and a quiz at the bottom on the changes that I must pass", so he can represent the work when opening or merging a PR and stay "really in the loop" ([[2026-07-06 Field Guide to Fable]]).
- `/catch-me-up` (Priscila Andre de Oliveira, Sentry, May 2026): a personal Claude Code skill that answers comprehension questions in six modes (architecture, convention, feature trace, syntax/API, testing, history) with depth limits per mode and visual output (diagrams, tables); she uses it to onboard to unfamiliar repos and to get enough context to approve a colleague's PR ([[2026-05-27 Comprehend First Code Later]]).

![[raw/assets/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent/00-11-00.jpg]]

## Related Ideas

- [[Multimodal Code Review]]: reviewing a change through formats other than the text diff; explainers are one such format aimed at the author's own understanding.
- [[Cognitive Debt]]: explainers and quizzes are Litt's main tool against it ([[2026-07-10 Understanding Is the New Bottleneck]]).
- [[#Microworlds|Microworlds]]: the next step when a document is not enough, an agent-built tool to live in ([[2026-07-10 Understanding Is the New Bottleneck]]).
- [[Human-in-the-Loop]]: the quiz is a self-imposed gate before human review ([[2026-07-10 Understanding Is the New Bottleneck]]).

## Microworlds

A microworld is a small, throwaway interactive environment that an agent builds so a person can understand one piece of code by living in it: a debugger, a simulation, a step-through control panel. "Agents can write code to help us understand code"; the point "isn't building software to ship" ([[2026-07-10 Understanding Is the New Bottleneck]]).

### Explanation

- Origin: Seymour Papert's "Mathland" (*Mindstorms*): a context "which is to learning mathematics what living in France is to learning French"; children programming the Logo turtle learn math. "The point isn't the robot, it's the kids that are changed" (12:04, slide) ([[2026-07-10 Understanding Is the New Bottleneck]]).
- [[Geoffrey Litt]] uses microworlds when reading prose or code does not give him "a feel" for what is going on. Fixing a bug inside one also gives "peripheral vision" on the system, which you lose if an agent just fixes the bug (13:36) ([[2026-07-10 Understanding Is the New Bottleneck]]).
- He links it to Alan Kay's vision of computers as dynamic simulations for understanding: people discovering that "code is free" and that they can make ephemeral UIs, debuggers and playgrounds are rediscovering "the goal all along" (18:20) ([[2026-07-10 Understanding Is the New Bottleneck]]).

![[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-13-04.jpg]]

### Examples

- **Prolog interpreter debugger**: an "ephemeral UI" Claude built only to visualize Litt's interpreter; scrub a step-by-step timeline, see all state at each step, leave comments on the timeline (13:04) ([[2026-07-10 Understanding Is the New Bottleneck]]).
- **Website port as a video game**: instead of trusting a migration script, a control panel ("Astro Port Generator") shows the old site and the new one side by side, the commands of each stage and the file trees; he clicks "next" through the stages, getting the benefit of porting by hand "without the pain" (14:10–14:18) ([[2026-07-10 Understanding Is the New Bottleneck]]).

![[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-14-18.jpg]]

### Related Ideas

- [[Disposable vs Durable Software]]: Inference: a microworld is disposable software by design, built for one person and one question.
- [[Prototyping]]: Inference: both are cheap agent-built code not meant to ship; a prototype tests an idea for the product, a microworld helps understand existing code.
- [[Cognitive Debt]]: microworlds are one of Litt's ways to keep understanding up ([[2026-07-10 Understanding Is the New Bottleneck]]).

## Open Questions

- Litt gives no measure of time cost or of how often the quiz catches gaps beyond "it really is shocking the number of times this has caught me" ([[2026-07-10 Understanding Is the New Bottleneck]]).
- Inference: an agent that writes both the change and the quiz could write a quiz that misses what it got wrong; the talk does not discuss quiz quality.
