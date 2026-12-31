---
type: source
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]", "[[raw/assets/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid/00-01-04.jpg]]"]
related: ["[[NVIDIA]]", "[[Prime Intellect]]", "[[Arcee AI]]", "[[Open-Weight Models]]", "[[Self-Hosted Inference]]", "[[Local Inference]]", "[[Post-Training]]", "[[Fine-Tuning]]", "[[Pretraining]]", "[[Small Language Models]]", "[[Data Flywheel]]", "[[Harness Engineering]]", "[[Fable]]", "[[verifiers]]", "[[prime-rl]]", "[[Hermes Agent]]", "[[Pi Coding Agent]]", "[[Together AI]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[Baseten]]", "[[Continual Learning]]", "[[Inference Economics]]", "[[AI Sovereignty]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, open-weight-models, local-inference, post-training, panel, nvidia, prime-intellect]
aliases: [Local Models Trust Control Optimization, "Local Models: Trust, Control, Optimization", Carter Abdallah Open Models Panel]
---

A 43-minute panel at the Local AI Summit of AI Engineer World's Fair (posted 7 August 2026), moderated by Carter Abdallah ([[NVIDIA]]) with Vincent Weisser (CEO and founder, [[Prime Intellect]]), Lucas Atkins (CTO, [[Arcee AI]]) and Chris Alexiuk (senior product research engineer on Nemotron, NVIDIA). In three rounds it argues the case for [[Open-Weight Models]]: **trust** means verifiable, guaranteed access (not safety), shown when enterprises moved to Chinese open models after Fable was restricted; **control** means owning the weights *and* the traces, post-training a model on your own harness, with the OpenMDW license making training on outputs explicitly allowed; **optimization** means most tasks do not need frontier intelligence and efficiency gains only compound in the open ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]). Video: https://www.youtube.com/watch?v=FWMJQDH3iK0

![[raw/assets/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid/00-01-04.jpg]]

The capture has no slides: all 18 frames were camera shots or sponsor cards, so every claim below is spoken, from vendors talking about their own products, and none comes with a benchmark. Speaker attribution follows self-introductions and the video description; where neither settles it, it is inferred from the flow (marked Inference) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]). It follows the summit's opening panel, [[2026-07-11 State of the Union Why Local Why Now]], which the moderator refers to as "the state of the union" (06:12).

## Key Points

### The panel as a stack

- [[Prime Intellect]] (Weisser): the goal from the start was to make frontier intelligence "open and accessible, not just the models but also the full stack to train the models"; it helps Arcee train frontier open models and supports NVIDIA's Nemotron coalition (01:14). Weisser offers, with a "we need to fact-check that", that Nemotron and Arcee's Trinity "might be the best two open models right now outside of China" (01:50) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]).
- [[Arcee AI]] (Atkins): founded early 2023 on the bet that "domain-specific owned models" would be needed, since people were using "monolithic very expensive closed APIs" (at the time "$100 per million tokens out") for narrow tasks; it built on open models and released its tooling (02:15) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]).
- Why Arcee started pretraining: the West "was starting to lose leadership in the open model space"; Chinese models are good, but with large enterprises "geopolitics gets involved" and buyers worry where the models come from. "Last year" Arcee "reoriented the entire company" to pretrain "a 400 billion parameter model in 6 months"; "a lot of people said it was impossible" ([03:50](https://www.youtube.com/watch?v=FWMJQDH3iK0&t=230s)) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]). Inference: the 400B model is Trinity, which Weisser names as Arcee's model (13:31); the panel does not say so. See [[Pretraining]].
- Nemotron (Alexiuk): "AI should be open, open as in weights, data, training methodology, training frameworks", and Nemotron aims to be "as open as humanly possible". NVIDIA's mantra is "faster models are smarter models": many design choices are "built around how fast can we make it go", and with local AI taking off models must run well "on hardware that doesn't just exist in massive buildings" ([05:20](https://www.youtube.com/watch?v=FWMJQDH3iK0&t=320s)) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]).

### Trust is availability and verifiability, not safety

- Atkins: "trust" gets weaponized and conflated with safety. Critics say you cannot trust open models "cuz you don't know what went into them", but "the same is true for these closed models ... even more so": an open model is files of matrices you can inspect, run by code you can read (implementations in prime-rl, vLLM, SGLang and the provider's own), so you know more about it "than you ever will ... when you hit an arbitrary API" ([08:05](https://www.youtube.com/watch?v=FWMJQDH3iK0&t=485s)) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]).
- Safe code is a separate question that applies to every model: treat outputs as those of "an inherently random system", with your own judgment and safeguards (08:32) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]).
- The tell: for years "you can't trust Chinese models" meant "you can't trust open models", but "as soon as Anthropic had to put [[Fable]] away" and access to frontier systems "might not be universal anymore", "a tremendous number of enterprises and developers and companies" moved to new Chinese models "because they could trust that they would always have access to them" ([09:13](https://www.youtube.com/watch?v=FWMJQDH3iK0&t=553s)) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]).
- His definition: trust is knowing what you are running and being "as sure as possible" that a given input yields the output you expect; the only way to be 100% sure today is an open model you run yourself or through a partner that validates it (09:48) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]).
- Open data (Alexiuk): NVIDIA releases datasets and RL environments with its models, so even without auditing the weights you have "a spreadsheet ... here's a couple trillion tokens of this data set"; the datasets sit on Hugging Face under NVIDIA, Prime Intellect and Arcee (10:47) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]). He does not think releasing data should be mandatory, since it is "rather straightforward to validate what data did go into a model" from the weights.
- Cost predictability as trust (Inference: Atkins): "make your CFO trust you by knowing exactly how much something's going to cost all the time". Companies with "unbelievably large token spend" are cutting back Opus use "because they burned through it all in a couple months"; per-token prices fell from GPT-4 to GPT-5.5, but tokens per session "have gone up exponentially", so total session cost rises. Owning the model also protects against a provider releasing a better but pricier model or deprecating the one you use ([14:07](https://www.youtube.com/watch?v=FWMJQDH3iK0&t=847s)) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]). See [[Self-Hosted Inference#Why self-host]].

### Control: post-train on your own harness

- Post-training is the accessible layer (Weisser): Prime Intellect went deep on the RL and post-training stack (environments, evals) because it is "the most economically viable way" to customize an open model on a specific eval environment and domain; it now helps people "post-train specialized agentic models" from bases such as Trinity or Nemotron (13:02) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]).
- Customer claim (vendor-reported, no numbers): a company such as Ramp or "Saber" [?] specialized an open model to automate finance "within like a week or two" and got "better performance than like Opus at a fraction of the cost of Haiku" ([13:31](https://www.youtube.com/watch?v=FWMJQDH3iK0&t=811s)) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]). Inference: Ramp is a probable reading; the description says only "a customer".
- "Outcome maxing" instead of "token maxing" (Weisser): get more than a dollar of value from a dollar of compute; per the Jevons paradox, cheaper specialized models get more use (15:11) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]).
- Model, harness and product blend (Inference: Atkins): OpenAI's Deep Research was his first "truly game-changing agentic experience" because of heavy RL on o3 for long research tasks that others had tried as "a for loop over search". Labs ship custom model versions for their own products, so "if their off-the-shelf GPT-5 isn't good enough for ... their Atlas web browser, why should it be good enough for our apps?" ([16:36](https://www.youtube.com/watch?v=FWMJQDH3iK0&t=996s)) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]). See [[Harness Engineering]].
- The mismanaged genius (Alexiuk): Nemotron and Trinity are designed to be as good as possible across many harnesses ("in Pi compared to Hermes"), but you use one; with open weights a team like Nous Research can post-train for its own harness. Closed models let you change prompts and skills, but "nothing will let you get the level of customization ... that you can achieve with open models"; dropping a coding environment into Prime Intellect's tooling makes "my model [feel] way better with very little effort" ([18:15](https://www.youtube.com/watch?v=FWMJQDH3iK0&t=1095s)) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]). See [[Pi Coding Agent]], [[Hermes Agent]].
- Call to action (Weisser): to build the next Claude Code, Cursor or Perplexity, "take the best open model and then post-train on your harness", making a product that is "truly AI native" (19:19) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]).

### Own your outputs, not just your weights

- Closed providers improve their models from users' data, by training on it or using it as a signal for what to find or generate; their terms of service say you "shouldn't be training on" Claude Opus, Fable or GPT-5 outputs, and they obfuscate to make that hard (20:24). Inference on the speaker (probably Atkins) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]).
- With an open model you keep every trace of its use in your harness, and later either fine-tune a smaller model on them directly "so you're not spending as much", or have a model mine them for signals to build environments with [[verifiers]], NeMo RL or NeMo Gym and "hill climb" ([20:53](https://www.youtube.com/watch?v=FWMJQDH3iK0&t=1253s)) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]). "As much as using open models is like owning your stack ... it's also owning your outputs." See [[Data Flywheel]].
- OpenMDW (Alexiuk): Nemotron and Trinity recently adopted the OpenMDW (model, data, weights) license, because "AI is very different than traditional software"; it makes "crystal clear" that using outputs to train a model is permitted, against ToS language "meant to dissuade you"; maturing licenses are "an extremely positive signal ... even the lawyers are on board" ([21:27](https://www.youtube.com/watch?v=FWMJQDH3iK0&t=1287s)) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]). See [[Open-Weight Models#Provenance, licensing and compliance]].

### Optimization: you rarely need the frontier

- Deploy to finish the job (Weisser): the concrete way to make agents automate a task (his example: taxes for "a million accountants") is to build an RL environment for it, train, deploy to those users and keep training on production, like Tesla's levels toward full autonomy; a general chatbot is not good at self-driving because it is neither trained nor deployed there (24:07). Specialize, post-train, deploy, then "continuously learn from production traces"; Prime Intellect works with "big AI natives" on computer use with millions of production traces. That is how application builders build their moats and a [[Data Flywheel]] ([25:26](https://www.youtube.com/watch?v=FWMJQDH3iK0&t=1526s)) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]). See [[Continual Learning]].
- Margins (Weisser): the open ecosystem (NVIDIA, vLLM, the model labs) keeps driving down inference and training cost for GLM, Trinity and Nemotron; closed APIs "have like a huge margin on top" and may not pass optimization savings on (26:02) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]).
- Alexiuk: "most people probably do not need frontier level intelligence for like 90% of their tasks"; a model "hyper generalized" across "90 different axes" suits a provider serving everyone from one endpoint, not a person doing one task. Open models let you pick the one or two things you do and make the model very good at them "at the expense of almost everything else" ([27:18](https://www.youtube.com/watch?v=FWMJQDH3iK0&t=1638s)) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]). See [[Small Language Models]], [[Fine-Tuning#When to fine-tune]].
- Efficiency happens in the open: like Linux, hyper-optimized by people running as resource-constrained as possible, the most efficient model ecosystem needs the many small contributions of a crowd; behind closed doors "you're shutting too many people ... out of the room" (28:53) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]).
- Closed models are not the enemy (speaker unclear; Inference: Atkins or the moderator): "I use those models near every day". Open and owned models are the Linux layer, already running enterprises through hyperscalers, neoclouds and providers like Fireworks, [[Together AI]] and Baseten; ChatGPT on the $20 plan is like a Mac for individual everyday tasks. For AI engineers, "there is another layer you can go down into and it's becoming way more accessible" (29:55). A panelist adds that headlines will not carry the nuance that both "will coexist and gain more usage" (31:54) ([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]).

### Predictions for the next year

| Who | Prediction (by about mid-2027) |
|---|---|
| Weisser | Open models stay very close to the frontier and catch up further as closed progress slows; the shift from chatbots and coding agents to knowledge-work and computer-use agents; "pretty likely" open models with "better than Fable [?]-level capabilities" within 12 months (34:11). GLM 5.2, "literally a month ago", felt "similar to the Opus inflection point" that made Cursor take off |
| Atkins | "The most consequential year" for how AI is distributed, after the "Fable and GPT-5.6 ... embargo" raised the question of at what capability level intelligence gets "politicized and kept back"; sovereign intelligence matters. Of 1-2 billion AI users, "maybe 0.000001%" have run an open model; he hopes 10-15% of people who have used AI will have run a model locally (36:17) |
| Alexiuk | No API needed for most daily AI tasks: a "sufficiently capable" model on your MacBook within the year ("already extraordinarily close"); systems or swarms of specialized models rather than one model; large architecture shifts such as text diffusion models suited to home hardware; computers sold with "agent operating systems", like an [[NVIDIA]] DGX Spark preloaded with Hermes (38:22) |
| Moderator or panelist | The September iPhone's new Siri will bring many people to AI for the first time, a moment like DeepSeek's (39:29) |
| Weisser | When on-device compute can run today's frontier-class models at decent speed on a phone or laptop "in a year or two", "the majority of humanity will probably run local models", more for consumers than heavy enterprise agents: a platform shift for on-device AI applications (39:56) |
| Panelist | A 4B-parameter model on a phone is already "way more useful than GPT-4 was when it came out" (40:57) |

([[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]). See [[Local Inference#Adoption gap]].

## Entities

- [[NVIDIA]]: moderator Carter Abdallah; Chris Alexiuk and Nemotron; open datasets and environments; NeMo RL, NeMo Gym; OpenMDW.
- [[Prime Intellect]]: Vincent Weisser; open training stack; post-training specialized agentic models; [[verifiers]], [[prime-rl]].
- [[Arcee AI]]: Lucas Atkins; Trinity; 400B pretraining in six months.
- [[Fable]]: put away by Anthropic; the "Fable and GPT-5.6 embargo"; the capability bar in Weisser's prediction.
- [[Together AI]], [[Pi Coding Agent]], [[Hermes Agent]]; in passing Anthropic, OpenAI (Deep Research, Atlas, GPT-5.5), Cursor and Claude Code.
- Plain text (no page): Carter Abdallah, Vincent Weisser, Lucas Atkins, Chris Alexiuk, Nous Research, Ramp, Perplexity, Fireworks, Baseten, Hugging Face, vLLM, SGLang, NeMo RL, NeMo Gym, Linux Foundation's OpenMDW license, DeepSeek, Siri.

## Concepts

- [[Open-Weight Models]], [[Self-Hosted Inference]], [[Local Inference]], [[Post-Training]], [[Fine-Tuning]], [[Pretraining]], [[Small Language Models]], [[Data Flywheel]], [[Continual Learning]], [[Harness Engineering]].

## Notable Quotes

- "The same is true for these closed models, even more so." (Lucas Atkins on not knowing what went into open models, 08:05)
- "They could trust that they would always have access to them." (Atkins, 09:13)
- "Faster models are smarter models." (Chris Alexiuk, NVIDIA's mantra, 05:20)
- "If their off-the-shelf GPT-5 isn't good enough for ... their Atlas web browser, why should it be good enough for our apps?" (16:36)
- "Take the best open model and then post-[train] on your harness." (Vincent Weisser, 19:19)
- "As much as using open models is like owning your stack, owning your intelligence, it's also owning your outputs." (21:20)
- "Most people probably do not need frontier level intelligence for like 90% of their tasks." (Alexiuk, 27:18)

## Transcript Corrections

- 00:38, 03:22, 11:22, 42:36 "RCAI", "RC" → "Arcee AI", "Arcee" (description)
- 00:38, 04:23, 04:46, 05:20, 05:51 "Neumotron", 13:31 "Nematron", 26:02 "NeMo Triton" → "Nemotron" (description; VOCABULARY.md)
- 01:50 "an Eleutheron and and Trinity" → "Nemotron and Trinity" (context: the two models of the panelists' companies; Inference)
- 04:18 "Chris Alexa" → "Chris Alexiuk" (description)
- 08:05 "Prime RL", "SG Lang" → "prime-rl", "SGLang" (wiki page; VOCABULARY.md)
- 09:48 "Prim Indelec", 35:13 "Primin Electin" → "Prime Intellect" (description)
- 13:31 "Ramp or Saber" → "Ramp" (context; Inference); "Saber" left as [?]
- 17:33 "news research" → "Nous Research" (context: post-trains models for its Hermes harness; Inference)
- 17:33 "Pi", "Hermes" → [[Pi Coding Agent]], [[Hermes Agent]] (wiki pages; context)
- 19:01 "cloud code" → "Claude Code" (VOCABULARY.md)
- 19:19 "post rate on your harness" → "post-train on your harness" (context)
- 20:53 "Verifiers", "Nemo RL or Nemo Gym" → [[verifiers]], "NeMo RL", "NeMo Gym" (wiki page; context)
- 21:27, 22:35 "Open MDW model data weights license" → "OpenMDW (model, data, weights) license" (description; context)
- 24:07 "automate your text" → "automate your taxes" (context: accountants; Inference)
- 25:12 "one got model chatbot" → "one god-model chatbot" (context; Inference)
- 25:12 "our environment for that use case" → "an RL environment for that use case" (context, 24:07)
- 25:26 "modes" → "moats" (context)
- 26:02 "GM", 34:43 "GM 5.2" → "GLM", "GLM 5.2" (wiki page; context)
- 26:02 "ViLM" → "vLLM" (context)
- 30:29 "Base 10's" → "Baseten" (context)
- 34:11 "fable metals level capabilities" → "Fable[-level] capabilities"; "metals" left as [?] (description: "Fable level capability")
- 35:46 "GPT 5.6" → "GPT-5.6" (wiki pages)
- 39:29 "a Spark preloaded with with Hermes" → "a DGX Spark preloaded with Hermes [Agent]" (wiki page NVIDIA; context)
- 39:56 "Deep Seek" → "DeepSeek" (context)
- 39:56 "run all posts like at a decent speeds" → paraphrased as "run today's frontier-class models" [?] (context: "serve the current of like today's frontier models")
- 16:11 "O3" → "o3" (context)

## Open Questions

- No numbers behind the headline claims: the finance customer's "better than Opus at a fraction of Haiku's cost", Arcee's 400B-in-six-months run, and "faster models are smarter models" all come without benchmarks, base models or costs (vendor-reported).
- "Nemotron and Trinity might be the best two open models outside of China" is offered by a partner of both, with "we need to fact-check that"; no benchmark is cited. Compare [[Daniel Han]]'s cost-quality Pareto, which puts GLM 5.2 on the front ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).
- Fable availability: Atkins says Anthropic "had to put Fable away" and speaks of a "Fable and GPT-5.6 embargo" with conversations "behind closed doors" in "the last couple weeks" (the panel was recorded the same day as the summit's opening panel, early July 2026, though posted 7 August), consistent with Han's "banned for the majority of everyone"; that same morning the opening panel said "Fable just came back" ([[2026-07-11 State of the Union Why Local Why Now]]). What the restriction was, and its dates, is still not in any source. See [[Fable#Open Questions]].
- Who customer "Saber" [?] is (13:31), and what "Fable metals" [?] means at 34:11 (perhaps the "Mithril class" [?] heard in [[2026-07-06 Field Guide to Fable]]).
- Whether OpenMDW actually covers training competitors on outputs, and what its other terms are: the panel gives only its intent.
- Several turns have unclear speakers (29:55, 39:29, 40:57); attribution there is inferred.
