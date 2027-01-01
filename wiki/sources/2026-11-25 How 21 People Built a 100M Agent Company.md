---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]"]
related: ["[[Enterprise AI Adoption]]", "[[Amp]]", "[[Frontier Development]]", "[[Sampled Review]]", "[[Agent Verification]]", "[[Factory Metrics]]", "[[Product Engineer]]", "[[AI Product Engineering]]", "[[Human-in-the-Loop]]", "[[Disposable vs Durable Software]]", "[[Taste]]", "[[2026-08-29 Which AI Startups Actually Land Enterprise Contracts]]"]
supersedes: []
superseded_by: []
tags: [enterprise, product, org-design, software-factories, talk]
aliases: [How 21 People Built a 100M Agent Company, A Company Built Around the Agent, Quinn Slack Amp Talk, Get Out of the Cage]
---

An 18-minute talk by Quinn Slack, CEO of [[Amp]] and former CEO of Sourcegraph, at AI Engineer Code Summit (November 2026; posted 25 November), titled on the slides "A Company Built Around the Agent". Amp started inside Sourcegraph, a 200-person enterprise code-search company, then spun out with 21 people who could not hire for most of a year. The constraint forced a different way of working: no task tracker, no support system and no PMs, everything done in agent threads, one meeting a week, pushes straight to main in small monitored steps, agents that prove their work, and a bug loop that fixes a report and then emails and credits everyone affected. He claims more than $100M in ARR, profitable, at 40 to 50 times the efficiency of "old-fashioned companies", and tells engineers to "get out of the cage" ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]).

Video: https://www.youtube.com/watch?v=Xyb1Bn_L2U4

All numbers are Amp's own (self-reported, from the CEO's slides and speech); none is audited, and the talk ends with a pitch ("reach out", a free month of Amp).

This is the first source of the wiki's `enterprise` line; see [[Enterprise AI Adoption]].

## Key Points

### Why a 200-person company could not change

- In January 2025 Slack and Thorsten Ball watched an early agent run commands and give itself feedback loops, and concluded that everything would change: how software is built, sold and distributed, and how teams are organized to build it (00:12–01:42, slide "Agents Change Everything") ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]).
- As CEO of Sourcegraph (about 200 people, 75 in engineering and 75 in sales and marketing on the slide) he could "in theory" drop mandatory PR review and other processes, "and yet it was very hard". They carved out about 20 people as an Amp team inside the company instead, and he asks engineers pushing their employer to be more agent-friendly to "have some empathy for your CEO too" (01:42–02:35) ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]).

![[raw/assets/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp/00-01-44.jpg]]

### Enterprise-ready versus frontier

- The old playbook (find a taste of success, then work through the enterprise checklist "to make the median enterprise buyer happy" and hire a sales team) would make a product "obsolete in like 3 months". What mattered was that people at customer companies loved the product (02:35–03:12) ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]).
- The slide sets the two lists side by side: enterprise-ready means customer and user model choice, self-hosted single-tenant deployment, building for every last developer in the enterprise, predictable costs and keeping lawyers and security happy; frontier means picking the best models with "no admin nerfing", multi-tenant cloud only, building for and amplifying the developers who get it, consumption pricing for maximum impact, and making the customer's CEO and developers happy (02:34, slide) ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]). This sits against the wiki's sovereignty and governance sources; see Open Questions.

![[raw/assets/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp/00-02-34.jpg]]

### No sustainable feature differentiation

- When agents can build any feature, a feature list (Amp's Orbs cloud agents, multiplayer) is no moat: "if we can do that and if we prove it then any of our competitors could as well", so "there's no sustainable differentiation" in features. Users say Amp is better only after using it; he shows public posts, including Adam Wathan's that it is "one of those 'you can't understand why it's better until you just use it' tools" (03:16–04:33, slide "Then they used it") ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]). Compare [[AI Product Engineering]].

![[raw/assets/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp/00-04-04.jpg]]

### The spin-out constraint

- Timeline slide: January 2025 Amp starts; September 2025 spin-out decided; November 2025 "on our own"; May 2026 spin-off done; today 21 co-founders. During the legal spin-off they could not hire or grant options and made do with the 21 people they brought over; there was no time for mandatory pull requests, meetings or enterprise deals that take months (04:46–05:39) ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]).
- The spin-out kept both companies owned by the same people: "we, you know, did the right thing by investors and employees and everyone has ownership in both, but we actually spun out" (04:46) ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]). Inference: Sourcegraph continues as a separate company.
- Everyone holds a large stake ("take 100% divide it by 21"), and he credits that "skin in the game" with making people better and faster; he predicts companies like this will "crush everyone else" (05:39–06:06, 15:42) ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]).
- While competitors hired (a log-scale headcount chart), Amp stayed at 21, which he calls a forcing function to find out how much more one can do with an agent (06:16–06:48) ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]).

![[raw/assets/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp/00-06-06.jpg]]

### Everything happens in the agent

- No Jira, no task tracking, no support system: the work, and even team communication, happens in Amp threads. A real-thread example (project "Spaces v1", 13,188 messages) shows teammates talking to each other in the thread while the agent listens and decides not to act when nobody asked it anything. A local laptop agent cannot bring a colleague in "if you realize you're in over your head" (07:01–07:28, slide "The thread is where the work happens") ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]).

![[raw/assets/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp/00-07-16.jpg]]

### No code review: push to main in tiny monitored steps

- Slide: "No code review. Push to main." About 130 production deploys a day, about 10 minutes median from push to production, and "The code review process is what creates the risk" (07:28, slide; self-reported) ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]).
- Pushing alone at any time lets you cut work into much smaller pieces: first add logging to check that "my understanding of the agent's understanding of the system is correct", push a small change, let the agent monitor it for an hour, then push the next; or run a shadow system beside the old one to compare results in every case. The slide's illustration: in the time one change waits for review (write, wait, fix, wait again, merge), the agent ships a dozen small ones, each with proof (1 change merged against 14 shipped; illustrative) (07:48–08:26) ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]). See [[Sampled Review]].

![[raw/assets/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp/00-07-28.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp/00-08-00.jpg]]

### Agents that prove their work

- "Give me irrefutable proof": to remove jitter from a loading UI, the agent recorded video, extracted every frame and compared the icon position across all of them, something "no human would ever have the patience to do" (08:35–09:06, slide) ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]). See [[Agent Verification]].
- "Don't iterate. Ask for nine versions": instead of waiting on one change at a time, ask for many variants at once (the dictation waveform in Amp), pick one and have the agent clean up the rest (09:06–09:38, slide) ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]).

![[raw/assets/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp/00-08-58.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp/00-09-20.jpg]]

### The bug-report loop

- Five steps on the slide: bug reports come in (4 users, 4 platforms, one crash); the agent investigates (logs, root cause, fix, push); a human approves each email in a plugin dialog (review, edit, send); the agent finds everyone affected in other users' logs; fixed, emailed, credited ($10 each, reports resolved). "Bugs handled en masse, not one at a time", "every email is reviewed by a human", about $390K in free credits given back since August (09:38–10:52, slides; self-reported) ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]).
- In the example the agent traced a 500 on the Android app's Orbs settings tab to a browser-side Svelte crash from a duplicate key, fixed it with a regression test, pushed to main, waited for CI and deploy, then drafted the four apology emails (one in Chinese because that report was) (09:56–10:52, demo frames) ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]). See [[Human-in-the-Loop]].
- Proactively contacting the others who hit the same error ("where there's smoke, there's fire") makes users trust that reports are acted on, so they send more feedback. He says engineers and support are still separate teams at most companies, and a loop like this is impossible "if you had to go through a PM or go to the team that owns this bug and the designers each time"; he claims Amp is "basically 100% built with AI" and users call it high quality (10:00–11:17) ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]).

![[raw/assets/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp/00-09-38.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp/00-10-00.jpg]]

### Dictate to your agent

- Dictation is "the fastest way to get bits of information from your brain to the agent". His slide: 69% of his messages are dictated, dictated messages run twice as long, and on a trip to Australia, in rooms with people, his dictations fell from 358 to 44 a day (310 after) — hence the slide title "How do you do RTO if everyone's dictating?" (11:17–11:56, slide; his own usage) ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]).

![[raw/assets/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp/00-11-18.jpg]]

### Build your own CRM

- The more the agent uses tools directly, the less the team needs the software product on the other end; only "a very small number of products" have sticking power. Amp built its own CRM inside Amp: nobody would vibe-code all of Salesforce, but you use about 2% of its features, and the agent can build that 2% plus another 2% that integrates perfectly with your stack, without waiting on a vendor's roadmap (11:57–13:25) ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]).
- If Salesforce, "the king cobra of SaaS", starts to be replaced, the SaaS model breaks down, because a company can no longer assume that a salesperson paid 100k to close a deal brings a contract that lasts 10 years and grows (13:25–14:19) ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]). See [[Disposable vs Durable Software]].

### No PMs, one meeting a week

- "PMs → everyone talks to customers": you are the ambassador to your customers and you own everything. A Sourcegraph SDR two years out of college built an ACH wire-transfer flow so large customers could pay; a teammate told a prospect that a deal would get "bogged down" in cross-functional requirements, the kind of candor he says a commissioned salesperson would not offer (14:48–15:42, slide) ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]). See [[Product Engineer]].
- "Roadmaps → one meeting a week": Monday asks what ships this week; otherwise "follow your energy", and feature flags and real usage decide what ships. He says most companies could not run like this; it works because everyone has a large stake (15:42–16:13, slide) ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]).

![[raw/assets/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp/00-15-42.jpg]]

### Results and the call to action

- "Opposite release cycles": enterprise software wants stable, predictable releases; Amp changes every day (49,686 commits to main and 196 news posts since February 2025 on the slide), and it is "hard to talk about both at once" (16:13, slide) ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]).
- Claim: profitable, more than $100M ARR, and "on a dollar in, dollar out" basis 40 to 50 times more efficient than old-fashioned companies (16:18; self-reported, with no method given) ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]).
- "Get out of the cage": the longer a well-paid, smart engineer stays in the company gossip channel about the change without acting, "you're starting to become part of the problem"; "get to a company that's willing to be shaped by the agents" (16:48–17:29) ([[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]).

![[raw/assets/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp/00-16-18.jpg]]

## Entities

- [[Amp]] (the speaker's company and agent). Sourcegraph (Amp's parent; folded into the Amp page). Quinn Slack (no page; first source featuring him). Thorsten Ball, Brady Jeong, Alex Kemper, Hamish (Amp team), Adam Wathan (Tailwind), Georgios Konstantopoulos (Tempo), Salesforce, Nathan Fielder: plain mentions.

## Concepts

- [[Enterprise AI Adoption]] (hub of the enterprise line), [[Frontier Development]] (change the way of working, not the tool), [[Sampled Review]] (no pre-merge review, small monitored pushes), [[Agent Verification]] (irrefutable proof), [[Human-in-the-Loop]] (a human approves each customer email), [[Product Engineer]] (no PMs, everyone talks to customers), [[Factory Metrics]] (self-reported deploy and revenue numbers), [[AI Product Engineering]] (no feature moat), [[Disposable vs Durable Software]] (build the 2% of the SaaS you use), [[Taste]] (see Open Questions).

## Notable Quotes

- "Enterprise ready ... we knew that that was just going to totally die off. You had to be on the frontier." (02:35)
- "If we can do that and if we prove it then any of our competitors could as well." (03:42)
- "The code review process is what creates the risk." (07:28, slide)
- "Get to a company that's willing to be shaped by the agents." (17:20)

## Transcript Corrections

- 03:16 "orbs" → "Orbs" (Amp's cloud agents; the Orbs tab on the demo slides)
- 05:14 "mandatory poll requests" → "mandatory pull requests" (context)
- 11:18 "Beyond, another amp co-founder" → "Beyang" (Inference: Sourcegraph co-founder Beyang Liu; not on a slide)
- 14:48 "Brady" → Brady Jeong (slide)
- 16:18 "more than 100 million ARR" kept; the chapter title says "$100M ARR" (description)

## Open Questions

- Enterprise-ready versus sovereignty and governance: Slack's frontier list rejects self-hosted single-tenant deployment, customer model choice and admin controls ("no admin nerfing"), while the wiki's sovereignty and platform sources argue enterprises need exactly those controls (model choice and self-hosting in [[AI Sovereignty]]; one governed platform in [[Model Gateway]]; guardrails against [[Shadow AI]]). Both are vendor positions; which buyers each describes is unclear.
- No code review versus review policies elsewhere: Amp pushes to main with no human review and calls review the source of risk, while other sources keep humans reading every PR for high-blast-radius code (see [[Sampled Review#Open Questions]]). Amp publishes no revert or incident rate.
- Hiring freeze length: the speech says "for a year until last Friday, we couldn't hire anyone", while the slide says "it took 8 months" and the timeline marks the spin-off done in May 2026. The gap is not explained.
- "Basically 100% built with AI" and "people say it's very high quality" (10:52) is a self-assessment; compare Tuomas Artman's view that agents "have no taste" ([[Taste]]).
- The 40 to 50x efficiency claim has no stated baseline or method.
- 06:47 "Hamish" and 11:18 "Beyond" are names heard in passing; only Brady Jeong and Alex Kemper are confirmed by slides.
