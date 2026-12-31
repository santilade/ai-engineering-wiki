---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]", "[[raw/software-factories/ai-engineer/2026-10-06-cooking-with-codex-charlie-guo-gabriel-chua-openai]]", "[[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]", "[[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]"]
related: ["[[2026-07-24 Setting Yourself Up for Success]]", "[[OpenAI]]", "[[Codex]]", "[[Computer Use]]", "[[Orchestration Engineering]]", "[[Memory Engineering]]", "[[Agent Skills]]", "[[Context Compaction]]", "[[Dominik Kundel]]", "[[LLM Wiki]]", "[[Obsidian]]", "[[OpenAI Agents SDK]]", "[[2026-08-10 How Codex Works]]", "[[Philipp Schmid]]", "[[2026-12-07 I Deleted 90 Percent of My Harness]]", "[[2026-07-09 The Golden Age of AI Engineering]]", "[[Peter Steinberger]]", "[[Romain Huet]]", "[[2026-10-06 Cooking with Codex]]", "[[Charlie Guo]]", "[[Gabriel Chua]]", "[[2026-09-16 Stop Chunking Like It's 2022]]", "[[2026-06-09 RAG Is Dead Right]]", "[[Agent Instruction Files]]", "[[Hermes Agent]]", "[[Agent Permissions]]", "[[Agent Verification]]", "[[Bash Is All You Need]]", "[[Code Review Agents]]", "[[Long-Running Agents]]", "[[Loop Engineering]]", "[[Model Routing]]", "[[Prompt Engineering]]", "[[Self-Improvement Loop]]", "[[Skill Evals]]", "[[Taste]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people, openai, retrieval]
aliases: [jxnl, Jason Liu OpenAI]
---

Jason Liu works in Developer Experience at [[OpenAI]], helping developers use [[Codex]], the [[OpenAI Agents SDK|Agents SDK]] and the OpenAI API; before OpenAI he created Instructor, a library for structured LLM outputs. In this wiki he is the source for using the Codex desktop app as a general computer tool, run through long-lived pinned threads ([[2026-07-24 Setting Yourself Up for Success]]).

## Details

- Handles: x.com/jxnlco, jxnl.co; GitHub `jxnl` (his `personal-monorepo-template`) ([[2026-07-24 Setting Yourself Up for Success]]).
- His work at OpenAI spans prototypes and demos, evals and hill climbing, launch videos, developer partnerships, education and operations, all run from the Codex app, with slides served in its in-app browser ([[2026-07-24 Setting Yourself Up for Success]]).
- Positions he argues (July 2026): compaction makes five-week-old threads usable, so pinned threads become teammates and thread-to-thread messaging creates manager threads; voice input over typing; Appshots (screenshot plus accessibility tree) as the best way to bring context in; personal skills shipped without evals and improved on every mistake; low and medium reasoning are underrated ([[2026-07-24 Setting Yourself Up for Success]]). See [[Context Compaction]], [[Orchestration Engineering]], [[Computer Use]].
- "Rag is dead. Spinning up 20 Codex spark subagents to search your filesystem is the solution" (post on X, 5 March 2026 per the slide, shown by Yuval Belfer of [[AI21 Labs]] as one of the "RAG is dead" claims he argues against) ([[2026-09-16 Stop Chunking Like It's 2022]]). See [[Retrieval-Augmented Generation]].
  - The same post opens Kuba Rogut's "RAG is dead, right??" talk ([[turbopuffer]]), which answers it by redefining RAG to include grep and filesystem tools ([[2026-06-09 RAG Is Dead Right]]).
- He says he has "unlimited tokens" and rarely watches agents work, which colours his model and cost choices ([[2026-07-24 Setting Yourself Up for Success]]).

## Relationships

- Works at [[OpenAI]] on [[Codex]] developer experience; [[Dominik Kundel]], also at OpenAI, explains the Codex harness from the inside ([[2026-08-10 How Codex Works]]). Inference: read together, Kundel covers the mechanisms and Liu the daily use.
- His personal memory vault resembles an [[LLM Wiki]] and uses [[Obsidian]] ([[2026-07-24 Setting Yourself Up for Success]]).
- OpenAI colleagues: [[Romain Huet]] heads Developer Experience, and [[Peter Steinberger]]'s manager thread is close to Liu's pinned Chief of Staff ([[2026-07-09 The Golden Age of AI Engineering]]).
- His add-a-surface approach (structured plugins, Appshots, computer use) runs against [[Philipp Schmid]]'s "give the model a computer, not a toolbox" ([[2026-12-07 I Deleted 90 Percent of My Harness]]). See [[2026-07-24 Setting Yourself Up for Success#Open Questions]].
- [[Charlie Guo]] and [[Gabriel Chua]] gave the day-one Codex workshop (29 June 2026) and pointed to Liu's next-day workshop for the step-by-step version ([[2026-10-06 Cooking with Codex]]).
- See also: [[Agent Instruction Files]], [[Hermes Agent]], [[Agent Permissions]], [[Agent Verification]], [[Bash Is All You Need]], [[Code Review Agents]], [[Long-Running Agents]], [[Loop Engineering]], [[Model Routing]], [[Prompt Engineering]], [[Self-Improvement Loop]], [[Skill Evals]], [[Taste]].
