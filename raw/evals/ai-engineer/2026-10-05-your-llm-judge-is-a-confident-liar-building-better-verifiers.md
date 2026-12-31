---
title: "Your LLM Judge Is a Confident Liar: Building Better Verifiers — Browserbase"
url: https://www.youtube.com/watch?v=xLxhT2ZI7UM
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-10-05
captured: 2026-12-30
duration: 21:14
language: en
transcript_source: auto-captions
frames: 11
frames_dir: raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers
marks: 0
line: evals
generator: video2raw
---

## Description

> The official judge said the agent succeeded 74% of the time. A better verifier said 38%.
>
> Miguel González Fernández, tech lead for Browserbase's agent platform, and Corby Rosset, researcher at Microsoft Research, present their research on verifiers for computer-use and web agents. Deterministic evals stopped scaling as agents improved, and the LLM judges bundled with popular web benchmarks turned out to be confidently wrong. Train against them and you get a more confident liar, not a better agent. They explain how the Universal Verifier works: task-specific rubrics, ranking the most relevant screenshots as evidence for each criterion, isolating errors, catching hallucinations and separating controllable from uncontrollable failures. It cut false positives from about half to near zero and agreed with humans as often as humans agree with each other. They also test whether an autoresearch loop can rebuild the verifier.
>
> In this talk:
> • Why LLM-as-judge verifiers on WebVoyager-style benchmarks overstate success
> • Rubric design: grade only what was asked, don't cascade errors, check the screenshots
> • Validating a verifier against human labels with Cohen's kappa
> • What autoresearch got right building a verifier in a day, and where humans still mattered
>
> SPEAKERS
> Miguel González Fernández, Tech Lead, Browserbase
> LinkedIn: https://www.linkedin.com/in/miguelgfz/
>
> Corby Rosset, Researcher, Microsoft Research
> X: https://x.com/corby_rosset
> LinkedIn: https://www.linkedin.com/in/corbyrosset/
>
> LINKS
> Paper: The Art of Building Verifiers for Computer Use Agents: https://arxiv.org/abs/2604.06240
> Browserbase blog: https://www.browserbase.com/blog/building-verifiers-for-computer-use-agents
> Fara + CUAVerifierBench (GitHub): https://github.com/microsoft/fara
> Stagehand: https://www.browserbase.com/stagehand
>
> CHAPTERS
> 0:00 Intro
> 0:22 Browserbase and Microsoft Research
> 1:02 The research
> 1:36 Why deterministic evals stopped scaling
> 2:45 LLM judges: confident liars
> 3:47 74% vs 38%: the verifier gap
> 4:22 Why existing verifiers fail
> 4:57 How the Universal Verifier works
> 6:26 Four guiding principles
> 7:11 Good vs bad rubrics
> 7:51 Don't cascade errors
> 8:41 Catching subtle hallucinations
> 9:26 Controllable vs uncontrollable failures
> 10:28 Verifying the verifier with humans
> 11:32 It started correcting humans
> 12:23 Better verifier, better training data
> 13:37 Can autoresearch build the verifier?
> 16:15 Paper, code and benchmark
> 17:45 Q&A: beyond the browser
> 19:00 Q&A: avoiding overfitting
>
> Recorded at the AI Engineer World's Fair 2026 in San Francisco.
> Subscribe for more talks from the engineers building with AI.
>
> AI Engineer: https://ai.engineer
> YouTube: https://www.youtube.com/@aiDotEngineer
> X: https://x.com/aiDotEngineer
> LinkedIn: https://www.linkedin.com/company/aidotengineer/
>
> #AgentEvals #ComputerUse #AIEngineer

## Chapters

- 00:00 Intro
- 00:22 Browserbase and Microsoft Research
- 01:02 The research
- 01:36 Why deterministic evals stopped scaling
- 02:45 LLM judges: confident liars
- 03:47 74% vs 38%: the verifier gap
- 04:22 Why existing verifiers fail
- 04:57 How the Universal Verifier works
- 06:26 Four guiding principles
- 07:11 Good vs bad rubrics
- 07:51 Don't cascade errors
- 08:41 Catching subtle hallucinations
- 09:26 Controllable vs uncontrollable failures
- 10:28 Verifying the verifier with humans
- 11:32 It started correcting humans
- 12:23 Better verifier, better training data
- 13:37 Can autoresearch build the verifier?
- 16:15 Paper, code and benchmark
- 17:45 Q&A: beyond the browser
- 19:00 Q&A: avoiding overfitting

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Intro

**[00:01](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=1s)** [music] Good afternoon everyone. Um, thank you for coming. Hope you've had a great expo so far. We're in the last stretch, but I know it's been a wonderful, wonderful expo, at least for me.

### 00:22 Browserbase and Microsoft Research

**[00:22](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=22s)** So hopefully you're learning a lot and

**[00:24](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=24s)** we can teach you a little bit more. Um, so I'm Miguel. I'm the tech lead for uh our agent platform at Browserbase. For those of you who don't know, browserbase is a infrastructure company for deploying agents on the web. Um it basically unlocks all of the web, not just what is easily accessible uh by managing browsers in the cloud and all the runtime that uh requires to do agentic web automation at scale.

**[00:52](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=52s)** So um

**[00:54](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=54s)** let >> and I'm Corby. I'm a researcher at Microsoft and I've been collaborating with with browser base to help build really good verifiers.

### 01:02 The research

**[01:02](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=62s)** >> So today we're here to talk about some research that we published about a month ago. Um and it is regarding evalance. It is regarding RL environments and LM judges as verifiers. So early

![[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-01-18.jpg]]

**[01:18](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=78s)** on so I've been working on this open source framework called stchen for about a year and a half now. And from the beginning as any good agentic product needs to have we were building evals to make sure that the changes that we were introducing in the framework and that the model capabilities continue

### 01:36 Why deterministic evals stopped scaling

**[01:36](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=96s)** to improve and hill climb on those evals and at the beginning all those evals were deterministic environments. um it was relatively simple. Model capabilities were some somewhat constrained and so we were able to build a lot of deterministic environments as model capabilities continue to improve as we continue to make improvements on the agent harness that just didn't scale. We found ourselves constantly patching or generating static sites um coming up with longer trajectories with a lot of checkpoints to make sure that the evals were deterministically verifiable.

**[02:10](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=130s)** And so there's many different project problems with automating the web at scale and verifying that what you intended to do actually succeeded. And it's that the web is very open-ended. There's not just one path to correctness. Um there is no ground truth. Sometimes the web changes and the product that you were checking for before is no longer there. So that breaks the whole determinism of your environment and there's blockages.

**[02:37](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=157s)** there's a lot of the environment errors that you face that don't let you get sort of a verifiable deterministic

### 02:45 LLM judges: confident liars

**[02:45](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=165s)** signal. So we recurred to what most people do which is trying to use an LLM judge to help improve um and scale this operation.

![[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-02-56.jpg]]

**[02:56](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=176s)** But we quickly found out that a lot of the leading benchmarks and some of you may know about OS World uh for computer use but there's some analogous benchmarks for web use called online minor web and web voyager. Those come with LLM judges as verifiers. And what we noticed when we were using our sort of human expert annotators to verify the verifier is that in many instances they're very confidently wrong.

**[03:24](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=204s)** And that leads to results that you can't really trust. So very quickly we realize that even if you were using this as an RL reward or as a signal to improve your hardness and auto research, you're not really training a better agent. You're just training a more competent liar.

### 03:47 74% vs 38%: the verifier gap

**[03:47](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=227s)** And so

![[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-03-48.jpg]]

**[03:48](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=228s)** in a real world use case at Microsoft, we trained this FARS 7B model which is a a web browser agent. And the same model on the same benchmark, we judged it according to the official web voyager judge, which is GPT40. Uh and it said that it had 74% uh success rate. But there's a huge gap between the real truth which is when we used our new universal verifier uh which has high agreement with human labels that that number quickly becomes 30 like 38%.

**[04:16](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=256s)** So there's a huge gap between what the existing verifiers say and what is actually the ground

### 04:22 Why existing verifiers fail

**[04:22](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=262s)** truth. And so we needed to find a way to to close this gap. The existing verifiers have lots of weaknesses. Um they're they use smaller and like much dumber models. uh as the LM as a judge they use 04 mini or GBT40 they don't even use rubrics so rubrics are the most critical thing that you need to have because you need to assign credit to where credit is due they don't look at the the relevant screenshots or they or they try to look at all the screenshots and they quickly get lost and overflow the context window of the LLM as a judge and sometimes they don't even look at the final answer or the action history of the model so our verifier checks

### 04:57 How the Universal Verifier works

**[04:57](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=297s)** all of these boxes um and

![[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-05-00.jpg]]

**[05:00](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=300s)** this is kind of how it works uh at a very high level you And you can look in the paper for more details, but given a task like book a cheapest flight from Seattle to Boston, the first thing we do is we generate a really good rubric and I'll give some examples of that. And a rubric has like maybe 10 different criteria of what success looks like. And then given that that criteria in the rubric, we look at the agents trajectory. All of the screenshots in this case are the the evidence of the ground truth.

**[05:28](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=328s)** and we rank what are the most relevant screenshots in the trajectory for each criterion. And then we use that group of of top K evidence to determine whether that criterion was met or not and if there's any like differences or contradictions between what the agent said it did and what the state of the environment actually showed. And then given that we output uh a scored rubric which we we call like a process score because it gives partial credit in some cases.

**[05:56](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=356s)** and we give an we output a uh an outcome boolean uh value to turn to basically say whether the agent accomplished the task according to what a reasonable user was would expect.

**[06:08](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=368s)** Um and so this is an example of what the rubric uh the rubric output is. It's basically a list of criteria um as well as the outcome verifier is basically a true false flag with an explanation as to why a reasonable user would expect um this trajectory

### 06:26 Four guiding principles

**[06:26](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=386s)** to have succeeded or not.

![[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-06-28.jpg]]

**[06:28](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=388s)** There were four guiding principles when we created this universal verifier. One is around rubric creation which is we wanted to grade only what was asked and not any extraneous criterion. Uh we also did not want errors to cascade from one rubric uh criterion to another. We wanted them to be isolated. And I'll give an example of that. You also wanted to look at the ground truth screenshots. Like this is a must. The agents will often overconfidently claim that they did something when in fact they did not do it.

**[06:56](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=416s)** And so you have to look at the ground truth state. And then we also needed to separate um what the agent could control versus what the agent could not control. The agent operates in a web browser. The web browser is an environment that it doesn't always have ability to control and

**[07:10](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=430s)** I'll show some examples of

### 07:11 Good vs bad rubrics

**[07:11](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=431s)** that too. So this is an example of what a good and bad rubric looks like. The task here is to uh find a cheap uh hotel in Jakarta for these dates and then use the hotel's address to search for the closest coffee shop and then output the name and address of that coffee shop. Now a bad rubric which we did see happen would output a criteria saying like please tell me the total price for the stay at the hotel.

**[07:37](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=457s)** This is actually an extraneous criterion that was not asked for in the task but we saw a lot of rubrics naively generated do something like this and they would artificially deflate the scores because the agent didn't do something it wasn't asked to do.

![[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-07-50.jpg]]

### 07:51 Don't cascade errors

**[07:50](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=470s)** Um

**[07:51](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=471s)** when it comes to not cascading errors, um there are very subtle mistakes because a lot of tasks build on each other uh if they are like multi-step tasks. So in this example here, the task was to um determine the net worth of the individual with the longest last name from among the members of NSync and Backstreet Boys. Okay. And so the agent in this case mistakenly thought that Timberlake had the longest last name which is only 10 letters whereas Kirkpatrick actually had the longest last name.

**[08:23](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=503s)** So the model made one arithmetic mistake in one criteria of the rubric and that should not cascade to the next criteria of the rubric which is report the net worth of of the person that you chose. Right? So if you're able to report the net worth of Timberlake uh accurately then you shouldn't

### 08:41 Catching subtle hallucinations

**[08:41](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=521s)** get penalized in this criteria. you should only get penalized in that one.

![[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-08-44.jpg]]

**[08:44](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=524s)** Hallucinations is the biggest one uh that we really wanted to focus on. So in this task, this is an example of a very subtle hallucination uh where you wanted to find some information about some image captioning model and the agent said that this model had plus 6.2% in some cider score, but in reality the abstract of the underlying paper said it was only 2.8% in cider score. And so this was a like a very subtle mistake that even humans will not catch unless an LLM

**[09:14](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=554s)** will flag it. Um so this kind of gives uh an overview of of how process scores and outcome scores differ. Um in the case we mentioned one of the principles was

### 09:26 Controllable vs uncontrollable failures

**[09:26](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=566s)** we wanted to separate controllable versus uncontrollable um failures. So, if the task is to buy, say, this uh plushy toy from Amazon, and the agent accurately searched for the plushy toy, but found that it was out of stock, it could not continue. And so, here we say that the agent gets full marks for doing its best effort uh to achieve the goal, but the outcome was still not met because it couldn't buy the thing that it wanted to buy because it was out of stock.

**[09:54](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=594s)** Um, so we basically enumerated a bunch of scenarios as to what could happen and how do we assign credit if the agent was able to find a similar alternative plushy toy in a different way. Um, it would still get success there uh for both for both cases and it would get penalized if it made a controllable mistake. Uh, it would get penalized if it made hallucinations and so on and so forth. So we basically enumerated a a schema of like all the possible

![[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-10-18.jpg]]

**[10:18](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=618s)** failure modes and how we would assign credit to that and the universal verifier adheres to those to those schema. So >> basically in

### 10:28 Verifying the verifier with humans

**[10:28](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=628s)** in order to evaluate the verifier and really tell whether or not we were able to hill climb the accuracy of that verifier, we started designing a lot of experiments with human experts and built a whole platform to collect data on what we call the ground labels that we've also released under cool verify bench for others to train upon. But the process that we followed was the following.

**[10:53](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=653s)** At first, we would show the full trajectory of evidence to the human verifiers and the annotators would judge based on the evidence and the result of all the actions that the agent took. After that, they would be prompted to a seeing the judgment of the universal verifier to say whether they agree or disagree with a human with a universal verifier.

**[11:19](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=679s)** And we found this to be a very reliable signal to tell whether or not we were working in the right direction because I'll

![[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-11-30.jpg]]

**[11:30](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=690s)** jump to this one straight up, but

### 11:32 It started correcting humans

**[11:32](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=692s)** the verifier started correcting humans at one point. They it would identify things that the humans were missing. And so ultimately the result of the of the universal verifier

**[11:42](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=702s)** on these golden labels was that we were able to reduce false positives from almost half to zero and coins cappa isometric to measure inner annotator inner annotator agreement. Um and what we can see here is that the h universal verifier agrees with humans as often as humans agree with one another. So we can see that 0.58 coins scalpa score uh versus the two annotators per task um where we computed coins scappa as well to see how much they agreed with one another.

![[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-12-18.jpg]]

**[12:20](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=740s)** >> Another way another

### 12:23 Better verifier, better training data

**[12:23](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=743s)** way to uh verify the another way to verify the quality of our verifier is to actually train on data filtered by it. So what we did was we did ran an experiment where we held constant the number of training examples. In this case it was 3k or 9k training trajectories, but we filtered those training trajectories based on whether our verifier said they were pass or not. And so when you're doing SFT, which is what we did here, you want to train only on SFT examples where they were true uh like successful trajectories.

**[12:54](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=774s)** And so if you train on 3,000 trajectories filtered by the process score of our universal verifier, you will get a much higher quality model than if you were to train on a worse verifier like our own a baseline verifier. And this held at larger scales as well. And so this basically this experiment told us that uh if you have a higher quality verifier, it means you can filter higher quality data uh and training on that data leads to a higher quality model.

**[13:22](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=802s)** And so this was like the ultimate experimental proof in addition to the um uh to the to the human agreements uh that this model this verifier is working and is and is reliable um in a real production uh scenario.

![[raw/assets/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers/00-13-36.jpg]]

### 13:37 Can autoresearch build the verifier?

**[13:36](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=816s)** Um the

**[13:37](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=817s)** last thing we did kind of as a side project is we wanted to determine whether AI in auto research can build the same verifier that we built. So basically what I did and what Miguel and I did is we sat down for three weeks um to build the universal verifier and to tweak the prompts and to write the code for it. And we basically ran about 30 different experiments over the course of three weeks to determine whether the verifier we were building agrees with human labels.

**[14:05](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=845s)** Okay. And so that's what the Coen Kappa score here on the Y-axis is measuring. It measures whether an individual verifier system is agreeing with the human labels. And so the blue line here is the model Miguel and I, the system Miguel and I were were creating this auto research uh this uh universal verifier. And then we wanted to see if if we stripped everything that we did away, could AI um in an auto research loop build the same verifier that we built with the same level of quality and fidelity?

**[14:36](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=876s)** And that's what the red and green lines here are. The red line is if we took away all of our code and prompts, could AI replicate that? The conclusion that we got from this is that while we took about three weeks to build this verifier, uh an auto research loop could do it in about one day. It ran the same number of experiments in about one day. However, it only reached about 70% of the agreements that our verifier uh was able to reach.

**[15:02](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=902s)** So there's still a gap there. And so the kind of the conclusion that I would draw here is that uh you can use auto research to build uh metrics and verifiers um at least to help you speed up uh experimentation. Um but you probably still need some level of human intervention here. Um then again, these these results were from Opus 4.6. I haven't tried it with Fable yet. Maybe it will do better, but it's a pretty powerful baseline and it got pretty far um along the way.

**[15:30](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=930s)** So, not only can auto research help you build a model, but in this case, auto research can help you build a verifier as well, which we thought was a pretty cool um thing. And and building verifiers is as important as building the models themselves is one of the takeaways I want to leave you with. So >> yeah, and just to double emphasize um the green light is the auto research verifier um primed with a lot of the findings that we had gotten from the three weeks of experimentation and in that optimization it was able to reach higher percentages than we were ever before.

**[16:06](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=966s)** So combining that human intuition with auto research loops has proven to be the most powerful recipe for many research tasks.

### 16:15 Paper, code and benchmark

**[16:15](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=975s)** Um

**[16:16](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=976s)** so the all of the work is open source. The paper is published under this uh as a preprint um on archive. Um and the Microsoft repo contains the golden labels on kua verifier bench. It contains the code to run the experiments. But beyond that um this research also yielded an entire new benchmark.

**[16:43](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=1003s)** So we've talked briefly about online minor web and web voyager. I spend a lot of time working with labs helping make sure that we can provide them quantitative signal to improve their models. A lot of those open source benchmarks are very quickly getting saturated and it is very difficult to provide any sort of signal because it feels like the the test data is already in the distribution of the training data.

**[17:09](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=1029s)** And so this new benchmark has proven to have the biggest gap to complete success and it's my daily driver to make sure that I can tell whether model capabilities are strong, whether they lack and how to continue to close the gap. So >> did you have more slides? >> No. >> Okay, >> we can take a little bit of I think questions, but uh we're good on time.

**[17:36](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=1056s)** >> Yes. Yeah. So the question

### 17:45 Q&A: beyond the browser

**[17:45](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=1065s)** is the question is whether we've used the uh the universal verifier for other kinds of tasks beyond just web web tasks. So one thing we're working on in Microsoft right now is to apply a version of this verifier for desktop tasks like things that you would do on your laptop like kind of enterprise workflows. And so we hope to publish another benchmark uh of not just web data but also like enterprise style desktop data. Uh and we would have basically the similar the same kind of verifier for that too.

**[18:13](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=1093s)** It would look at a little bit more information because on desktops you have the terminal, you have more telemetry, more logs than just the browser. So the verifier would take those things into account as well. Yeah. Any other questions? >> Yeah. >> So I personally never when you present I was thinking about like how do you think about that show?

### 19:00 Q&A: avoiding overfitting

**[19:00](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=1140s)** Yeah. >> Yeah. So, the question is about how do you make sure you're not overfitting the verifier to the human labels because that is a problem. Uh Miguel and I spent a lot of time uh working on this question. And so like one thing that we did was we uh kind of held out uh two sets of labels. One we we basically had a set of like 150 trajectories. um on about 50 of those trajectories, I labeled them myself and I used them to hill climb in those 30 experiments.

**[19:31](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=1171s)** But for the other hundred trajectories, they were basically held out to us. They were done by humans uh that we had paid uh with like 2x overlap. So once our verifier was done being built, we gave it to those human annotators and each human labeled each trajectory, sorry, two humans labeled each trajectory and then that's what we published in KUA verifier bench. And so those are the numbers that we report here.

**[19:56](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=1196s)** Um so we're pretty confident that we didn't overfit because we held out at least twothirds of the labels. Um like we did not train like iterate on them. >> Yeah. So that's very important is you don't want to train on like to be able to >> Yeah.

**[20:25](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=1225s)** Yeah. Yeah. The gold standard is uh is to hire humans um and train them to do the the verification task themsel and then see whether your system agrees with it. Yeah. Any other questions? Anyone want to help us build more benchmarks? >> Yeah. Oh yeah. Okay. Okay. Yeah. Yeah. Yeah. >> Awesome. Well, thanks a lot.

**[20:51](https://www.youtube.com/watch?v=xLxhT2ZI7UM&t=1251s)** Uh hopefully you enjoyed the rest of the expo. It was a pleasure. >> Thank you so much. >> Thank you so much. >> Yeah. Yeah.
