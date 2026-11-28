# Michelin Kitchen, Not Software Factory

*A visual report on the conversation between Matt (host) and Potato about the trust ladder, verification, environment design and shipping 2,500 PRs a month with agents.*

Oct 13, 2026 · @Santiago Parladé Adeva

## At a glance

2,500 production PRs in a month come from a system, not from typing 2,500 prompts: agents that can see their own output, a codebase that makes bad code hard to write, and loops that feed outside context to coordinator agents that merge their own work.

|  | Matt (host) | Potato (guest; Lauren Tan, @poteto) |
| --- | --- | --- |
| Background | Drama degree; TypeScript educator (Total TypeScript); maintains a popular skills library; filming a software-factory course | Ex-Meta, React team; joined Cursor in March 2026 (now part of what he calls SpaceX AI); works on the agents window and Grokbot; author of the pstack skill library |
| Known for | Skills such as grill-me, wayfinder and docs; the tip on eliminating tautological tests | The talk on shipping 2,500 PRs last month (about 3M views on X); the Michelin-kitchen framing of agent work |
| Earlier guest on the show | Uncle Bob, on software quality and agents |  |

**The claim, unpacked**

- 2,500 PRs are not 2,500 features. Most of the volume is gardening: bug fixes, performance work, removing banned patterns, migrations, and a toy rewrite in another language.
- Nobody opens 2,500 chats. More than 10 coordinator agents (his chiefs of staff) run at once, each owning an area, each spawning sub-agents. External triggers supply the orders.
- Agents merge their own PRs after an intense verification loop. Review happens after landing, by reading the commit history each morning and course-correcting.
- It took months of environment work to get here. His own caveat: this is hard, and no skill library makes it easy on its own.

**The thesis in one line:** the bottleneck is no longer the model; it is how well you transfer intent, how much the agent can verify for itself, and how much of your judgment you have moved into the environment.

&#91;embedded content: how the pieces fit · 4 layers\]

Each layer is built on the one below. The environment comes first, and the human's job shifts from checking everything to sampling as trust rises.

## The journey up the trust ladder

Every rung was earned by removing himself as the proxy between the agent and reality, starting with a burnt-out side project in early 2026 and ending with agents merging code while he sleeps.

| When (2026) | What happened | Lesson that stuck |
| --- | --- | --- |
| Jan–Feb | Burnt out at Meta (React team), took a month off and started a side project with AI coding. The community was obsessed with custom orchestrators and terminal agents; he got nerd-sniped by it. | He was spending hours micromanaging a single agent, writing skills he could not measure, iterating fast but flying blind. |
| Feb–Mar | The side project grew a skills folder and a brain directory; it later became the basis of pstack and is still open source on his GitHub. | The real goal was to extract his own ability and hand it to the agent: make it code and run workflows the way he does. |
| March | Joined Cursor. Abandoned his personal skills, assuming they would not matter there. | Wrong assumption: the lessons on rigor and verification turned out to be the most transferable part. |
| Early April | Asked to fix the laggy agents window. Weeks of flame graphs and heap snapshots, done by hand. | He was the meat proxy between the agent and Chrome DevTools, and it annoyed him enough to fix it. |
| April onward | Built the verification skill, his first at Cursor. Started hill-climbing performance with a loop. | This, not the how or why skills, is what first let him ascend the ladder, because the agent could finally see its own result. |
| Spring–summer | Split Grokbot's eight 10,000-line god files into feature directories; built the internal Dune framework and strict lint rules; every app got an auto-maintained verification skill. | Every repeated agent mistake became a lint rule or convention until bad code was hard to write. |
| Summer | Connected the outer loop (Grokbot routines watching Slack, X, email, Linear) to the inner loop (Cursor Projects with coordinator agents). | Agents could fetch their own context, so he stopped ferrying bug reports by hand. |
| Recent | Turned on full autopilot: verifier agents fuzz each PR and agents merge their own code overnight. The first night was scary. | Review moved after the merge, to sampling the commit history each morning. He says he sleeps better. |
| Early October | Gave the talk on 2,500 PRs in a month; about 3M views on X. | The prerequisite for the volume is the environment, not the number of agents. |

&#91;embedded content: the trust ladder · 6 rungs\]

Rungs one and two still routed every result through him. Rung three, verification, is where the agent could first see its own work, and everything above it compounds on that.

## Domain expertise, intent and language

Both agree the bottleneck has moved from the model to the human: as frontier models get good (Potato singles out Opus 5.5), what limits output is how clearly you can express intent and goals in a form the agent can carry out.

**Domain expertise is worth more, not less.** Matt asks whether expertise matters less now that people lean on AI. Potato's answer is the opposite: a doctor, a lawyer or anyone with deep non-engineering expertise who is a little tech-curious can now build real products, provided they hold a clear vision and can articulate it. The job is the transfer of that vision to the agent.

**Words are compressed intent.** Matt has been obsessed with language since agents arrived: the composition of a prompt, what hides in a phrase, and the moment an agent hooks onto a word and starts reusing it in its own thinking traces. Potato describes a single word carrying a whole bundle of meaning, which is why the right word changes behaviour more than a paragraph of instructions.

| Word that does work | What it changes in the agent |
| --- | --- |
| TDD | Whether TDD is strictly right matters less than that the word makes the agent write tests first and reprioritise its work |
| Tautological (tests) | Matt's tip, now copied into pstack: stops agents from producing tests that merely restate the implementation, one of Potato's pet peeves |
| Grill (grill-me) | Makes the agent interrogate you before building, drawing the precise words out of you or proposing them so you can confirm |
| Verification | Gives the agent hands and eyes rather than a vague instruction to check its work |
| Gardening | Reframes maintenance as continuous, agent-driven upkeep rather than occasional cleanup |

**Natural language meets programming language.** Both have long been interested in how languages, human and programming, come to be. Agents are where the two meet, and in Potato's words it is all communication under the hood. Matt, who did a drama degree, says years of thinking about Shakespeare and phrasing made this feel familiar. A skill, after all, is just markdown; any magic in it is the words chosen.

## The Michelin Kitchen metaphor

Potato prefers Michelin Kitchen to software factory because factory conjures volume without craft, while a kitchen keeps quality, taste and the chef's name on the plate at the centre of a system that still scales.

**Why the metaphor fits.** Cooking is utilitarian (feed yourself) yet a chef turns ordinary ingredients into something that takes you back to childhood. Technologists care about the product and the user experience the same way. And a cook's career mirrors the trust ladder: the home cook does all the prep, cooking and cleanup alone; add a partner and siblings to the kitchen and most people get stressed, because nobody knows where the utensils live (Matt admits his kitchen has a capacity of one). The question is how to divide the work so that the sum is better than the parts, not division for its own sake.

**The chef as tech lead.** A chef is the CEO of the kitchen: not cooking every dish, but deciding when to order ingredients, how to store them, when to prep them, how the whole room runs. Engineers are now in the same position: agents write the code, but your name and reputation are still attached to the result. How you set up the kitchen, meaning your skills, environment and codebase, are the new ingredients.

| In the kitchen | In the engineering setup |
| --- | --- |
| Home cook doing everything | You micromanaging a single agent |
| The whole family crowding in | Adding agents with no structure: stress, duplicated work |
| Sous chefs | Sub-agents doing bounded tasks |
| Executive chef | Coordinator agent, the chief of staff (Cursor Projects) |
| Knives a chef carries from job to job | Your own skills, sharpened and understood |
| Dull knives, no tools | Never having learned your tools: Notepad instead of VS Code or Vim, no Git |
| Garlic press and other machines | CLIs, scripts and codemods for the deterministic parts |
| Where everything lives in the kitchen | Codebase conventions, the framework, lint rules |
| Orders reaching the pass | Triggers from Slack, X, email and Linear via Grokbot |
| Tasting the dishes | Reviewing PRs; at scale, sampling rather than tasting every plate |
| Opening a second and third restaurant | Running many projects at once, helicoptering between them |
| The chef's name on the menu | Your reputation on the output, whoever wrote it |

**Sharp knives and the rut.** If you have never sharpened your tools, everything takes long; add looming deadlines and you are stuck micromanaging with no room to think about productivity. A Michelin kitchen where cooks have no machines is inefficient and every cook improvises something different.

**Chain of restaurants.** Once one kitchen runs well without him, he can open the second and the third. Each project or big chat is a restaurant, and he moves between them depending on how closely he is in the loop. Matt extends it: manually opening chats is carrying orders to the chefs yourself; an agent on the expo lets the kitchen run itself.

**Dark kitchen or dimmer switch?** Matt asks whether this is a dark factory. Potato says partly yes, since agents merge overnight. Matt counters that it is unlike Karpathy's original vibe coding, where the code almost stops existing: here code and environment are everything, so garbage in gives garbage out. They settle on a dimmer switch, and on the kitchen as the better image because a restaurateur still drops by to taste.

## Verification: the first skill to build

Verification is the one skill Potato says belongs in every toolkit, whatever library you use, because an agent that cannot see the result of its work cannot iterate, and you stay the proxy forever.

**What it means.** Give the agent hands and eyes: it runs the code, interacts with the app the way a human user would, debugs it, and takes traces and snapshots. It was the first skill he built at Cursor, and it did what the earlier how, why and process skills could not: those were still routed through him as the link between agent and output.

**Why a loop is a loop.** People talk about agent loops as if the term were abstract. For Potato the part that makes a loop a loop is verification: the agent checks its own work, so you drop out of the cycle. His first use was the agents-window performance work, where he wanted hill climbing: a rubric or score, and an agent that keeps trying improvements against it. The labs use the term, and Karpathy's auto-research is built on the same idea.

&#91;embedded content: the verification loop · 5 steps, 1 decision\]

The agent iterates against its own observation of the running app, not against a human's report of it. Hill climbing is this same loop driven by a score instead of a yes-or-no.

**The custom CLI.** The skill ships with a CLI that is, in his words, just glue around Playwright and the Chrome DevTools Protocol. It exists for three reasons:

1. Context. Late last year compaction was poor and the community joke was that an agent went stupid after its first summary, so he wanted the skill to spend as little context as possible. Harnesses summarise better now, but a clean context window still helps.
2. Determinism. The CLI takes the mechanical part of verifying (launch, navigate, click, snapshot) out of the agent's judgement, leaving only the parts that need thought. The skill becomes a thin wrapper of light instructions around the tool.
3. Speed and consistency. Without it, every agent rebuilt the world from scratch, each differently; one agent's working script was discarded before the next began. Encoding it once means every agent benefits. Matt reads this as information hiding: the skill stays small and the agent behaves consistently.

**Verification at scale.** Internally every app at Cursor has its own verification skill, maintained automatically, and the whole team depends on it. In full autopilot the loop grows teeth: verifier agents are spawned per PR, fuzz the app by clicking through it like a real user, look for regressions, fix what they find, and repeat until the PR can land. It is token-intensive and tunable, from ten verifiers down to one or a plain instruction to verify your own work. Verification plus the environment are the two things that let him step away.

## Determinism vs judgement

One of Potato's core principles: every piece of agent work sits on a gradient from fully mechanical to fully judgement-based, and the mechanical end should be code, not prompts.

**The gradient.** Some work needs thought: assembling several pieces of context, weighing a fix, deciding what a cluster of bug reports really means. Other work is mechanical: refactoring from one pattern to another does not need an agent to reinvent the approach each time. The waste happens when judgement is spent on things that never needed it.

&#91;embedded content: the determinism gradient · 7 kinds of work\]

Work on the left is written once as code so every agent reuses it; work on the right is where the model earns its keep.

**The rule.** Extract the deterministic parts into scripts and CLIs, and leave the agent only what needs judgement, because the non-deterministic part is what models are trained to be good at. His challenge to listeners: look at your skills and rules and ask how much of them could simply be deterministic.

**Where it shows up.**

- The verification CLI: launching, navigating, clicking and snapshotting are code; judging what the snapshot means stays with the agent.
- Migrations: moving a codebase to a technology that suits agents better is mostly codemods that crawl the abstract syntax tree and transform code mechanically, with a script doing the work instead of the model.
- Lint rules and type constraints: a mistake the agent keeps making is cheaper to forbid than to explain.

**Matt's extension.** Anything the agent reliably gets wrong should be made impossible in the environment rather than corrected in a prompt. That removes the mistake for every future agent and every human, and it keeps the instruction set the agent has to hold small.

## The environment is the new job

Potato's claim is that the engineer's job has become building the environment agents work in: a codebase where there is one way to do things, where every repeated mistake has been turned into a constraint, and where the easy path is the right path.

**Why it comes first.** Without trust in your agents you are stuck low on the ladder, micromanaging, with no room to think about anything higher-level. The analogy is a developer who never learned VS Code, Vim or Git and still works in Notepad: dull knives, and with deadlines looming, a rut you cannot climb out of. Frontier models still take shortcuts and do the easy thing, so most of his skills exist to make the easy thing the right thing.

**What a good codebase is.** Matt's definition: one that is easy to make changes in, because guard rails keep both humans and agents on narrow paths. That means automated checks (linting, type checking) but also the shape of the abstractions themselves.

**Type narrowing as the model.** Both come from TypeScript, and Potato's old TypeScript Conf talk was about constraining types. His favourite feature is narrowing: a broad type that could be anything is reduced, through type guards and runtime checks, to one precise type. Constraints in a codebase do the same thing to the space of possible code, until only one shape remains.

**Dune.** Their internal framework (not open source) is described as an internal Next.js for their Electron apps:

- Very restrictive lint rules, and a codebase designed so there is only one way to do something.
- Conventional patterns: every feature lives in its own directory, and a registry discovers features by crawling the codebase.
- The effect is that bad code is hard to write, which frees mental capacity for humans and agents alike. A new feature goes in a new feature directory, never appended to a god file.
- The origin was pain: the first versions of Grokbot were about eight god files of 10,000 or more lines each, which he had to break apart. Matt notes that TypeScript itself famously carried a 25,000-line checker file.

&#91;embedded content: the environment feedback loop · 4 steps, 1 decision\]

The only decision is whether the mistake repeats across agents. A repeat becomes a lint rule, type or convention that removes it for every agent and every human, and the watching continues.

**Observe, then constrain.** The habit behind all of this: watch how agents fail, and every time you see a mistake ask how to turn it into a lint rule or a convention that makes the mistake impossible. Done enough times, the environment guides the agent so well that you can step away.

**Why it beats more rules in the prompt.** The agent is not overloaded with things to remember; it bumps into the constraints at the moment they matter. The same environment makes a new hire productive on day one instead of opening a string of low-quality PRs, so the investment pays the whole team, not just the agents.

## Scaling mechanics: inner loop and outer loop

The volume comes from connecting two loops: an outer loop that pulls context from Slack, X, email and Linear, and an inner loop of coordinator agents that turn that context into PRs without him in the middle.

**The inner loop and its stale snapshot.** His inner loop is agent engineers building toward a snapshot of his intent. The snapshot goes stale the moment new information arrives: a bug report in Slack, a feature request on X, a note that the backend has a limitation. For a long time he was the proxy who gathered all of that and ferried it to the agents.

**The outer loop.** Tools like Grokbot (often called personal agents) sit outside the codebase with connectors to email, calendar, Slack, Linear, X and services such as Plaid. He gives them routines that subscribe to a channel and watch: for example, watch for bug reports about the Grokbot desktop app and send them to my Cursor project. A simpler version is a Slack MCP or a Slack subscription in your own harness.

**Connecting the two.** Once the loops are joined, agents fetch their own context. A bug report arrives; an agent triages it, reproduces it with the verification skill, and confirms the bug exists on main rather than in the user's setup, data or a missing dependency. The guiding question is always: where am I the bottleneck, and why do my agents need me to answer this? The aim is to let them answer with real data, not guesses. He thinks terms like company brain or context graph overcomplicate what is simply teaching the agent to fetch what you used to hand it.

&#91;embedded content: outer and inner loops · 2 containers, 11 parts\]

Grok Bot routines turn Slack, X, email and Linear into context for coordinator agents. Sub-agents, verifiers and merges run below without him, and the morning sample feeds corrections back into the environment rather than into any single agent.

**Cursor Projects: the chief of staff.** A Project is a coordinator agent in the cloud with its own computer. It does no implementation work itself; it holds a list of tasks, delegates, spawns sub-agents, supervises them and keeps the work moving. Grokbot can message a Project directly, so he can say create a project for this series of related tasks without opening Cursor. When 30 issues land in one burst, the coordinator picks a topology for the team of agents and distributes the work.

**Why batch related issues.** Spawning one agent per bug loses the thread between them: work gets duplicated and nobody sees the higher-level problem. Several slightly different reports let you zoom out and notice that the bug you thought lived here actually lives one layer up. The chief of staff can see the forest while the sub-agents execute.

**Context, not control.** A phrase from his Netflix days: managers drive outcomes by giving context, not by micromanaging. It carries straight over to agents: teach them to be self-sufficient and you stop supervising every step.

**The unlock.** The question that reorganised everything was: how do I get to the point where my agent can merge its own code? Working backwards from that produced the environment, the verification loop and the connected loops. Today more than 10 coordinators run at once: one on Grokbot desktop performance, one on user-reported bugs, one exploring a rewrite in another language purely as a toy.

## Gardening, buffers and the chief of staff

Much of the 2,500 PRs is gardening, and the most interesting gardening routine deliberately does not fix anything: it writes findings to a buffer so a human (or a coordinator) can spot the pattern behind them.

**Gardening.** Potato uses the word for continuous upkeep: removing foot-guns, fixing performance regressions, migrating patterns, keeping the codebase in the shape the environment demands. It matters most on a large human team, because a well-tended codebase lets a new hire be productive from day one. Some of the orders come from reading the code itself rather than from users.

**The ban-pattern routine.** Matt asks what triggers these agents: a cron job, every hour? Potato's example is a routine (the same idea Matt has been tweeting about) that runs continuously and looks for banned React patterns, of which there are many. The sequence:

1. The agent scans the codebase for a banned pattern.
2. It does not fix it. It appends the finding to a document.
3. Every couple of days he reads the document.
4. He notices that many entries are the same underlying thing.
5. The fix goes to the root cause, often as a lint rule or a convention, rather than one patch per finding.

**Why a buffer beats instant execution.** When you are in pure execution mode, dispatching sub-agents at every order the moment it arrives, you miss the big picture. A queue forces a pause: the findings sit there as an artifact you can look at with human judgement (or hand to an agent to review), and patterns surface that single-bug fixes would hide.

**The forest and the trees.** This is also the second reason for a chief-of-staff agent. Beyond distributing execution, a coordinator that sees every incoming report can notice the shape of the problem. Matt's reaction was that the idea of a chief of staff inside the software factory might change the course he is filming next week.

## Reviewing 2,500 PRs: sampling, not blocking

He does not review PRs before they merge; he samples the commit history each morning, and when several agents show the same bad pattern he fixes the environment rather than the agent.

**Did you taste every dish?** Matt's framing, and the answer is a version of no. You never want to stop tasting your food entirely, but with several restaurants you cannot taste every plate. Here the factory image is apt: a quality supervisor samples. The daily practice is to open a sample of PRs and scrutinise the code rigorously, looking for inefficiencies and bad patterns.

**Fix the kitchen, not the cook.** The response to a problem depends on whether it repeats:

- A one-off mistake: often nothing to fix.
- Several agents taking the same shortcut or propagating the same workaround: a signal to amend the kitchen, meaning the skills, the constraints, the lint rules and the type system, so that it cannot happen again.
- Repeated enough times, the environment guides agents so well that stepping away becomes safe. That, he says, is the dream.

&#91;embedded content: full autopilot · 7 steps, 1 decision\]

Verifiers loop until a PR comes out clean, it lands overnight, and the human's review becomes a morning read of the commit history, with reverts and new lint rules as the correction.

**Full autopilot.** In pstack, telling an agent full autopilot starts an intense verification loop: it spawns a set of verifier agents for the PR, which fuzz the application by actually running it and clicking around like a real user, hunting regressions and implementation bugs. Issues found are fixed, the verifiers run again, and the PR lands when it comes out clean. It is token-intensive and tunable: ten verifiers, one, or a plain instruction to verify your own work.

**The morning after.** He reviews after the fact by reading the commit history. If he sees problems he reverts or modifies the change and adds the lint rule that would have caught it. The first night he turned this on was frightening: what if something breaks overnight? It took some bravery, and now, with agents working around the clock on more than 10 coordinated areas, he says he sleeps better than before.

**His own caveat.** Getting here is very hard. It is not something a skill library hands you; it takes a long stretch of thinking carefully about your code, where your agents fail, and which guard rails make the right thing the default.

## One-way doors and verifiability

Autopilot merging depends on how verifiable the domain is: strong verification turns one-way doors into two-way doors, and where verification is weak, Potato admits nobody has the answer yet.

**Matt's question.** Potato works in a security-conscious environment, but what about medical, legal or financial software? Some PRs are two-way doors: merge, and if it is wrong, revert cheaply. Others are one-way doors that cause data loss or something that cannot be walked back. What if most of your PRs are one-way doors?

**Potato's answer.** It comes back to the quality of verification you can get from the agent. Where the work is verifiable, a one-way door becomes a two-way door in practice, because you know before merging. Where the work is very hard to verify programmatically, reaching this point is very hard, and he does not pretend otherwise. Software engineering is quite verifiable in many cases, not all; mathematics is verifiable in parts, for example when a proof can be written and checked.

&#91;embedded content: reversibility against verifiability · 3 placed items\]

Potato's point in one picture: strong verification moves work to the right, and a one-way door you can verify behaves like a two-way one. Where verification is weak, the human gate stays, and nobody has a better answer yet. Matt's medical, legal and financial examples sit low on the reversibility axis; the conversation did not settle how verifiable they are, so they are placed on the midline.

**Proofs and agent-oriented languages.** His hope and prediction is a wave of new programming languages designed for agents. The most interesting he has seen is Bend, which marries programming with proofs. A proof here means formally verifying that code is mathematically correct, which suits code written in a functional style. Until now that meant a separate language such as Lean or TLA+: write the proof, and a solver confirms every case is covered and no race condition remains. If the code compiles and the proof shows it is correct, his question is why you would not merge it.

**Open question.** Not every domain is verifiable, and he leaves it as something the industry and engineers will have to work out together.

## Skills philosophy: your own knives

A skill is a process written down in markdown, nothing more, so the right move is to mine your own transcripts for the corrections you keep making and turn those into skills, lint rules or tools, borrowing from pstack and Matt's library wherever they fit.

**Skills are processes in words.** Matt sees his skills as processes turned into language; Potato agrees that a skill is just English. The two libraries are complementary and meant to be woven together: grill-me with docs, wayfinder with pstack's execution skills, wayfinder combined with potato mode into a custom mode of your own. Which you lean on comes down to whom you trust, and since the files are only words you can read them, take what you like and rewrite the rest.

**Bring your own knives.** Every chef carries their own knives from restaurant to restaurant. Trust, for Potato, is trust in your own tools: the time spent sharpening and understanding them is what makes great work possible, and everyone's set will look different.

&#91;embedded content: the transcript-mining wheel · 4 steps\]

pstack encodes the wheel itself: recall rebuilds context from past chats, correct mines them for repeated mistake classes and fixes each at the highest level that works, and automate-me drafts a mode skill of your own from how you have actually worked.

**Mine your transcripts.** Matt's tip from the same day, which Potato endorses: go through your past chats and look for the places you corrected the agent or had to intervene. The past chats are the real process materialised, not an abstract idea in your head, so they are a treasure trove. Ask the agent to review them and propose new lint rules or skills so the mistake stops repeating.

**The recall skill.** pstack's recall skill came from exactly this. While fixing a long run of virtualisation bugs in Cursor, every new chat wanted the context of the last one, so he kept telling agents to read the previous transcript. Recall compresses that instruction into a skill so he no longer writes the same essay each time.

**Skills are shrinking.** Last year's skills were full of implementation detail: exact commands, exact scripts. With the latest models those parts can be deleted, leaving the workflow, a series of steps. Potato expects skills to keep getting smaller and more compact as models improve, which keeps them malleable: it is all language, so you can do anything with it.

**Matt's closing point.** There is nothing magical in a skill. If there is magic, it is in the words chosen and the thinking done to turn an abstract process into language. Once that thinking is done it sits on the surface, and you can simply take it.

## Action checklist: climbing your own ladder

The conversation reduces to a sequence you can start tomorrow with one agent, in the order Potato climbed it.

**Rung 1 to 2: sharpen the knives**

- [ ] Write down the question behind every manual intervention you make this week. Each one is a candidate skill, lint rule or script.
- [ ] Ask an agent to read your recent transcripts and propose skills or lint rules for the corrections that repeat.
- [ ] Cut implementation detail out of existing skills; keep the workflow as a series of steps.

**Rung 3: give the agent hands and eyes**

- [ ] Build or adopt a verification skill for your app: run it, click through it, take snapshots and traces.
- [ ] Move the mechanical steps (launch, navigate, click, snapshot) into a CLI the skill wraps, so every agent reuses it instead of rebuilding it.
- [ ] Pick one measurable target and let an agent hill-climb it in a loop.

**Rung 4: constrain the environment**

- [ ] Each time an agent makes a mistake, ask whether it repeats; if so, encode it as a lint rule, a type or a convention rather than a prompt.
- [ ] Enforce one way to do things: a directory per feature, no god files, restrictive lint.
- [ ] Use codemods and scripts for migrations; keep the agent for judgement.

**Rung 5: connect the loops**

- [ ] Route bug reports and requests from Slack, X, email or Linear into a coordinator agent rather than ferrying them yourself.
- [ ] Batch related issues under one coordinator so the higher-level problem is visible.
- [ ] For gardening, append findings to a buffer document and review it every few days before fixing.

**Rung 6: step away**

- [ ] Turn on autopilot for one low-risk area: verifier agents fuzz, fix and merge.
- [ ] Read the commit history each morning; revert, modify, and add the missing lint rule.
- [ ] Decide per area whether its PRs are two-way or one-way doors, and whether verification is strong enough to convert them.

## Glossary

Every term the two of them use, with the meaning it carries in this conversation.

| Term | Meaning here |
| --- | --- |
| Trust ladder | The progression from micromanaging one agent to agents merging their own code; each rung is earned by letting the agent do more without you checking |
| Software factory | The buzzword for scaling yourself to implausible PR counts with agents; accurate but, to Potato, suggests volume without craft |
| Michelin kitchen | Potato's preferred metaphor: a system that scales output while keeping quality, taste and the chef's name on the plate |
| Dark factory / dimmer switch | A factory with the lights off, nobody watching; Potato's runs dark overnight, Matt suggests a dimmer: some parts dark, some lit |
| Meat proxy | The human sitting between the agent and reality (DevTools, Slack, the running app), relaying information by hand |
| Verification | The skill that gives an agent hands and eyes: run the code, use the app like a person, take traces and snapshots, judge the result |
| Loop / agent loop | An agent iterating on its own output; the verification step is what makes it a loop rather than a one-shot |
| Inner loop | Agent engineers building toward a snapshot of your intent inside the codebase (for Potato: Cursor Projects) |
| Outer loop | Agents with connectors watching Slack, X, email, Linear and so on, pulling new context into the inner loop (for Potato: Grokbot) |
| Snapshot of intent | What the inner loop is building toward; it goes stale as new information arrives outside the loop |
| Hill climbing | A lab term: define a rubric or score and let an agent keep making improvements against it in a loop |
| Auto-research | Karpathy's release built on the hill-climbing idea |
| Rubric | The scoring definition a hill-climbing loop optimises against |
| Full autopilot | A pstack mode: verifier agents fuzz, fix and re-verify a PR until it can land without a human gate |
| Verifier agents | Agents spawned per PR to run the app and hunt regressions; the count is tunable, from ten down to one |
| Fuzzing | Here, an agent clicking around a running application like a real user to shake out bugs |
| Determinism gradient | The spectrum from mechanical work (scripts, codemods, CLIs) to judgement work (left to the agent) |
| Codemod | A script that crawls the abstract syntax tree (AST) and rewrites code mechanically, used for migrations |
| Context window / compaction | The agent's working memory and the summarisation that trims it; once poor, now better, still worth conserving |
| Skill | A markdown file encoding a workflow; just language, increasingly a series of steps rather than exact commands |
| Brain directory | A folder in Potato's early side project for storing extracted knowledge for the agent |
| Gardening | Continuous codebase upkeep by agents: foot-guns, performance, banned patterns, migrations |
| Buffer / queue | A document findings are appended to instead of fixed immediately, so patterns can be seen before acting |
| Routine | A standing instruction an outer-loop agent runs continuously or on a schedule (watch this channel, scan for this pattern) |
| Subscription | A routine attached to a channel or feed so new items trigger work |
| Connector / personal agent | Integrations into email, calendar, Slack, Linear, Plaid and similar; Grokbot is this kind of tool |
| Coordinator agent | Cursor Projects' cloud agent with its own computer that delegates, orchestrates and supervises sub-agents; the chief of staff or executive chef |
| Topology | The arrangement of agents a coordinator chooses for a batch of tasks |
| Sampling vs blocking | Reviewing a sample after merge instead of gating every PR on a human read |
| Two-way door | A change that can be merged and cheaply reverted |
| One-way door | A change that cannot be walked back, such as data loss |
| Verifiability | How far a domain's work can be checked programmatically; the deciding factor for autopilot |
| Proof / formal verification | Mathematically proving code correct, historically in a separate language such as Lean or TLA+ |
| Agent-oriented language | Potato's predicted new class of languages; Bend, which marries programming with proofs, is his example |
| Type narrowing | TypeScript's reduction of a broad type to a precise one via type guards; the model for constraining a codebase |
| God file | A huge file holding too much; Grokbot started as about eight of them at 10,000+ lines |
| Feature directory / registry | Dune's convention: each feature in its own directory, discovered by crawling the codebase |
| Lint rule | The default destination for any repeated agent mistake |
| Tautological test | A test that only restates the implementation; Matt's tip to eliminate them, adopted into pstack |
| TDD | Test-driven development; valuable as a word that reorients the agent toward tests, whatever its merits as dogma |
| Grill / grill-me | Matt's skill that interrogates you before building, drawing out precise words |
| Context, not control | A Netflix management principle Potato applies to agents: supply context and self-sufficiency instead of micromanaging |
| Company brain / context graph | Industry terms Potato finds needlessly abstract for teaching agents to fetch their own information |
| Nerd-sniped | Being pulled into an engineering rabbit hole; how the side project turned into pstack |
| Orchestrator | The early-2026 obsession with custom multi-agent orchestration in the terminal |
| Foot-gun | A pattern that makes it easy to hurt yourself; React has many, hence the ban-pattern routine |
| Sharp knives / garlic press | The tools a chef carries and the machines a kitchen owns: your skills and your deterministic tooling |

## Tools, projects, people and references

The transcript is auto-captioned, so several names arrive garbled; the table gives the likely real name, checked against the pstack repository where possible, and the spelling the transcript used.

| Name | What it is in the conversation | Transcript spelling |
| --- | --- | --- |
| [Potato / poteto](https://x.com/poteto) | The guest: Lauren Tan, React core team, ex-Meta and Netflix, now at Cursor; author of pstack | potato, Lauren, Laura |
| Matt | The host: TypeScript educator (Total TypeScript), skills-library author, filming a software-factory course | Matt |
| [pstack](https://github.com/backnotprop/pstack) | Potato's open-source skill library, published in Cursor's plugins repo (mirror linked); skills, playbooks and 24 one-line principles | PAC, Pstack |
| [poteto-mode](https://github.com/backnotprop/pstack/blob/main/skills/poteto-mode/SKILL.md) | pstack's entry skill: matches a task to a playbook (bug fix, perf, hillclimb, autopilot-full, orchestrate, autonomous run) and routes to other skills | potato mode |
| [create-verification-skill](https://github.com/backnotprop/pstack/blob/main/skills/create-verification-skill/SKILL.md) | Generates a project-local verify skill with a feature map; maintain-verification-skill keeps it in sync, which is the auto-maintenance he describes | the verification skill |
| [how](https://github.com/backnotprop/pstack/blob/main/skills/how/SKILL.md), [why](https://github.com/backnotprop/pstack/blob/main/skills/why/SKILL.md) | Walkthrough of how a subsystem works; why it was built that way, querying source control, issue tracker, docs and chat | how skill, why skill |
| [unslop](https://github.com/backnotprop/pstack/blob/main/skills/unslop/SKILL.md) | Removes AI tells from writing | unsop |
| [recall](https://github.com/backnotprop/pstack/blob/main/skills/recall/SKILL.md) | Rebuilds recent context on a topic from your own chat history into a current-state brief | recall |
| [correct](https://github.com/backnotprop/pstack/blob/main/skills/correct/SKILL.md), [automate-me](https://github.com/backnotprop/pstack/blob/main/skills/automate-me/SKILL.md) | The transcript-mining idea as skills: correct mines history for repeated mistakes and fixes each at the highest level (architecture, types, lint, CI, tests, docs); automate-me drafts your own mode skill from how you have worked | not named directly |
| [benny automation](https://github.com/backnotprop/pstack/blob/main/automations/benny) | A dormant pack in pstack that triages Slack issue reports, then reproduces and fixes confirmed bugs with UI evidence: the outer-loop triage he describes | not named directly |
| Grok Bot | The desktop app Potato gardens and maintains; also the personal-agent tool with connectors and routines that forms his outer loop | Grockbot, Grabbot, Grogbot, graphbot |
| Cursor Projects | Cursor's coordinator agents in the cloud; his inner loop | projects |
| Cursor agents window | The UI whose performance he was first asked to fix | agents window |
| SpaceX AI | How Potato refers to Cursor's current parent, said in passing | SpaceX AI |
| Dune | Cursor's internal, closed-source framework for Electron apps, an internal Next.js with strict lint and one way to do things | Dune |
| grill-me, wayfinder, docs | Skills from Matt's library mentioned as combinable with pstack | grill me, Wfinder, docs |
| Opus 5.5 | The frontier model Potato praises; pstack's default panel pairs it with Grok | Opus 5.5 |
| Playwright, Chrome DevTools Protocol | What the verification CLI glues together | Playright, Chrome DevTools protocol |
| Slack, X, email, Linear, Plaid | Connector sources for the outer loop | as named |
| Lean, TLA+ | Proof languages historically separate from the code they verify | lean, tla+ |
| Bend | A language that marries programming with proofs; his example of an agent-oriented language | bend d bend |
| Andrej Karpathy | Cited for auto-research (hill climbing) and the original definition of vibe coding | Andre Carpathy, Kapathy |
| Uncle Bob | Previous guest on the show, on software quality and agents | Uncle Bob |
| Gordon Ramsay | The chain-of-restaurants analogy | Gordon Ramsay |
| TypeScript Conf | Where Potato once spoke about constraining types | Typescript conf |
| Netflix | Source of the context-not-control principle | Netflix |
| agents | Garbled throughout the captions | Asians |

Sources: [pstack standalone mirror README](https://github.com/backnotprop/pstack) (opened for skill names, author and principles); the canonical plugin lives at [cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack). Everything else in this report comes from the transcript itself.
