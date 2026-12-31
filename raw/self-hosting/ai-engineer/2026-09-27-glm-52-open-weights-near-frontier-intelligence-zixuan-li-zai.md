---
title: "GLM-5.2: Open Weights, Near-Frontier Intelligence — Zixuan Li, Z.ai"
url: https://www.youtube.com/watch?v=9JFGohx4E7U
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-09-27
captured: 2026-12-31
duration: 13:46
language: en
transcript_source: auto-captions
frames: 6
frames_dir: raw/assets/self-hosting/ai-engineer/2026-09-27-glm-52-open-weights-near-frontier-intelligence-zixuan-li-zai
marks: 0
line: self-hosting
generator: video2raw
---

## Description

> Zixuan Li, head of Z.ai, introduces GLM-5.2 to the world. On the hardest long-horizon coding and agentic benchmarks, it lands between Claude Opus 4.7 and 4.8. Even its non-thinking mode beats GLM-5.1 with thinking turned on, and it leads other open-weight models on the Artificial Analysis Intelligence Index.
>
> Li also explains where the GLM name comes from (a 2021 paper that put Z.ai among the earliest LLM labs), and why GLM is more than a coding model. The core of his talk is why Z.ai releases near-frontier models as open weights. It lets enterprises and governments run models on their own servers, lets companies fine-tune for law, finance and security, and lets customers co-design where the models go next. He closes with one more thing: Z Code, Z.ai's own coding harness built for GLM-5.2 that also works with other frontier models.
>
> Related links:
> Z.ai: https://z.ai
>
> Timestamps:
> 0:00 Intro from swyx
> 0:47 Z.ai and GLM
> 2:05 Where the GLM name comes from
> 3:10 Intelligence beyond IQ
> 4:25 GLM-5.2 benchmarks vs. frontier models
> 5:20 A new high thinking level
> 5:55 More than a coding model
> 6:55 Why open weights
> 8:00 Fine-tuning for law, finance and security
> 8:45 Co-designing the future
> 9:15 Thanks to the open-source community
> 10:00 Tech blog, API and coding plan
> 11:00 One more thing: Z Code
> 12:10 Wrap-up
>
> ---
>
> Watch along with the corrected transcript, summary, timestamps and resources on this talk's official AIE page:
> https://ai.engineer/talks/9JFGohx4E7U-youtube-b4ae2559dea247af03e3
>
> Join our upcoming AI Engineer conferences (see https://ai.engineer landing page):
>
> - AIEi Shanghai, November 5–6 — the first for meeting top Chinese labs and engineers
> - AIE CODE in SF, November 10–12 — the top AI Coding conference returns
> - AIEi Sydney, December 7–8 — the first AIEi run alongside NeurIPS 2026 in Sydney
>
> ---

## Chapters

- 00:00 Intro from swyx
- 00:47 Z.ai and GLM
- 02:05 Where the GLM name comes from
- 03:10 Intelligence beyond IQ
- 04:25 GLM-5.2 benchmarks vs. frontier models
- 05:20 A new high thinking level
- 05:55 More than a coding model
- 06:55 Why open weights
- 08:00 Fine-tuning for law, finance and security
- 08:45 Co-designing the future
- 09:15 Thanks to the open-source community
- 10:00 Tech blog, API and coding plan
- 11:00 One more thing: Z Code
- 12:10 Wrap-up

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Intro from swyx

**[00:12](https://www.youtube.com/watch?v=9JFGohx4E7U&t=12s)** Without further ado, we're going to bring on Zishan for for his keynote if we're all set. Hey, how are you? >> Great I'm here. >> Yes, to the magic of the internet. It's really good to see you again. Zishan

**[00:28](https://www.youtube.com/watch?v=9JFGohx4E7U&t=28s)** has you've been speaking with AI Singapore and obviously GLM is the talk of the town right now. There's been an amazing booth downstairs in the expo and I think a lot of people are just very excited to hear from you on what all is going on with ZIAI. So if you want to take it away.

### 00:47 Z.ai and GLM

**[00:47](https://www.youtube.com/watch?v=9JFGohx4E7U&t=47s)** >> Yes, sorry again for not showing up in person, but I have a team whole team coming to the town and we have a booth. So you

![[raw/assets/self-hosting/ai-engineer/2026-09-27-glm-52-open-weights-near-frontier-intelligence-zixuan-li-zai/00-00-56.jpg]]

**[00:56](https://www.youtube.com/watch?v=9JFGohx4E7U&t=56s)** have any questions, feel free to reach out to me on X link and also you can look for my team on our booth. And since I cannot see my slides, so I will need Swee to help me flip through all the slides for me. Yeah.

**[01:14](https://www.youtube.com/watch?v=9JFGohx4E7U&t=74s)** >> You're good. >> Here Swee, like what which slides we are in right now? >> Yeah, so we're we're on the opening slide. We're talking about intelligence and ZIAI. >> Okay, so yeah, so you can you can see that it's the first time for us to introduce GLM 4.2 5.2 to the world and also we are going to share something about Z.AI and GLM because maybe people will think Z.AI and GLM they're irrelevant, right?

**[01:43](https://www.youtube.com/watch?v=9JFGohx4E7U&t=103s)** You

**[01:44](https://www.youtube.com/watch?v=9JFGohx4E7U&t=104s)** are your company is not G.AI or your model's called Z1 or Z2. And you can find my X and our company's X account here, so you can just search for my name Zishan Lee and the Z A I org. And you can follow them for the follow-ups. So, yeah, we can go to the second slide.

### 02:05 Where the GLM name comes from

**[02:05](https://www.youtube.com/watch?v=9JFGohx4E7U&t=125s)** Yeah, actually I cannot see the slide, so I'll try to >> So, we we >> Yeah, try to make sure that it is correct. So, the company actually is called

**[02:18](https://www.youtube.com/watch?v=9JFGohx4E7U&t=138s)** Zhipu. Maybe some people have heard of it. And the all the models, it's it's called GLM. Actually, it's not a a brand name, it's a generic term. So, GLM actually represent general language model pre-training with auto-regressive blank filling. And that paper was published back in 2021. So, actually we were the one of the first labs to do explorations on large language models at the same time with OpenAI, and Anthropic, and DeepMind.

**[02:53](https://www.youtube.com/watch?v=9JFGohx4E7U&t=173s)** And even today, we we no longer use GLM as the architecture, we still use the name GLM as our brand name. So, we use GLM 5.1, 5.2,

![[raw/assets/self-hosting/ai-engineer/2026-09-27-glm-52-open-weights-near-frontier-intelligence-zixuan-li-zai/00-03-04.jpg]]

**[03:04](https://www.youtube.com/watch?v=9JFGohx4E7U&t=184s)** and it become like one of our like most prod uh proddest product and

### 03:10 Intelligence beyond IQ

**[03:10](https://www.youtube.com/watch?v=9JFGohx4E7U&t=190s)** model. And the second thing that we look for is intelligence upper bound. So, in terms of intelligence, we we may feel that it's represent IQ, something something like that. And when Deep Seek launched one 01 launch, people are talking about the model's capability to solve math problems, physics problems. But what actually intelligence mean is not just like IQ or AIME or other other physics problem.

**[03:40](https://www.youtube.com/watch?v=9JFGohx4E7U&t=220s)** So, from GLM 4.5 to GLM 4.7, we are exploring like several things, like reasoning, coding, and agentic capabilities. So, as you can see from the slides,

![[raw/assets/self-hosting/ai-engineer/2026-09-27-glm-52-open-weights-near-frontier-intelligence-zixuan-li-zai/00-03-52.jpg]]

**[03:52](https://www.youtube.com/watch?v=9JFGohx4E7U&t=232s)** So, we add like Yeah, the last slide. Yeah, we were actually I haven't like finished that slide.

![[raw/assets/self-hosting/ai-engineer/2026-09-27-glm-52-open-weights-near-frontier-intelligence-zixuan-li-zai/00-04-00.jpg]]

**[04:00](https://www.youtube.com/watch?v=9JFGohx4E7U&t=240s)** Yeah, so Okay. Yeah, need to go back to the two two slides. >> I don't have back I don't have a back button. Thank you. I would you I don't understand clickers that don't have back buttons. Like why Okay, I you know, anyway, go ahead. >> Yeah,

### 04:25 GLM-5.2 benchmarks vs. frontier models

**[04:25](https://www.youtube.com/watch?v=9JFGohx4E7U&t=265s)** never mind. Yeah, because people want to see the GLM 5.2. They they don't want to see you like GLM 4.1 or 5. But like GLM 4.2 actually specialize in coding and genetic task as you can see from the graph because there are a lot of rumors whether your model is close to mythos, fable, but actually I want to share these slides to all of you. So, you can see it's somewhere between Opus 4.7 and 4.8 and we use the hardest problems like Deep Sweep, Terminal Bench 211, which was mentioned by the Open AI team uh several minutes ago.

**[05:01](https://www.youtube.com/watch?v=9JFGohx4E7U&t=301s)** And all the like long horizon task and benchmark shows that the capabilities are on par with at least Opus 4.7 and it it it shows a significant improvements over 1.1. Also, for GLM 1.2, we add

### 05:20 A new high thinking level

**[05:20](https://www.youtube.com/watch?v=9JFGohx4E7U&t=320s)** a thinking uh level called high. So, because we also noticed as we move to the harder task it may consume more tokens and also we we care a lot about the token efficiency. So, it's the first time we add the high level for thinking budget. But even without thinking, the non-thinking model is better than the 5.1 thinking model.

**[05:45](https://www.youtube.com/watch?v=9JFGohx4E7U&t=345s)** So, I think it's a huge improvement for the open weight model. That's what really impressed the world and why people are talking about GLM 5.2 lately.

### 05:55 More than a coding model

**[05:56](https://www.youtube.com/watch?v=9JFGohx4E7U&t=356s)** Okay, the next slide. And one one thing that I want to mention is that GLM is more more than coding model because people use it inside clock code code X, open code. But actually, we have trained a lot of things outside coding. For example, we improve a lot in GDP valve and also math problems. We also care about math problems, frankly speaking.

**[06:23](https://www.youtube.com/watch?v=9JFGohx4E7U&t=383s)** And also, we train a lot of thing uh related to role play, general chat. We want to improve every aspect of the model. So, you can see from the artificial analysis intelligence index actually leads the other open way model a lot and close to the frontier model. So, I want you if you are you haven't experienced GLM yet, you can use GLM to do general chat, use it to process your daily workflow, not just for coding, but you can

### 06:55 Why open weights

**[06:55](https://www.youtube.com/watch?v=9JFGohx4E7U&t=415s)** explore the model like beyond the coding scope. Next slide.

![[raw/assets/self-hosting/ai-engineer/2026-09-27-glm-52-open-weights-near-frontier-intelligence-zixuan-li-zai/00-07-00.jpg]]

**[07:01](https://www.youtube.com/watch?v=9JFGohx4E7U&t=421s)** And GLM 4.2 is a open weight model. So, people always ask me, "Why do you open weight? So, do you care about your business or like do you care about losing market to some infra suppliers?" But actually, we open the weights for several things because there are users' needs and there are our own needs. If we can meet their needs, I think it's okay.

**[07:28](https://www.youtube.com/watch?v=9JFGohx4E7U&t=448s)** It's definitely okay for us to to open the model. For example, if our users want security and control and we want to build trust, we can open weight model. For for some cases, if enterprise or government especially in the Western world, want to use the model, we open way, we upload to the hugging face so that they can use the model on premise.

**[07:53](https://www.youtube.com/watch?v=9JFGohx4E7U&t=473s)** I think it's very beneficial for the whole ecosystem it to explore the model, especially when the capabilities

### 08:00 Fine-tuning for law, finance and security

**[08:01](https://www.youtube.com/watch?v=9JFGohx4E7U&t=481s)** is close to the frontier model. And second, if people want diversity. So, in terms of diversity, I mean the capabilities in legal, finance, security, they can fine-tune the model. So, we need to open the model to let them fine-tune. For example, Harvey is fine-tuning GLM 4.1, and maybe they're thinking about fine-tuning GLM 5.2 afterwards.

**[08:29](https://www.youtube.com/watch?v=9JFGohx4E7U&t=509s)** And I've I have like talked to a lot of other companies. They're also thinking about fine-tuning GLM as their like next step or next strategy to differentiate themselves from other application company.

### 08:45 Co-designing the future

**[08:45](https://www.youtube.com/watch?v=9JFGohx4E7U&t=525s)** And third, if our customer or an individual want to co-design and predict the future, sometimes they need to see the architecture of the model. They need to see the recipe of how you train the model. So, we want to make the norm. We want to make my bets. So, we want to co-shape the future with our customers with the open source uh community.

**[09:13](https://www.youtube.com/watch?v=9JFGohx4E7U&t=553s)** So, I think our needs and

### 09:15 Thanks to the open-source community

**[09:15](https://www.youtube.com/watch?v=9JFGohx4E7U&t=555s)** our ecosystem really like fits into each other. And GLM 5.2 couldn't succeed without you, all the open source community players like Onflos and Media and and some like individuals, super developers, they are part of it. And thanks a lot to application builders like Peter. Right? Because open source doesn't just include open source model, but also open source softwares and open source other sorts of support.

**[09:49](https://www.youtube.com/watch?v=9JFGohx4E7U&t=589s)** So, all your support and what are you you're doing right now pushes to to make better models. I think uh

### 10:00 Tech blog, API and coding plan

**[10:00](https://www.youtube.com/watch?v=9JFGohx4E7U&t=600s)** you you are the true hero. And the last, I want to share a a great resource for you to go through. Geo 5.2 is our tech blog. So, actually

![[raw/assets/self-hosting/ai-engineer/2026-09-27-glm-52-open-weights-near-frontier-intelligence-zixuan-li-zai/00-10-12.jpg]]

**[10:12](https://www.youtube.com/watch?v=9JFGohx4E7U&t=612s)** in that tech blog, we share several things like our hugging face repo, how how you can try the Geo and 5.2. You can try the inside the chatbot agent, and also you can call the API. And also we have a coding plan like the Codex or cloud core subscription for you to use your tokens as individuals. And also we share something about our training pipeline training recipe, which you can understand why it's a good model.

**[10:43](https://www.youtube.com/watch?v=9JFGohx4E7U&t=643s)** So, there are a lot of things behind the behind the model, not just um a a model that had great data. We also have fantastic technologies behind the model, so you can export the model yourself. You can see what difficulties

### 11:00 One more thing: Z Code

**[11:00](https://www.youtube.com/watch?v=9JFGohx4E7U&t=660s)** we have gone through. And the last slide, actually it's kind of a one more thing. So, it's the first time we share the code to the whole community. Woo! So, that one more thing is we actually have our own harness. The Z code, actually it's built for Geo 5.2, but also support all frontier models.

**[11:26](https://www.youtube.com/watch?v=9JFGohx4E7U&t=686s)** You can bring your own key. You can connect to Z code. Actually, the I think the operation is is similar to Kodak. Actually, you you can try some techniques like go or other like compact technique techniques like what you've done in in Kodak and car code. And this harness is I think it's the perfect one for GLM 102.

**[11:51](https://www.youtube.com/watch?v=9JFGohx4E7U&t=711s)** If you haven't experienced it, you can just search Z code or you can go to our booth. We have our team members showing this harness to you. And welcome to to our booth. And welcome to like talk to me in the future. And next time I'll definitely be in SF

### 12:10 Wrap-up

**[12:10](https://www.youtube.com/watch?v=9JFGohx4E7U&t=730s)** talking to everyone. Yeah, thanks. >> Thank you very much. Um So uh trust me, the very first World's Fair, I wasn't allowed to come back in the country for my own conference, so I know exactly this feeling. Uh but it it it's all good. Uh the ZAI team, I really appreciate them uh making the effort. They really want to meet you.

**[12:35](https://www.youtube.com/watch?v=9JFGohx4E7U&t=755s)** They're here to meet you. And this is the whole point of the World's Fair, to bring all the top world's AI uh companies

**[12:42](https://www.youtube.com/watch?v=9JFGohx4E7U&t=762s)** and labs uh all in one place, so you can do business together, uh meet the people behind the models that you use, ask the questions that he cannot answer in public, but you can ask in private. Um I'm also very proud. Uh he showed uh Zhicheng showed that that list of uh Hugging Face uh you know, top uh contributors. I think we are four for eight uh in that list uh present at World's Fair. Uh we're working with Nvidia and Unsloth and Ollama and then uh all those other fine-tuners as well to uh to make our our sort of the inference and the local tracks uh that you're going to see over the next few days.

**[13:16](https://www.youtube.com/watch?v=9JFGohx4E7U&t=796s)** Um with that, thank you so much to Zhicheng. Uh I'm going to invite on uh the next uh couple folks. I think I I I think I might be doing Ali's job here, so

**[13:24](https://www.youtube.com/watch?v=9JFGohx4E7U&t=804s)** uh we'll we'll talk to Hugging Face next and Minimax. Thank you.
