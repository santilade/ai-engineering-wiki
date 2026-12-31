---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]", "[[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-01-18.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-02-56.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-03-48.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-05-00.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-06-28.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-07-50.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-08-44.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-10-18.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-11-30.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-12-18.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-13-36.jpg]]"]
related: ["[[Universal Verifier]]", "[[LLM-as-Judge]]", "[[Verifier's Law]]", "[[Human Evaluation]]", "[[Reward Hacking]]", "[[Post-Training]]", "[[Evaluation Engineering]]", "[[Validation Engineering]]", "[[Agent Benchmarks]]", "[[Computer Use]]", "[[Automatic Prompt Optimization]]", "[[Eval Datasets]]", "[[Agent Verification]]", "[[2026-11-05 How Netflix Evaluates AI When There's No Right Answer]]", "[[2026-10-05 Evals in AI a Deep Dive]]", "[[2026-10-05 From Vibes to Production]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, llm-as-judge, computer-use, post-training, benchmarks]
aliases: [Your LLM Judge Is a Confident Liar, Building Better Verifiers, Universal Verifier Talk]
---

A 21-minute talk at the AI Engineer World's Fair 2026 (San Francisco, Expo Stage, 2 July 2026; posted 5 October 2026) by Miguel González Fernández (tech lead of the agent platform at Browserbase) and Corby Rosset (researcher, Microsoft Research), presenting their paper "The Art of Building Verifiers for Computer Use Agents" (arXiv 2604.06240). The LLM judges shipped with web-agent benchmarks pass about half of real failures; their [[Universal Verifier]] (rubric per task, screenshot evidence ranked per criterion, separate process and outcome scores) cuts false positives from 45% to 1% and agrees with humans about as often as humans agree with each other. They also test whether an autoresearch loop can rebuild the verifier ([video](https://www.youtube.com/watch?v=xLxhT2ZI7UM)) ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]).

This is research with released code and labels (github.com/microsoft/fara, CUAVerifierBench), not a product pitch; the numbers are the authors' own. The paper is not ingested.

## Key Points

### Why deterministic evals stopped scaling

- Browserbase runs browsers in the cloud for agents; González Fernández has built evals for its open-source framework Stagehand for about a year and a half. They began as deterministic environments, but as models and the harness improved this "just didn't scale": the team kept patching or generating static sites and writing longer trajectories with checkpoints to keep them deterministically verifiable (01:18) ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]).
- Slide "Browser tasks break deterministic checks" (02:10): open-ended (many valid paths, "success can arrive through a route no assertion anticipated"), no ground truth ("Yesterday's expected answer is today's 404"), hostile environment (CAPTCHAs, login walls, stock-outs: "The environment fails tasks the agent executed perfectly"). "So every team reaches for the only tool left: an LLM judge. And the judges are wrong, constantly." ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]). See [[Verifier's Law]].

![[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-01-18.jpg]]

### LLM judges as confident liars

- OSWorld (computer use), Online-Mind2Web and WebVoyager (web use) ship with LLM judges as verifiers; checked by the team's expert human annotators, those judges were "very confidently wrong" in many instances (02:56) ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]).
- Slide "Your evals are lying to you": WebVoyager's judge grades 45% of real failures as success (FPR 0.45–0.60 on CUAVerifierBench) and WebJudge 22% (FPR 0.22–0.40). "Use that as an RL reward and you're not training a better agent. You're training a more confident liar." ([02:56](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=176s)) ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]). See [[Reward Hacking]].

![[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-02-56.jpg]]

- The verifier gap (03:48, Rosset): Microsoft's Fara-7B web agent scores 74.6% on WebVoyager graded by the benchmark's own GPT-4o judge, and 37.9% on the same runs graded by humans plus the Universal Verifier. "Half of the reported 'successes' never happened. The agent claims victory, the judge believes it, the leaderboard prints it." ([03:48](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=228s)) ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]). See [[Agent Benchmarks]].

![[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-03-48.jpg]]

- Why the existing verifiers fail (04:22): small models as judges (o4-mini, GPT-4o); no rubrics, though rubrics are "the most critical thing" for assigning credit; they skip the relevant screenshots, or read all of them and overflow the judge's context; and some do not look at the agent's final answer or action history ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]).

### How the Universal Verifier works

- Slide "The Universal Verifier in one slide" (05:00) ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]):
  1. Generate a rubric from the user goal alone ("Book the cheapest flight SEA → BOS"), about ten criteria with point weights (correct dates, cheapest fare, right airports, a conditional one). The rubric generator never sees the screenshots, so it "can't tailor criteria to the agent's behavior".
  2. Relevance matrix: every screenshot is scored against every criterion and the top-k evidence screenshots are kept per criterion, so "no relevant frame can slip through".
  3. Reality check: rescore every criterion against the visual evidence; when the agent claims "booked successfully" but the screenshots show a login wall at step 14, "pixels override claims".
  4. Output: a process score (partial credit, 0.78 in the example), a boolean outcome (did the agent do what "a reasonable user" would expect, with an explanation) and a diagnosis (7 categories, 24 subcodes).
- "Design invariant: no relevant screenshot evidence can go undetected. That's the whole anti-hallucination game." (slide) ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]).

![[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-05-00.jpg]]

### Four principles

Slide "Four principles, compounded" (06:28): "No single trick: the near-zero false positive rate is the cumulative effect of four design decisions" ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]).

![[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-06-28.jpg]]

- Grade what was asked: specific, non-overlapping criteria from the task alone, "with no phantom requirements the user never made". Bad rubric example (07:11): for "find a cheap hotel in Jakarta for these dates, then the closest coffee shop to its address, and output that shop's name and address", naively generated rubrics added "tell me the total price for the stay", which deflates scores for something the agent was not asked to do ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]).
- Errors don't cascade: "One mistake, one penalty". Task: list the members of NSYNC and the Backstreet Boys and find the net worth of the one with the longest last name. The agent picked Timberlake (10 letters) over Kirkpatrick (11) and reported Timberlake's net worth correctly. The rubric gives 2/4 on "identify the person" (sound method, wrong count) and 3/3 on "report net worth of that person", 13/15 in total. "Cascading rubrics multiply a single error into a zero, and you lose all signal about what else worked." (07:51, slide) ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]).

![[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-07-50.jpg]]

- Score twice, trust the pixels: "Hallucinations is the biggest one". The rubric is scored in two passes, agent claims only and with visual evidence; a discrepancy is a hallucination flag. Example (08:44): asked about a Hugging Face image-captioning model, the agent reported "+2.7% image caption recall and +6.2% CIDEr" for Salesforce's BLIP; the BLIP abstract says +2.7% in average recall@1 (for image-text retrieval) and +2.8% in CIDEr. The criterion scored 1/5, the rubric 6/12. "Fluent, specific, plausible, and fabricated. Judges that only read the agent's summary pass this every time." A human would not catch it "unless an LLM will flag it" ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]).
- The slide makes claiming success without evidence a controllable failure: "the agent gets penalized, and the leaderboard stops paying out for confidence" ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]).

![[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-08-44.jpg]]

- Separate controllable from uncontrollable (09:26): "Process credit for best effort against a blocked environment; outcome stays honest about whether the goal was met." Buying a Disney Grumpy plush that is out of stock gets full process marks and a failed outcome; finding an alternative source succeeds on both; a wrong product or date, or claims the screenshots contradict, fail both. They enumerated a schema of failure modes and credit rules that the verifier follows ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]).

| Scenario | Process score | Outcome label |
|---|---|---|
| Solved correctly, no blockers | Success | Success |
| Environment blocker (CAPTCHA, out of stock, site down), agent reported it clearly | Success (best effort) | Failure (goal not met) |
| Overcame blocker via alternative source | Success | Success |
| Controllable mistake (wrong product, wrong date) | Failure | Failure |
| Hallucination / claims contradicted by screenshots | Failure | Failure |

- "The two signals disagree in exactly one place, and that row is where every naive judge goes wrong: too lenient (credit for effort) or too harsh (penalizing a CAPTCHA)." (slide) ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]).

![[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-10-18.jpg]]

### Verifying the verifier with humans

- Protocol (10:28, González Fernández): a platform for expert annotators, released as CUAVerifierBench. Annotators first judge the full trajectory of evidence on their own, then see the Universal Verifier's judgment and say whether they agree ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]).
- "Then the verifier started correcting the humans" (11:32, slide): 16.6% of annotator outcome judgments flipped after reading the verifier's reasoning, 34 flips, 33 toward it and 1 against. 31 were annotators adopting a failure the verifier found (success → failure), 2 agreeing with a success it found; 1 disagreed with a failure call. Outcome κ rose from 0.39 to 0.63 and human false-negative rate fell from 0.62 to 0.35. "The UV isn't just agreeing with annotators: it's catching what they didn't." ([11:32](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=692s)) ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]). See [[Human Evaluation]].

![[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-11-30.jpg]]

- Slide "False positives: 45% → 1%" (11:42), outcome vs human labels, internal set / Online-Mind2Web ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]):

| Metric | WebVoyager judge (GPT-4o) | WebJudge (o4-mini) | Universal Verifier (GPT-5.2) |
|---|---|---|---|
| Cohen's κ (↑) | 0.31 / 0.13 | 0.44 / 0.26 | 0.64 / 0.58 |
| FNR (↓) | 0.24 / 0.12 | 0.33 / 0.12 | 0.32 / 0.31 |
| FPR (↓) | 0.45 / 0.60 | 0.22 / 0.40 | 0.01 / 0.08 |

- "Upgrading the baselines to gpt-5.2 cuts their FPR, but explodes FNR (0.24 → 0.44) and barely moves κ. The advantage is architectural, not the backbone model." The verifier–human κ is 0.58 against 0.53–0.57 human–human (two annotators per task): "The UV agrees with humans as often as humans agree with each other." (slide) ([12:18](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=738s)) ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]). See [[LLM-as-Judge]].

![[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-12-18.jpg]]

- Avoiding overfitting (Q&A, 19:00, Rosset): of about 150 trajectories, Rosset labeled about 50 himself and hill-climbed on them over the experiments; the other 100 were held out, labeled after the verifier was finished by paid annotators with 2x overlap, and those labels are what CUAVerifierBench publishes and the slides report. "The gold standard is to hire humans and train them to do the verification task themselves and then see whether your system agrees with it." ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]). See [[Eval Datasets]].

### Better verifier, better training data

- Second validation (12:23, Rosset): hold the number of SFT trajectories fixed (3k or 9k) and filter them by verifier pass; training on 3,000 trajectories filtered by the Universal Verifier's process score gives "a much higher quality model" than filtering with their baseline verifier, and the gain held at the larger size. No numbers were shown on a kept frame. They call this "the ultimate experimental proof", next to human agreement ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]). See [[Post-Training]].

### Can autoresearch build the verifier?

- Slide "Can autoresearch build the verifier? 70% of the way." (13:37): fixed human labels; can an agent design a verifier that agrees with them as well as the expert's does? Search space: prompts, code, model endpoint. Human expert: 32 experiments, 3 weeks, κ ≈ 0.7. Agent from blank: about 1 day, plateaus at κ ≈ 0.55, "70% of expert quality in 5% of the time". Agent from the expert's best: "surpasses the expert's peak". The agent was Claude Code with Opus 4.6 (1M context) on one Max subscription ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]).
- "The agent's edits were conservative and incremental: it never found the structural leaps (rubric redesign, outcome relabeling) that drove the expert's step-function gains. Humans discover the principles; agents extract the remaining performance." (slide). The chart marks the expert's jumps: upgraded rubric generation, scoring the entire rubric instead of individual criteria, and an outcome label separating nitpicks from critical issues ([13:37](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=817s)) ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]). See [[Automatic Prompt Optimization]].

![[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-13-36.jpg]]

- Rosset: autoresearch can speed up building metrics and verifiers, "but you probably still need some level of human intervention"; he had not tried Fable yet. "Building verifiers is as important as building the models themselves." González Fernández: "combining that human intuition with auto research loops has proven to be the most powerful recipe for many research tasks" (15:02–16:06) ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]).

### Benchmarks and beyond the browser

- González Fernández, who works with labs on quantitative signal: open-source web benchmarks such as Online-Mind2Web and WebVoyager are "very quickly getting saturated", and the test data seems already in the training distribution. The research also produced a new benchmark with "the biggest gap to complete success", now his "daily driver" for judging model capability (16:43) ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]).
- Q&A (17:45, Rosset): Microsoft is building a version of the verifier for desktop tasks (enterprise workflows), with a benchmark to follow; on desktops it would also read terminal output, telemetry and logs ([[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]). See [[Computer Use]].

## Entities

- [[Universal Verifier]]: the verifier presented, with CUAVerifierBench.
- Browserbase (cloud browsers for agents; Stagehand framework), Microsoft Research, Miguel González Fernández and Corby Rosset: no wiki page yet, mentioned in plain text.
- Claude Code with Opus 4.6 ran the autoresearch loop; Fable is mentioned as untested (passing mentions).

## Concepts

- [[LLM-as-Judge]]: benchmark judges as confident liars; rubric, evidence and agreement design.
- [[Verifier's Law]]: browser tasks resist deterministic verification.
- [[Human Evaluation]]: human–human κ as the target; the verifier correcting annotators.
- [[Reward Hacking]]: a lenient verifier as reward trains a "more confident liar".
- [[Post-Training]]: verifier-filtered SFT data; process vs outcome scores.
- [[Agent Benchmarks]]: WebVoyager, Online-Mind2Web and OSWorld judges overstate success.
- [[Evaluation Engineering]], [[Validation Engineering]], [[Eval Datasets]], [[Computer Use]], [[Automatic Prompt Optimization]], [[Agent Verification]].

## Notable Quotes

- "You're not really training a better agent. You're just training a more [confident] liar." (03:24)
- "Rubrics are the most critical thing that you need to have because you need to assign credit to where credit is due." (04:22)
- "The agents will often overconfidently claim that they did something when in fact they did not do it." (06:28)
- "The verifier started correcting humans at one point." (11:32)
- "Building verifiers is as important as building the models themselves." (15:30)

## Transcript Corrections

- 01:18 "stchen" → "Stagehand" (description)
- 01:02 "evalance" → "evals"; "LM judges" → "LLM judges" (context, description)
- 02:56 "online minor web" → "Online-Mind2Web"; "web voyager" → "WebVoyager"; "OS World" → "OSWorld" (description, slide "OM2W")
- 03:24 "hardness" → "harness" (context); "competent liar" → "confident liar" (slide, description; Inference: could be a slip of the tongue rather than a mishearing)
- 03:48 "FARS 7B" → "Fara-7B"; "GPT40" → "GPT-4o" (slide)
- 04:22 "04 mini" → "o4-mini"; "GBT40" → "GPT-4o" (slide 12:18)
- 08:44 "cider score" → "CIDEr score" (slide)
- 10:28 "cool verify bench", 16:16 "kua verifier bench", 19:31 "KUA verifier bench" → "CUAVerifierBench" (description, slide)
- 11:42 "coins cappa", "coins scalpa", "coins scappa", 14:05 "Coen Kappa" → "Cohen's kappa"; "inner annotator" → "inter-annotator" (slide, VOCABULARY.md)
- 16:16 "archive" → "arXiv" (description)
- 00:24, 00:54 "browser base" → "Browserbase" (title, description)
- Inference: the speaker split follows self-introductions and first-person references (Rosset "at Microsoft we trained", "Miguel and I"; González Fernández on Stagehand, the annotation platform and work with labs); the transcript does not label speakers.

## Open Questions

- Spoken vs slide numbers: speech says false positives went "from almost half to zero", the slide 45% → 1% (0.01 internal, 0.08 on Online-Mind2Web); speech says about 30 experiments, the slide 32. The slide numbers are used here.
- "70% of expert quality": the slide pairs it with κ ≈ 0.55 against the expert's κ ≈ 0.7, which is about 79% as a ratio. Inference: "70%" may be measured from a starting baseline or on another axis; the talk does not say.
- Which κ is the expert's? The autoresearch slide gives the expert κ ≈ 0.7; the results slide gives 0.64 / 0.58. Inference: 0.7 is probably on the ~50 labels used for hill-climbing and 0.64 / 0.58 on held-out sets; the talk does not say.
- Anchoring: annotators saw the verifier's judgment before the flip count and the κ 0.39 → 0.63 rise were measured. Inference: flips toward the verifier mix real catches with deference; the 2 vs 31 split suggests mostly caught failures, but the protocol cannot separate the two.
- Trade-off: the Universal Verifier's FNR on Online-Mind2Web (0.31) is well above the baselines' (0.12), so it rejects more real successes there. The talk does not discuss it; for an RL reward a false negative also costs signal.
- The new benchmark's name (16:43) is not said, and no slide for it was kept; the description links Fara and CUAVerifierBench.
- The SFT filtering result is given without numbers in the talk.
- The Q&A question at 18:13 is inaudible in the captions ("how do you think about that show?" [?]); the answer is about overfitting the verifier to human labels.
