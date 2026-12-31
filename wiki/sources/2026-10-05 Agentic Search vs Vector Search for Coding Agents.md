---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]", "[[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-02-24.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-03-00.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-04-08.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-04-36.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-06-06.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-07-40.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-09-28.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-10-44.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-12-20.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-13-18.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-13-50.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-14-20.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-14-40.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-15-14.jpg]]"]
related: ["[[Jess Wang]]", "[[Braintrust]]", "[[Evaluation Engineering]]", "[[Agentic Search]]", "[[Retrieval-Augmented Generation]]", "[[Agent Observability]]", "[[Eval Datasets]]", "[[Claude Code]]", "[[Cursor]]", "[[OpenAI]]", "[[Greptile]]", "[[2026-10-26 How to Build an AI Code Review Agent]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-10-25 How to Write Your First AI Eval]]", "[[2026-10-05 From Vibes to Production]]", "[[2026-05-27 The Maturity Phases of Running Evals]]", "[[2026-09-23 Building the Document Context Layer for AI Agents]]", "[[Retrieval Engineering]]", "[[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]", "[[Hybrid Search]]", "[[Chunking]]", "[[2026-09-16 Stop Chunking Like It's 2022]]", "[[2026-06-09 RAG Is Dead Right]]", "[[2026-07-22 CrabRAG Graph Memory Not More Tokens]]", "[[Graph RAG]]", "[[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]", "[[LLM-as-Judge]]", "[[2026-06-03 Benchmarking Semantic Code Retrieval on Claude Code]]"]
supersedes: []
superseded_by: []
tags: [evals, retrieval, evaluation, coding-agents, observability, talk]
aliases: [Agentic Search vs Vector Search, We Ran the Eval Braintrust, Jess Wang Braintrust Talk]
---

An 18-minute talk by [[Jess Wang]] (developer advocate, [[Braintrust]]) at the AI Engineer World's Fair 2026 (Expo Stage, 30 June 2026; posted 5 October 2026). The first half covers eval basics: what evals answer, the four parts of an eval (dataset, task, scorer, experiments), the observability-evals flywheel and evals as a team sport. The second half runs one eval: on bug-fix PRs from Microsoft's TypeScript Go repo, [[Claude Code]] finds and fixes the bug with either agentic search or vector search. Both reached 70% accuracy; vector search used about three times the tokens and cost ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]). Video: https://www.youtube.com/watch?v=T3SS931wU0I

This is a vendor talk: the screenshots are Braintrust's UI and the experiment is a small one-off run that she says has "so many holes". The transferable parts are the eval anatomy and the experiment design; Braintrust UI walkthroughs (natural-language querying, logs) are summarized in one line each.

## Key Points

### Why evals

- Don't ship on vibes (01:02): teams she talks to ship because engineering said it was ready or a PM "tried out a couple of prompts". What you want to hear instead: "I ran 200 different test cases, and 94% of them passed", or "this feature increased accuracy by 5%, but decreased tone by 5%" ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]).
- Evals are "a way to answer questions about your AI system" (01:30). Slide "Why evals? Evals help answer questions" ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]):

| Question type | Slide question |
|---|---|
| Model selection | Which LLM is the best choice for our needs? |
| User experience | How does the AI perform across diverse real-world scenarios? (spoken: English but not Japanese, Python but not TypeScript) |
| Cost efficiency | Can we achieve high performance without excessive costs? ("becoming more topical now") |
| Brand consistency | Does the AI reliably reflect our company's voice and standards? |
| Feedback integration | Are we learning from users and improving iteratively? |
| Debugging and regression detection | How do we know when something breaks or gets worse? |

![[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-02-24.jpg]]

- Regression example (02:25): in April 2025 [[OpenAI]] shipped a model update meant to make the model more helpful that made it sycophantic, "too agreeable and therefore less truthful"; the slide (a TechCrunch headline, "OpenAI explains why ChatGPT became too sycophantic") says OpenAI "had to revert an entire model update because the changes that were supposed to improve one aspect ... ended up breaking another". Her point: evals catch this kind of regression in complex, non-deterministic systems ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]).

![[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-03-00.jpg]]

### The four parts of an eval

- (03:02–04:32, slide "Evals") ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]):
  1. **Dataset**: the inputs; it "should cover the scenarios that matter to your product, like golden standard, edge cases, and failure modes you've seen in production".
  2. **Task**: "the system that takes an input and produces an output"; concretely a system prompt and the model that runs it.
  3. **Scoring**: "Break 'good' into specific facets—correctness, tone, policy compliance—and score each one. This prevents you from accidentally optimizing the wrong thing." Usually a PM or engineer writes the criteria; types she names are deterministic scoring, LLM-as-a-judge and human review.
  4. **Experiments**: "every configuration of a specific data set, a specific task, and a specific scoring system equals to one experiment"; testing a hypothesis means changing one of the three and running again ([04:08](https://www.youtube.com/watch?v=T3SS931wU0I&t=248s)).
- The slide's example scorer is an LLM judge named `BrandAlignment` (GPT-5 mini) for "Sunshine Co." support replies: five criteria (positive tone, proactive approach, apologetic when appropriate, solution-oriented, professional: no emojis, slang or profanity), then "Answer Y if all criteria are met, or N if any criteria are missing", with choice scores N = 0 and Y = 1 ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]). Inference: this one judge bundles five criteria into one label, unlike the slide's own advice to score each facet, and unlike [[LLM-as-Judge|one-quality-per-judge]] advice elsewhere in the wiki.

![[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-04-08.jpg]]

- Compare experiments (04:36, slide): pick two experiments to compare (the screenshot compares Vector Search and Agent Search), read green and red improvement and regression indicators, and drill into rows to see which test cases changed ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]).

![[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-04-36.jpg]]

- Product features shown, left out in detail (vendor description): natural-language questions across traces and experiments ("summarize my experiments", "highlight the problems", "which experiment performed the best"), which she finds useful for spotting hallucination or drift in long multi-turn traces (04:54); a CLI and an MCP server for the same; and production logging by wrapping code with the Braintrust SDK, with dashboards (05:47) ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]). The slide at 04:54 titled the query feature "Use Loop" (frame not kept).

### The observability-evals flywheel

- (06:06, diagram): App (app code and prompts) → Logs (real-world LLM inputs and outputs) → Datasets ("data filtered using tags, metadata, and human review") → Evals ("tasks, data, and scoring functions are used to evaluate performance") → "Results inform tweaks to app" ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]).
- Her walk-through: ship a docs chatbot; production logs arrive; sample "maybe like 10 to 20 rows" into a dataset; write task and scorer, run evals, tweak dataset, prompt or scorer across several runs; ship the change that wins; its effects show up in production logs and the loop repeats ([06:34](https://www.youtube.com/watch?v=T3SS931wU0I&t=394s)) ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]). See [[Eval Datasets]] and [[Agent Observability]].

![[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-06-06.jpg]]

### Evals are a team sport

- Slide (07:40) maps four roles to eight tasks: get real-world data into your eval platform, label sample data, develop hypotheses, decide on success criteria, tweak simpler tasks such as a prompt, tweak advanced tasks such as a tool call, develop scorers, analyze results ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]):
  - AI engineer: code changes and getting data into the platform.
  - Product manager: "usually spearhead evals at a company"; develops the hypothesis of what success looks like and tweaks prompts.
  - Subject matter experts: label data or provide ground truth, especially in niche domains (insurance, medicine, law).
  - Data analysts: analyze the results.

![[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-07-40.jpg]]

### The question: agentic search or vector search?

- Origin (08:52): her CEO Ankur sent her a [[Cursor]] post to eval. The slide (09:28) shows Cursor's post (27 Jan 2026): "Semantic search significantly improves coding agent performance. For very large codebases, Cursor's indexing process is now several orders of magnitude faster." Next to it ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]):
  - Ethan Lipnik (31 Jan): "Does anyone know why Codex and Claude doesn't use cloud-based embeddings like Cursor to quickly search through the codebase?"
  - Boris Cherny (@bcherny), replying: "Early versions of Claude Code used RAG + a local vector db, but we found pretty quickly that agentic search generally works better. It is also simpler and doesn't have the same issues around security, privacy, staleness, and reliability."
  - Kyle Corbitt (7 May 2025): "Agentic RAG works better than semantic search RAG and it's not even close. Will post results soon."
- She says Cursor used "semantic search, also known as agentic search" (08:52). The post itself is about semantic search over an index, that is, the vector side; Inference: a slip of the tongue, since the rest of the talk treats semantic search as vector search ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]).

![[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-09-28.jpg]]

- Vector search (09:32, slide "What is vector search?"): "1. Embed code chunks into vectors (numbers) 2. Given a query, find chunks with similar embeddings 3. Returns top N 'semantically similar' chunks"; embeddings live in a vector database (she names Qdrant and Pinecone) and a query like "where does the database logic in my code base live?" returns the chunks closest to "database" and "logic" ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]).
- Agentic search (10:44): give an LLM tools such as grep, find, ls, cat and bash; it explores "like a human would": look up a function name, open and read the file, follow the call into another file, repeat until it has found what it needs ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]). See [[Agentic Search]].

![[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-10-44.jpg]]

### Experiment design

- **Dataset** (11:26, slide "Experiment Design Overview: Dataset"): 1 found merged PRs with "fix" in the title in Microsoft's open-source TypeScript Go repo; 2 checked out the parent commit, the "buggy" state; 3 had Claude generate a bug task (like a Linear ticket) from the diff between buggy and fixed code; 4 fed that task to an LLM using either RAG or agentic search to find the buggy code ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]). She says about 20 PRs; the results slide says 10 rows (see Open Questions).

![[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-12-20.jpg]]

- **Task** (12:20, slide "Implementing Vector & Agentic Search"): both arms use the [[Claude Code]] harness "to keep the experiment consistent". Agentic search is Claude Code's default. For vector search ([12:47](https://www.youtube.com/watch?v=T3SS931wU0I&t=767s)) ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]):
  - Claude calls `run_vector_search.sh search --repo "..." --commit {commit_sha} "query"`.
  - To stop it falling back to grep and find: the `--disallowed-tools Grep,Glob` CLI flag plus explicit prompt instructions, because "prompting is never enough".
  - The prompt on the slide: "Your task is to fix the following bug. DO NOT write tests – just fix the bug in the source"; "CRITICAL: You can ONLY discover code via vector search. Grep, Glob, and Read tools are [disabled]"; once vector search names the relevant files, `cat` them; "Use the Edit tool to make changes"; workflow "1. Vector search to find relevant files 2. cat to read the files 3. Edit to fix the bug 4. Done"; "DO NOT use grep, find, ls, or any exploration commands – they will fail."
  - Inference: the vector arm could still `cat` whole files once vector search pointed to them, so it was vector search for locating plus full-file reads, not chunks alone.

![[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-13-18.jpg]]

- **Tracing subprocesses** (13:19, slides "Tracing Setup"): "Problem: Claude Code runs as subprocesses, traces are orphaned. Solution: Pass parent span IDs via environment variables. Result: Full visibility into every tool call, nested in our experiment." Before the fix the trace showed only a `run_claude_agent` span; after it, every turn, LLM call and terminal command (grep, bash, ls, find) nests under it, which she calls "really important" for debugging later ([14:08](https://www.youtube.com/watch?v=T3SS931wU0I&t=848s)) ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]). See [[Agent Observability]].

![[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-13-50.jpg]]

![[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-14-20.jpg]]

- **Scoring** (14:40, slide "Scoring"): score `test_passed` ("Did the test pass?"), binary: 100% if the fix passes the repo's own test suite, 0% if not; metrics: duration, total tokens, cost. The trace tree shows spans `reset_repo`, `run_claude_agent` (27.04 s of a 29.13 s task), `apply_test_files`, `run_tests`, `check_fix_applied`, and scores `test_passed`, `fix_applied`, `agent_success` ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]).

![[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-14-40.jpg]]

### Results

Slide "Results", "Ts-go (10 rows)" (15:14) ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]):

| Arm | Accuracy | Avg tokens | Avg cost |
|---|---|---|---|
| Vector | 70% | 2.9M | $4.40 |
| Agentic | 70% | 946k | $1.58 |

![[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-15-14.jpg]]

- Spoken summary: same accuracy, "vector search cost four times more than agentic search" ([14:57](https://www.youtube.com/watch?v=T3SS931wU0I&t=897s)); the video description repeats "about four times". The slide's numbers give about 2.8x on cost ($4.40 / $1.58) and 3.1x on tokens ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]). See Open Questions.
- Why vector search fell short, from reading the traces by hand (15:22): returned chunks "often miss things like imports or tool calls or the calling code above it", so the agent lacks the context to solve the bug. In one row the vector agent made 26 searches and still "couldn't piece together how three functions interacted across the file". The agentic run grepped the function name, read the whole function, spotted the flaw and followed the calling logic into another file ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]).
- Her framing: "vector search gave a lot of proximity to the correct code, but agentic search had more of the connective tissue" ([15:52](https://www.youtube.com/watch?v=T3SS931wU0I&t=952s)) ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]).
- Why it cost more (16:27): vector search kept searching, returning a chunk, searching again, and "all of those LLM calls piled up" ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]).

### Caveats she lists

- (16:48) Run multiple trials per task, because LLMs are non-deterministic and repeated trials make the score more trustworthy; her vector search implementation "was relatively weak"; expand the dataset (only about 20 rows) to more repos. The talk's point is to show an eval end to end, "not to create the best eval ever" ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]).
- Not stated: the embedding model, chunking scheme, vector store and top-N used, the Claude model, or how many trials ran per row ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]).

## Entities

- [[Jess Wang]]: speaker, developer advocate (developer relations engineer) at Braintrust.
- [[Braintrust]]: her company and the eval platform shown (experiments, comparison view, trace tree with score spans, natural-language queries, SDK, CLI, MCP server).
- [[Claude Code]]: the harness for both arms; `--disallowed-tools`; subprocess tracing.
- [[Cursor]]: its January 2026 semantic search post started the eval.
- [[OpenAI]]: the April 2025 sycophancy rollback as the regression example.
- Plain mentions: Microsoft (TypeScript Go repo), Qdrant and Pinecone (vector databases), Boris Cherny, Kyle Corbitt and Ethan Lipnik (posts on the slide), Ankur (Braintrust's CEO), TechCrunch, Linear.

## Concepts

- [[Evaluation Engineering]]: dataset, task, scorer and experiments; multiple trials; evals as a team sport.
- [[Agentic Search]]: the agentic arm and the result that it matched vector search at about a third of the cost.
- [[Retrieval-Augmented Generation]]: the vector arm (embeddings, vector database, top-N chunks) and why chunks lacked context.
- [[Agent Observability]]: the flywheel from logs to datasets to evals; parent span IDs to un-orphan subprocess traces.
- [[Eval Datasets]]: a dataset built from merged fix PRs at their parent commits, scored by the repo's own tests.
- [[LLM-as-Judge]]: named as one scoring type; the BrandAlignment judge example.

## Notable Quotes

- "Every configuration of a specific data set, a specific task, and a specific scoring system equals to one experiment." (04:08)
- "Evals are a team sport." (07:47)
- "If you've ever done this before, you know that prompting is never enough." (12:47, on forcing vector-only search)
- "Vector search gave a lot of proximity to the correct code, but agentic search had more of the connective tissue to connect the actual logic of those chunks of code." (15:52)

## Transcript Corrections

- 00:12 "BrainTrust" → "Braintrust" (description, slide)
- 00:12 "Jess" → Jess Wang (description; title card "Jessica Wang, DevRel Engineer")
- 02:02 "does AI reliably affect our company's voice" → "reflect" (slide)
- 03:43 "human in review" → "human review" (context). Inference.
- 08:52 "my CEO Ankur" → Ankur, Braintrust's CEO. Inference: Ankur Goyal; the surname is not said or shown.
- 10:44 "give an LM tools" → "LLM" (context)
- 11:26 "TypeScript go repo" → Microsoft's TypeScript Go repo, "Ts-go" on the results slide (slide, description)
- 12:47 "the disallowed tools flag" → `--disallowed-tools` (slide)
- 13:19 "trace running the traces" → running the traces (context; false start)

## Open Questions

- Chunking scheme unknown: AI21's experiments show recall varies widely with chunk size and that the best size depends on the query ([[2026-09-16 Stop Chunking Like It's 2022]]), so the vector arm's result may depend on a choice the talk does not state. See [[Chunking]].
- Rows: she says "maybe ... like 20 different PRs" (12:17) and "only ran this on like 20 different rows" (17:16), but the results slide says "Ts-go (10 rows)". Inference: 70% on 10 rows is 7 of 10 per arm, one trial each as far as stated, too few to separate the arms on accuracy ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]).
- "Four times the cost": the talk and description say about 4x, the slide's averages give about 2.8x on cost and 3.1x on tokens. The wiki pages use the slide's numbers ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]).
- Against [[Greptile]]'s view: [[Daksh Gupta]] says grep is imprecise and expensive and that most coding-agent tokens go to grep and file reads, so Greptile indexes the codebase ([[2026-10-26 How to Build an AI Code Review Agent]]). In this eval the agentic arm used a third of the vector arm's tokens. The setups differ (Greptile's index holds flows and file lists, not raw chunks, and serves review, not bug fixing), and Wang calls her vector implementation weak.
- Against [[Cursor]]'s post that semantic search "significantly improves coding agent performance" (January 2026, shown on the slide): no accuracy gain here, on 10–20 rows of one repo with a deliberately simple index ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]). Cursor's post likely means semantic search in addition to grep, not instead of it (Inference); this eval tested replacement only.
  - Cursor's own numbers are now in the wiki: its semsearch post (6 Nov 2025) reports +12.5% average answer accuracy on an internal benchmark with semantic search in addition to grep, vendor-reported ([[2026-06-09 RAG Is Dead Right]]). This supports the Inference above.
- Hybrid not tested: the vector arm was barred from grep and glob, so the eval does not say whether adding vector search to agentic search helps ([[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]).
  - George He ([[LlamaIndex]], 2026) argues that the code result does not transfer to company documents (code is small, structured, plain text and on disk) and puts hybrid retrieval and grep in one harness, without a measured comparison ([[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]).
- Vector vs graph: Stephen Chin's vendor demo (Neo4j, July 2026) has a vector-store agent fail two home-lab questions that a graph-memory agent answered, same model; it does not test agentic search. See [[2026-07-22 CrabRAG Graph Memory Not More Tokens]] and [[Graph RAG]].
