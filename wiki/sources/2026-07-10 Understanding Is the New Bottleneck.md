---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-00-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-01-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-02-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-04-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-06-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-07-38.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-07-58.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-08-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-08-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-09-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-09-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-11-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-11-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-11-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-11-42.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-12-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-12-38.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-13-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-13-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-14-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-15-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-16-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-18-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-18-54.jpg]]"]
related: ["[[Geoffrey Litt]]", "[[Notion]]", "[[Cognitive Debt]]", "[[Code Explainers]]", "[[Human-in-the-Loop]]", "[[Multimodal Code Review]]", "[[Simon Willison]]", "[[Disposable vs Durable Software]]", "[[Agent Verification]]", "[[2026-08-12 show-me Skill Post]]", "[[2026-11-22 Build the Workshop Before the Software Factory]]", "[[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]", "[[2026-04-26 Collaborative AI Engineering]]", "[[GitHub Ace]]", "[[2026-08-27 How Anthropic Builds Lessons from Labs]]", "[[Theory of Constraints]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-review, human-oversight, cognitive-debt, visual-communication]
aliases: [Understanding Is the New Bottleneck, Geoffrey Litt Understanding Talk]
---

A 19-minute talk by [[Geoffrey Litt]] (design engineer at [[Notion]]) in the AI Designers/Design Engineers track of the AI Engineer World's Fair (1 July 2026 per the slide banner; posted 10 July 2026). His claim: humans still need to understand the code agents write, not mainly to verify it (agents increasingly do that) but to keep participating, because understanding is what produces the next idea. He shows three techniques borrowed from education, explainer docs with a quiz ([[Code Explainers]]), agent-built [[Code Explainers#Microworlds|Microworlds]], and shared spaces for team understanding ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]). Video: https://www.youtube.com/watch?v=WkBPX-oDMnA

## Key Points

### Why understand: verify versus participate

- Thesis slide: "It's important for humans to understand how the code works." Agents "are landing 50,000 line PRs", and keeping up is getting harder, but reading code line by line is no longer the only way to understand (00:32–01:13) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]).
- His three practices (slide "How I understand agent code"): code explainers, quizzes, micro-worlds (01:32, slide) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]).
- Most people think humans understand in order to **verify**: the "code review is the bottleneck" view, where the human's job is a thumbs up or thumbs down on correctness (matches the spec, does not take down production, well architected). The slide quotes four tweets: Beyang ("The bottleneck in coding is now the time it takes a human to review agent-generated code"), Sam Saccone ("code-review is the bottleneck of 2026"), Logan Kilpatrick (16 Mar 2026: the bottleneck moved "from code generation to code review" and "None of the current systems / norms are setup for this world yet") and Aiden Bai ("the bottleneck for coding agents is now testing / code quality") (02:56, slide) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]).
- Agents can ask those correctness questions too, and given "the right verification loop" they get better at it; "the role of humans in correctness checking is decreasing", which he welcomes (03:26) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]). See [[Agent Verification]].
- The deeper reason is to understand in order to **participate**. It is not one loop: each time you review, "you come away changed", and that understanding is what you take into the next loop. Slide "Understanding lets you have the next idea": a chain of loops, each producing a lightbulb that feeds the next (04:19–04:32, slide) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]).
- People who "have rich conceptual structures in [their] head" that they can recombine fast, without asking an agent or a human how it works, can "fluidly take creative leaps"; coming up with the next idea is "the human part of the work", and better agents do not remove it (04:32–05:05) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]). See [[Human-in-the-Loop]].
- **Cognitive debt**, by analogy to technical debt: you may get away with degraded understanding for a while, then get burned; in vibe coding you suddenly realize "I've no idea what's going on" and "basically can't participate anymore". He credits the term to the scholar Margaret-Anne Storey and notes [[Simon Willison]] also blogged about it (05:23–05:49) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]). See [[Cognitive Debt]].

![[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-04-32.jpg]]

### Technique 1: explainers and quizzes

- "How do we build human understanding?" is a question the field of education already studies; he takes "the best ideas that have ever been invented in education" (06:28) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]).
- The naive explanation of agent work is the code diff. The generative question: if a team spent a year building a personalized curriculum to explain this one change, what would it look like? (06:56) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]).
- His answer is a skill, `/explain-diff`, that he and many co-workers use daily. Example: a Zen-garden drawing game whose perspective changed from top-down to isometric; the skill writes a code explainer doc as HTML or markdown, which he puts in Notion so the team can comment on it (07:23–07:38) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]). See [[Code Explainers]].
- The doc's principles, one slide each (08:00–09:30, slides) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]):
  - **Start with background**: how the system works (the game engine, Phaser; the coordinate system; the subsystems) before what changed. Skip or personalize it if you already know.
  - **Intuition before details**: the slide's doc says "The goal of this commit: make the garden *feel* three-dimensional using only 2D drawing tricks", with a box on what isometric projection is, then "Trick 1: The Squashed Ellipse". "Like a well-written commit message, a little deeper"; "this is what good math teachers do".
  - **Interactive figures**: drag rocks around a simulation that shows coordinates and how the Z layers change. This uses Notion's HTML blocks, launched the morning of the talk, so agents can put interactive simulations in pages. Interactivity "can just be a crutch" and "kind of slop", but used tastefully it gives understanding static pictures cannot.
  - **Literate code diffs**: then the code, but in prose and in the right order, with an explanation before each file, not a list of files.
- He prints the docs and reads them in a coffee shop "like I'm reading a textbook about this PR" (09:50) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]).
- Reading is hard and people are lazy: he once sent a PR he thought he understood and could not answer a co-worker's most basic question. Inspiration: Andy Matuschak's line "books don't work" (easy to read a book and not notice you did not understand it), and Quantum Country by Matuschak and Michael Nielsen, an essay with embedded spaced-repetition quizzes that keep emailing you (10:08–11:02, slide) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]).
- Each explainer ends with a quiz: five medium-difficulty questions; pick an answer to see whether it is right and why (slide: "Five questions to test your understanding", in an embedded `quiz.html`). His rule: "I don't send code to others on my team to review unless I can pass the quiz about what my agents wrote." It catches him surprisingly often (11:03–11:20, slide) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]).
- "A quiz is a speed regulator" (slide: "Do I actually understand?" in a loop). With every incentive to go faster, the quiz makes sure "we're not just moving at the speed of correctness, but also of understanding" (11:26) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]).
- He published the skill (QR code on the `/explain-diff` slide) in two versions, one that outputs HTML and one that outputs Notion; "It's really simple, actually" (11:42) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]).

![[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-08-22.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-09-00.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-11-20.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-11-26.jpg]]

### Technique 2: microworlds

- From Seymour Papert's "Mathland" (slide quote from *Mindstorms*: a context "which is to learning mathematics what living in France is to learning French"); kids programming the Logo turtle robot learn math. "The point isn't the robot, it's the kids that are changed" (12:04, slide) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]). See [[Code Explainers#Microworlds|Microworlds]].
- Prolog interpreter: written for his own learning; parts such as substitution read as abstract on Wikipedia (slide "Abstract explanations can be hard to follow"). He had Claude build a microworld, "a debugger, ephemeral UI" made only to visualize his interpreter: scrub a step-by-step timeline of what the interpreter does, see all state at every step, and leave comments on the timeline for himself. He used it to fix narrow bugs and, while doing so, got "a feel for the machine", the "peripheral vision" you do not get if an agent just fixes the bug (12:38–13:36, slide "An interactive debugger for a Prolog interpreter") ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]).
- Website migration: Claude wrote a migration script that seemed to work, but reading it gave him no feel for what it did (slide "Abstract code can be hard to follow"). He asked for "a video game where I do the port myself": the slide "A control panel / video game for porting a website" shows an "Astro Port Generator" with the old site on the left, the new one on the right, the commands for each stage and file trees showing files move; he clicks "next" through stages, like doing it by hand "without the pain" (13:50–14:18, slide) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]).
- Takeaway: "agents can write code to help us understand code"; the point "isn't building software to ship", it is a simulation of "just this thing" (14:18–14:46) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]).

![[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-13-04.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-14-18.jpg]]

### Technique 3: shared spaces

- Teams need to understand together to "jam and have creative ideas together". Slide "Shared understanding enables communication": shared names for parts of a system, UI elements or concepts (15:00–15:19, slide) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]).
- Notion is exploring multiplayer chat threads with several humans and agents: he asks his PM what users want, she pulls in another agent, and both see each other's exchanges instead of each talking to a private agent, "like going from one-on-one conversations to Slack channels" (15:37–16:04) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]).
- Documents you can discuss together: a plan Claude wrote sits in a shared space, so he comments on a passage and a teammate replies there (slide "Building plans together") (16:04–16:26, slide) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]).
- Notion launched, the week before the talk, the ability to bring coding agents (Claude and Cursor) into Notion; his team builds much of its code in Notion "because having it in a shared space is just so valuable" (16:36) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]). See [[Notion]].

![[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-16-26.jpg]]

### Back to the vision

- He widens the thesis: "it's just important for humans to still understand how everything works", something "we actually have to actively fight for" (17:06) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]).
- Alan Kay's essay "A Personal Computer for Children of All Ages" (about 50 years before the talk) imagined kids modifying a game's code while playing it to learn physics: "the point isn't the computer, it's the kids"; the point of computers was "to level us up as humans", a vision Kay says computing detoured from (17:36–18:06) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]).
- Meme slide: "wait, the point of computers is to create new dynamic simulations to help people understand complex concepts?" / "always has been", with Kay as the astronaut. People discovering that "code is free" and that they can make ephemeral UIs, simulations, debuggers and playgrounds are rediscovering the original goal (18:20, slide) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]).
- Closing slide: "It's important for humans to understand how things work. And with the right tools, we can understand better than ever before." With AI we can put "ourselves more deeply in loops than we ever have before", not just take ourselves out of them (18:45–18:54, slide) ([[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]).

![[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-18-20.jpg]]

## Entities

- [[Geoffrey Litt]] (speaker), [[Notion]] (his employer; HTML blocks, multiplayer agent threads, coding agents in Notion), [[Simon Willison]] (blogged about cognitive debt).
- Passing mentions: Margaret-Anne Storey, Andy Matuschak, Michael Nielsen, Quantum Country, Seymour Papert (*Mindstorms*, Logo turtle), Alan Kay, Claude, Cursor, Phaser, Astro, Prolog, Beyang, Sam Saccone, Logan Kilpatrick, Aiden Bai, Microsoft (track sponsor).

## Concepts

- [[Cognitive Debt]], [[Code Explainers]], [[Code Explainers#Microworlds|Microworlds]], [[Human-in-the-Loop]], [[Agent Verification]], [[Multimodal Code Review]], [[Disposable vs Durable Software]].

## Notable Quotes

- "I think it is still important for people to understand how code works." (00:32)
- "When you review what's happening and get in the loop, you come away changed." (04:19)
- "I don't send code to others on my team to review unless I can pass the quiz about what my agents wrote." (11:10)
- "How do we make sure we're not just moving at the speed of correctness, but also of understanding?" (11:26)
- "Agents can write code to help us understand code." (14:18)
- "Not just taking ourselves out of loops, but actually putting ourselves more deeply in loops than we ever have before." (18:54)

## Transcript Corrections

- 00:22 "Jeffrey Litt" → "Geoffrey Litt" (video title, slide)
- 05:23 "Margaret Stories" → "Margaret-Anne Storey" (Inference: context, a scholar who popularized "cognitive debt"; no slide shows the name)
- 07:23 "explainedif" → "`/explain-diff`" (slide at 11:42)
- 11:42 "put the scale on the internet", "the Explain Diff scale" → "skill", "the explain-diff skill" (slide, context)
- 16:26 "because this isn't a collaborative space, not on my computer locally" → "because this is in a collaborative space" (Inference: context, he contrasts the shared doc with a local file)

## Open Questions

- The talk gives no URL for the `/explain-diff` skill, only a QR code; the code was not decoded for this page.
- How the talk fits other views on staying in the loop (Lydia Hallie's "step out of the loop", Clare Liguori's "feed agents, don't babysit them", Armin Ronacher's "moderate the speed") is recorded on [[Human-in-the-Loop#Open Questions]].
- Litt asks whether humans should keep reading and understanding the code; [[Simon Willison]] by May 2026 inspects agent code only when problems appear ([[2026-10-13 Modern AI Engineering Workbook]]). See [[Cognitive Debt#Open Questions]].
- Shared spaces as a product: [[Maggie Appleton]]'s [[GitHub Ace]] (April 2026) builds Litt's multiplayer threads and plans-built-together into a dedicated environment, and argues a chat tool like Slack will never get the software primitives ([[2026-04-26 Collaborative AI Engineering]]). Litt's team instead brings coding agents into Notion. Which home works better is not measured by either.
