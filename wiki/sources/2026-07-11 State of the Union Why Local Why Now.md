---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo/00-02-40.jpg]]", "[[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]"]
related: ["[[NVIDIA]]", "[[EXO Labs]]", "[[Local Inference]]", "[[Self-Hosted Inference]]", "[[Open-Weight Models]]", "[[Small Language Models]]", "[[Fine-Tuning]]", "[[Quantization]]", "[[Model Routing]]", "[[Continual Learning]]", "[[LLM-as-Judge]]", "[[Hermes Agent]]", "[[Harness Engineering]]", "[[Data Flywheel]]", "[[Andrej Karpathy]]", "[[Cursor]]", "[[Codex]]", "[[Fable]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[2026-08-07 Local Models Trust Control Optimization]]", "[[2026-09-19 What's New in Inference Engineering]]", "[[Speculative Decoding]]", "[[2026-11-02 Your Company Should Train Its Own AI Models]]", "[[Modal]]", "[[Alex Cheema]]", "[[2026-05-26 Run Frontier AI at Home]]", "[[2026-11-21 What Runs Where Local AI in Production]]", "[[Ahmad Osman]]", "[[AI Sovereignty]]", "[[2026-04-10 Running LLMs Locally Practical LLM Performance on DGX Spark]]", "[[2026-05-19 What Breaks When You Build AI Under Sovereignty Constraints]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, local-inference, open-weight-models, small-language-models, nvidia, panel]
aliases: [State of the Union Why Local Why Now, Why Local Why Now, Local AI Summit Opening Panel]
---

A 44-minute opening panel of the Local AI Summit at AI Engineer (posted 11 July 2026), moderated by Nader Khalil ([[NVIDIA]], Brev) with [[Alex Cheema]] ([[EXO Labs]]), [[Ahmad Osman]] (Osmantic, moderator of r/LocalLLaMA), Matthew Berman (Forward Future) and Joseph Nelson (Roboflow). It argues local AI hit an inflection point in 2026 because both open models and harnesses got good; the case for local is cost under always-on agents, privacy and sovereignty (pinned versions, no rug pulls); the hardware is already there (a DGX Spark is the data-center Grace Blackwell architecture on a desk, and EXO got 10x on it in three weeks at NVIDIA by assembling known optimizations); the missing piece is point-and-click onboarding, not capability ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]). Video: https://www.youtube.com/watch?v=KB41dTlX1Uc

![[raw/assets/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo/00-02-40.jpg]]

The capture has no slides: every frame was a camera shot of the panel, so all claims below are spoken. Speaker attribution follows the video description where it names who said what; otherwise it is inferred from the flow of the conversation (Inference) ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).

## Key Points

### Why local, why now

- The moderator's framing (00:26–02:28): the 2026 inflection point is that "not only did the models get really good, but the harnesses got really good". Reasoning models changed the token profile (a plateau of thinking tokens the user never reads before each burst), and agents made people want them always on. Always-on agents fed with enterprise IP or personal data (health records, home camera footage) raise two needs local answers: data must not leak, and "as you also have a profile of tokens continuously generating, suddenly costs matter"; on local hardware cost plateaus and "everything sits in that room" ([01:16](https://www.youtube.com/watch?v=KB41dTlX1Uc&t=76s)) ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).
- Peripherals and harnesses (10:25): what made frontier intelligence useful was giving it access to the world: a phone camera, CLIs that plug business systems into an agent, and [[Cursor]] replacing copy-paste with ChatGPT by giving the agent the whole file system. Local models get more useful the same way ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]). See [[Harness Engineering]].
- Control and sovereignty (15:03, Alex Cheema, Inference on attribution): enterprises "don't want to be told what they can do by Dario", don't want to pay for "a giant gigantic model that costs $50 per million tokens" for workloads that do not need it, want to switch models, and "don't want to get rugpulled ... from one day to the other ... because of some safety risk or whatever"; "the market is basically pulling" local solutions out of startups and enterprises ([15:03](https://www.youtube.com/watch?v=KB41dTlX1Uc&t=903s)) ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).
- Version pinning (16:28, moderator): as with any software foundation, an enterprise wants to know exactly which model version it runs, that it cannot change underneath it, and to choose when to opt into updates "on your entire stack" ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).
- Full-stack control (17:00, Ahmad Osman): AI as "civilizational infrastructure" means being in charge "full stack end to end": hardware, software, model weights, the specific model version and how you fine-tune it. "Local" here includes on-premises, colocated hardware, rented clusters or Brev, as long as you control it end to end ([21:08](https://www.youtube.com/watch?v=KB41dTlX1Uc&t=1268s)) ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]). See [[Self-Hosted Inference]].

### How fast local caught up

- Qwen 3.5 4B on an iPhone is "basically the same quality" as GPT-4o, which used to be served from data centers (06:36; Alex Cheema per the description; no benchmark given) ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).
- Alex Cheema's milestones (07:08–08:30) ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]):
  - Llama 405B locally (EXO ran it on two MacBooks): closed much of the gap to frontier models but, dense, ran at about 2 tokens/s, "so it wasn't useful".
  - DeepSeek V3 and R1: the sparse model "seemed to unlock the performance": a massive model at "decent performance" on a Mac Studio or a DGX Spark, comparable with the cloud.
  - GLM 5.2: "Opus level" (his assessment), running at the summit on a DGX Station "that like literally can fit on your desk".
  - Trend: smaller devices, less memory, better compression; local "soon ... will be the default".
- Ahmad Osman (40:23): the same RTX 3090s he used for Llama 2 and Dolphin fine-tunes now run Qwen 3.5 and Qwen 3.6 27B "with excellent performance". He and Berman date their own start to Llama and Llama 2 on an RTX 4090 ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).
- Joseph Nelson's airplane story (08:47): Apple's accessibility image description told a blind passenger the seat back was "a printer"; the then-new LLaVA, run locally, correctly said "you're on an airplane, that's the seat tray". His point: "even the largest companies don't have a monopoly on the frontier of intelligence" ([08:47](https://www.youtube.com/watch?v=KB41dTlX1Uc&t=527s)) ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).

### A multi-model world

- Vision as "the original local AI" (11:32, Joseph Nelson): language lives where people are, so it can use data-center compute; vision often runs with poor connectivity, on a device or robot, with only the compute it has. That forced specialized in-domain models early, and language is now following: specialized harnesses (coding agents) and last-mile fine-tunes for tax or legal preparation. "The pendulum [has] swung back" from "one model will rule them all" to specialized models ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]). See [[Small Language Models]].
- NVIDIA's position (12:54, moderator): "it's going to be a multimodel world" ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).
- Matthew Berman's usage (13:19): Fable at the top, Sonnet as the workhorse, local models for things that do not depend on low latency. Coinbase (Brian Armstrong's post; also cited in [[2026-09-27 What It Actually Takes to Build a Software Factory]]) reports exploding tokens on flat costs by mixing models; "you don't need the top model for every single use case and in fact most use cases you don't". Pattern: the top model plans, a cheaper smaller model executes the code; the panel adds that local models "are great at writing code" while planning goes to a frontier model ([13:57](https://www.youtube.com/watch?v=KB41dTlX1Uc&t=837s)) ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]). See [[Model Routing]].
- Open problems the moderator names (16:03): routing between models, giving each routed model the context it needs, and a framework for splitting a plan into subagents ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).
- Routing belongs in the entry point (29:16, Berman): whatever is "the front entry point to somebody's AI experience ... should be what is choosing which model at the right time for the right use case"; routing is "only one piece of it" ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).

### Collect traces now, specialize later

- Ahmad Osman (17:50): small, specialized models per use case and per workflow are the future (his position since 2024), so businesses should start onboarding now "because you want to collect the data points": traces from employees' agent use plus feedback decide which use case goes to which model or endpoint, and agents can automate that analysis. He applies "recursive self-improvement" (a model renting compute, training and deploying its next checkpoint) to agents, harnesses and enterprise workflows ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]). See [[Data Flywheel]].
- Brev, NVIDIA's GPU-access product, now treats agents as "a first class audience" because of growing usage from agents that "just want to go grab a GPU" (19:00, moderator) ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).
- Cloud models train on "the normal distribution" (31:01, Ahmad Osman): providers fine-tune on average feedback from everyone. Specialized models need per-entity data on how each business's employees use agents, which "we can't just generalize"; that is "why continual learning is not being talked about by the frontier [labs] as much ... it needs to be running on local hardware for it to happen". Today's agents save to markdown files (skills, memories) until context length "becomes inefficient"; "the next one will be updating the weights and that needs to happen locally" ([31:01](https://www.youtube.com/watch?v=KB41dTlX1Uc&t=1861s)) ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]). See [[Continual Learning]].

### 10x on the DGX Spark

- Setup (19:45–23:43): EXO set up "a second headquarters" in an NVIDIA conference room for about three weeks; NVIDIA "swarmed" (Jensen Huang's term for the company mobilizing around one thing), pulling in experts from the Nemotron team, data-center teams and vLLM teams, including "a vLLM for Spark team" ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).
- Result: about 10x the performance of NVIDIA's existing DGX Spark playbook, which used [[Hermes Agent]]. The work used vLLM as the inference back end and tuned and quantized the models "to be fit for local" (self-reported; the model, metric and baseline numbers are not given) ([24:09](https://www.youtube.com/watch?v=KB41dTlX1Uc&t=1449s)) ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).
- The email to Jensen Huang said "we didn't solve any new computer science": the wins came from assembling optimizations NVIDIA's experts had already solved ([21:50](https://www.youtube.com/watch?v=KB41dTlX1Uc&t=1310s)) ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).
- Why it worked (24:32, Alex Cheema): the Spark is the same Grace Blackwell architecture as the data center, so "the kernels are already really good", but tuning and configuration are "designed specifically for the data center"; the job was tweaking them for the Spark. "We already have the hardware"; models are getting better at compression ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).
- Demo at the summit: Nemotron 3 Ultra, a 550B-parameter model, on four DGX Sparks at 30 tokens/s ([25:24](https://www.youtube.com/watch?v=KB41dTlX1Uc&t=1524s)) ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).
- Homelabbers and enterprises share one problem (20:26, Ahmad Osman): extract the most economic value from the hardware and software you have; "quantizations came to be because of that". The same constraint holds for a DGX Station in a mid-sized business or a DGX B300 cluster: optimize software for the latest open frontier model under budget ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]). See [[Quantization]].

### Where local still falls short

- Onboarding (26:11, 27:18): Ahmad Osman puts local AI in "the '90s of the Linux operating system"; infrastructure "is not there yet". Matthew Berman's bar: it "needs to basically be as simple as opening Cursor", or installing [[Codex]]; today it is "quite far from that", more sophisticated than most people "including myself" can handle, "let alone a business". Most people "just want it to work", ideally inside Cursor or Codex ([27:18](https://www.youtube.com/watch?v=KB41dTlX1Uc&t=1638s)) ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).
- Fit guidance: users need to know which use case suits which model, harness and hardware, at home or rented, and "it shouldn't be just in documentation" (28:30) ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).
- ODS (26:11, 30:01): Osmantic's open-source deployment system installs and configures a set of open-source tools and agents per hardware, end to end. An NVIDIA user's reaction: it immediately downloaded a 2B model to play with, then the next model that fits the device. "Don't make them sit down and have to think about all these quantizations" ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).
- Generalist vs specialist (30:30, moderator): a big generalist lets you ask anything without understanding your use case; to specialize, "you need to know what that something is" ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).

### Fine-tuning and distillation

- Why fine-tuning as a service stalled (32:33, moderator, citing a swyx tweet): model customization is a hard problem, and you need models you can hack on; that is why NVIDIA releases Nemotron with data, weights and recipes all open ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).
- Berman "keep[s] flip-flopping": a generalist with the right context vs a fine-tuned model "and all the work that comes with that", against the value of "a bunch of" small specialized models working together. What end users care about is whether it solves the use case within budget; they want the fine-tuning process abstracted away (33:00, 35:00) ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).
- Open source explores every path and the winner spreads (33:29, Alex Cheema): speculative decoding (a smaller model approximating a larger one to speed it up) had about three breakthroughs in one week, from DeepSeek and from Modal with the SGLang team (DFlash draft models for Qwen models, Inference on the name). Someone with a need publishes a specialized model, others adopt it, as with early LoRAs for image generation ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]). See [[Self-Hosted Inference#Tuning parameters]].
- Roboflow's distillation flow (35:34, Joseph Nelson): "think of any object" is harder than "think of an object in your fridge", and deployed models usually face the second. MBARI (Monterey Bay Aquarium Research Institute), which found a new fish species, processes deep-sea submarine footage with Roboflow ([35:34](https://www.youtube.com/watch?v=KB41dTlX1Uc&t=2134s)) ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]):
  1. Several large models (Segment Anything 3 and others) each take a pass over the footage in an auto-labeling pipeline.
  2. LLM-as-judge checks for consensus, which yields a specialized dataset.
  3. A specific small model trained on it runs on the submarine in real time and speeds up post-processing.
- Common mistake (37:09): fine-tuning SAM 3 itself, which throws away what makes it good (open vocabulary). For a fixed class list, drop SAM's large, expensive encoder and train a specialized model such as a DETR-family detector (Inference: likely RF-DETR) for speed and accuracy. Roboflow sells the platform and recipes, and forward-deployed engineers can do it for you ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]). See [[Fine-Tuning#Distillation]] and [[LLM-as-Judge]].
- Bootstrap from frontier models (38:30, Alex Cheema): "this year and next year you're going to see a lot of using these like monster frontier models to bootstrap ... a more efficient setup that runs on open source"; that is how many open models were built and it is "proving to be like quite hard to ... stop". The moderator links this to swyx's "AI engineer" essay: start from the use case, get into ML later if it makes sense ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).

### Open problems

- Ahmad Osman (39:58): inference optimization, easy kickstart per hardware (ODS, EXO), and squeezing performance out of budget and hardware constraints; "we are still very early" ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).
- The summit's other panels cover what NVIDIA sees as the big open questions: quantization (footprint on smaller hardware), model routing and models generally (41:28, moderator) ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]).
- Joseph Nelson (42:01): the trade-off of simplicity vs customizability (local is yours to optimize; hosted works out of the box), and that "the importance of open models is becoming increasingly in question": "if you think local AI is important, then you think open source AI is important", so advocate for being able to "use, change, adapt, and toy with models". A panelist points non-technical people to righttointelligence.org (inferred spelling) ([[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]). See [[Open-Weight Models]].

## Entities

- [[NVIDIA]]: host; DGX Spark, DGX Station, Nemotron, Brev; swarming on the Spark.
- [[Alex Cheema]]: EXO Labs co-founder; also gives a workshop ([[2026-05-26 Run Frontier AI at Home]]).
- [[EXO Labs]]: Alex Cheema's company; 10x on the DGX Spark, Nemotron 3 Ultra on four Sparks.
- [[Hermes Agent]]: used in NVIDIA's pre-existing Spark playbook (the 10x baseline).
- [[Cursor]], [[Codex]]: Berman's bar for ease of use.
- [[Fable]]: Berman's top model; "Fable just came back" the day of the panel (04:04).
- [[Andrej Karpathy]]: quoted by the moderator on keeping up (watch agents "like a hawk" in November, "struggling to keep up" three months later) (00:40).
- Plain text (no page yet): swyx (fine-tuning-as-a-service tweet; coined "AI engineer"), Nader Khalil, Ahmad Osman and Osmantic (ODS), Matthew Berman (Forward Future), Joseph Nelson and Roboflow, MBARI, Coinbase, Brev, DeepSeek, Modal, SGLang, vLLM, Segment Anything 3, LLaVA, Llama, Qwen.

## Concepts

- [[Local Inference]], [[Self-Hosted Inference]], [[Open-Weight Models]], [[Small Language Models]], [[Fine-Tuning]], [[Quantization]], [[Model Routing]], [[Continual Learning]], [[LLM-as-Judge]], [[Harness Engineering]], [[Data Flywheel]].

## Notable Quotes

- "Not only did the models get really good, but the harnesses got really good." (moderator, 00:26)
- "Even the largest companies don't have a monopoly on the frontier of intelligence." (Joseph Nelson, 09:56)
- "You don't need the top model for every single use case and in fact most use cases you don't." (Matthew Berman, 14:10)
- "They don't want to get rugpulled ... from one day to the other." (15:28)
- "We didn't solve any new computer science to do this." (moderator, quoting the email to Jensen Huang, 21:50)
- "We're in the '90s of the Linux operating system and we are like just starting." (Ahmad Osman, 25:52)
- "It needs to basically be as simple as opening Cursor." (Matthew Berman, 27:18)
- "The next one will be updating the weights and that needs to happen locally." (Ahmad Osman, 32:05)
- "If you think local AI is important, then you think open source AI is important." (Joseph Nelson, 42:20)

## Transcript Corrections

- 00:40 "Andre Karpathy" → "Andrej Karpathy" (VOCABULARY.md)
- 02:40 "ExoLabs" → "EXO Labs" (description)
- 02:48 "Llama for AB on two MacBooks" → "Llama 405B on two MacBooks" (context, 07:14; Inference)
- 02:48 "Neimatron ultra running on four sparks" → "Nemotron Ultra running on four [DGX] Sparks" (description)
- 03:18 "Ahmed Osman" → "Ahmad Osman" (description)
- 03:28 "local lamb subreddit", 19:56 "local lama" → "r/LocalLLaMA" (context)
- 05:19 "Lamatu" → "Llama 2" (context, 40:23)
- 06:36 "GT40" → "GPT-4o"; "quen 3.5 the four parameter for billion parameters" → "Qwen 3.5 4B" (description)
- 07:08 "Llama 45b" → "Llama 405B"; 07:14 "llama 4 was dense" → "Llama 405B was dense" (context; Inference)
- 07:14 "deepseek v3 and r1" → "DeepSeek V3 and R1" (context)
- 07:56 "DJX station", 26:47 "DJX Spark" → "DGX Station", "DGX Spark" (description)
- 09:20 "Lava" → "LLaVA" (description)
- 10:25 "40" → "GPT-4o" (context)
- 15:03 "Dario" → Dario Amodei (context)
- 16:03 "sub aents" → "subagents" (context)
- 17:35 "Jos's" → "Joseph's" (context)
- 18:42 "brev" → "Brev" (context; NVIDIA product)
- 19:56 "home labers" → "homelabbers" (context)
- 20:26 "DGXP300 cluster" → "DGX B300 cluster" (context; Inference)
- 23:18, 25:24 "Neatron", 32:33 "Neotron" → "Nemotron"; "neatron 3 ultra" → "Nemotron 3 Ultra" (description)
- 23:18, 24:12 "VLM" → "vLLM" (context: "inference back end"; Inference)
- 25:52 "Alex Gmail" → "Alex Cheema" (description)
- 25:52 "'9s" → "'90s" (description)
- 27:18 "codecs", 29:16 "codeex" → "Codex" (VOCABULARY.md)
- 29:04 "chat GBT users, your cloud users" → "ChatGPT users, your Claude users" (VOCABULARY.md; Claude inferred)
- 32:05 "one rebel" → "one repo" (context; Inference)
- 32:33 "Swix", 39:08 "Swix" → "swyx" (VOCABULARY.md)
- 33:59 "modal and uh the SG Lang team" → "Modal and the SGLang team" (context)
- 33:59 "Dlash draft models for like various Quen models" → "DFlash draft models for various Qwen models" (context; Inference)
- 34:27 "early Lauras" → "early LoRAs" (context)
- 35:34 "Embari" → "MBARI" (context: Monterey Bay Aquarium Research Institute); "RobFlow" → "Roboflow" (description)
- 36:09 "segmented anything 3" → "Segment Anything 3 (SAM 3)" (context, 37:09); "LMS as judge" → "LLM-as-judge" (wiki page); "autolel pipeline" → "auto-label pipeline" (context)
- 37:22 "autoenccoder portion of SAM" → paraphrased as SAM's large encoder (context; Inference); "DTOR" → a DETR-family detector [?] (see Open Questions)
- 40:23 "coins 3.5 coins 3.6 6 27 billion" → "Qwen 3.5, Qwen 3.6 27B" (context)
- 40:23 "XOS" → "EXO is" (context)
- 43:23 "right to intelligence.org" → "righttointelligence.org" (context; Inference)
- 43:49 "Locally Summit" → "Local AI Summit" (description)

## Open Questions

- The 10x DGX Spark speedup comes without model, metric (decode tokens/s? throughput?) or baseline numbers; "versus what NVIDIA had running on the Spark in their existing playbook, which was using Hermes Agent" suggests an agent workload, not a raw benchmark (self-reported by EXO and NVIDIA).
- "Qwen 3.5 4B ≈ GPT-4o" and "GLM 5.2 is Opus level" are panelists' impressions with no benchmark named.
- "DTOR" at 37:22: probably a DETR-family detector, possibly Roboflow's RF-DETR [?].
- Alex Cheema introduces himself as "creator of local.ai" [?] (02:40); the description lists only EXO Labs.
- What ODS stands for and where it is published is not said. Partly answered: the panel calls it an open-source deployment system, and Osman's November 2026 talk links github.com/Osmantic/ODS ([[2026-11-21 What Runs Where Local AI in Production]]).
- Off-line tangent: the moderator's history of Silicon Valley as a tension between capitalists and hippies who shared software ideas freely (42:58); no substance for this line.
- Partly resolved: the name DFlash is confirmed by Baseten's slides (a diffusion drafter for speculative decoding, in Baseten production by July 2026); its authorship (Modal with the SGLang team) is still unconfirmed ([[2026-09-19 What's New in Inference Engineering]]). See [[Speculative Decoding]].
