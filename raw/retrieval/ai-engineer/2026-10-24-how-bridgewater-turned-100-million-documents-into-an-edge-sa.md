---
title: "How Bridgewater Turned 100 Million Documents Into an Edge - Sam Green & Aaron Linsky, Bridgewater"
url: https://www.youtube.com/watch?v=CLve4Nx_RwI
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-10-24
captured: 2026-12-30
duration: 16:44
language: en
transcript_source: auto-captions
frames: 14
frames_dir: raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa
marks: 0
line: retrieval
generator: video2raw
---

## Description

> Bridgewater Associates built the Vault: more than 100 million documents from 135 external sources plus the firm's own memos and meetings, cleaned, permissioned and tagged to its internal ontology. Sam Green (team lead, Applied AI) and Aaron Linsky (head of product engineering) share three lessons: humans and agents need different things from search, the biggest wins come from one tool that serves both, and the real prize is agents that proactively bring investors what deserves their attention. Includes how a hand-built benchmark took precision at 10 from about 60% to over 90%.
>
> Chapters
> 00:00 Intro: three lessons from building the Vault
> 01:11 Bridgewater's 50-year research process
> 02:35 Why unstructured data needed the same rigor
> 03:25 What's in the Vault
> 04:14 Open web vs the Vault: a side-by-side
> 06:53 Search for humans vs search for agents
> 08:19 Benchmarking precision: "Vault search is bad"
> 09:32 Fast filtering at scale
> 11:35 Getting investors to change their habits
> 13:02 What the Vault enables: analysts, forecasts, signals
> 14:05 Proactive agents: the investor workbench
> 15:44 How the Vault compounds what the firm learns
>
> Sam Green, Bridgewater Associates
> Aaron Linsky, Bridgewater Associates
>
> ---
>
> Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.
> Get tickets → https://ai.engineer/europe/2027
>
> Read the transcript and browse related resources on the official AI Engineer talk page:
> https://ai.engineer/talks/CLve4Nx_RwI-bridgewater-turned-100-million-documents-into-edge
>
> ---

## Chapters

- 00:00 Intro: three lessons from building the Vault
- 01:11 Bridgewater's 50-year research process
- 02:35 Why unstructured data needed the same rigor
- 03:25 What's in the Vault
- 04:14 Open web vs the Vault: a side-by-side
- 06:53 Search for humans vs search for agents
- 08:19 Benchmarking precision: "Vault search is bad"
- 09:32 Fast filtering at scale
- 11:35 Getting investors to change their habits
- 13:02 What the Vault enables: analysts, forecasts, signals
- 14:05 Proactive agents: the investor workbench
- 15:44 How the Vault compounds what the firm learns

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Intro: three lessons from building the Vault

**[00:01](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=1s)** [music] Good morning everyone. I'm Sam

**[00:14](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=14s)** Green, team lead for applied AI at Bridgewater Associates, and this is my colleague Erin Lensky. And today we're here to talk to you about the Vault, the data platform that we've built at Bridgewater to turn unstructured data into a first-class asset in our investment process. And as part of the talk this morning, we'd like to share three lessons that we've learned building the Vault. The first is that humans and agents have very different needs from a data platform.

**[00:43](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=43s)** And so you have to build for those different needs separately. The second is that the greatest impact occurs when a single tool can meet both of these sets of needs at the same time. And the third

![[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-00-54.jpg]]

**[00:54](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=54s)** is that the real prize is when you can build the foundations needed to make agents a proactive participant in your investment process or whatever you're doing with your with your your tools instead of a reactive reactive tool for your humans to use.

### 01:11 Bridgewater's 50-year research process

**[01:11](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=71s)** Before

**[01:12](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=72s)** I I dive deeper into talking about the Vault, I wanted to start with some some background about Bridgewater. Over the last 50 years, Bridgewater has been in the constant pursuit of the world's best understanding of how markets and economies work. And turning that into a systematic encoding that we can use to stress test our logic over time. And what originally began as a set of if-then rules on a yellow legal pad evolved into a continuous compounding process with humans at the center constantly looking for the next thing that's changing in markets.

**[01:44](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=104s)** And more recently, we've been working on building Ayla, the artificial investment associate, which puts a machine at the center of this continuous process. Across all these phases of evolution, we've had a constant philosophy in mind, which is that we want to be constantly looking at how the world is changing and what's going on in the world. Noticing what what dynamics are not yet encoded in our understanding and use that learning to improve and compound for the future.

![[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-02-14.jpg]]

**[02:14](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=134s)** For most of Bridgewater's history, that meant building and overseeing time series models on structured data. And that structured data needed to be carefully built so that it could be safe for use in our research process and aligned to our internal ontology and world model so that we could get great leverage out of using the the data that we had built.

### 02:35 Why unstructured data needed the same rigor

**[02:35](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=155s)** With the emergence of language models, we had a huge new opportunity to engage with a with a much wider world of data. Um, you know, news and research transcripts, policy documents, and all of the internal conversation that was previously just in the ether. So, the internal memos and meeting transcripts and debate happening inside the firm. We quickly realized that all of that

![[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-02-58.jpg]]

**[02:58](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=178s)** data needed the exact same treatment to be fit for purpose. It needed to be carefully cleaned, governed, and made ready for use in both point-in-time research questions today and also our systematic study over time. And when we looked out at the landscape of data vendors and data platform providers, there was nothing that provided us with all of the control that we needed to build and maintain our data advantage.

### 03:25 What's in the Vault

![[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-03-26.jpg]]

**[03:25](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=205s)** And

**[03:26](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=206s)** so, we built the Vault, which is our repository of external and internal unstructured data. Um, and the platform that indexes, organizes, and makes all of it ready for use by our human investors and agents. Today, the Vault has more than 100 million documents in it with thousands more added every day, uh, minute by minute, from 135 external sources and again growing all the time, as well as all of the data from inside of Bridgewater.

**[03:55](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=235s)** And crucially, all that data is not just dumped on our investors' desks. It is carefully aligned to our internal internal ontology with enrichments like the countries, concepts, markets, and most importantly, time period discussed in the document.

### 04:14 Open web vs the Vault: a side-by-side

**[04:14](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=254s)** To bring this to life, I want to start with a a quick motivating

**[04:16](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=256s)** example. So, what I did here is I asked a fairly basic representative investment question to an enterprise chat client. I asked, "How is AI infrastructure investment impacting the Korean won, and do market participants expect this to continue?" And as as you're all I'm sure familiar with, the agent goes to the web and looks for resources it can draw on because I've explicitly asked it to go find uh other people's perspectives on the question.

**[04:46](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=286s)** And you can see it it zooms in and it finds 15 relevant-looking resources to draw on uh before

**[04:54](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=294s)** it gives me back its answer. And when I when I zoomed in on the answer it gave back, a couple of things stood out to me. The first is that even though it found 15 relevant-looking sources, it only picked one or two to answer to answer my question. And the second is down at the end of this response where the agent itself acknowledges that it hasn't answered my question. It didn't find enough documents on the open web to establish a market consensus and meet the meet the parameters that I laid out.

**[05:24](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=324s)** When I double-clicked even further, the problem got even worse.

![[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-05-28.jpg]]

**[05:28](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=328s)** One of the notes that it primarily drew on to answer my question was published way back in July of 2026, even though I asked this question and captured this answer just at the end of last week in early October. In the age of AI and in investing, four 3 months is a massive amount of time. It's not even close to good enough to draw uh draw on this resource to answer my question.

**[05:54](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=354s)** When I ask this exact same query attached

**[05:56](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=356s)** to the vault, something totally different happens. The first is that the connection to the vault helps to prompt the agent that it should look for a specific period of time when answering my question, so it zooms in on October 1st to October 8th. It finds a much wider array of resources, 52 candidate documents that are relevant to the query over this specific period of time because of the vault's much more significant corpus of content that's relevant to investing questions.

![[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-06-24.jpg]]

**[06:24](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=384s)** And when it ultimately answers my question, it draws on seven instead of only one or two. And gives me back a rich answer that the agent is more confident is going to address my question. And so for us, this is the the big lesson of from building the vault to kind of motivate the talk today, which is that it takes great data and the right connectors to make agents impactful. And I'm going

**[06:48](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=408s)** to talk hand it over to Aaron now to talk about some of the product engineering takeaways from building the vault.

### 06:53 Search for humans vs search for agents

**[06:54](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=414s)** >> Thanks, Sam. So, hi. I'm Aaron. I run product engineering at Bridgewater. I'm going to take us through a few of our learnings from building the vault over the past few years. I'm going to start with one that might seem obvious, but I still think it's worth saying, which is search is hard.

**[07:11](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=431s)** But it gets even harder if we're designing for two different consumers. And in this case, we're designing for humans and agents. I'm going to go over the difference here starting with us. So,

**[07:22](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=442s)** humans need precision and a high signal-to-noise ratio because we can only read so much. Even a fast reader manages about 300 words a minute, and personally, I'm much slower. Agents are a different kind of reader. They're far less sensitive to precision. If the data is there, they'll find it. And basically, anything you hand to them will get attended to. They scale super quickly and they come and they consume

**[07:48](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=468s)** about uh a hundred times faster, 30,000 words per minute. And so we need to build Vault for both of these. And when we're thinking about the dimensions that matter, there are these five on on the board. Recall, precision, filtering, entitlements, and scale. Some of them matter

**[08:08](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=488s)** to people, some matter more to agents, many to both. I'm going to go deep on three of these. Precision for people, scale for agents, and then filtering for both.

![[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-08-18.jpg]]

### 08:19 Benchmarking precision: "Vault search is bad"

**[08:19](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=499s)** So, precision. Once we've filled the Vault, our which was a heroic effort by our data and legal teams, recall was no longer a pressing issue. However, the number one complaint was Vault search is bad. As a product owner, it's painful to hear that, but my response was let's benchmark it. And that's what we did. We collected questions and found the

![[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-08-44.jpg]]

**[08:44](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=524s)** best documents by hand, including ones that looked helpful but weren't. In all In total it was about 200 examples and it took us less than a week. It was not fun or very glamorous, but it was very helpful. And after we ran it, it was very clear. Search was bad. The key metric we were looking at is precision at 10, which is of the top 10 results, how many are the right documents.

**[09:09](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=549s)** And we were hitting about 60%. So, the people were right, it was bad. But now we had a way to measure all of the improvements. And here on the board are five of them. And by the time we got done with Agentic search, we were up in the 90-95% uh recall at 10 or precision at 10. All right, so that was precision.

### 09:32 Fast filtering at scale

**[09:32](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=572s)** Now on to filtering. Like anyone, we want the most relevant documents. But when we looked at the production traces, what we were seeing is that almost always there was some condition, either as of a certain date or from a certain source or about a specific asset. And all of that requires advanced filtering, and that's where we ran into our first major performance issue.

**[09:58](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=598s)** So I'm going to quickly go through this

**[10:00](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=600s)** of a little bit technical here of there's classically two ways to fill filter a vector database. Post filtering will use that vector index first and then filter the top results by metadata. It's fast, but recall could be pretty low because the globally relevant results might not match your filters.

![[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-10-20.jpg]]

**[10:20](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=620s)** On the other side, we have pre-filtering where we'll filter first and then calculate distances for every one of those matches. The advantage there is that the recall is very good, but it can be very slow, and we needed something in between. So that's what led us to try and then ultimately switch to Turbo Puffer. Their approach, which they called native filtering, looks only in the nearest clusters that contain matches and then scores just those. What you end up getting is something that's fast like post filtering, but with close to the same recall as pre-filtering.

**[10:53](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=653s)** And lastly, I'm going to talk about scale. Human scale for us is pretty pedestrian, 100 queries an hour. We have 300 users. They're going to search, you know, every so often. It takes our users minutes to read the docs that they're that they're receiving.

![[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-11-08.jpg]]

**[11:08](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=668s)** Agents on the other hand are a few orders of magnitude beyond that, easily 100 plus queries a second, and agent swarms can hit thousands easily. And they obviously, will read, as I said earlier, will read docs in seconds. So we needed something that could scale as well, and again, Turbo Puffer handled that easily, too. So we were covering all five dimensions. I didn't talk about entitlements, but I'll be talking about that later today.

**[11:34](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=694s)** Um but we covered

### 11:35 Getting investors to change their habits

**[11:35](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=695s)** it all. It unlocked new workflows. But it didn't change

**[11:40](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=700s)** how our researchers worked. They still weren't coming to Vault every morning. And that's my second lesson that I want to share here is that no matter how amazing the tools are, we can't just drop them on our investors' desks and expect them to be used. We need to migrate their old habits into an a new form.

**[11:58](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=718s)** And so we looked at what they were already doing. Many of them were living in email. The research came straight from the brokers. They had subscribed lists. They had rules that filtered everything into folders. It worked. It was familiar. And they knew that they weren't missing anything. So we had to build all of these features into the Vault. That's exactly what we did. Everything's searchable. The subscribe lists became saved searches.

**[12:25](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=745s)** And folders became saved collections. It's the same habits, just a new home. And once we had them there, we can open up new habits. So we can ask they can ask questions across all the data as Sam showed. They can follow dynamic feeds by topic. And they can

![[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-12-40.jpg]]

**[12:40](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=760s)** hand those collections over to their agents to take further action. And that's when we clearly had product market fit. And once we had that fit, the users wanted it everywhere. So we put it in chat. We made a phone app. It's in Slack in their IDE. And of course, we availed all of that to the agents as well. Um including a a CLI because agents love CLIs.

### 13:02 What the Vault enables: analysts, forecasts, signals

**[13:02](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=782s)** And so the main question here is okay, so what does this enable? Sam's going to talk about what we're building right now. But first and foremost, it's helping us to move around that research circle faster. With our pocket analyst, which is our first AI analyst, it can do it can do hours it can do hours of research in just a few minutes for a few dollars.

**[13:24](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=804s)** And that's relying on the Vault. And then we're expanding now with the researcher, which is the next generation. It's the same idea stretched across

![[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-13-32.jpg]]

**[13:32](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=812s)** days or weeks. We're also able to train custom models to more intelligently reason over the vault's data and use those together with other foundation models to feed systematic decision-making processes. The forecaster is our first one, which produces AI-generated macro-relevant predictions. And then, we also have a built investment signals from the vault, turning unstructured data into structured, tradable strategies.

**[14:00](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=840s)** Now, I'll hand it to Sam to take us through Vault's latest capability.

### 14:05 Proactive agents: the investor workbench

**[14:05](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=845s)** >> Thanks. So, like I alluded to at the beginning of the talk,

**[14:10](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=850s)** the real prize is when you can take agents from a reactive resource that can be ready to answer a a human's question and instead make them proactive participants helping to steer your high-value professionals towards the most important areas for their attention. And the way that we're solving that problem is in an experience we're calling the investor workbench, where the agent is always on, tracking what's important to that investor, and presenting them with the areas that are most in need of their attention.

**[14:42](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=882s)** It looks like an experience like this that relies on the vault, where a topic is proposed and several pieces of information are presented to the investor to decide whether they should dig deeper or ignore that topic entirely. You can see

**[14:56](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=896s)** here the card that an investor sees in order to decide whether to dig in deeper into the same AI impact on currencies question that we looked at earlier in the talk. And the investor receives everything they need, an agentic summary if they want a quick scan across the agent's findings. They also get the exact evidence that the agent was drawing on, so they can assess for themselves what was leading to this recommendation.

**[15:21](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=921s)** And if they choose to dig deeper, they have a direct connection to the research output from the analytical tools that Aaron was just describing.

![[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-15-28.jpg]]

**[15:29](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=929s)** And when they dig deeper alongside the agent to look at the dynamics driving this question, the learnings are automatically captured, the results of their collaboration are automatically captured back in the vault.

### 15:44 How the Vault compounds what the firm learns

![[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-15-44.jpg]]

**[15:44](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=944s)** And so this for us is the key lesson. The vault enables compounding because it provides the right evidence, the right extra internal and external information at the fingertips of our investors and agents, and it automatically captures the synthesis that they generate and puts it back in the corpus for the next turn. And that makes us go around the circle faster and better. And so when we think back to our the the question we began with, what it takes to make an agent work is the right context and the right understanding of what's going on in your world.

**[16:16](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=976s)** And so our question for you is, does your AI know what's going on in the world? And

**[16:20](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=980s)** does it remember what your firm has learned about it? Because we are teaching ours too. And if these sounds like an sound like an exciting challenge, we'd love to talk. Thank you. [applause]

