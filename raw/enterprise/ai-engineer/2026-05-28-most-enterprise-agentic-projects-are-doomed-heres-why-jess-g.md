---
title: "Most Enterprise Agentic Projects Are Doomed, Here's Why — Jess Grogan-Avignon & Jack Wang, Accenture"
url: https://www.youtube.com/watch?v=AGkzpxMdPn8
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-05-28
captured: 2027-01-01
duration: 20:34
language: en
transcript_source: auto-captions
frames: 13
frames_dir: raw/assets/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g
marks: 0
line: enterprise
generator: video2raw
---

## Description

> Jess Grogan-Avignon and Jack Wang at Accenture built an agentic application in two weeks. Getting it to production took another 12 months. Not because the code was wrong. Because the infrastructure team, the security team, the AI gateway team, the data governance team, and the application team all had to align before anything could ship. That is not a technology problem, and fixing the code does not fix it.
>
> The deeper issue is that GitHub averaged 275 million commits per week in 2025 on track for 14 billion by year end, while the approval infrastructure was never designed for that throughput. They name five tensions that predict whether an enterprise agentic project succeeds before it starts: human approval chains need to become executable code rather than longer signoff meetings; finance should back a portfolio of AI bets the way a VC would rather than demanding committed returns from each project; delivery should run on hypothesis driven loops not milestone programs; trust is built by graduating through shadow mode, advisory mode, and controlled autonomy with each step gated by outcome evidence not by project plan completion; and the real moat is not the data in your ERP but the living memory your product builds from real customer signals every day.
>
> Speaker info:
> - https://www.linkedin.com/in/jessicaannbiggs
> - https://www.linkedin.com/in/jackxwang
>
> ---
>
> Watch along with the corrected transcript, summary, timestamps and resources on this talk's official AIE page:
> https://ai.engineer/talks/AGkzpxMdPn8-most-enterprise-agentic-projects-are-doomed-here-s-why
>
> Join our upcoming AI Engineer conferences (see https://ai.engineer landing page):
>
> - AIEi Shanghai, November 5–6 — the first for meeting top Chinese labs and engineers
> - AIE CODE in SF, November 10–12 — the top AI Coding conference returns
> - AIEi Sydney, December 7–8 — the first AIEi run alongside NeurIPS 2026 in Sydney
>
> ---

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

**[00:07](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=7s)** [music]

**[00:15](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=15s)** >> All right. Hi everyone. I'm Jess. This is Jack. And we're very excited to be here today. So, let us tell you about our world. So, we work in the world of enormous enterprises. So, telecoms, utilities, serving entire nations, government, healthcare that you just heard a little bit about, consumer products in your home right now. And when you operate at that scale, actions have consequences.

**[00:44](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=44s)** So, bad deployment for example can take down critical national infrastructure. And so, over time these organizations have built structures for this reality. Control, process, repeatability, governance, layers and layers of it. And this has worked really well, right? Like for years these companies have seen massive successes and growth. But always at human pace.

**[01:10](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=70s)** Human pace. That is what shifted. We're entering a world at a machine speed and transforming everything we know. Our work, our clients, and ultimately the societies these enterprises

![[raw/assets/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g/00-01-24.jpg]]

**[01:24](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=84s)** underpinning. Our research show that 12% of companies reach what we called AI achiever. It means that most of the company are still stuck piloting

![[raw/assets/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g/00-01-36.jpg]]

**[01:36](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=96s)** and spending millions and perhaps not getting too much in their return. 80% The tragedy is not just wasted spend. It's about falling behind in a world that accelerating beyond what they can compute. Many of you here

**[01:56](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=116s)** may ship here on Fridays and then rollbacks on Saturdays. A decision you take an afternoon could easily take an enterprise 6 months or more. Octopus, Klarna, Shein, they think that's insane. And then they go on and redefine the games themselves. Others studied the games, crafted the playbooks, and then ran the workshop. But they went home. We stayed.

**[02:22](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=142s)** We shipped through the reality. And that is our mode. When you stay, you learn things that the slide decks don't warn you about.

**[02:32](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=152s)** So, for example, it's not just about data availability or API availability that impacts AI success. It's the entire enterprise scaffold itself. The very thing that has made these companies so successful, which is increasingly becoming the drag, the thing that is holding them back from capturing AI value at scale. So, we're going to share with you today five enterprise

![[raw/assets/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g/00-02-56.jpg]]

**[02:56](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=176s)** tensions, learning from our experience deploying AI at large enterprises over the last couple of years. And if you understand these five, we think you can probably predict the success of your next AI project before you get started. Cool. Let's get into it.

**[03:13](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=193s)** Um 18 months ago, you were probably still needed to explain why AI mattered, why speed mattered. But that battle's gone. The C-levels are convinced. You know, the CEOs are terrified of being left behind now. But yet, the enterprise speed has not really shifted. It's not because AI cannot write good code. It is not because our engineers

![[raw/assets/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g/00-03-36.jpg]]

**[03:36](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=216s)** can't solve the context problem. I think it's something a lot more deeper. It is the actual enterprise scaffolding itself. A human operating system that designed for human and running at a human speed. The automation behind every delivery and that Jess mentioned about. Think about data access, security reviews, you know, deployment process. Most of the enterprises never needed to invest like a tech company.

**[04:05](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=245s)** Corporate process balanced with minimal engineering investment with the complementary of stakeholder meetings. And that is how enterprise runs today. Fit for enterprise, fit for human. We had the pleasure of delivering agentic solution in a large corp and integrating their centralized AI gateway. You know, we've been given the essentially testing configuration templated to us. Every single configuration change required a manual review before you can actually hit the test to run.

**[04:37](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=277s)** And we eventually have to automate it at and the whole application we built took about 2 weeks. It then took another 12 months to get that into production. And because their infrastructure team, their security team, their AI gateway team, their data governance team, their application teams, they all needed to align. Um the best way I can describe this is think about Google search.

**[05:03](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=303s)** Before you see the results come out, they're going to be three teams review the results first. Need to be a legal sign-off for the results. And then they say, wait for 2 weeks because we're quarter end, it's change freeze. That is how AI in enterprise delivery today. So, how do you go faster? I guess you hand an AI coding agent to your developers and the next thing that you find is a massive bottleneck at the code review and the deployment stage, right?

**[05:34](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=334s)** And this is going to get worse because these coding agents are turning everyone into a builder, PMs, designers, domain experts. And so, the the supply of deployable code is exploding. Some of you might have seen the GitHub stats. In 2025, they reported 1 billion commits. So far this year we're averaging 275 million per week, which means we're

**[05:58](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=358s)** on track for 14 billion by the end of the year. And this is super exciting, but approval infrastructure, deployment infrastructure hasn't changed because these processes were ultimately designed for human speed. The real tech debt here goes beyond the legacy code that exists within applications. And it's the years of underinvestment in the engineering automation, CI/CD, et cetera that allows companies

![[raw/assets/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g/00-06-24.jpg]]

**[06:24](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=384s)** to move faster while maintaining control. So, what's the pathway? Every single human process needs to become adaptable, executable code. Not another meeting, not a sign-off chain, code. And the good news here is that AI can help you build this faster and cheaper, right? Like these aren't new capabilities, but it does represent a fundamental mindset shift for a

![[raw/assets/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g/00-06-48.jpg]]

**[06:48](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=408s)** lot of the organizations that we work with. Okay, next up. Who here has had to start a project with a business case to unlock internal funding? Cool. Welcome to our world. Um now, business cases aren't wrong per se. They, you know, they raise a lot of the right questions, they create oversight, they ensure that someone has thought about ROI. All of these are really good things.

**[07:14](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=434s)** But they assume that three things are knowable up front. The scope and the solution, the expected value, and the cost and time to deliver. Now, with AI, this is often backwards, right? You learn the solution and the business case by doing the work. And more importantly,

**[07:33](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=453s)** when the execution cost for prototyping, experimentation, building, et cetera drops down to near zero, this is no longer just about efficiency. This is now unlocking capabilities, entire new categories of things that weren't possible previously.

**[07:50](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=470s)** It means you can now attempt things that were previously economically impossible for the organization. And that means things like new products, new services, customer experiences,

**[08:00](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=480s)** they are just waiting to be reinvented. Um and we see this born out in the stats. So, in terms of the AI achievers that we mentioned earlier, we see them achieving about 50% higher

**[08:12](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=492s)** revenue growth than their peers. And that's not from cost cutting, that's from doing entirely new things. If you think about as well recent AI product successes, often they've been emergent. So, you think about Cursor's user base of live coders, they didn't exist when they started building the product or when they released it. Cloud code wasn't something that was planned out on a product roadmap months and months in advance. And on the enterprise side, you have examples like Walmart for example, who built out a social media trend scanner and generative designer that's now allowing them to compete in entirely new ways with the likes of Shein and Temu.

**[08:49](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=529s)** Um or JP Morgan who started building something as an internal productivity tool that they've now been able to productize and generate entirely new revenue stream. Now, currently the enterprise finance is wired for certainty, which means that generally your project starts life justifying itself in terms of committed benefits and predictable cost phasing. And that framing can kill projects before you even begin because it's asking a question based on can we justify this specific thing based on predictability, rather than asking about what now becomes possible.

**[09:22](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=562s)** And so, the right question to be asking is, what is the impact of

**[09:26](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=566s)** not doing this? What is the cost of not doing this?

![[raw/assets/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g/00-09-30.jpg]]

**[09:31](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=571s)** So, your CFO needs to think like a VC. At least when it comes to agentic transformation. Um a VC doesn't bet on one project and demand like 3 years fixed guaranteed payback because they know the certainty from a business

**[09:48](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=588s)** case is a fantasy. Rather, they back a portfolio, they're knowing most of the bets may not pay off, but they will basically

**[09:56](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=596s)** looking for those ones that compound. They knows that where the true value really lies is in that beyond certainty and that power law exponential growth. Enterprise investment works the same way for AI. The question is not can we justified this project, but are we placing enough bets across the portfolio that we going to hit the right ones that's going to change everything for us.

**[10:21](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=621s)** So if your finance function cannot think like that, that is where your transformation should start and because everything else is downstream.

![[raw/assets/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g/00-10-30.jpg]]

**[10:31](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=631s)** Cool. Next one. Um do we have any data scientist or machine learning engineers here? Brilliant. I think hopefully you guys going to like this part. You guys been doing something different everyone else, I hope. Um hypothesize and and experiment, statistical confidence. Um most of enterprises probably treated you guys like the modern IT crowd. Brilliant, quietly right and just very kindly ignored.

**[11:00](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=660s)** Um kept you guys in the basement while the upstairs doing the real work through the Jira board at PI planning. However, I think this is your opportunity. Agentic delivery is your world, not theirs. Models are non-deterministic. Agent behavior is emergent. And you should not scope it like just a feature build like software traditionally. And you cannot milestone it like a fixed program.

**[11:27](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=687s)** And yet that's what entire enterprises are trying to do. When you are in that delivery trench, what we see is that the more enormous effort we have to spend to really not about building the things, but to really try to bridge that gap between and how any system actually work versus what our stakeholders actually expect. You know, the um the never-ending utopian design up front and the constant conversation you have to talk about guaranteed performance and those kind of endless status updates to for those decisions that never gets made.

**[12:07](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=727s)** And those are the things that is currently consumed the energy when we come to delivery this the agentic systems.

![[raw/assets/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g/00-12-16.jpg]]

**[12:19](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=739s)** The IT crowd is never the problem, right? The organization just need to learn your language. And it's the only language we think is matter for agentic delivery. Um the team needs to upskill themselves to learn hypothesis driven delivery. You need to reshape your program around one goal, which is building that statistical confidence. Small loops of build, evaluate, iterate, fast evidence. And then and and actually your delivery team needs to look quite different, too.

**[12:49](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=769s)** People who are comfortable with ambiguity who can articulate what they have learned, not just what they have delivered.

**[12:56](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=776s)** And most importantly, they can translate those statistical number into stakeholder confidence. And those are different kind of skill set. You need hire for it, you need train for it, and you probably need to value that as well. All right, next one.

**[13:14](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=794s)** Now, as a society, we are collectively learning to trust AI. I mean, no one cross-checks their Google results anymore, right? And we in this room are probably quite comfortable with using AI tools. Um probably all of us

**[13:28](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=808s)** don't review every single code output that we generate. Um now, AI is on that same trajectory, right? But it's not there yet, and it's our job as AI engineers to bridge that gap. And for large enterprises, that trust gap is not small. Um and what we have learned is that the completion of individual features is not necessarily the most valuable thing that you ship. Um the trust in the outputs and the AI that you build over time is the more valuable thing.

**[13:55](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=835s)** And and when I say trust, I mean in the broader sense, you know, in the content, in the accuracy, responsible use, privacy, all of those things that collectively allow end users to trust an AI system. You can think about agentic delivery in some ways as a deposit or a withdrawal into a trust account with your stakeholders, your leadership, with your end customers. And what survives over time isn't necessarily a specific feature.

![[raw/assets/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g/00-14-24.jpg]]

**[14:24](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=864s)** It's that trust that you've built as things evolve and things change. And so the question we ask is, how do you build trust at speed, deliberately, and with evidence? So we spend a lot of time talking to companies about progressive autonomy. Many companies still see agents as basically the same as traditional automation where you complete some tasks, you run them, you deploy them, and they run, and that's that.

**[14:50](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=890s)** But agents aren't just built and then turned on, right? Like you can't foresee every single response or behavior up front and test for it. Um their behavior is emergent. And this is particularly relevant in the context of autonomous processes, which is something we do with quite a lot of our clients. Um and so the eval suite, we've heard a lot about it over the last few days, that's super important, um and you have to evaluate the right things,

**[15:16](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=916s)** but we also talk about how you actually deploy into production and increase autonomy

**[15:22](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=922s)** over time. So you follow this exposure ladder. So you start with a shadow mode where an agent might run alongside human processes, but it can't actually affect outcomes. Um you compare the human decisions that are made to what the agent is saying, and you use that as a signal to iterate um and build up confidence in the specific behaviors that you're you're trying to achieve. Um you keep iterating,

**[15:46](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=946s)** you then move up to more of an advisory mode where the agent runs live, um but it only recommends. So the humans are still playing an active role in the workflow. They can approve or reject the outcome. And again, this provides you with another signal that you can incorporate and you iterate again. Then you shift up to controlled autonomy where the agent is able to run and trigger actions, but in a narrow, low-risk uh scenarios.

**[16:14](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=974s)** Um and it has clear limits, kill switches. And over time, you can extend that up to um to to

![[raw/assets/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g/00-16-22.jpg]]

**[16:22](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=982s)** wider autonomy based on achieving the right level of confidence in the target behaviors that you're trying to drive. And the key here is that each step is gated by evidence in outcomes. It's not based on completion of activities in a project plan or pass-fail testing. It's entirely about the confidence, the trust in those outcomes. So, engineer for trust, not just for completion.

**[16:48](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=1008s)** Right, last one. Um we mentioned our moat earlier. Now, what is yours? In a recursive world where AI codes AI, anything you ship can be cloned a minute it goes viral. So ask this, what is unique only to you? I think your existing enterprise knowledge, the CRM, the ERP, the SOPs, they got you to the table.

**[17:14](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=1034s)** We call it the your transaction your transactional memory. However, every competitor has one version of that. It's a floor, not a fortress. The real moat is in the moment when your customer touches your product. Edge cases, corrections, emotional intent, and actual behavior at your specific scale in your specific context. Those signals belong to you. And we call it your living memory.

![[raw/assets/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g/00-17-42.jpg]]

**[17:44](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=1064s)** The day the day you ship is not the finish line. Far from it. It is when the race actually begins. How quickly

**[17:52](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=1072s)** you can compound and iterate. How fast you can turn a signal into value. It is a race against yourself to engineering your own competitive edge recursively

**[18:02](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=1082s)** and constantly. The pathway requires a fundamental shift in your engineering vision. Every feature you ship should either generate that feedback signal or deliver on what the signal has already taught you. Um because if it does neither, you're building something anyone can copy. Feedback is not the option. Feedback is the only moat. So,

**[18:28](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=1108s)** five enterprise tensions, speed, value, delivery, trust, moat. How do you then apply what we've learned here to make sure that your next agentic project is a success? So first, we

**[18:44](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=1124s)** say start now. Deliver differently, measure in terms of confidence, uh shape the project around hypotheses rather than requirements or specific features, and run delivery in small loops of experimentation, iteration, and evaluation. Second, make finance a transformation partner, not just a gatekeeper. Um create a portfolio of different AI bets across the organization rather than justifying each project in isolation.

**[19:11](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=1151s)** And see

**[19:12](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=1152s)** value beyond the certainty of cost out. And third,

**[19:16](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=1156s)** um make the governance speed your CTO's top engineering problem. The ultimate technical debt you want to rectify. And the not last

![[raw/assets/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g/00-19-26.jpg]]

**[19:26](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=1166s)** one, um that's for CEOs. Your moat is not in what you hold from yesterday. It is what it is in what you are learning and compounding every day. The technology will accelerating. Those who will survive won't be the ones that has to be the earliest adopter, but they will be the ones that learn to learn. They'll be ones that living and building the the memories through the feedback loops.

**[19:52](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=1192s)** They will be the ones to cultivate the trust for their people and their customer. And you cannot buy that. And you can you cannot copy that. You can only start building that by now. And by never treating the journey as finished. So, prescription is simple. Bet like

**[20:10](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=1210s)** a VC, upgrade for machine speed, and engineer for trust with the feedback loop from day one. Thank you. Thank you. >> [applause]

**[20:24](https://www.youtube.com/watch?v=AGkzpxMdPn8&t=1224s)** [music]
