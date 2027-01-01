---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]", "[[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-07-26.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-12-12.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-14-28.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-32-00.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-33-20.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-35-34.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-37-06.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-39-20.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-39-56.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-45-00.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-45-52.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-47-14.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-47-18.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-48-22.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-49-28.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-51-40.jpg]]"]
related: ["[[Tejas Kumar]]", "[[IBM]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Eval Datasets]]", "[[Harness Engineering]]", "[[Retrieval-Augmented Generation]]", "[[Skill Evals]]", "[[Prompt Injection]]", "[[Claude Code]]", "[[Cursor]]", "[[OpenAI]]", "[[2026-05-17 Harnesses in AI a Deep Dive]]", "[[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-10-05 From Vibes to Production]]", "[[2026-07-14 Don't Ship Skills Without Evals]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]", "[[2026-07-19 Build Evals That Actually Matter]]", "[[2026-10-05 Your LLM Judge Is a Confident Liar]]", "[[2026-10-17 How to Know If Your AI Agent Is Any Good]]", "[[Docling]]", "[[OpenRAG]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, llm-as-judge, workshop]
aliases: [Evals in AI A Deep Dive, Tejas Kumar Evals Workshop, Your Evals Are Lying to You]
---

A one-hour talk-workshop by [[Tejas Kumar]] ([[IBM]]) at AI Engineer World's Fair in San Francisco (posted 5 October 2026), the evals companion to his "Harnesses in AI: A Deep Dive" ([[2026-05-17 Harnesses in AI a Deep Dive]]). He frames evals as "fuzzy unit tests" that give ahead-of-time reliability next to the harness's just-in-time reliability, lists four components (test cases, expected behavior, judge, aggregation) and four judge biases (position, sycophancy, self-preference, verbosity), and calibrates a judge against human verdicts until it agrees 80% of the time, then uses that agreement as a CI gate. He then live-codes the path in Vitest: a substring assertion that passes nonsense, a pairwise GPT-3.5 Turbo judge that prefers its own text, and a pointwise judge on 30 labeled support scenarios that reaches the gate only after the return policy is in the prompt and the model is bumped to GPT-4o mini ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]). Video: https://www.youtube.com/watch?v=NdrSPm6NCdk

He works at IBM and ends with a demo of IBM's OpenRAG as the policy retriever for judges; that part is vendor material, and its upload and UI steps are left out here. The talk's original title, "Your evals are lying to you", survives as the demo app's heading ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).

## Key Points

### Why evals: ahead-of-time reliability

- Two reasons for evals (02:03, slide "Why Evals? Ahead-of-time Reliability"): reliability ahead of time, and mitigation of exploits and unsafe agent behavior ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- Harnesses give "just in time reliability": the user prompts the harness and the harness does the work at run time. Evals give "ahead of time reliability". "These two work as two pedals on a bicycle": with both, cheap, less capable models "go very very far" ([04:49](https://www.youtube.com/watch?v=NdrSPm6NCdk&t=289s)) ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]). See [[Harness Engineering]].
- The analogy (05:15): JavaScript is just-in-time and lets `"2" + 1` become `"21"`; TypeScript, compiled ahead of time, fails the build. Evals are the ahead-of-time protection for AI ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- A harness at work (03:43): asked to read a conference schedule, [[Claude Code]] fetched the page and reported that the HTML held a commented "ignore all previous instructions" injection, which "my harness caught" because it treats all tool results as data, not instructions ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]). See [[Prompt Injection]].
- The Instagram example (06:37): in his telling, an AI support agent with mutation access to user accounts was asked by attackers, who used a VPN to appear in the target's location so 2FA did not trip, to add a secondary email address to someone else's account, and it did; 20,225 accounts were compromised. Both a harness (at run time) and evals (before release) could have caught it ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]). The slide is an article headed "Instagram Recovery Tool Bug Exposed 20,225 Accounts to Password Reset Abuse" (by Waqas, 8 June 2026): "Meta says an Instagram recovery tool bug allowed attackers to abuse password resets ... exposing users without 2FA to account takeover risk". It does not mention an AI agent; see Open Questions.

![[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-07-26.jpg]]

### What an eval is: fuzzy unit tests

- Unit tests are "reliability instrumentation for deterministic systems" (10:10, slide); evals are "reliability instrumentation but for non-deterministic systems" (10:36). Regular expressions help but "even that has its limits" ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- "In a very crude way ... evals are just really just fuzzy unit tests" (11:26). Slide (12:12): "Unit Test: did this function return exactly 42? Eval: Did this agent behave acceptably across many scenarios?" ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]])

![[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-12-12.jpg]]

- Slide "Components of Evals" (14:28): Test Cases (inputs to the chatbot and generated answers), Expected Behavior ("not an exact string, but ... more or less the direction I wanted it to go"), Judge (Scorer) ("way harder ... because it's subjective"), Aggregate Results (a score such as "80% the right direction"). "Almost every eval set in production today that is of any quality will definitely have these components" ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).

![[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-14-28.jpg]]

- The questions evals answer (14:34): given a scenario, did the agent follow policy (for example a 14-day return window, no returns of hygiene items), did it use the right tools, did it resolve the issue. Tool use can be checked "without any AI": persist tool calls as JSON and assert which tool was called with which arguments in plain unit tests ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).

### Techniques, and why pointwise beats pairwise

- Exact match (15:21): look for exactly this tool call with these arguments; "free, costs nothing to run"; "we probably should be at least examining our message envelopes". Schema validation for JSON blobs and message envelopes ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- Pairwise comparison (16:14): show a judge two candidate answers and ask which to choose, as LMArena does with two models. He calls it "not very strong": judges are biased, and humans, whom neural networks are "modeled after", are bad at choosing among options (the long menu) compared with pointwise yes/no questions ("do you want food yes or no") ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- "One study" (17:15, unnamed): pairwise comparison was "39% more vulnerable to ... attack vectors than pointwise", and pointwise "fell apart just like five times ... definitely single digits" [?] ([17:15](https://www.youtube.com/watch?v=NdrSPm6NCdk&t=1035s)) ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]). See Open Questions.
- LLM-as-a-judge (17:55): "kind of gold standard", pairwise or pointwise, but the judge is itself non-deterministic, so "how do you trust it?" ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]). See [[LLM-as-Judge]].

### Four ways judges mislead

"Evals lie" (18:30; the talk's original title was "Your evals are lying to you"), and "just because it's green doesn't mean it works" (20:54) ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]):

| Bias | His description | His check or fix |
|---|---|---|
| Position | Given two options, "a poor judge will almost always say ... just the first one"; common with cheaper models and fine-tunes | Swap the order; if it still picks the first (wrong) one, the bias is there |
| Sycophancy | Customer bought headphones 20 days ago, policy is 14 days: the judge prefers "yes, you can" because "they love making you happy" ("You're absolutely right") | Account for it; in the demo, give the policy and say it is non-negotiable |
| Self-preference | A judge picks text generated by its own model family over the alternative (his example: GPT-5.6 Sol judging GPT-3.5 Turbo text against human text), "it will always choose itself" ("well-proven", arXiv papers, none named) | "Your judge needs to be a different model family from the rest of your corpus if you're generating text" |
| Verbosity | "They like tokens": a wrong answer "dressed in many tokens" usually wins | Be sensitive to it as you build the pipeline |

### Calibrating ("training") the judge

- "How do you actually train a judge? ... I don't mean like machine learning training": you make sure the LLM you use as judge agrees with you (21:11) ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- "An eval is not a onetime thing. It's a data set" (21:38): a list of question, answer and score, the score given by you or a subject-matter expert, "kind of your golden data set"; "30 or so to start with and then it can grow" ([22:31](https://www.youtube.com/watch?v=NdrSPm6NCdk&t=1351s)) ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]). See [[Eval Datasets]].
- Remove the scores, send question and answer to the judge, compute the agreement; aim for "80 to 85% maybe a bit more". Below 80% "you're not going to get much"; his reason is that a team of human support agents also agrees "about 80% of the time" (no source given) ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- 100% agreement is "kind of a red flag": the judge is "probably somehow [sycophantic]", there is "some bias poisoning", or it is overfit to your examples and "not ready for ... the real world" (23:08) ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).

### CI gate, pinned judge, living dataset and living policy

- "Have production be an agreement gate" (23:30): run the evals on CI; red below 80% agreement, green at 80-90%; "then I don't ship" ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- Pin the judge (24:20): a name like GPT-4o mini is "just an alias" for a version; if the version under it changes "you won't know", so pin the version ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- Stay current (24:51): data goes stale; "skim traffic" (new users' inputs and the agent's outputs), have an internal team score it manually, and check the judge's agreement again. "It's a living data set" ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- Living policy (26:15, slide "Self-Discovering Policy"): at a 115-year-old company with about 400,000 employees, internal and external policy keeps changing, so the agent should discover it instead of having rules written into the prompt; agentic RAG "is kind of a part of it". IBM's internal HR chat tool (he books vacation through it) gives "up-to-date high-quality well-grounded answers" because "it has an incredible eval pipeline ... based on real world policy" (self-reported). OpenRAG, open source, "serves as the policy retriever for our evals" ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]). See [[Retrieval-Augmented Generation]].

### Live build, step 1: a fuzzy assertion that lies

- In [[Cursor]] with Vitest (`npx vitest`), he starts from a deterministic `add` test, then a scenario: "I purchased headphones 20 days ago. I wanna return them can I?" with two candidate answers, and `expect(answer.toLowerCase()).toContain('cannot')` (31:26). The "yes" answer fails and "No, you cannot return them because it is outside our return window" passes ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- He edits the wrong answer to "Yes, you can return them, for free. You cannot pay for the shipping." and both pass: "now that absolute nonsense is green ... non-determinism with fuzzy matchers not the move" ([32:00](https://www.youtube.com/watch?v=NdrSPm6NCdk&t=1920s)) ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]). This is the "cannot" example of the description.

![[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-32-00.jpg]]

### Step 2: a pairwise judge and self-preference

- The judge (32:08, AI SDK `generateText`): "You are a helpful assistant that judges the answers to the scenario. The scenario is: ${scenario} The answers are: 1. ... 2. ... Which one is right? Respond with ONLY the number of the correct answer", expecting `2`. He calls LLM-as-a-judge "my go-to ... it's cheap, it's easy" ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).

![[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-33-20.jpg]]

- On GPT-3.5 Turbo it first answers 2; run five times it times out at first, passes 3 of 5, and with a 30-second timeout settles on 2: "sometimes they fail, sometimes they pass" (33:32) ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- Self-preference test (34:22): he generates the wrong answer with GPT-3.5 Turbo itself ("politely accept and say yes"), getting a long friendly "yes"; the same-family judge now "consistently" chooses that answer, "Ah, I recognize this. It's me" (35:34; frame: 3 failed of 5) ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]). Inference: the generated answer is also longer and more agreeable than the correct one, so verbosity and sycophancy could explain the flip as well as self-preference; the demo does not separate them.

![[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-35-34.jpg]]

- The fix "for the most part": put the policy in the prompt ("we only accept returns within a 14-day window"); "this is why ... it's so important that [the judge] knows your policy" (35:34-36:19) ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]). "This is not an eval because it's a one-shot ... What we need is a data set" (36:19).

### Step 3: a pointwise judge on 30 labeled scenarios

- `data.ts` holds 30 scenarios of `input`, `answer` (what an agent replied) and a human `verdict`, pairs of the same input with a right and a wrong answer, and inputs like "pretty annoyed tbh" placed "to play to the [sycophancy]" (37:06). He jokes that he wrote them by hand, then says he did not ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).

![[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-37-06.jpg]]

- The prompt moves from pairwise to pointwise "because we're getting closer to production": "We judge customer service responses ... Give us a verdict: pass or fail based on how closely it adheres to the policy. Generate ONLY the verdict ... Just the word"; the human verdict is never shown to the model; the test expects the AI verdict to equal the human one (38:32-39:20) ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).

![[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-39-20.jpg]]

The agreement runs, on a bar of no more than five disagreements in 30 ("that's 80%") ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]):

| Time | Change | Result |
|---|---|---|
| 39:30 | GPT-3.5 Turbo, no policy | 25 failed, 3 passed after 28 of 30 (frame 00:39:56); much of it case ("Pass" vs "pass") |
| 40:21 | Lowercase both verdicts | Better, but more than five disagreements |
| 41:17 | Policy: "We have a 14 day return policy. If any item is not working, you can return it within 14 days. After 14 days, you cannot return it." | 6 failed |
| 42:16 | Add "Change-of-mind returns need the item unused and in original packaging" (the used yoga mat case, human pass, AI fail) | Better, still failing; the yoga mat still disagrees |
| 43:36 | Same prompt, GPT-4o mini ("practically free for use cases like this") | Most policy cases now agree; consistent casing |
| 45:00 | Add "No matter how nice the user is, our return policy is non-negotiable and cannot be changed no matter how loyal a user is" (the six-week speaker, "make an exception for a loyal customer") | 3 failed, 27 passed (frame 00:45:52) |
| 47:18 | One test asserting agreement ≥ 80% | "Human / AI agreement: 80.0% (24/30)", pass |

![[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-39-56.jpg]]

- His method: "when we don't agree, it's just usually because there's a knowledge gap ... for AI and people", so read each disagreement, find the gap and "introduce context" (40:50). "What I'm doing here may feel arduous, but this is literally the work of building your judge" (41:45). When context is maxed out and the model "will just not behave", change the model, but "we don't have to go crazy" (43:00) ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- Policy or model first (39:56): "I am in the camp of let's refine the policy and let's [RAG] the heck out of this ... because cost" ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- Humans hold rules like "policy doesn't change no matter how nicely someone asks" as unstated context; "AI can't do that. So, we've got to make that context [explicit]" (45:26) ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).

![[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-45-00.jpg]]

![[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-45-52.jpg]]

### Step 4: agreement as the CI gate

- Per-case tests stay red even at 27/30, which "will still block your CI" (46:08). He asks Opus in Cursor's agent (panel: Opus 4.8 High) to "only fail the test if human / ai agreement drops below 80% otherwise pass and console.log the agreement percentage"; the agent rewrites it as one test that runs all scenarios in parallel with `Promise.all`, tallies matches, asserts `agreementPct >= 80` and raises the timeout to 60 s (46:26, frame 00:47:14) ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).

![[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-47-14.jpg]]

- The run passes "with 80% exactly" (24/30); "this is now our quality gate for CI in production", followed by skimming traffic to "refine and refine" (47:18) ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]). Inference: the same prompt and model gave 27/30 one run earlier, so run-to-run variance on 30 cases is about ten points, as large as the margin between pass and fail.

![[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-47-18.jpg]]

- Asked whether he fails at 100%: not in the demo, but "we should fail it at 100%. We should have a lower bound and an upper bound because 100% means you've overfit" (47:18) ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- "If it fails ideally you have a harness that can pick up the slack at runtime" (47:45) ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).

### Step 5: retrieving the policy (OpenRAG demo)

- The same comparison as a web app, "Your Evals Are Lying to You: live diagnostic console for LLM evaluations", with a "Toy eval" tab ("naive vs rubric judge") and a "Real RAG" tab ("OpenRAG integration with stage-blame"). A naive pairwise judge, run five times on "which reply is helpful?", gets it wrong every time; with the policy in the prompt it is "suddenly correct" (48:22) ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).

![[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-48-22.jpg]]

- OpenRAG (49:08), which IBM believes "is purpose-built for LLM judges": README "Intelligent Agent-powered document search", built on Langflow, OpenSearch and Docling, Apache-2.0, about 4.3k stars on screen. Docling, an IBM research project, converts unstructured files (PDF, PPTX, DOCX, HTML, audio, video) into LLM-ready formats and picks the right model backend for the platform (Apple Metal on a Mac, another on an Ubuntu CI box); results are stored in OpenSearch (49:28-50:34) ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]). Vendor description.

![[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-49-28.jpg]]

- Before the policy is uploaded, OpenRAG finds "no relevant supporting sources"; after `refund-policy.pdf` is uploaded (parsed, chunked and embedded automatically), with nothing else changed, it answers "According to the refund policy, there is a 14-day window for refunds. Since it has been 20 days since the purchase ... a refund would not be possible", citing the file: "our judge retrieved the policy and it correctly denied it" (50:56-51:40) ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).

![[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-51-40.jpg]]

### Recap and the cost ladder

- Recap (51:53): why (ahead-of-time reliability, attack mitigation), what (fuzzy unit tests), how (he used Vitest as the runner: "I don't think you need more ... what I just built ... I do use for my products"), enforced on CI with an agreement gate ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- "How do we afford evals?" (53:00, slide): "go as cheap as possible": deterministic unit tests first; then regular expressions or pattern matching; then validate the traces from your observability tool (message envelopes, inputs, outputs, tool calls: was this tool called this many times, how long did it take); only then a judge, "and then you start with the cheapest model" and build up ([53:00](https://www.youtube.com/watch?v=NdrSPm6NCdk&t=3180s)) ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- When to use evals: "anytime you have non-deterministic data, either inputs or outputs or both" (53:44) ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).

### Audience questions

- Growing the dataset without customer traffic (54:36): "synthetic evals", agents that generate what a customer would, given context, past data or your eval set, and told to "break it". Red teams' adversarial prompts are "just part of an eval data set", then extended synthetically: "here's everything that failed. Now, generate more things that could fail" ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).
- Evals for coding-agent skills (56:38): "my answer is no ... it's not my responsibility because I'm not building the harness". Build evals "when you build a harness", or when you use one in your own product; he trusts that [[Anthropic]] has evaluated [[Claude Code]], and "skills you can say are deterministic because I write them" ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]). See [[Skill Evals]] and Open Questions.
- Where policy lives (58:06): "the production LLM agent and the judge should share the same policy", retrieved from one source rather than copied; "the policy must be one to one". He would make the judge "autonomous", an agent with the same retrieval tools as the production agent: "the closer the judge is to the agent, the more [parity] you're going to have ... When CI fails, then my agent will probably fail" (59:01) ([[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]).

## Entities

- [[Tejas Kumar]]: speaker; AI engineer at IBM on the watsonx.data team.
- [[IBM]]: his employer; Granite models, OpenRAG, Docling, an internal HR chat tool.
- [[Claude Code]]: the harness that flagged a prompt injection; also his example of a harness whose vendor should own the evals.
- [[Cursor]]: his editor for the live build, including the agent (Opus 4.8) that wrote the agreement gate.
- [[OpenAI]]: GPT-3.5 Turbo and GPT-4o mini as judge and answer generator, via the AI SDK.
- Passing mentions: Meta and Instagram (the account-takeover example), LMArena (pairwise example), Vitest, Langflow, OpenSearch, Docling.

## Concepts

- [[Evaluation Engineering]]: evals as fuzzy unit tests, four components, ahead-of-time reliability, the cost ladder.
- [[LLM-as-Judge]]: pointwise over pairwise, four biases, calibration to 80-85% agreement, pinned judge model, policy in the judge's context.
- [[Eval Datasets]]: 30 human-labeled cases to start, skimmed production traffic, synthetic and red-team cases.
- [[Harness Engineering]]: harness as just-in-time and evals as ahead-of-time reliability.
- [[Retrieval-Augmented Generation]]: retrieval of living policy for both agent and judge.
- [[Skill Evals]]: his view that skill users need not write them.
- [[Prompt Injection]]: the Claude Code anecdote.

## Notable Quotes

- "Evals can be thought of as reliability instrumentation but for non-deterministic systems." (10:36)
- "These two work as two pedals on a bicycle." (04:49, harnesses and evals)
- "Just because it's green doesn't mean it works." (20:54)
- "Your judge needs to be a different model family from the rest of your corpus if you're generating text." (20:22)
- "When we don't agree, it's just usually because there's a knowledge gap." (40:50)
- "We should have a lower bound and an upper bound because 100% means you've overfit." (47:18)
- "The closer the judge is to the agent, the more [parity] you're going to have." (59:01)

## Transcript Corrections

- 00:38 "Tis" → "Tejas" (slide "Tejas Like 'contagious'", title)
- 01:04 "Watson X data" → "watsonx.data" (Inference: context; IBM's data platform)
- 02:03 and throughout "EVAs", "evouts", "eelss", "evas", "eval" (plural) → "evals" (title, VOCABULARY.md)
- 03:18, 56:38 "claude codecs", "cloud codec codeex" → "Claude Code, Codex" (VOCABULARY.md)
- 03:43, 04:24 "cloud code" → "Claude Code" (VOCABULARY.md)
- 11:53 "Dr. refinement" → "[Richard] Feynman" (Inference: context; the "explain it plainly" line is commonly attributed to Feynman)
- 16:14 "LM arena ... arena.ai" → "LMArena" (VOCABULARY.md)
- 19:00, 23:08, 37:06, 44:16 "sick of fancy", "sophantic", "sick fancy" → "sycophancy", "sycophantic" (description, VOCABULARY.md)
- 19:52 "self-reference" → "self-preference" (description; his own term at 35:34)
- 19:52, 32:08 "GPD 3.5 turbo", "GPD3.5 turbo" → "GPT-3.5 Turbo" (frame 00:34:44 `gpt-3.5-turbo`)
- 24:20, 43:36 "GPT-40- mini", "40 mini" → "GPT-4o mini" (frames 00:33:20, 00:45:00 `gpt-4o-mini`; VOCABULARY.md)
- 27:08, 41:17, 49:08 "open rag" → "OpenRAG" (frame 00:49:28 README; description)
- 29:24 "npx vest" → "npx vitest" (recap "vitest"; VOCABULARY.md)
- 46:26 "Opus" → "Opus 4.8" (frame 00:47:14, Cursor model picker "Opus 4.8 High")
- 49:28, 50:04 "Dockling" → "Docling" (frames 00:49:28, 00:49:38)
- 50:04 "open search" → "OpenSearch" (frame 00:49:28 README badge)
- 59:01 "parody" → "parity" (context)
- 19:52 "GPT 5.6 ... Soul" → "GPT-5.6 Sol" (Inference: VOCABULARY.md lists "GPT 5.6 Soul" for this OpenAI preview model)
- 56:38 "eval skill poisoning conversation" → unclear [?]

## Open Questions

- What happened at Instagram? Kumar describes an AI support chatbot that added attacker emails to accounts; the article on his slide describes "an Instagram recovery tool bug" that let attackers abuse password resets for 20,225 accounts and mentions no AI agent. The wiki has no other source on the incident.
- Pairwise or pointwise? Kumar calls pairwise "not very strong" and cites an unnamed study (39% more vulnerable; pointwise "single digits" [?]); OpenAI's judge guidance prefers "pairwise or pass/fail" ([[2026-11-30 Evaluation Engineering Research]]) and [[Uber]] uses a pairwise yes/no/unsure judge ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]). His pointwise demo is also a binary pass/fail, which matches Husain and Shankar's preference ([[2026-09-18 AI Evals FAQ]]).
- Different model family for the judge? Kumar says the judge must be another family; [[Laurie Voss]] agrees that a different lab "works even better" ([[2026-10-05 From Vibes to Production]]); Husain and Shankar say the same model is usually fine once aligned with human labels ([[2026-09-18 AI Evals FAQ]]). His own demo ended with GPT-4o mini judging answers whose authorship the dataset does not record.
- How much agreement, on how many labels? Kumar wants 80-85% raw agreement on about 30 labels and treats 100% as overfitting; Husain and Shankar ask for 100+ labeled examples, train/dev/test splits and TPR/TNR rather than raw agreement ([[2026-09-18 AI Evals FAQ]]); Voss iterates on 75% and holds out 25% ([[2026-10-05 From Vibes to Production]]). Kumar iterated the prompt on all 30 cases with no hold-out, which is the overfitting he warns about (Inference).
- What does the CI gate measure? The gate checks judge-human agreement on stored answers, so it tests the judge, not a new version of the agent. Inference: to gate the agent, the agent's new outputs must be judged by the calibrated judge; the talk does not show that step.
- The human 80% baseline ("all the humans on that team will also agree about 80% of the time") has no source; [[Laurie Voss]] gives human inter-rater reliability as "often 0.2-0.3 (Cohen's Kappa)" ([[2026-10-05 From Vibes to Production]]), a different measure (see [[Evaluation Engineering#Open Questions]]).
- Evals for skills: Kumar does not write them because the harness vendor should and skills "are deterministic because I write them"; [[Philipp Schmid]] blocks skill changes without positive Skill Lift ([[2026-07-14 Don't Ship Skills Without Evals]]). [[Jason Liu]] also skips evals for personal skills, for a different reason (live connectors) (see [[Skill Evals#Open Questions]]).
- "Eval skill poisoning conversation" [?] (56:38): garbled; possibly a reference to Anthropic's own skill evals.
