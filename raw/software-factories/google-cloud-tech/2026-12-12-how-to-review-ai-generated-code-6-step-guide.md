---
title: "How to review AI-generated code (6-Step Guide)"
url: https://www.youtube.com/watch?v=otF2zoef_b4
channel: "Google Cloud Tech"
channel_url: https://www.youtube.com/channel/UCJS9pqu9BzkAMNTmzNMNhvg
published: 2026-12-12
captured: 2027-01-01
duration: 09:15
language: en-US
transcript_source: manual-captions
frames: 13
frames_dir: raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide
marks: 0
line: software-factories
generator: video2raw
---

## Description

> Explore Google Antigravity → https://g.dev/ai/start-now
> Read the Gemini 4 Hydrogen launch blog → https://g.dev/ai/gemini-4-agentic-workflows
>
> Reviewing a 200,000-line AI pull request line by line does not scale, so the smarter move is slicing the diff from multiple angles.
>
> Keeping pull requests small is still the first rule, even with AI coding loops. When a massive PR is unavoidable, YK Sugi (CS Dojo) walks through a practical six-step code review workflow built with Gemini, Gemini 4 Hydrogen, and Google Antigravity.
>
> He starts with automated one-shot Gemini PR comments, then switches to interactive code review in Antigravity by asking for one-sentence file summaries and digging into fetch_repo.py. Next, he generates a TESTING.md map of unit, integration, and end-to-end suites, then moves into multimodal review: turning the PR into an interactive architecture website and video with the repo-walkthrough skill, running automated Gemini 4 Hydrogen visual QA critics across screen sizes to spot and fix overlapping UI bugs, and converting a diff into an audio review you can listen to like a podcast. He finishes with how to tailor end-to-end tests for UI, CLI (tmux), and data-heavy apps.
>
> Chapters:
> 0:00 - How to deal with a 200,000-line PR (and whether to split it first)
> 0:47 - The watermelon analogy: slicing large PRs from multiple angles
> 1:08 - Step 1: One-shot AI code review with Gemini PR comments
> 2:02 - Step 2: Interactive code review in Antigravity (fetch_repo.py demo)
> 3:07 - Step 3: Reviewing test suites and generating TESTING.md
> 4:27 - Step 4: Multimodal code review with the repo-walkthrough skill
> 5:28 - Exploring architectural layers, SVG graphs, and diff visualizers
> 6:08 - Step 5: Automated visual QA with Gemini 4 Hydrogen critics
> 7:02 - Step 6: Turning pull requests into audio and podcast reviews
> 8:14 - Tailoring end-to-end tests for UI, CLI (tmux), and data apps
>
> More resources:
> * Docs: Review GitHub code with Gemini Code Assist → https://g.dev/ai/review-github-code
> * Codelab: Getting Started with Google Antigravity → https://g.dev/ai/getting-started-google-antigravity
> * Codelab: Authoring Google Antigravity Skills → https://g.dev/ai/antigravity-skills
> * Docs: Gemini API documentation → https://g.dev/ai/gemini-docs
>
> Connect with CS Dojo online:
> * YouTube → https://g.dev/youtube/csdojo
> * GitHub → https://g.dev/cloud/ykdojo
> * X → https://g.dev/community/ykdojo
> * LinkedIn → https://g.dev/ai/ykdojo
>
> 🔔 Subscribe to Google Cloud Tech → https://goo.gle/GoogleCloudTech
>
> Speaker: YK Sugi (CS Dojo)
> Products Mentioned: Gemini, Gemini 4 Hydrogen, Gemini Code Assist, Google Antigravity, Agent Development Kit, GitHub Pull Requests

## Chapters

- 00:00 How to deal with a 200,000-line PR (and whether to split it first)
- 00:47 The watermelon analogy: slicing large PRs from multiple angles
- 01:08 Step 1: One-shot AI code review with Gemini PR comments
- 02:02 Step 2: Interactive code review in Antigravity (fetch_repo.py demo)
- 03:07 Step 3: Reviewing test suites and generating TESTING.md
- 04:27 Step 4: Multimodal code review with the repo-walkthrough skill
- 05:28 Exploring architectural layers, SVG graphs, and diff visualizers
- 06:08 Step 5: Automated visual QA with Gemini 4 Hydrogen critics
- 07:02 Step 6: Turning pull requests into audio and podcast reviews
- 08:14 Tailoring end-to-end tests for UI, CLI (tmux), and data apps

## Transcript

### 00:00 How to deal with a 200,000-line PR (and whether to split it first)

![[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-00-00.jpg]]

**[00:00](https://www.youtube.com/watch?v=otF2zoef_b4&t=0s)** How do you deal with a PR that's 200,000 lines long?

**[00:04](https://www.youtube.com/watch?v=otF2zoef_b4&t=4s)** The first thing you want to check is, is it actually a valid PR? What I mean by that is, does it need to be 200,000 lines long? Could it be 10 PRs with 20,000 lines of code each?

![[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-00-14.jpg]]

**[00:18](https://www.youtube.com/watch?v=otF2zoef_b4&t=18s)** Or could it be maybe 50,000 lines of code instead of 200,000 to achieve the same results? Before AI, it was the best practice to keep each PR small,

![[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-00-26.jpg]]

**[00:29](https://www.youtube.com/watch?v=otF2zoef_b4&t=29s)** and it is still the best practice. So definitely look at that aspect first, no matter who generated it, whether it's from a loop or someone else. But these days, the reality is it's sometimes difficult to keep your PRs small. Sometimes it's not feasible or realistic, so what should we do about that?

### 00:47 The watermelon analogy: slicing large PRs from multiple angles

**[00:49](https://www.youtube.com/watch?v=otF2zoef_b4&t=49s)** So personally, I think of code review like eating a watermelon.

**[00:54](https://www.youtube.com/watch?v=otF2zoef_b4&t=54s)** It used to be the case that you could eat the whole watermelon because each PR, at least in theory, was small enough to read line by line. But with a large PR, the best you can do is slice it in a few different ways.

### 01:08 Step 1: One-shot AI code review with Gemini PR comments

**[01:08](https://www.youtube.com/watch?v=otF2zoef_b4&t=68s)** So to show what this looks like in practice, we're going to take a look

![[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-01-12.jpg]]

**[01:13](https://www.youtube.com/watch?v=otF2zoef_b4&t=73s)** at this particular PR from this repo right here. First, you might already have a system for automatically reviewing your PR, and that's great if you already do. So here, it looks like this, where Gemini automatically reviews every single open PR

**[01:32](https://www.youtube.com/watch?v=otF2zoef_b4&t=92s)** and gives you comments on specific parts of the PR, and then as a reviewer or as the person who submitted this PR, you need to address them, resolve them, and so on.

![[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-01-42.jpg]]

**[01:45](https://www.youtube.com/watch?v=otF2zoef_b4&t=105s)** And that's a great first step, and I consider these systems to be essentially one-shot AI code review systems.

**[01:54](https://www.youtube.com/watch?v=otF2zoef_b4&t=114s)** And even though these one-shot AI code review systems are great, they're often not sufficient by themselves.

### 02:02 Step 2: Interactive code review in Antigravity (fetch_repo.py demo)

**[02:02](https://www.youtube.com/watch?v=otF2zoef_b4&t=122s)** So what I recommend to add on top of that is more of an interactive code review. So the way you can do that is you can specify

![[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-02-08.jpg]]

**[02:10](https://www.youtube.com/watch?v=otF2zoef_b4&t=130s)** the PR you want to review and say, "I'm in the process of reviewing this PR. Can you give me a summary of each file, just a quick one-sentence summary so I can understand it better?" So that way, you can get a quick summary for each file, and then because this is interactive code review,

![[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-02-28.jpg]]

**[02:30](https://www.youtube.com/watch?v=otF2zoef_b4&t=150s)** whether you're using Antigravity or any other coding agent like that, you can ask any questions about any of these files. So you can say, for example, "I want to understand this file better, fetch_repo.py. It says it analyzes local directories, Git diffs, and Git repos to rank candidate files and suggest architectural layers. But how does it work exactly? How does it actually rank these different files?

**[02:57](https://www.youtube.com/watch?v=otF2zoef_b4&t=177s)** Can you explain concisely?" And then you can go as many rounds as you want to have a deeper

**[03:03](https://www.youtube.com/watch?v=otF2zoef_b4&t=183s)** understanding of the changes that you made or someone else has made.

### 03:07 Step 3: Reviewing test suites and generating TESTING.md

**[03:07](https://www.youtube.com/watch?v=otF2zoef_b4&t=187s)** Next up, it's important to review the tests you wrote for this. Hopefully, you already have some tests for it, whether they're unit tests or integration tests or end-to-end tests, and you can review them manually, just file by file, test by test. That's totally valid, but you can also generate what I like to call testing.md.

**[03:33](https://www.youtube.com/watch?v=otF2zoef_b4&t=213s)** You don't have to call it exactly this name, but the idea is it's a summary of how everything has been tested and how to test everything yourself.

**[03:42](https://www.youtube.com/watch?v=otF2zoef_b4&t=222s)** So here you have an instructions about how to run all of these different tests and what each test suite verifies.

![[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-03-48.jpg]]

**[03:52](https://www.youtube.com/watch?v=otF2zoef_b4&t=232s)** For example, we have this test file, and we have a description about what it tests. This one, what it tests and all of that. And that way you can get an overview of the tests you have. You might not have to look at the test directly at all times, but if you want to look into each test, you have an option of clicking into a test file or the original file and each test, look at them manually, or you can ask your AI coding agent about them as well.

### 04:27 Step 4: Multimodal code review with the repo-walkthrough skill

**[04:27](https://www.youtube.com/watch?v=otF2zoef_b4&t=267s)** And then the next few steps I recommend are what I consider to be multimodal code review. You can use a few different things for it. You can actually use, for one, this code itself that's already merged here in this PR that we were just reviewing as practice.

**[04:46](https://www.youtube.com/watch?v=otF2zoef_b4&t=286s)** It's called repo-walkthrough. It's a skill for turning any code, diff,

![[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-04-50.jpg]]

**[04:52](https://www.youtube.com/watch?v=otF2zoef_b4&t=292s)** PR, or repo into an interactive visualizer and a video, so you can review it from a different angle.

**[05:02](https://www.youtube.com/watch?v=otF2zoef_b4&t=302s)** Here, I already have the skill installed, so I can just say, "Can you turn this PR, just this entire PR, into a walkthrough visualizer website and video so I can check it that way?" So that's the prompt you can use once you install it. The way it looks is, once you get the result, is like this.

### 05:28 Exploring architectural layers, SVG graphs, and diff visualizers

**[05:28](https://www.youtube.com/watch?v=otF2zoef_b4&t=328s)** You have different layers of this PR, and then you can look at this layer by layer, where you have the top layer, README, and then SKILL.md that define basically the documentation for the human and the documentation for the agent. And then it goes into this SVG graph and diff visualizer,

![[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-05-46.jpg]]

**[05:51](https://www.youtube.com/watch?v=otF2zoef_b4&t=351s)** and it goes through this data-adk file as well. So you can start to get an understanding of the architecture that way, a visual understanding of that as well. Alternatively, you can just ask questions about the architecture, too.

### 06:08 Step 5: Automated visual QA with Gemini 4 Hydrogen critics

![[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-06-08.jpg]]

**[06:08](https://www.youtube.com/watch?v=otF2zoef_b4&t=368s)** The second concept I wanted to introduce is the fact that you can automate a lot of visual QA testing as well. So I created a system, for example, that uses Gemini 4 Hydrogen to first automatically record the screen for your website in different screen sizes, and then have Gemini 4 Hydrogen critics watch the videos as well as the screenshots to make sure there's no issue.

**[06:36](https://www.youtube.com/watch?v=otF2zoef_b4&t=396s)** And if there are issues, they report back to the main thread, and the main thread is able to either just report it or fix it automatically. For example, these overlapping elements, it's able to fix them automatically. So that way, you still need to do QA testing yourself.

![[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-06-52.jpg]]

**[06:54](https://www.youtube.com/watch?v=otF2zoef_b4&t=414s)** You still need to click around and make sure everything is good, but it's able to catch a lot of these bugs automatically, too. And finally, if you're more of an audio person,

### 07:02 Step 6: Turning pull requests into audio and podcast reviews

**[07:04](https://www.youtube.com/watch?v=otF2zoef_b4&t=424s)** if you're more of a podcast person, then there's an option to turn your PR or PR description, whatever you need to review, into an audio format, too.

**[07:14](https://www.youtube.com/watch?v=otF2zoef_b4&t=434s)** So a skill that I have privately here is I can take this PR and say, "Can you take this PR, just the whole PR, and then give me a few paragraphs summary and give me an audio review site for that." So again, that's a private skill that I set up just here, and as a result, you'll be able to get something like this,

**[07:40](https://www.youtube.com/watch?v=otF2zoef_b4&t=460s)** where it actually has the attached video version of the repo-walkthrough, which is kind of a bonus. I didn't even ask for that, actually. And then you can get this audio review that you can listen at different speeds. You might not necessarily want to review everything in this format,

![[raw/assets/software-factories/google-cloud-tech/2026-12-12-how-to-review-ai-generated-code-6-step-guide/00-07-56.jpg]]

**[08:00](https://www.youtube.com/watch?v=otF2zoef_b4&t=480s)** but whether it's a diagram, whether it's a video, whether it's a podcast, whatever format that works best for you, find that, and then, again, slice your PR in different ways to review them from different angles.

### 08:14 Tailoring end-to-end tests for UI, CLI (tmux), and data apps

**[08:14](https://www.youtube.com/watch?v=otF2zoef_b4&t=494s)** And then after all of that, one thing to keep in mind is that the best way to review and test your code depends on the nature of the project and the nature of the PR itself as well. So, for example, if you're building a UI-intensive application, let's say a front-end website, stuff like that, then you might want to create end-to-end tests using browser tests. If you're writing a CLI application, you might want to write end-to-end tests just for that using something like tmux.

**[08:45](https://www.youtube.com/watch?v=otF2zoef_b4&t=525s)** If you're writing a data-intensive application or sending a PR to a data-intensive application, then you might want to create tests that test different kinds of data to make sure it works with different types of data, different volumes of data as well. So depending on the particular situation and setup you have,

**[09:04](https://www.youtube.com/watch?v=otF2zoef_b4&t=544s)** make sure you have good tests and a good way to ensure the reliability of your system.

