# Transcript Vocabulary

Terms that speech-to-text (YouTube captions, Whisper) gets wrong in this wiki's domain. Claude checks every transcript against this list during ingest and adds new entries after each transcript ingest (see "Transcripts" in CLAUDE.md). `video2raw` sends the Term column to Whisper as a spelling hint.

Add a term once it was misheard or is likely to be: product and company names, people, acronyms, jargon. Common words go here only as a phrase that gets misheard ("merge to main").

| Term | Heard as | Notes |
|---|---|---|
| --dangerously-skip-permissions | dangerously skip permission, dangerously dangerous to skip permissions, dangerously escape permissions | Claude Code flag that bypasses permission prompts |
| --disallowed-tools | disallowed tools flag | Claude Code CLI flag that blocks named tools, e.g. `Grep,Glob` (Jess Wang slide) |
| .case-tested | dot case tested | Case harness test-marker file the agent faked with `touch` (Nick Nisi) |
| .env | end file, our.env, uhv file | Secrets file; target of deny rules |
| .litertlm | lighter TLM file, Light or TLM file | Single-file LLM format for LiteRT-LM, bundles tokenizer; replaced .task for LLMs (Cormac Brick) |
| .txt | dot.text, dottxt | Structured-outputs company (dottxt.ai), CEO Rémi Louf (title, slide) |
| /best-of-n | best of 10, best event, passive end | Cursor command that runs one subagent per model in separate worktrees (David Gomes slides) |
| /ce-doc-review | C do review, dock review | Compound engineering plugin command (slide) |
| /dev/kvm | dev KVM | Linux hypervisor API that VMMs call (Abhishek Bhardwaj slide) |
| /doctor prompt-audit | doctor prompt audit | Claude Code command that audits CLAUDE.md and skills for a model |
| /goal | slash goal, {slash} goal, gold mode, SLGO (inferred), slash go (inferred) | Slash command for long persistent agent work (Jediah Katz; Codex /goal in Dominik Kundel talk) |
| /iterate | {slash} iterate | PR comment that re-runs a HumanLayer control loop (Kyle Mistele) |
| /lfg | SL LFG | Compound engineering plugin autonomous loop command (slide) |
| /statechart | state chart | pstack skill that draws state machines from the user's view (poteto slide) |
| /teamwork | command/teamwork | Antigravity slash command for agent teams (description) |
| A/A test | AA test | Running the same system twice to measure its own variance (OutRival ceiling test) |
| a16z | ACC, ACCNC | Andreessen Horowitz; Reducto investor (slide) |
| Aamir Shakir |  | Mixedbread CEO (title) |
| Aaron Linsky | Erin Lensky | Bridgewater head of product engineering; Vault and permissions talks (AI Engineer New York 2026) |
| AAuth | AI off, A off, Aether, AI ("where AI can exist") | Dick Hardt's agent authorization protocol (aauth.dev): missions, budgets, no API keys (Keycard panel) |
| Abhi Arya | Avi | Reducto product, MCP rebuild talk (video title) |
| Abhilash Asokan |  | ZS Associates director of AI engineering; pharma analytics agent talk (World's Fair 2026) |
| Abhishek Bhardwaj | | OpenAI RL and agent infrastructure; sandbox cloud talk; created Arrakis |
| abort | onboarding | Phrase: "how often I'm aborting it" (pressing ESC; Armin Ronacher slide "ESC aborts") |
| acceptance length | acceptance lens | Speculative decoding: tokens accepted per draft (Sitanshu Gupta, CoreWeave) |
| Ace | ACE | GitHub Next's Agent Collaboration Environment, a multiplayer agent prototype (Maggie Appleton, April 2026); not the ACE context-engineering paper |
| ACPX | | Workflow tool on ACP from the OpenClaw community (spelling inferred) |
| Adam Huda |  | Uber engineer; end-to-end software-factory demo (World's Fair 2026) |
| Adam Wolff | Adam Wolfe | Anthropic engineer on Claude Code's bash tool (spelling inferred) |
| Adamic-Adar | Dama Kedar | Neighborhood-overlap score weighting rare shared neighbors (Soal Labs entity resolution) |
| Addy Osmani | Adi, Addie | Anthropic, Member of Technical Staff (formerly Google) |
| adf.h | ADF.h H | AMD NPU programming header GEPA learned to avoid (slide) |
| Adit Abraham | De | Reducto co-founder and CEO (World's Fair 2026) |
| Aditya Khandelwal |  | Amazon AGI Lab; agents, codebases and teams talk (World's Fair 2026) |
| AdmitPerf | admin perf, admit puff, admitf | Harshul Jain and Parv Khatri's LLM admission-control library and benchmark harness (slide) |
| adversarial testing | a serial tasting | Rybka governance layer (slide) |
| Aeneas | Eneus | Rust-to-Lean functional translation tool (slide) |
| Aesop's fables | Asop's fables, ASOPs | Source of Steve Yegge's agent names (Lark, Swallow, Mouse, Hare) |
| Aetna | Etna | US health insurer; SonderMind partner (slide logo) |
| AfterQuery | after query | Data company; Terminal-Bench 2.0 post-training with Tinker and Harbor (Shaw slide) |
| AG-UI | AGUI | Agent-user interaction protocol for chat front ends; AgentCore CLI option next to HTTP and MCP (inferred; Mike Chambers) |
| agent | Asian, agency | |
| agent auth | agent off | Agent authentication and authorization (Kamil Potrec, Keycard talk title) |
| agent bankruptcy |  | Discarding yesterday's agent sessions and starting over (Matt Dailey, Ref) |
| Agent Baseline | agent baseline.org | agentbaseline.org, Keycard's secure software factory reference implementation (description) |
| Agent Bricks |  | Databricks agent platform: agents, orchestration, governance (Sandipan Bhaumik slide) |
| Agent Builder | agent builder | Elastic's agent platform in Kibana (skills, tools, workflows, MCP server) |
| Agent Chip | Agent Ship, agent chip | Monzo's in-house Slack coding agent (#agent-chip) |
| Agent Client Protocol | agent client protocol | ACP; generic protocol between agent UIs and harnesses, compared with the Codex App Server (Dominik Kundel) |
| Agent Teams |  | ZoomInfo's multi-agent orchestration layer in GTM Studio (Brian Kennedy, Code Summit 2026) |
| Agenta | an agenda | Open-source LLMOps platform (Mahmoud Mabrouk, description) |
| AgentCore | agent core, Asian core, bedrock agent core, agent core deploy | AWS agent runtime service (Amazon Bedrock AgentCore); AgentCore Memory (Al Harris Kiro demo); CLI `agentcore create`, `agentcore dev`, `agentcore deploy` (Mike Chambers) |
| agentic | Agentech, Asantic, aentic, Agente ("Agente AI"), Agilent ("Agilent flows", Latré), energetic ("energetic world", AAuth panel), identity ("identity workflows", Carpintero) | Adjective (McKinsey talk; slides say "agentic PDLC") |
| Agentic AI Foundation | AI agentic AI Foundation, Aentka Foundation, Agentyc Foundation, Agoric AI Foundation | Linux Foundation body (AAIF); goose, MCP, AGENTS.md (Luke Alvoeiro talk) |
| agentic coding | gentle coding, agent decoding, a genetic coding | Phrase (inferred; Thariq Shihipar) |
| agentic coding assistant | agent encoding assistant | Phrase (Clare Liguori on Kiro; inferred) |
| agentic engineering | energetic engineering | Phrase: AI Engineer World's Fair track name (Dominik Kundel talk, slide) |
| agentic PDLC | agent APDLC | Agentic product development life cycle (McKinsey slides; inferred) |
| Agentic Resource Discovery | aentic resource discovery, ard | ARD; standard for directories exposing agent resources (slide) |
| agentic retrieval | aentic dribble | Phrase: search inside an agent loop (inferred; Jo Kristian Bergum) |
| agentic review | gigantic reviews | Agent-run code review (Khandelwal slide "CI/CD + agentic reviews") |
| agentic search | genetic search, identic search | Agent searches with grep, SQL, scripts |
| agentified | aensified (inferred) | Uber's word for adapting tools (DevPods, SDLC loops) for agents |
| AGENTS.md | agents.md, agents MD, agent MD, HSMD, agent dot, agents M, agents.mmockdown, agency MD, agent's MD, agent.md, agent and D (inferred), agents.m MD, agents. MD | Repository instruction file for agents |
| AgentShip | agentship | Harshul Jain's open-source framework for shipping agent harnesses (slide) |
| Ahmad Osman | Ahmed Osman | Founder and CEO of Osmantic, r/LocalLLaMA moderator (Local AI Summit panel, July 2026; What Runs Where workshop, Nov 2026) |
| AI Engineer Europe | a engineer in Europe | AI Engineer conference in London (Philipp Schmid talk) |
| AI Engineer New York | AIEE | AI Engineer conference in New York (Cameron Wolfe talk, October 2026) |
| AI Engineer World's Fair | Air Engineer World's Fair, AI engineers welfare, AI engineer welfare, AI engineer warfare, AI Engineer World Fair | Conference in San Francisco (AI Engineer channel) |
| AI FinOps | AI finops | Managing agent and token cost (McKinsey talk) |
| AI slop | AI's lock | Phrase: AI-generated-looking content (Uber food-photo talk) |
| AI slop tell | AI slop tail | Telltale pattern of generated output (Paul Bakaus, inferred) |
| AI SRE |  | incident.io's automated production-investigation product (Lawrence Jones) |
| AI Studio | EI studio | Google AI Studio, ai.studio (Philipp Schmid slide) |
| AI Village | agent village | AI Digest's village of agents pursuing open-ended goals with computer use (Joel Becker, METR session; frame) |
| AI-native forge | ANA to forge | Dex Horthy's forge that holds specs, plans, designs, sessions and patches (slide) |
| AI-pilled | AI pled | Sarah Sachs talk title: "how not to go from AI-pilled to AI-poor" (slide) |
| AIA | Ayla | Bridgewater's artificial investment associate; AIA Labs (slides) |
| AICore | AI core, AI Core | Android system service that provides Gemini Nano to apps (Cormac Brick slide) |
| Aiden Bai | Aiden by | Author of React Doctor (inferred; Kyle Mistele talk) |
| Aiden Sochowski |  | Runlayer founding engineer (AI Engineer New York 2026) |
| AIME | Amy, AM | American Invitational Mathematics Examination benchmark (slide "AIME 2025") |
| Air Canada | Arcada | Nathanael Weill's employer; supplier-contract review agent (AI Engineer New York 2026) |
| Airbyte | Airbet, Airbite, air bite | Open-source data movement company; agent Context Store, MCP server and CLI (title) |
| Ajay Prakash | AJ | Senior Staff Engineer at LinkedIn, CAPT playbooks talk (slide) |
| Akele Reed | Aka Breed, Alea, AA, Ale | SonderMind principal AI engineer; mental-health coach evals talk (World's Fair 2026) |
| Akshay Sharma | Akshat | Lyft senior ML engineer, customer care agent architecture (description) |
| Alamos |  | Steve Yegge's factory rewrite after Wheelhouse (Nov 2026) |
| Alejandro Vidal |  | Mindmakers founder; psychometrics for LLM evals (World's Fair 2026) |
| Aleksa Gordić | Alexa Gordic | Wrote a vLLM walkthrough blog (Frye slide) |
| Alex Cheema | Alex Gmail | Co-founder and CEO of EXO Labs |
| Alex Hancock | Alex Hancock | Block engineer on goose, MCP Rust SDK maintainer, ACP talk |
| Alex Lebedev | | PostHog AI research and self-driving; Code Summit 2026 workshop |
| Alex Shaw |  | Laude Institute; creator of Harbor; "Everything Is a Rollout" (World's Fair 2026) |
| Alien Facehugger pattern | alien face hugger pattern | Steve Yegge: a bespoke factory grown deep into its product |
| Allen Institute | Alan Institute | Ai2 (Nouha Dziri) |
| Allie Howe | Ali How | Keycard technical staff; moderated the intent-based auth panel (description) |
| allowed_hosts | allowed hosting, allow us hosts | Credential and environment host allowlist field in Claude Managed Agents (CJ Avilla and Harrison Stall workshop, slide) |
| Alpic | Alpic | MCP hosting company; Skybridge framework (title) |
| Alvin Pane |  | OutRival head of agent intelligence (AI Engineer New York, Oct 2026) |
| Alyx | Alex | Arize's in-product AI agent (SallyAnn DeLucia workshop, slide) |
| Aman Gupta | Ammon, Amen | Nubank principal ML engineer; SimulationMaxxing talk (World's Fair 2026) |
| Amazon AGI Lab |  | Amazon's AGI lab (Aditya Khandelwal) |
| Amazon Neptune |  | AWS graph database; a Graphiti backend (Chalef slide) |
| AMD Ryzen AI Max+ 395 | AMD Ryzen Max Plus 395 | Laptop/workstation CPU in Liquid AI's llama.cpp benchmark (slide) |
| Ameya Ketkar | Amir | Uber senior software engineer; uReview talk (World's Fair 2026) |
| Amp | amp flat (inferred), amp (lowercase) | Coding agent and company spun out of Sourcegraph in 2026; CEO Quinn Slack |
| Ampere | Ampio | NVIDIA GPU generation before Hopper (Baseten slide) |
| Andon Labs |  | Runs AI agents in real businesses; Vending-Bench (slide) |
| Andreas Kollegger |  | Neo4j; co-curated the World's Fair 2026 Graphs track with Stephen Chin |
| Andrej Karpathy | Andre Karpathy, Andre (Steinberger Q&A), Audrey, Carpathia, Adnan Qureshi (Sonar talk) | AI researcher; LLM Wiki, vibe coding (Laurie Voss talk) |
| Andrew Ng | Andrew Young, Andrew Ing, Android (inferred) | AI educator (DeepLearning.AI); agent memory course with Ignacio Martinez; Generative AI with LLMs course with Mike Chambers |
| Andrew Wilson | Andrei | Anthropic Applied AI solution architect (London); co-presenter of the May 2026 long-running agents workshop; "Andrei" heard once (inferred) |
| Andrey Rybka |  | Bloomberg head of architecture and emerging technologies, Office of the CTO (AI Engineer New York 2026) |
| Andy Matuschak | | Researcher; Quantum Country with Michael Nielsen; "books don't work" (Geoffrey Litt talk) |
| Angelos Perivolaropoulos |  | ElevenLabs speech-to-text lead; llm-from-scratch workshop (AI Engineer Europe 2026) |
| Ankit Jain |  | Aviator founder (Code Summit 2026) |
| Anna Wintour | Anna Winter | Vogue editor; Sarah Sachs's joke about negotiating Notion's AI contracts (description) |
| Annabell Schäfer | Annabelle | Langfuse AI solutions engineer; evals for high-stakes agents workshop (AI Engineer New York 2026) |
| Annapurna Labs | Anapuna labs | AWS chip design unit (Trainium, Inferentia); Sitanshu Gupta's prior employer (slide) |
| Anterior | interior | Healthcare AI company where Chris Lovejoy worked (inferred) |
| Anthropic | enthropic, Anthropica, anthopic, Anthropics, Entropic, Enthropics, entropy, Intropic | AI lab; Claude |
| Antigravity | anti-gravity, Anti-gravity | Coding agent named with Cursor, Claude Code and Codex (Philipp Schmid slide) |
| Antikythera mechanism | a ticket through mechanisms | Sean Cai's name for systems that turn messy business context into evals and training signal (slide) |
| antimemetics | anti-imetics | "Head of antimemetics" agent, after the novel There Is No Antimemetics Division (Steve Yegge) |
| Antithesis | | Deterministic simulation testing company |
| Antje Barth | Antia | AWS, later Amazon AGI; DeepLearning.AI "Generative AI with LLMs" co-instructor (inferred; Mike Chambers) |
| Aparna Dhinakaran | Aparna | Arize AI co-founder and chief product officer; agent-as-a-judge keynote (World's Fair 2026) |
| Aperture | aperture | Tailscale's LLM gateway on the tailnet (Guercio talk) |
| app book | upbook | Ignacio Martinez's interactive workshop app for the Total Recall agent harness (chapter title) |
| app.arize.com | app.arise.com | Arize AX web app URL |
| Apple FastVLM | Apple's fast VLM, fast VLM | 500M-parameter vision language model, run on a Qualcomm NPU via LiteRT (slide "AppleFastVLM on NPU") |
| Apps SDK | apps SDK, app SDK | OpenAI's SDK for ChatGPT apps, compatible with MCP Apps (slide) |
| Appshots | app shots, appshots | Codex feature: screenshot plus the app's accessibility tree (Jason Liu workshop) |
| Ara Khan |  | Cline engineer; "Evals Are Broken, Use Them Anyway" (AI Engineer Europe 2026) |
| ARC-AGI | RKGI | Abstraction and reasoning benchmark (GEPA slide) |
| Arcee AI | RCAI, RC, RC's | US open-model lab (Trinity); CTO Lucas Atkins |
| Arena AI | LM the LM arena, arena for the AI | LMArena leaderboard as named on Google's Gemma 4 slides (Cassidy Hardin) |
| ArguAna | ArgueAna | BEIR retrieval benchmark dataset (Arceo, vLLM Agentic API file search) |
| ARIA | Arya, AR | CoreWeave ARIA, W&B's AI Research & Iteration Agent |
| Arize AI | Rise AI, Arise AI, a rise, our eyes, AriseAI, Aris, Arise, Rise, ARIS's | Laurie Voss's, SallyAnn DeLucia's and Dat Ngo's company |
| Arize AX | AX, Aris X, Arise AX, Arise EX AX, Rise AX, a Rise AX, Arise X | Arize's platform (slide "Log into Arize AX") |
| Arize Phoenix | Arise Phoenix, Phoenix | Arize's open-source observability project; `phoenix.evals` library (Laurie Voss workshop) |
| Arize skills | Arise skills | Arize-ai/arize-skills, coding-agent skills for tracing, evals and datasets |
| Armin Ronacher | Armand | Earendil CTO, Pi coding agent; @mitsuhiko; creator of Flask |
| Artificial Analysis | artificial intelligence leaderboard (inferred), AA benchmarks (inferred), artificial analysis | Model leaderboard (Thomas Wolf, World's Fair 2026) |
| arXiv | archive, Arvix | Preprint server; FlashNorm is arXiv:2407.09577 |
| Asaf Gardin | aaf, SF | AI21 Labs inference engineer; vLLM Jamba debugging talk |
| Asana | a sauna, asauna, ASA, ASAN | Task tracker; Asana MCP server in the Kiro demo |
| Ash Prabaker | Ashish, Ash | Anthropic Applied AI engineer; generator-evaluator harness |
| Ashok Chandrasekar | Ashok Chandra Seeker | Google staff software engineer; Inference Perf, llm-d benchmarking SIG lead (title) |
| ASIC | asex, AS6, ASICH | Application-specific chip (slide: ASICs) |
| AskUserQuestion | ask user questions, ask user question tool, ask you a question tool | Claude Code's question-picker tool |
| Asma Beevi | build ("I'm build NVIDIA model optimizer") | NVIDIA Model Optimizer engineer; NVFP4 (Compression at the Edge panel, Aug 2026) |
| ASSERT | Assert, a search evaluation | Microsoft Research tool generating eval scenarios and rubrics from a behaviour spec (github.com/responsibleai/ASSERT) |
| ast-grep | AST grep | Structural code search and lint tool; loop sensor (Kyle Mistele) |
| ATIF | | Agent Trajectory Interchange Format, Harbor's JSON trajectory spec (Xander Song, Arize; slide "ATIF → OpenTelemetry") |
| Attio | atio | CRM; ora journey demo site (frame) |
| AudioContext | audio context | Web Audio API class; Matt Pocock's cannot-fail test example |
| Aura Agent |  | Neo4j Aura console agent builder with vector and text-to-Cypher tools (slide) |
| auth bypass | off bypass | Security bug class; GPT models produce more of them than Claude (Daksh Gupta, Greptile) |
| auth service | off service | Phrase: "update-auth-service" demo session (Ben Holmes, Warp) |
| auto mode | automo, automo classifier | Claude Code permission mode with a safety classifier (Lydia Hallie) |
| auto-label | autolel | Phrase: "auto-label pipeline" (Roboflow distillation flow) |
| AutoAgent | auto agent | Kevin Gu's open-source self-optimizing agent library driven by a Harbor eval (slide) |
| AutoGPT | autog | Early autonomous agent loop (2023) |
| AutoLab |  | Ben Burtenshaw's multi-agent autoresearch lab (Hugging Face, 2026) |
| autoregressive | auto aggressive | Decode generates one token at a time (Alex Cheema workshop) |
| autoresearch | auto research | Karpathy's agent research loop; W&B ARIA does it on itself |
| autovacuum | auto vacuum | Postgres background maintenance (Kyle Mistele control-loop example) |
| Autowiki | auto | Factory's auto-generated, always-fresh docs from a codebase |
| Aviator |  | Merge queue and code review company |
| axial coding | aial coding, AIAL coding | Grouping open codes into failure categories (Laurie Voss workshop slide) |
| Axios | XIS | JavaScript HTTP library hit by a supply-chain attack (Steinberger, April 2026) |
| Azure Blob Storage | Azure BOP stories | Microsoft object storage; with S3 and GCS on turbopuffer slides (Eskildsen) |
| B200 | V 200 | NVIDIA Blackwell GPU; Revolut serves GLM 5.3 on 56 B200s (David Abitbol slide) |
| B300 | beta 100 (inferred) | NVIDIA Blackwell Ultra GPU; 8xB300 Runpod pod serves Kimi K3 |
| BabyAGI | baby agi | Early autonomous agent loop (2023) |
| backfill | backfield, back fill | Scheduled workflow that adds tests for existing code (Duolingo) |
| backprop | back drops | Phrase: "the training loop backprops and changes the weights" (Abhishek Bhardwaj) |
| Backstage | backstage | Internal developer portal for service catalogs (Imad Touil) |
| BAML | ML, Bemo | Boundary's programming language (slides) |
| BankerToolBench | Banker toolbench | Handshake's investment-banking agent benchmark on Harbor (slide) |
| Baseten | Base 10's, base 10, Base Ten, BE 10 | Inference provider (Local AI Summit panel; Philip Kiely) |
| bash | hash | "bash tools" |
| Basis |  | Accounting-agent company, New York; co-founder Mitchell Troyanovsky (talk title, slide) |
| batching | patching | Phrase: running many requests together; "which kind of hardware do you need" for batching (context) |
| BaxBench | Backsbench, backsbench.com | Benchmark of vulnerable code written by models (ETH Zurich, UC Berkeley; Jack Cable, inferred) |
| Bazel | basil (inferred) | Build system; Uber moved to monorepos and Bazel |
| BBQ |  | Elastic Better Binary Quantization for HNSW vectors |
| Beads | BEADS | Steve Yegge's issue/Kanban tool (inferred) |
| Bedrock Mantle | Bedrock mantel | Amazon Bedrock's new inference data plane, built with Kiro |
| BeepBeep | beep beep | 2007 acoustic ranging paper for low-cost devices (Simon Willison, Nov 2026; inferred) |
| BehaviorTrace | behavior trace | W&B trace-clustering tool in the WBAF flywheel |
| below bar | low ball | Router rubric verdict "Technical: Below bar" (Uber slide) |
| Ben Burtenshaw |  | Hugging Face; coding agents for kernels, fine-tuning and research (AI Engineer Europe 2026) |
| Ben Kunkle | Ben Kunkel, Ben Conungle | Zed edit predictions lead; Zeta2 talk (title) |
| BenchPod | bench pod, benchpod | Runpod's vLLM benchmarking template (Chris Vela, Oct 2026) |
| Bending Spoons |  | Italian software company; Cristina Poncela Cubeiro's previous employer |
| Benjamin Clavié | Ben Clavier | Mixedbread MTS, Tokyo; knowledge-agents talk, World's Fair 2026 (title) |
| Benjamin Cowen | Ben Cohan | Modal forward-deployed ML engineer (AI Engineer Europe 2026) |
| Benjamin Verbeek | Benjamin van Beek | Lovable member of technical staff; self-improvement talk (AI Engineer Europe 2026) |
| Bennet Fenner | Bennett | Zed engineer; live-coded ACP agent talk (title) |
| best-of-k | best-at-k (inferred) | Run several agents across models per prompt and keep the best (Warp eval sidecar, Suraj Gupta) |
| Better Auth | better off | TypeScript auth library; SSO and API-key plugins used as real-code migration benchmarks (Justin Poehnelt) |
| Beyang Liu | Beyond (inferred) | Sourcegraph and Amp co-founder; not on a slide (Quinn Slack talk) |
| BF16 | Bflow 16, Bflat 16 | bfloat16 weight format; the unquantized baseline for KL divergence checks |
| BFCLv4 | BFCL | Berkeley Function Calling Leaderboard v4, tool-use benchmark (Liquid AI slide) |
| BigQuery |  | Google data warehouse; Blumenfeld's lakehouse demo |
| Bilge Yücel | Viguen | deepset senior developer relations engineer (AI Engineer Europe 2026) |
| bin-pack | binack | Phrase: packing projects into shared partitions (Legora's Postgres setup; inferred) |
| Birgitta Böckeler | Pitta | Thoughtworks; martinfowler.com harness engineering article (Mike Chambers slide) |
| bitemporal | by temporal | Time series keeping both valid time and record time; Bridgewater's macro database (inferred) |
| bitsandbytes | bits and bites, bits and bittes | Tim Dettmers' quantization library behind QLoRA (Hugging Face ecosystem) |
| Bitter Lesson of Agent Engineering | bitter lessons of ancient engineering | Philipp Schmid slide title |
| bitter lesson pilled | bitter lesson pill | Phrase: fully bought into the bitter lesson (Lance Martin on memory schemas) |
| Blackstone |  | Alternative asset manager; Factory customer (Nikhil Harithas) |
| Blackwell | black wall | NVIDIA GPU generation (B200); FP4 recommended on it (David Abitbol) |
| BLEU | Blue | Text-overlap metric (Arize "Types of evals" slide: ROUGE / BLEU) |
| Blobby | Bloopy | Omni Analytics' AI agent (inferred; Stephanie Jarmak, October 2026) |
| Bluesky | Blue Sky | Social network; Laurie Voss is seldo.com there |
| BM25 | BM35, PM25 | Okapi "Best Match 25" lexical scoring function; k1 and b parameters |
| Bombadil | | Antithesis UI property-based testing library |
| Borg | bog | Google's cluster scheduler, predecessor of Kubernetes |
| Boris Cherny | Boris Cherney, Boris Turney | Claude Code (Anthropic); @bcherny; five role archetypes tweet (Addy Osmani slide); "I write loops" quote (Kyle Mistele slide) |
| BPE | byte push, BP tokenizer | Byte pair encoding tokenizer (Perivolaropoulos workshop) |
| Braintrust | BrainTrust, Brain Trust, gray trust | AI evals and observability company (braintrust.dev); Jess Wang, Hossein Niazmandi |
| Bret Taylor | Brett Taylor | Rewrote Google Maps in a weekend (poteto's "coding machine" example) |
| Brev | brev | NVIDIA product for getting a GPU (Nader Khalil) |
| Brian Kennedy |  | ZoomInfo principal engineer; "Your LLM Judge Is Hallucinating Too" (slide) |
| Brian Lewis |  | Millennium Management AI product lead (World's Fair 2026) |
| bring your own bucket | spring your own bucket, bring on bucket | Customer-owned storage deployment mode (Mixedbread slide) |
| BrowseComp-Plus | browsecom plus, browse comp plus, browser comp plus, browse plus, Bruscom plus | Deep-research retrieval benchmark, 830 questions over 100,195 web pages (arXiv:2508.06600; Bergum slides) |
| Browserbase | browser base | Cloud browsers for agents; Stagehand (Miguel González Fernández, World's Fair 2026) |
| bugpocalypse | bug apocalypse | "AI bugpocalypse": surge of AI-found vulnerabilities (Jack Cable talk title) |
| build to delete | build totally delete | Phrase: "Build to delete your code before the model does" (Philipp Schmid slide) |
| Bumble | Bumble | Dating app, 20M+ monthly active users; AI photo feedback (title) |
| bun check | Bun Check | TypeScript type checker built into Bun (Jarred Sumner) |
| Burbn | Bourbon | Instagram's predecessor app (inferred) |
| BYOK |  | Bring your own key (model API keys) |
| byte-pair encoding | bite parent coding | Tokenization of semantic-ID tokens (Saboo talk) |
| ByteDance | Biteance, Bite Dance | OpenClaw contributor company (slide) |
| Byung-Gon Chun | gone (as "Gon") | FriendliAI founder and CEO (title slide) |
| cache rate | cash rate, cash costs | Prompt-cache hit rate and cached-input price (Will Brown) |
| cache-aware routing | cash aware routing | Routing requests to the pod holding their prefix (FriendliAI slide); same idea as KV-aware routing |
| cache-heavy | cash heavy | Phrase: agentic workloads are input- and cache-heavy (Eugene Cheah) |
| cacheability | cashability | Context-construction goal: prompts that hit the prompt cache (Dominik Kundel slide) |
| cached compute | cash compute | turbopuffer's frame: an embedding index as compute cached once and amortized across sessions (Kuba Rogut slide) |
| calibration dataset | collaboration data set | Representative data used to measure layer sensitivity before quantizing (context) |
| CAPT | contextual agent playbooks and tools | LinkedIn's internal MCP system of tools and playbooks (slide) |
| cargo stow |  | Boundary dependency-graph checker (slide) |
| Carter Abdallah | | NVIDIA; moderator of the Local AI Summit open-models panel |
| Case | case | Nick Nisi's coding-agent harness at WorkOS (state machine on Pi) |
| CaseReportBench | case report bench | Data-extraction benchmark (Liquid AI slide) |
| Cassidy Hardin | | Google DeepMind researcher; Gemma 4 deep dive |
| Cat Wu | Kat Woo | Anthropic, Claude Code (inferred; Thariq Shihipar talk) |
| catch-me-up | catch me up | Personal Claude Code comprehension skill (Priscila Andre de Oliveira) |
| Cedar |  | AWS open-source authorization policy language |
| Cedric Clyburn |  | Red Hat senior developer advocate; Docling talk (2026) |
| centering a div | centering a diff | CSS meme; Bakaus's example of using Opus for too-low-level work (inferred) |
| centroid | centroidids | Cluster centre in a vector index tree; "root centroid" (turbopuffer slide) |
| Cerebras | Cabris | Wafer-scale inference chips (inferred, Frye) |
| Chainguard | chain guard | Vendor of pre-vetted, updated container images (Steve Yegge security talk) |
| Challenger disaster | challenger disaster | Willison's term for a front-page prompt-injection incident (slide, Nov 2026) |
| Charles Dickens | Charles | Snorkel AI research scientist; rLLM-FinQA-4B talk (title slide) |
| Charlie Guo | | OpenAI developer experience; Cooking with Codex workshop (June 2026) |
| Charlie Holtz | | Conductor co-founder and CEO; Orchestras, Not Factories talk (June 2026); not Charlie Guo |
| ChatGPT | CH GPT, chatbt, Chad GBT, chat GPD, chat GBT, chatbt a, chat GBD, Chat DBT | Phrase: "ChatGPT launch" (heard "CH GPT lounge") |
| ChatGPT Dots | trag (inferred) | Agent interface on a Harvey Spectre slide |
| Chetas Joshi | Jas | Robinhood data platform engineer; hybrid PR reviewer talk (Code Summit 2026) |
| Chief of Staff thread | cha staff thread, Shiva staff thread | Jason Liu's pinned Codex thread that reads all connectors on a schedule |
| Chris Alexiuk | Chris Alexa, Chris Alex | NVIDIA product research engineer on Nemotron (llm_wizard) |
| Chris Lovejoy | Chris Lovejoy | Doctor turned AI engineer; Oracle-Evaluator-Architect (title) |
| Chris Vela | Chris Bella | Runpod forward-deployed engineer (AI Engineer New York, Oct 2026) |
| Chrome DevTools MCP | Chrome DevTools for agents | Google's DevTools MCP server and CLI for coding agents (Michael Hablich) |
| Chronicle | | Codex research preview: memories from recent screen context (Pro) |
| Chronos | Kronos, Kronos on | Admission-control paper with a TTFT deadline bound (Audible/SAP talk slide) |
| chunkless RAG | chunklist RAG | Agent reads a document outline instead of a vector index (Docling slide) |
| CIDEr | cider | Image-captioning metric; BLIP hallucination example (Universal Verifier talk) |
| CIM | SIM, SIMS | Confidential information memorandum, private-equity deal document (context; Soal Labs) |
| CIMD | CIMD | Client ID Metadata Documents; MCP client registration superseding DCR |
| Circleback | CircleBack | Meeting-notes tool used by Reducto's sales team (context) |
| CISPO |  | RL objective named as an improvement over GRPO (Fiorucci talk) |
| CJ Avilla | CD (inferred) | Anthropic, Member of Technical Staff; Flows workshop (October 2026) |
| CL-Bench | CL Bench | Continual Learning Bench (Lance Martin) |
| clanker | clinker | Slang for a coding agent (Francisco Javier Arceo) |
| Clare Liguori | Claire La Gory | AWS senior principal engineer, works on Kiro |
| Clarifai | clarify | AI platform; published a vLLM vs SGLang vs TensorRT-LLM benchmark on gpt-oss-120B (slide) |
| Claude | Clods, cloud (inferred, spend on Claude), Cloud (Alex Cheema, API providers), cloud (Soria Parra) | Anthropic's model family; phrase "one man, two dozen Claudes" (Maggie Appleton) |
| Claude Agent SDK | Cloud Agent SDK, cloud agent SDK, claw agent SDK, claud agent SDK, cloud SDK, cloud agent SDK (Sampath) | Formerly Claude Code SDK |
| Claude API | cloud API | Anthropic's API (Tejas Kumar workshop) |
| Claude API skill | Cloud API scale, Cloud API skill | Claude Code skill with sub-commands such as `managed-agents-onboard` and `hill-climb` (Anthropic Flows workshop) |
| Claude beige | claw beige, cloud beige | Bakaus's name for the 2026 AI design look (beige, italic serif) |
| Claude Code | Cloud Code, cloud code, cloud codes, Clojure Code, CloakCode, clawed code, cloud cloud run (a Claude run), code code, cool code, tool code, gold code, Cloud Codes, cloth code, plot code, claw code, chord code, Claude Coder, Quad Code (Jerry Liu talk), Cloudflare Codes (as "Claude Code's tests", Jarred Sumner), codeexcloud code, clock (with Cursor, Joey Wang), closed code, core code, called code, Cloud Cove, thought code, Copilot Code (Jack Cable), hard code, Cloud Code (Ajay Prakash), Cloud Code (Matt Carey), cloud core (Karan Sampath), cloud code sessions (Abhi Arya), Quad Coach (Joel Becker session), cloth code, cloud code codex (Claude Code, Codex) |  |
| Claude Code projects | CloakCode projects | Claude Code orchestrator feature, beta in November 2026 (name inferred) |
| Claude Console | Cloud Console | Anthropic's API console (slide) |
| Claude Cowork | co-work, Claude Code Work, Cloud Co-work, Quad Code Work (Jerry Liu talk), Cloud Coolwork, cloud core work | Anthropic's desktop agent product |
| Claude Design | Cloud Design | Anthropic Labs design product, second release June 2026 |
| Claude Desktop | cloud desktop, clog desktop, Cloud Desktop | Anthropic desktop app as an MCP client (Lowin) |
| Claude for Chrome | code for Chrome, Claude for Chrome MTP | Anthropic browser-use extension and MCP (also called Claude in Chrome) |
| Claude for Life Sciences | Claude bio / life sciences | Anthropic life-sciences offering (inferred; Sean Cai, July 2026) |
| Claude Haiku 4.5 | Haiku F 4.5, Claude 4.5, Hi crew | Anthropic small model, `claude-haiku-4-5-20251001`; Laurie Voss's demo agent |
| Claude Haiku 5.5 | Haiku 55, Anthropic Haiku 5.5, high Q5.5, Hiku | Anthropic model, `claude-haiku-5-5` (Tejas Kumar workshop) |
| Claude Managed Agents | Cloud managed agents, Claude manager agent, Cloud Manager agents, manage agents, cloud management agent, cloud managed agents (Sampath) | Anthropic's hosted agent API, "harness as a service" (Tejas Kumar) |
| Claude Max | Cloud Max | Anthropic $200 subscription plan; Steve Yegge runs 22 accounts |
| Claude Plays Pokémon | Cloud Play's Pokémon | Anthropic's Pokémon-playing agent stream |
| Claude Tag | Cloud Tag, cla tag, tag, tags, claw tag | Anthropic's proactive, multiplayer agent (Thariq Shihipar, July 2026); org-level harness (Lance Martin) |
| CLAUDE.md | CloudMD, cloud.md, Claude MD, Cloud MD, cloud dot MD, custom Cloud identity, the Claude that I made, Claude.ai MD, cloud MDs | Claude Code instruction file |
| ClaudeDevs | Cloud Devs | Anthropic developer account on X (@ClaudeDevs, slide) |
| ClaudeSDKClient | Cloud SDK client | Claude Agent SDK Python client that keeps context across `query()` turns (Voss notebook) |
| Claw Patrol | claw patrol | Deno's MIT-licensed agent egress proxy with HCL rules (Ryan Dahl) |
| Clawd | (on slides; spoken as Crab D) | Name of Stephen Chin's crab mascot on his CrabRAG slide text, also written Crabd |
| Clawfather | claw father | Peter Steinberger's nickname as OpenClaw creator (name card) |
| ClickHouse |  | Column-store database; Langfuse's data plane, slides read "Langfuse by ClickHouse" |
| Cline | Client, Cointreau | Open-source coding agent company (title) |
| Clojure spec | closures spec | Clojure library cited with property-based testing (Al Harris) |
| CLOUD Act | cloud act | US law letting authorities compel US-headquartered vendors to hand over data stored abroad |
| Cloudflare | Cloudflow, Cloudfl | Network and edge platform; code mode, isolates; CEO Matthew Prince's bot-traffic post |
| ClusterMAX | ClusterMax | SemiAnalysis rating of managed GPU cluster operators (v3.0, Oct 2026) |
| CMEK | cmech | Customer-managed encryption keys; revocable per-customer keys (Legora, inferred) |
| COBOL | cobalt | Mainframe language; Morgan Stanley's DevGen.AI reads legacy COBOL (Justin Reock, DX) |
| Code - OSS | code OSS | Open-source VS Code base that Kiro, Cursor and Windsurf fork |
| Code Context Engine | CCE | Open-source local code index for coding agents, elara-labs/code-context-engine (description) |
| code evals | Kodi valves, Kodi valve, Kodval, Kodi valal, Kodi val, Kod valves, Cody bells | Deterministic evaluators (Arize slide "Code evals") |
| code-modernization plugin | code monetization plugin, code mod plugin | Anthropic's open-source Claude Code plugin (uplift, transform, reimagine) |
| codebuff | Code Buff | Early CLI coding agent (Dex Horthy talk) |
| CODEOWNERS | code owners | GitHub file mapping paths to reviewers; Cursor's agentic code owners |
| Coder | Coda, Coded, Curder | Company selling self-hosted remote development environments (Michael Patterson talk) |
| CodeRabbit | code rabbit | Third-party AI code review service |
| Codex | codeex, code ("code sessions"), Code X, code acts (inferred), codecs, Codus, codec cli, CEX, codex mixing (inferred), Code Accesses (inferred), Kodak, CodeX code code, code X's, Cortex (inferred, Savkin), codec sessions, Kodak | OpenAI's coding agent |
| codex exec | Codex Exec, Codex exact | Codex CLI non-interactive mode for scripts and CI (Dominik Kundel) |
| CODING_STANDARDS.md | coding standards.md, a file called coding standards | Matt Pocock's file for reviewer-only standards (inferred) |
| Cognee | Cogney, Cogny | Memory startup; graph memory on a Neo4j backend in Stephen Chin's CrabRAG demo (screen) |
| Cohen's kappa | coins cappa, coins scalpa, coins scappa, Coen Kappa | Agreement statistic; Universal Verifier κ 0.58 vs humans 0.53-0.57 |
| Colab | collab | Google Colab notebooks |
| ColBERT | colmer | Late-interaction multi-vector index, listed with vector and text indexes (Eskildsen; inferred) |
| cold prefill | cord prefill | Phrase (inferred): "turning a cold prefill into a cache hit" (FriendliAI) |
| cold start | code start | Phrase: "2x faster cold starts" (OJ slide, Fabian Hedin) |
| ColGrep | coal grap | LightOn's multi-vector semantic grep CLI (inferred; Monigatti) |
| Collibra | Calibbra | Data governance company; acquired Deasy Labs in 2025 (description) |
| Commit0 | commit zero | Library-from-skeleton coding benchmark; Commit0-Lite (Nouha Dziri slide) |
| commitlint | commit lint | Commit-message linter |
| compact_20260112 | Compact 2026 one | Anthropic server-side compaction edit type; beta `compact-2026-01-12` |
| competency gap | consistency gap (inferred) | Troyanovsky's first gap of coding-style agents: complexity pushed onto the user (slide) |
| Composer 2 | composer two | Cursor's coding model (inferred from Composer on Cursor's semsearch chart; Kuba Rogut) |
| Compound Engineering |  | Kieran Klaassen (Every) method and plugin |
| CONCUR | concour, Conqueror, Conc | Admission-control paper: dual gate on KV use and cache hits per agent session (slide) |
| conductance | conduance | Community-quality metric: links inside vs outside a cluster (inferred; Blumenfeld) |
| Conductor | conductor | Desktop app for running many coding agents at once (conductor.build) |
| config-based workflow | conflict-based workflow | Phrase: Lyft's planned eval harness (slide "Config driven") |
| conformer | | Convolution-augmented transformer; Gemma 4 E2B/E4B 305M audio encoder |
| constrained decoding | constraint decoding | Restricting generation to a schema or tool list; LiteRT-LM applies it only to tool calls (Cormac Brick) |
| context | contacts (in "managing contacts") | Phrase: context management (Lyft flywheel slide) |
| context anxiety | context sense anxiety | Model hurries to finish near the end of its context window |
| context bloat | context blo | Tool schemas filling the context window (Factory slide) |
| Context Store | contact store | Airbyte's search-optimized index of a customer's SaaS data for agents (description) |
| context.mjs | context. MJS, context M.JS JS | Impeccable script that runs on every call and prints next steps |
| Context7 | level 7 (in "Tessle level 7"), context seven | Documentation MCP server (inferred, Al Harris) |
| ContextBench | context bench | Public benchmark of files, lines and symbols a coding agent should read (description) |
| Continual Learning Bench |  | Open-source benchmark of agent memory writing; "Continual Learning Bench 1.0" (Lance Martin slide) |
| continuous batching | continuous patching | In-flight batching of requests in an inference engine |
| Convex | convex | Real-time backend; Codex plugin used in Cooking with Codex |
| Copilot | co-pilot | GitHub Copilot, named as an AI autocomplete tool |
| Cora | Kora, core | Every's AI email client (Kieran Klaassen) |
| Corby Rosset |  | Microsoft Research; Universal Verifier for computer-use agents |
| CORE-Bench | Corebench | Benchmark of reproducing scientific papers; Opus 4.5 42% → 95% after grading fixes |
| coreferee | core referee | spaCy coreference plugin (Soal Labs) |
| CoreWeave | corewave, core, Kov, Corv | GPU cloud; brands W&B's ARIA |
| Cormac Brick | Cormbrick | Principal Engineer, Google AI Edge; tiny LLMs and LiteRT-LM talks |
| Cornelia Davis | Cornelia Davis | Temporal principal technologist, author of Cloud Native Patterns; MCP tasks talk |
| Corridor | Quarter | Jack Cable's security platform for AI coding |
| Cortana |  | Uber's internal AI assistant (Slack, CLI, web); not Microsoft's |
| Cowork | co-work | Claude Cowork, Anthropic's knowledge-work agent with a VM |
| Crabd | Crab D, Krabdi, crab D | Stephen Chin's personal-assistant crab mascot (slide "This is Crabd.") |
| CrabRAG | Grab Rack | Stephen Chin's (Neo4j) graph-memory talk and its "CrabRAG Cockpit" A/B demo (slide, screen) |
| Crabtrap | Crabt Trap | Brex's HTTP proxy with an LLM judge (Ryan Dahl talk; spelling inferred) |
| craft culture | card culture (inferred) | Phrase: benchmark development as "the [craft] culture" each team must build (Rustem Feyzkhanov) |
| CrewAI | crewa | Agent framework, named next to LangChain (Sandipan Bhaumik) |
| Cristina Poncela Cubeiro | Christina | Earendil software engineer, formerly Bending Spoons; "The Friction Is Your Judgment" with Armin Ronacher |
| CriticGPT | critic GPT | OpenAI model (2024) trained to catch bugs in model-written code |
| Cross-App Access | cross-app access, crop cross-app access, XA | MCP enterprise feature with identity providers (Google, Okta): one login reaches MCP servers (Soria Parra slide) |
| cross-encoder | across encoder, crossing coder | Reranker that reads query and document together (Ignacio Martinez slide) |
| crosvm | CrosVM, Cross VM | Rust VMM from Google ChromeOS; Firecracker forked it (Abhishek Bhardwaj slide) |
| CrowdStrike | crowd strike | Endpoint-detection vendor; flagged an agent's credential harvest (Docker Sandboxes talk) |
| cruft | craft | Phrase: "QEMU has a lot of cruft" (context) |
| Crusoe | Cruso | GPU cloud; cited on tokenizer bottlenecks (inferred, Frye) |
| CSAT | C set | Customer satisfaction score; bank chatbot 4.4/5 (Sandipan Bhaumik slide) |
| CUAVerifierBench | cool verify bench, kua verifier bench, KUA verifier bench | Human labels for computer-use verifiers (github.com/microsoft/fara) |
| Cucumber |  | BDD tool running Gherkin scenarios |
| CUDA | Coda | NVIDIA's GPU programming platform (context) |
| CUDA graph | CUDA capture | Captured DAG of a forward pass's kernels, launched at once to cut host overhead (Frye slide) |
| Cursor | Curser, Chris (in "Claude Coder Chris") | AI code editor |
| Cursor Bugbot | cursor bug bot, BugBot | Cursor's AI PR reviewer |
| CursorBench | Cursor bench | Cursor's coding-agent benchmark (CursorBench 4.0, Gemini 4 Carbon slide) |
| CUTLASS | cutless | NVIDIA CUDA template library for GEMM and attention kernels (inferred) |
| CV + VLM | CD plus VLM | Hybrid document parse: computer-vision layout models plus a VLM (Reducto slide) |
| CVE | CV, CV (Matt Carey) | Common Vulnerabilities and Exposures; "CVE data" |
| Cypher | cipher | Neo4j's graph query language |
| d0 | D0 | Vercel's internal data agent (spelling inferred) |
| Dafny | Daphne | Verification-aware language with requires/ensures contracts (Erik Meijer) |
| Daksh Gupta | Daksh, Du, D | Greptile co-founder; code review agent talk (AI Engineer New York 2026) |
| Dan Barrett |  | Creator of OpenProse (AI Engineer New York workshop, October 2026) |
| Dan Bjornn | Dan Bjorn | Lease End senior data scientist; calcification tax talk (title) |
| Dan Shapiro | Dentsu Bureau | Glowforge; five levels of AI-assisted development, dark factory |
| Daniel Chalef |  | Zep founder; provenance for LLM-built knowledge graphs (World's Fair 2026) |
| Daniel Han |  | Unsloth; kernels, RL and reward hacking seminar, AIE World's Fair 2026 |
| Daniel Szoke | Daniel Zook | Sentry Rust SDK maintainer; "Why Rust is the Ideal Language for Vibe-Coding" (AI Engineer Europe 2026) |
| Danny Gollapalli |  | Raindrop back-end and SDK engineer; self-diagnostics workshop (AI Engineer Europe 2026) |
| Dat Ngo | Dat | Arize AI architect; observability and eval scopes talk (AI Engineer Europe 2026) |
| data moat | data mode | Business advantage from proprietary data |
| Databricks | data bricks | Data and AI platform company |
| Databricks Genie | Genie | Databricks natural-language-to-SQL tool |
| Datacurve | Data Curve, data curve | Training-data company; DeepSWE benchmark (slide logo) |
| Datadog | DataDog, Data dogs, data dog, Data Dog | Observability and APM vendor; skill source for Arize managed agents (Fuad Ali workshop frame) |
| datasketch | data sketch | Python MinHash and LSH library (Soal Labs slide) |
| Dave Morin | Dave | Helping set up the OpenClaw Foundation (slide) |
| Dave Revere | Dave Revier, Dave River | SonderMind staff AI engineer; clinician annotation-to-eval pipeline |
| David Abitbol | | Revolut AI operations lead; self-hosted GLM talk (AI Engineer New York, Oct 2026) |
| David Cramer | David Ker, David Kramer | Sentry co-founder; "Designing for Agents" post (slide) |
| David Gomes | | Cursor engineer; worktree skill talk (AI Engineer Europe 2026) |
| Daytona | | Sandbox provider; Arize runs Harbor on it with ~200 concurrent workers (Xander Song) |
| DBFS |  | Oracle Database File System: filesystem interface over Oracle AI Database |
| DCR | DCR | Dynamic client registration (OAuth); uneven IdP support (Galow Q&A) |
| DDoS | dodoed (DDoSed) | Phrase: "DDoSed by security advisories" (Steinberger slide "The Security DDoS") |
| DealCloud | deal felt, Dcloud | CRM for private capital (Soal Labs slide) |
| Deasy Labs | DZ Labs, DZ, DZY, the easy | Unstructured-data curation company, acquired by Collibra (title, slide) |
| decision cards | | Agent-generated widgets that ask a human for one decision and record it as a label (Will Brown slide) |
| decision model | decision law model, decision one model | Small classifier-style judge returning a typed label and confidence, e.g. TypeSafe AI's Jev (Arize slide "Jev-as-a-Judge") |
| deconfliction | deconliction | Resolving a new fact against existing ones (Graphiti ingestion; Chalef) |
| deduplication | dduplication, ddupe | Entity dedup in Graphiti ingestion (Chalef) |
| Deep (Learning) Focus | deep learning focused | Cameron Wolfe's newsletter (description) |
| DeepEP | deepseek DP | DeepSeek's MoE all-to-all communication kernels (inferred, Frye) |
| DeepGEMM | deep gem | DeepSeek's GEMM kernel library; SGLang default (inferred, Frye) |
| DeepSeek | Deep Seek, deep seat, Deep Six | Chinese open-weight lab (V3, R1, V4) |
| DeepSeek V4 Flash | Deep Seek V4 Flash | DeepSeek text-only model in Pamela Fox's model-swap workshop |
| DeepSeek V4.1 Flash | DeepSeek-V4 and Flash, Deep Seek 4.1 flash, DeepSeek V4 Brain 1 Flash | Open model Featherless calls a popular all-rounder (slide, Oct 2026) |
| deepset | Deepset | Company behind the Haystack orchestration framework |
| DeepSWE | Deep SVE, deep SWE, Deep Sweet, deep suite, Deepswuite, deepu, deep squeezes (inferred), Deep Sweep, Deep Suite, deepsweet, deep site | Coding-agent eval set (DeepSWE 1.1, Philipp Schmid slide) |
| DeepWiki | deep wiki | Cognition's generated wiki over code repos (Frye slide) |
| Define Goal | define goal | Skill in OpenAI's skills repo that writes goal criteria for Codex /goal |
| Delta Lake |  | Open-source table layer over raw files, base of Databricks |
| Delta Sharing |  | Databricks data-sharing protocol under Unity Catalog |
| deltaChrF | delta car f | Character n-gram similarity metric in Zed's edit-prediction eval (slide) |
| Deno | Dino | JavaScript runtime company; Deno Deploy hosting (Ryan Dahl) |
| Denys Linkov | Dennis | Wisedocs SVP of AI; insurance claims talk (AI Engineer New York 2026) |
| Descript | Dcript (inferred), Dscript | Product named as building evals after shipping on vibes (Laurie Voss) |
| design debt | design deck | Design-system drift cleaned up at the end of the Impeccable workflow (description) |
| DESIGN.md | design MD | Design-system file Impeccable reads |
| DevEx | DevX | Developer-experience framework (2023), part of DX's research lineage |
| DevGen.AI | DevGen AI | Morgan Stanley's internal legacy-code agent (DX talk slide) |
| DevGuild Write-Only Code Summit | a conference that was here in town last month | Conference on not reading agent code (Kyle Mistele slide) |
| Devin | Devon, dev in | Cognition's coding agent |
| DevPod | devpod, devots, dev port, mega dev port | Uber's cloud remote development environment; "mega DevPod" holds every repo |
| Devstral 2 |  | Mistral coding model, shown as a coding agent on an Arize slide (Dat Ngo) |
| Dex Horthy | Dex Hardy, Dex Hadley, Dexter Horty, Dexter Horthy | HumanLayer founder; smart zone / dumb zone |
| DFlash | Dlash, D flash, deflash, deep flash, the flash | Diffusion drafter for speculative decoding; in Baseten production (slides) |
| DGX B300 | DGXP300 | NVIDIA data-center system (inferred) |
| DGX Spark | DJX Spark, Spark, sparks, Spark DGX, Spark TGX, Spark teacher, Jetson Spark, J uses Spark | NVIDIA desk-side Grace Blackwell machine |
| DGX Station | DJX station | NVIDIA desk-side workstation; ran GLM 5.2 at the Local AI Summit |
| DigitalOcean | digital ocean | Cloud provider; Codex plugin for cloud dev environments |
| Dillon Mulroy | Dylan Moroy | Author of dmmulroy/anti-slop Oxlint rules (slide) |
| Dimillian | Demilyan | X handle of Thomas (inferred), builder of Codex Monitor and Codex for iOS |
| Diogo Almeida | Diego Almeida | TypeSafe AI co-founder (video lower third); X: CompleteSkeptic |
| Dioxus | Diosis, Dioxis, Daxis, Deiosis, dioxysis, DAXis | Rust cross-platform app framework (Jonathan Kelley; acquired by Cognition) |
| directives | directors | Phrase: "directives over passive information" (Philipp Schmid skill tip) |
| disaggregated prefill | disintegrated prefill | Serving technique (prefill/decode split) reused in RL inference (Will Brown) |
| DiskANN | disk NNN, disk ANN | Disk-based graph ANN index; pgvector option at Legora (slide) |
| DiskBBQ | disbel (inferred) | Elastic disk-based BBQ vector storage format (slide) |
| Docling | Dockling, Doc Lee, DocQuery, DocLing | IBM open-source document converter (PDF, PPTX, audio, video to LLM-ready text); part of OpenRAG (Tejas Kumar evals talk, frame) |
| DocTags | doc tags | Docling's XML-like intermediate document format |
| DocuSign | docuign | E-signature service |
| dogfooding | dog dog feeding | Internal use before launch; Uber "Dogfooding Loop" slide |
| Doneyli De Jesus | Donelli, Donnely, Donnelli, Don | Langfuse AI solution architecture lead; Northwind bank demo |
| dontAsk | don't ask (permission mode) | Claude Agent SDK permission mode for unattended runs (inferred, Laurie Voss Phoenix workshop) |
| DoorDash | Door Dash, Gord Dash | Delivery marketplace; LLM distillation for search (Saboo talk) |
| DORA | Dora | DevOps research metrics (deployment frequency, change failure rate) |
| DORA regulation | Tora (inferred) | EU Digital Operational Resilience Act (Gautam Korlam) |
| DR Tulu | Dr. Tulu | Deep-research model paper with evolving rubrics as rewards (Cameron Wolfe slide) |
| dreaming | dream now called dreaming, the streaming process | Background consolidation of conversations into a memory profile |
| Droid | droid, Droids | Factory's coding agent |
| Droid whispering | droid whispering | Factory's term for choosing a model per role (Luke Alvoeiro) |
| Dru Knox | Drew Knox | Tessl, head of product and design; harness engineering World's Fair talk |
| DSpark | deep spark | DeepSeek confidence-scheduled speculative decoding (slide) |
| DSPy | DS Pi, DSPR, DSPI, Dspy, despite | Framework of typed LLM signatures; OpenProse calls itself its opposite |
| DuckDB | DogDB | In-process analytics database; Splink backend (Soal Labs) |
| dumb zone | dump zone, dump zone (Hablich) | Context range where model quality drops; paired with smart zone |
| Dune apps | Dunanaps (inferred) | Apps built on the Dune framework (poteto) |
| Duolingo | Dualingo, Duelingo | Language app; iOS test-generation pipeline (Kush Agrawal) |
| Durable Streams | durable stream standard | Append-only stream protocol spec (Electric SQL) |
| durable system of record | sturable system of record | Notion's positioning (Sarah Sachs) |
| Dustin Mihalik | Dustin Macholic | Indeed tech fellow, MCP Apps talk (title slide) |
| Dwarkesh Patel | Workesh Patel | Podcaster |
| Dwarkesh Podcast | Darkash podcast | Podcast where Karpathy described RL (slide) |
| Dynamic Highlights |  | Exa feature returning only the needed tokens from results (slide) |
| EAGLE-3 | Eagle 3 | Speculative-decoding drafter trained on the target model's hidden states |
| Earendil | Arendelle | Company behind the Pi coding agent (Armin Ronacher) |
| EARS | years (format) | Easy Approach to Requirements Syntax; Kiro acceptance criteria (WHEN ... THE ... SHALL) |
| EC2 | easy to (in "easy to instances") | AWS virtual machines; Langfuse self-hosting answer (context) |
| ECHO | Echo | RL algorithm: GRPO plus cross-entropy on environment tokens; in prime-rl (Will Brown slide) |
| edge AI | Edgi | Running models on devices (context) |
| Effect | a factor | TypeScript effect library HumanLayer migrates to (Kyle Mistele) |
| EHR |  | Electronic health record (Chalef example) |
| Elasticsearch | elastic search, Elastic Search | Search engine; Legora's first search cluster ("Elastic", "ES" on slides) |
| Electric SQL | electric sequel | Sync engine; Durable Streams spec |
| Eleonora Drykina |  | In The Pocket product engineer; payment-rulebook RAG talk (2026) |
| EleutherAI | Eleuther AI | Open AI research collective with a Discord (Dan Barrett) |
| ElevenLabs | Eleven Labs, Level Ups | Voice AI company; Scribe v2 transcription model |
| Eliyahu Goldratt | Ellie Goldroat | Author of "The Goal"; theory of constraints |
| EmbeddingGemma | embedding Gemma | Google 300M text-embedding model for RAG, September 2025 |
| Emil Eifrem | Emil Efim | Neo4j founder and CEO (spelling inferred) |
| Engram | anagrams, any graphs, Ngram | DeepSeek's lookup-embedding memory (Engram tables), shipped in DeepSeek V4.1 Flash; EngramEdit edits it (slides) |
| Epoch Capabilities Index | Epochs Index | Epoch AI aggregate benchmark score (ECI; slide) |
| erasableSyntaxOnly | erasable syntax-only | TypeScript compiler mode: only type annotations that can be erased, no transpiled constructs (Earendil lint rules) |
| Eric Zakariasson | | Cursor developer experience engineer; software factory workshop (AI Engineer Europe 2026) |
| Erik Meijer | Eric Meyer | Leibniz Labs research scholar; LINQ, Rx; proof-carrying agent plans |
| err on the side | air on the side | Phrase (Max Kanat-Alexander) |
| ESQL | SQL class, VSQL | Elasticsearch Query Language, styled ES-pipe-QL; uses `*` wildcards, not `%` (Monigatti) |
| eval awareness | simulation awareness | A model noticing it is being tested and behaving differently (Andon Labs, Anthropic system card chart) |
| eval-tool | eval tool | incident.io's CLI for agents to list, get, replace and add eval cases in large YAML suites |
| evals | e-walls, e-vals, evils, EVA (EVA harness), evolves, e-bows, vowels, emails, evouts, eelss, evas, EVAs, e-bells, valves (AI valves), evalance | Evaluations (Philipp Schmid talk; Uber food-enhancement talk "eval loops") |
| evaluate_dataframe | evaluate dataf frame, evaluate data frame | phoenix.evals function that runs evaluators over a spans dataframe |
| Every | every is | AI lab and publication (Dan Shipper, Kieran Klaassen) |
| Exa | access (inferred), X, X or, extra | Search API and CLI that OpenProse sub-agents are pinned to |
| Exa Snapshot | Axis Snapshot, Access Snapshot, excess snapshot | Exa's version-controlled web search (slide) |
| exec | exact | Phrase: "fork and exec" (Abhishek Bhardwaj slide) |
| EXO Labs | ExoLabs, XOS ("EXO is"), Exa, Exodus, Exhale, Axle, XO, Exa clusters | Alex Cheema's local-inference company (exo) |
| explain-diff | explainedif, Explain Diff scale | Geoffrey Litt's skill that writes a code explainer doc with a quiz |
| Eyal Blum | Alon Blum | Figma software engineer; agent adoption talk (World's Fair 2026) |
| Fabian Hedin | | Lovable co-founder and CTO (Code Summit 2026) |
| Fable | Sable, feeble | Anthropic model family (Thariq Shihipar, July 2026) |
| Fable 5.1 | Fable 51 | Anthropic model in Runlayer's cost example (inferred) |
| Fable 5.2 | Fable 52, 52, Fable 5 2, for 52, Fable 4 5.2 | Anthropic model, launched November 2026 |
| Factories-as-Code | factories in code | Warp's layer 00: the factory defined in a repo (`factory.yaml`, agent definitions) |
| failure mode | seller mode | Phrase (context; Lyft talk) |
| Faire | Fair | Company; its review agent is "Fairey" (DX talk slide) |
| fal | Fall (inferred) | Generative media inference company (Namespace customer) |
| FalkorDB |  | Graph database; a Graphiti backend (Chalef slide) |
| fan-in and fan-out | funneling and funnel | Event subscriptions make agent fan-in and fan-out free (Rémi Louf slide) |
| fan-out + loop until done | fan out and loop intel done | Flow pattern on the agentic-laziness slide (Anthropic Flows workshop) |
| Fara-7B | FARS 7B | Microsoft web-browsing agent model; 74.6% vs 37.9% on WebVoyager |
| Faros | Pharos | Engineering-analytics vendor; AI Engineering Report 2026 |
| fast kernels | fast corners | Phrase (FriendliAI slide) |
| fast-check | fast check | Property-based testing library for JavaScript/TypeScript |
| FastAPI | fast API | Python web framework |
| fastcoref | Fast core ref | Neural coreference library (Soal Labs) |
| FastMCP | fast MCP, fast MCP (Cornelia Davis), fastmcp, fast MTP, FastMPP | Python MCP framework; Soria Parra: better than the official Python SDK |
| Featherless AI | Felis AI, Fiddler's | Inference provider serving 40,000+ open models; Eugene Cheah (description) |
| Felippe Felisola Caso | Felipe | Monzo engineer; Agent Chip talk (title slide) |
| fencing token | | Monotonic token rejecting stale writers (Kleppmann) |
| few-shot learning | fshot learning | Phrase |
| FIEMAP | FIE map | Linux ioctl listing a file's extent mappings; used for block diffs (slide) |
| Figma | figmas (in "linearfigmas") | Design tool; Legora's analogy "Linear, Figma, Notion, GitHub for legal work" |
| Files API | V1 files (inferred) | Anthropic API for durable files (`/v1/files`) |
| Filip Makraduli | | Superlinked; FlashNorm co-author |
| FinanceBench | finance bench | Financial-document QA benchmark; one of AI21's multi-scale indexing datasets (Yuval Belfer slide) |
| FinePDFs | fine PDFs | Hugging Face PDF dataset processed with Docling (inferred) |
| FinQA |  | Snorkel AI financial table-QA dataset and benchmark from 10-K filings |
| Firecracker | firecracker | AWS microVM used as an agent sandbox |
| Fireworks | fire ("GLM fire") | Inference provider in Warp router model IDs (`glm-5.2-fireworks`) |
| Fivetran | Fiverr | Data-integration company; a Fivetran MCP server curated from many tools to a few (Lowin slides) |
| FlashAttention | flash attention | Exact-attention kernel; Wolf says it made linear attention fade |
| flashify | flash you say flashify | Transformer Tricks function that folds RMSNorm weights (spelling inferred) |
| FlashInfer | flash and fur | Attention kernel library used as an engine backend (inferred, Frye) |
| FlashNorm | flash norm | Exact RMSNorm rewrites (weight folding, deferred normalization, pre-norm cancellation); Makraduli and Graef |
| FlashStates | flash data | Together AI, UIUC and UT Austin vLLM fork that checkpoints hybrid-model state at turn ends (slide, Nov 2026) |
| FleetKit | Fleet Kit | GEICO and Anthropic markdown rulebook for agent fleets (Ford Prior) |
| FLOPs | flip-flop operations | Floating-point operations; arithmetic intensity is FLOPs per byte moved (context) |
| Fluid-WAIT | clued weight, fluid weight | Admission-control paper: threshold on KV use (slide) |
| FOMAT | flow mat | "Fear Of Missing Agent Time" (Clare Liguori slide) |
| for loop | four loop | Phrase: an eval harness as "a for loop" over input examples (Hossein Niazmandi slide) |
| forbid_trumps_permit | forbid Trump's permit | Cedar proved property (slide) |
| Ford Prior |  | GEICO senior staff engineer and tech evangelist (AI Engineer NYC 2026) |
| FP8 | floatate, float a (inferred) | 8-bit floating point (E4M3, E5M2) |
| FPS games | FBS games | First-person shooter games (Dex Horthy slide) |
| fractally infinite | interactively large (inferred) | Phrase: bugs are fractally infinite (Daksh Gupta) |
| frame-src | Frame SRC | CSP directive for allowed iframe sources (slide) |
| Framer Motion | Frame Motion | React animation library (inferred) |
| Francesco Galletta |  | Monzo engineer; Agent Chip talk (title slide) |
| François Chollet | France Chalet, Francois | Quoted: "Agentic coding is a form of machine learning" (Shaw slide) |
| Freedoom | FreeDoom | Free Doom game data used in Kundel's Codex-inside-Doom demo |
| FriendliAI | friendly AI, friendly, unfriendly AI ("on FriendliAI"), friendly.ai (friendli.ai) | Inference cloud for agents; Byung-Gon Chun (slide) |
| frontend-design skill | funed design skill, front end design skill, font and design skill | Anthropic's design skill (about 55 lines of bans in its original version) |
| frontier models | front end models | Phrase in Steinberger Q&A on prompt injection |
| FrontierCode | frontier code, Frontierbench, Frontier Bench (Han), frontier squeezes (inferred), Frontier Code | Cognition's "would you merge this?" benchmark (June 2026) |
| Frédéric Barthelet | Fred | Alpic CTO and co-founder; MCP Apps double-iframe talk (title) |
| FSDP | FSTP | Fully Sharded Data Parallel (PyTorch training); RL trainer side (AI21 talk) |
| Fuad Ali | Fouad Ali | Arize AI product manager; Signal self-improvement loop workshop (AI Engineer New York, October 2026) |
| full-text search | fulltech search | Phrase: inverted-index keyword search (Eskildsen) |
| FunctionGemma | function journal, function Gemma, function demo | Google 270M function-calling model on Gemma 3 technology; FunctionGemma Tuning Lab (slide) |
| fused cross-entropy | fuse cross entropy | Kernel that computes the loss without materializing full logits |
| Fuzzilli | V8 Zilly | Google's fuzzer for JavaScript engines (Jarred Sumner slide) |
| Gabriel Chua | Gabe | OpenAI developer experience (Singapore); Cooking with Codex workshop |
| Gagan Bhat | Gagen, Gogen, GoGan, Goan, Goagan | Anthropic Applied AI; Managed Agents talk (World's Fair 2026) |
| Garrett Galow | Garrett Gallo | WorkOS head of product; Cross-App Access talk (title) |
| Gas Town | Gastown | Steve Yegge's multi-agent orchestrator |
| Gated DeltaNet | gated Delta Net | GDN, linear-attention layer in Qwen3.5 (slide) |
| Gautam Korlam | Goautam | Gitar co-founder and CTO, ex-Uber (slide) |
| GB300 | GB 300, GB 300s | NVIDIA GPU generation before Vera Rubin (Walden Yan) |
| GDP.pdf | GDP PDF, GDF GDP PDF | Surge AI benchmark of decisions from PDFs (spelling inferred from a partly visible slide) |
| GDPval | GDP vow, GDP valve | OpenAI occupational-task benchmark |
| GeGLU | gate activation function | Gated GELU activation used in ModernBERT (Diego Carpintero slide) |
| GEICO | Geico | US car insurer, Berkshire Hathaway (Ford Prior) |
| Gemini | Jimmy (inferred, "Jimmy and I"), Gina (inferred, "Gina and the mixbride search tool") | Google model family; see Gemini 4 rows |
| Gemini 3.5 Flash | Gemini 3.5 FL | Google model, April 2026; leads Antigravity agent teams (slide) |
| Gemini 4 Argon | | Google DeepMind model, October 2026 (Philipp Schmid slides) |
| Gemini 4 Carbon | Gemini four carbon, Gemini carbon | Google DeepMind model launched 10 Nov 2026 |
| Gemma 3 270M | GMA 3270M, Gemma 3270M, Gemma 327M, 3M | Google tiny base model; FunctionGemma and Eloquent derive from it |
| Gemma 3n | Gemma 3N | Google open model; first Gemma with audio, vision and text input |
| Gemma 4 | Java 4, Gemini 4 (inferred, "tiny" model, Alex Cheema), GMA 4, jama | Google open-weight model generation (E2B, E4B), base of Gemini Nano (Cormac Brick); four models E2B, E4B, 26B A4B, 31B (Cassidy Hardin) |
| Geoffrey Huntley | Jeffrey Huntley, Jeff Huntley | Creator of the Ralph loop |
| Geoffrey Litt | Jeffrey Litt | Notion design engineer; "Understanding is the new bottleneck" |
| GEPA | GA, GPA, GDPA, JPA, GAPA, Jeepa, Jeppa, JPEA, Japa, Jpa, JEPA, Jeppo, Jepper, JEA, Japa, GAPA, GIA, GI, gape | Prompt-optimization method; Monigatti's keyword-search test query |
| Gergely Orosz | Gergo Orosz | The Pragmatic Engineer newsletter; product-minded engineer (inferred) |
| Ghostty | Ghosti | Mitchell Hashimoto's terminal; non-profit model for the OpenClaw Foundation |
| GHSA | Gshjp (GHSA-4jpw) | GitHub Security Advisory ID prefix |
| GIL |  | Python's global interpreter lock; caps single-process benchmark harnesses (Google talk) |
| Girish Konda | | Microsoft principal engineer; SAFE hand-offs talk (Code Summit 2026) |
| git | get, commit to get | "get diff", "get history" |
| Gitar | QAR, guitar, GAR, gitas | AI code review and CI company acquired by Sonar (slides) |
| GitHub Codespaces | GitHub code spaces | Cloud dev environments used to run workshops |
| GitHub Copilot | github, copilot | GitHub's coding agent; Impeccable runs on it |
| GitHub Next | next, the next team | GitHub's labs team (githubnext.com); builds GitHub Ace |
| GLiNER | gler | Small named-entity-recognition model (inferred; Blumenfeld) |
| GLM | Gnome, JLM, GM | Open-weight model family; Revolut's self-hosted coding model |
| GLM 5.1 | GLM 51 | GLM version Revolut first self-hosted, April 2026 (inferred) |
| GLM 5.2 | GPD 5.2, GPT 5.2 (when GLM is meant), GLF2, G 5.2, GM 5.2, GLM 4.2 (misspoken), GLM 102, Geo 5.2, GLM 1.2, GLM 52 | Open-weight GLM version, June 2026; check context against GPT-5.2 (Daniel Han, July 2026) |
| GLM 5.3 | GLM 53, GRM 5.3, GR553, JM 5.3 | ~800B-parameter GLM version (David Abitbol slide) |
| GLM 5.3 Flash | GLM 5.3 flash, GLM 53 flash | GLM variant PostHog benchmarked (blog on screen) |
| glmnet | GlimNet | R package for Elastic Net regression (Friedman, Hastie, Tibshirani) |
| GOALS.md | goals.mmuckdown, goals.md | Milestone goal file for long Codex /goal runs (Gabriel Chua) |
| Gofer | gopher | gVisor's file-access daemon (slide "sentry and gofer") |
| golden checkpoint | | Lovable's base VM snapshot (OS, tools, dev server) copied per project (slide) |
| Gong | | Sales-call recording tool; a Linear intake source |
| Goodhart's law | good art, Goodart's law | Measure becomes target, stops measuring |
| Google AI Edge Eloquent | Eloquent, AI edge eloquent | Google offline transcription app chaining ASR and text-polishing tiny models (slide) |
| Google AI Edge Gallery | | Google app for running LLMs and agent skills on device (slide) |
| Google DeepMind | deep mind, GDM, JDM, D-Mine | Google AI lab that publishes Gemma |
| GoogLeNet | Google Net | 2016-era vision CNN (inferred; Cormac Brick background) |
| goose | Goose | Block's open-source agent harness, donated to the Linux Foundation |
| GPT Engineer | | Lovable's 2023 product name (slide) |
| GPT-2 | GP2, GP2 GPT-2 | OpenAI 2019 model; architecture of nanoGPT and llm-from-scratch |
| GPT-3.5 | GBT 3.5 | OpenAI model (2022), first model good at programming per Daksh Gupta |
| GPT-3.5 Turbo | GPD 3.5 turbo, GPD3.5 turbo | OpenAI model; Tejas Kumar's cheap judge and harness model |
| GPT-4.1-mini | 41 mini | OpenAI model used as a judge (Arize workshop frame) |
| GPT-4o | GT40, 40 ("4o era"), GPT40, GBT40, GPT-4 all | OpenAI model (2024) |
| GPT-4o mini | GPT-40 mini, GPT-40- mini, 40 mini | OpenAI small model; judge in Tejas Kumar's evals demo (frame `gpt-4o-mini`) |
| gpt-4o-mini | GPD 40 mini | OpenAI small model; DoorDash's fine-tuned labeler (slide) |
| GPT-5 | gbt5, GPD5 | OpenAI model (slide `codex · gpt-5`, Xander Song) |
| GPT-5 mini | GPD5 mini | OpenAI small model (Bakaus: a poor rule follower) |
| GPT-5.1-Codex-Max | GPT 5.1 Codex Max | OpenAI model (November 19, 2025), first natively trained on compaction |
| GPT-5.2 | 52, GPT 52 | OpenAI model; Notion's picker and Kimi K2.6 slide (July 2026); check against GLM 5.2 |
| GPT-5.3-Codex-Spark | 53 spark, GPT 5.3 could spark | Fast Codex model on Cerebras (inferred in Jason Liu workshop) |
| GPT-5.4 mini | GPT-5-4-Mini, GPT-5 for mini | OpenAI model (code on screen: openai/gpt-5.4-mini) |
| GPT-5.5 | 55, five five, GPD55, GBD 5.5, Jubilee 5.5, Juby 5.5, GPT-3.5 (when 5.5 is meant), GPT-5 5, GB55 | OpenAI model; also "GPT-5.4" heard as "54", "45 54" |
| GPT-5.6 | GPD 5.6, GBD 5.6, Guby 5.6 | OpenAI model, preview late June 2026 (Sol, Terra, Luna) (Daniel Han, July 2026) |
| GPT-5.6 Sol | GPT 5.6 Soul, soul, Terara (for Terra), GPT 56 Luna (for GPT-5.6 Luna), GPT 56 saw | OpenAI preview model, July 2026; also Terra and Luna (spelling inferred, no slide) |
| GPT-6 Astra | Astra | OpenAI model in Jarmak's harness-swap chart and SlopCodeBench (slide legend) |
| gpt-oss | GBTOSS, GPT- OSS, OpenAI's GPUs, GPTOSS, GPTO OSS, GBT OSS, GPOSS | OpenAI open-weight model |
| GPU MODE | GPU mode | Kernel community and leaderboard (slide) |
| graduate your evals | create your evals | Phrase: move saturated evals into regression evals (Philipp Schmid slide) |
| Grafana | graphana | Observability dashboard tool; "Grafana-like" single-node architecture (Xander Song) |
| Granite 4 Tiny | Granite 4 tiny | IBM's small Granite model, run via Ollama (Tejas Kumar) |
| Granite-Docling-258M | granite docling 258 million | IBM vision model for Docling's VLM pipeline (name inferred) |
| Granola | Granoola | AI meeting-notes app; recaps synced into Obsidian (Bouchard) |
| GraphAcademy | Graph Academy, Graphacademy | Neo4j's free online training (dev.neo4j.com/ga-rag) |
| Graphiti | Graffiti, gravity database | Zep's open-source temporal knowledge-graph framework (getzep/graphiti) |
| GraphRAG | Graph RAG, graph rack | Retrieval over a knowledge graph; book "GraphRAG: The Definitive Guide" (Chin, Hunger, Barrasa) |
| Greg Brockman | GDB | OpenAI co-founder and president; "gdb" is his handle (Aparna Dhinakaran keynote, inferred) |
| Greg LeMond | Greg Lamont | Three-time Tour de France champion; "it doesn't get easier, you just get faster" (slide) |
| grep | grap, grapping, GP, grape, grab, grabs, grip, gpping, prep ("prep read") | Unix text search |
| greppable | grapable, grappable | Code's "narrow, greppable surface" (Clavié slide) |
| Greptile | Graptile, Griptile, Reptile, Grabtile, Gravile, Grapile, Graval, Grubile, Graile, Grapple, guptile, graphile, Graal, Grav, gretile | AI code reviewer that builds a graph of the repository |
| Grok | Grock, Grock 4.3 | xAI model family |
| Grok 4.1 Fast | 4.1 fast reasoning | xAI model, reasoning variant (inferred; Ignacio Martinez workshop) |
| Grok 4.20 | Grok 420 | xAI multi-agent model, four or more agents per request (inferred; Alex Cheema, April 2026) |
| Grok Bot | Rock Bot, Graphbot, Graphdat, Grokbot, Grockbot, GrokBot, Mike Grockbot (my Grok Bot), Graph Bot, Gulp bot, Grabot, Growth Bot | xAI desktop agent (x.ai/bot); poteto works on it |
| Grok Build | Grokbuild, Grock build, Groq build, drop build | Name poteto uses for Cursor after a rename (spelling inferred) |
| Groq | Grock, gro, Grok ("Grok acquisition by Nvidia") | LPU inference chips; decode in NVIDIA Dynamo slide (context) |
| GRPO | gpo, GPU ("GPU and RL") | Group relative policy optimization (RL algorithm) |
| gskill | GSkill | GEPA feature that learns agent skills from trajectories (slide) |
| GTM Studio |  | ZoomInfo go-to-market workflow product hosting Agent Teams |
| guiderails | guide rails | Sonar's word for guardrails that guide agents along a path (slide "Fewer have guiderails") |
| gVisor | Gvisor, G visor | Google's user-space application kernel for containers |
| H100 | 8100 | NVIDIA GPU; parameter golf trains on eight of them (inferred, Lance Martin talk) |
| Haiku | Haku (inferred), Haiku 5.5 (for Haiku 4.5, Soal Labs) | Anthropic's small model family |
| Harbor | harbor, Harbors, Harper, Harvard | Container framework for agent benchmarks and experiments; Phoenix integration (Fuad Ali workshop) |
| Harbor Exec |  | Harbor feature for agentic map-reduce over many inputs (Alex Shaw demo) |
| Harborbyte | HarborBite, Harbor Bite | Synthetic proxy prompt in OutRival's tokenmaxxing talk |
| hardening pass | Harding pass | Phrase: an agent's security-hardening pass over a code base (Steve Yegge) |
| Hare | hair | One of Steve Yegge's named agents |
| harness | hardness, furnace, hardnesses, Hardest (in "Hardest, that means updating") | Phrase: "the harness is parsing the response" (slide) |
| Harrison Chase | Harrison for (as "Harrison [Chase] put it") | LangChain co-founder; "You don't know what your agent will do until it's in production" post (Raphael Kalandadze slide) |
| Harrison Stall |  | Anthropic, Member of Technical Staff; Claude Managed Agents (October 2026) |
| Harshul Jain | Hershel Jan, Hersel | Audible senior software engineer; LLM inference workshop (title) |
| Harvey LAB | lab (in "their lab legal benchmark") | Harvey's legal benchmark; LangChain tested open models as trace judges on it (Vivek Trivedy slide) |
| Hasura | hustra, hassur | GraphQL engine company (Tanmai Gopal) |
| Haystack |  | deepset's open-source LLM orchestration framework |
| HBM | HPM, HVM | GPU high-bandwidth memory (inferred; CoreWeave KV offload) |
| HCL |  | HashiCorp Configuration Language (Terraform); Claw Patrol rules |
| hill-climb skill | hill climb scale | `/claude-api hill-climb`, prompt optimization modelled on Karpathy's autoresearch |
| Hilltop | hilltop | WorkOS's PRD ritual (Hilltop document); drafted by its PM agent (Ryan Cooke) |
| HIPAA | HIPPA | US health-data regulation |
| HITRUST | High Trust | Healthcare security framework (Lovejoy and Howard) |
| HLE Diamond | HELLE Diamond | Humanity's Last Exam subset; 43-point open-closed gap on Osman's slide |
| HNSW | HSW&N, HSW | Hierarchical navigable small world vector index |
| homelabbers | home labers | People running models on their own hardware at home |
| Hornet | Hornet Dev | hornet.dev, BM25 retrieval infrastructure for agents; CEO Jo Kristian Bergum |
| Hossein Niazmandi | Hussein | Braintrust solution engineering lead (West); eval platform talk (World's Fair 2026) |
| httpjail | HTTP jail | HTTP-layer agent proxy with method and path rules (spelling inferred) |
| Hugging Face | hugging phase, phase space ("second phase space") | Model hub and baseline inference server (context) |
| Hugo Santos |  | Namespace CEO (AI Engineer Europe 2026) |
| human grader | human greater | Phrase: a person scoring agent outputs (Phil Hetzel, context) |
| HumanEval | human eval | OpenAI code-generation benchmark (functional correctness) |
| HumanLayer | Human Layer | Dex Horthy and Kyle Mistele's company |
| hypergrowth | hyperrowth | Phrase: Uber's growth phase (Tuomas Artman) |
| IaC | IA | Infrastructure as code (inferred, CDK context) |
| IC memo | I see memos, ICMA (meetings) | Investment-committee memo; IC decks heard as ICDEX (Soal Labs) |
| ID-JAG | ID Jag, identity JWT authorization grant | Identity Assertion JWT Authorization Grant; token in Cross-App Access (slides) |
| Idan | Edon (inferred) | GitHub Next teammate in the Ace demo, screen name idan |
| idempotency | item potency | Workflow property: no duplicate runs (Kush Agrawal) |
| idempotency key | item potency key | Key that prevents duplicate appends |
| idempotent | item potent, item pot | Re-running gives the same result (graph loads) |
| identity and access management | I data nation access management | IAM (Michael Davis, inferred) |
| Ido Salomon | Ido | MCP-UI co-creator with Liad Yosef (inferred) |
| IFBench | IF bench | Instruction-following benchmark (Liquid AI slide) |
| Ignacio Martinez |  | Oracle developer advocate; @nacho_martinez; Total Recall workshop |
| Ilya Sutskever | IA, Ilia Satska | AI researcher; next-token prediction argument |
| Imad Touil | Imatel | QuantumBlack distinguished engineer; skills governance talk (World's Fair 2026) |
| IME | independent medical evaluation | Independent medical examination in insurance claims (slide) |
| imec | IMEC, I am (inferred, "as imec going forward") | Belgian semiconductor R&D centre; Steven Latré's lab |
| ImmutableMap.copyOf | immutable map copy of | Java/Guava copy inside TensorSet.merge that made a quadratic hotspot (Rajat Shah slide) |
| Impeccable | impeccable | Paul Bakaus's design skill for coding harnesses (impeccable.style) |
| impeccable-talks | impeccable miners talks, PBA Aus/impeccable miners talks | Paul Bakaus's talk repo (github.com/pbakaus/impeccable-talks) |
| import-linter | import linting | Python tool that enforces module import boundaries (slide) |
| In The Pocket |  | Belgian digital product studio (title) |
| in-app GenAI | App Gen AP Gen AI, app gen AI | Google's term for models shipped inside the app, vs system GenAI (slide) |
| in-workflow tooling | inward flow tooling | Max Kanat-Alexander: checks that run without anyone choosing to run them |
| incident.io | incident, Incident | Incident response platform; AI SRE (Lawrence Jones talk, title) |
| Indeed | Indid | Job site where Andon's AI café and store posted jobs (context) |
| inference | influence | Common mishearing in inference talks (Philip Kiely) |
| Inference Perf | inference perf, inferencepf | CNCF LLM serving benchmark tool from the Kubernetes serving working group (description) |
| inference-time compute | instance and compute | Phrase (Nouha Dziri slide) |
| InferenceX | inference act | SemiAnalysis public inference calculator (B200 engine comparison) |
| InjectGuard | Inject Guard | Prompt-injection dataset, 75K labeled prompts from 20 open sources (Diego Carpintero slide) |
| Ink | ink | React library for terminal UIs; PostHog Wizard TUI (inferred) |
| inner loop | inter loop, interloop | Phrase (Uber talk slide "inner") |
| Inngest | ingest | Durable-execution company, named with Temporal and Restate (inferred; Tejas Kumar) |
| INP | IMP | Interaction to Next Paint, a Core Web Vital (slide) |
| input.value | input down value | OpenInference span attribute (inferred) |
| input_required | input required | MCP task lifecycle state that pauses for client or human input |
| Inspect | inspects | Ramp's background coding agent (inferred; Ryan Cooke); not the UK AISI eval harness of the same name |
| Instrument Serif | instrument serif, instrument fonts (inferred) | Font Bakaus names as part of "Claude beige" design slop |
| Instruqt | instruct | Hands-on lab platform used for workshops (slide) |
| intake UI | Intapp UI | UI that captures structure when a document arrives (Soal Labs slide) |
| INTELLECT | intellect | Prime Intellect's own model series (inferred) |
| intelligence per watt | intelligence per what | Stanford Hazy Research metric, task accuracy per unit of energy; Cheema prefers "per joule" |
| intent-based auth | intent-based off, intent-based office, intent-based OS, based on Antenna (based on intent) | Intent-based authorization (slide "Intent Based Auth") |
| Inter | in, enter (inferred) | Font named in the frontend-design skill's bans |
| inter-annotator agreement | inner annotator agreement | Agreement between human labelers (Universal Verifier talk) |
| inter-rater reliability | interrator reliability | Agreement between human labelers; Cohen's kappa (Arize slide) |
| inter-token latency | inner token latency | ITL; time between output tokens |
| invariants | invariance | Aviator review rules (slides) |
| Isabella Kai He | | Anthropic Applied AI; Managed Agents talk (World's Fair 2026) |
| issuer | issue | Token issuer checked by a resource server ("Check issuer, expiry, audience", Keycard slide) |
| Itamar Friedman |  | Qodo co-founder |
| Item Response Theory |  | Psychometric model (IRT); difficulty b, discrimination a, ability theta |
| ITSM |  | IT service management; alerting systems an incident playbook plugs into (Sandipan Bhaumik) |
| J-curve | Jacob, Jacob cutoff, Jacob things, Jacob explanations | Productivity dip then rise after adopting a tool (Meta agents example; METR session chapter title) |
| Jack Wang | Jack (first name only) | Accenture; "Most Enterprise Agentic Projects Are Doomed" talk with Jess Grogan-Avignon (title) |
| Jacob Lauritzen | Jacob, Jake | Legora engineer; World's Fair 2026 talk with Simon Eskildsen (description) |
| Jai Chopra | Jay | Uber applied AI product lead; closed-loop evals talk (World's Fair 2026) |
| Jake Broekhuizen |  | Leads LangChain Labs; "The Next Run Should Be Better" agent memory talk (World's Fair 2026) |
| Jake Nations | Jack Nation's | Author of "Vibe Coding Our Way to Disaster" (slide) |
| Jakob von Uexküll |  | Biologist who coined Umwelt (Ignacio Martinez talk) |
| James Shi |  | Datacurve founding engineer; DeepSWE talk (World's Fair 2026) |
| James Williams |  | Elastic search solutions architect; hybrid search workshop (title) |
| Jarred Sumner | Jared | Creator of Bun, at Anthropic; AOT compiler keynote (Code Summit 2026) |
| Jason Kramberger | Jason Kroger | Google software engineer; Inference Perf co-maintainer (title) |
| Jason Lemkin | Jason | SaaStr founder; Replit production-database deletion, July 2025 |
| Jason Liu | | OpenAI Developer Experience; Codex workshop; created Instructor |
| Jason Mancuso |  | Modal; async agent RL recipe talk (AI Engineer New York 2026) |
| Jediah Katz | Jedidiah | SpaceX AI agent-harness engineer, ex-Cursor; @jediahkatz |
| Jeff Koss | Jeff CS | Deasy Labs staff customer engineer (title) |
| Jeff Vestal | Jeff Estle | Elastic AI architect; hybrid search workshop (title) |
| Jellyfish |  | Engineering-intelligence company joining AI telemetry with workflow data (Nicholas Arcolano) |
| JEPA | J Pa | Yann LeCun's joint-embedding predictive architecture |
| Jeremiah Lowin | Jeremiah Lowin | Prefect founder and CEO, creator of FastMCP |
| Jeremy Adams-Casanas | Jeremy Adams Castanas | Neo4j; GraphRAG workshop facilitator (slide) |
| Jess Grogan-Avignon | Jess (first name only) | Accenture; five enterprise tensions talk with Jack Wang (title) |
| Jess Wang | Jess (first name only) | Jessica Wang; Braintrust developer advocate; @daRubberDuckiee; agentic vs vector search eval |
| Jesús Barrasa |  | Neo4j; co-author of "GraphRAG: The Definitive Guide" (slide spells Jesus Barrasa) |
| JetStream 3 | JetStream three | JavaScript engine benchmark suite (Jarred Sumner slide) |
| Jev | Jeff, Jev land, Jeff-ification (inferred), jobification (inferred), Jeff style, JAF, JEP-like | TypeSafe AI's model; OpenProse plans it as verifier |
| JFlights | JF flights, Jlights | JMail suite app built on Reducto extraction |
| Jimmy Lin | Jimmy Lynn | University of Waterloo IR researcher; DR-DCI group (inferred) |
| Jina | Gina (inferred), GINA, genome models | Embedding and model provider named in deepset's sovereign stack |
| jina-embeddings-v5 | genome embeddings v5 | Jina embedding model family; `-nano` is jina-grep's default |
| jina-grep | Gina Grap, Gina Grab, gen | Jina's grep-compatible CLI for semantic search over files |
| Jinja | Ginger | Template language of Hugging Face chat templates |
| JMail | Jmail, Jail | Gmail-style search app over the released Epstein email files (Reducto workshop) |
| Jo Kristian Bergum | Joe Bergam, Bio (inferred, "Bio talked about this this morning") | CEO of Hornet; ex-FAST Search, Yahoo, Vespa (title slide) |
| Joe Zein | Joe Zen | Soal Labs co-founder (title) |
| Joel Becker |  | METR researcher; developer productivity RCT and time-horizon forecast session (Code Summit, November 2025) |
| Joey Wang |  | Harvey engineering lead; Spectre talk (Code Summit 2026) |
| John Carmack |  | Programmer; Savkin's "best engineer" in the genie thought experiment |
| John Ousterhout | John Osterhout | Author of A Philosophy of Software Design; deep modules |
| Jonas Templestein | Jonas Tempelstein | Iterate; event-sourced agent harness workshop (AI Engineer Europe 2026) |
| Jonathan Kelley | Jonathan Kelly | Founder of Dioxus Labs |
| jose | Jose | JavaScript JWT library; migration benchmark target (Justin Poehnelt slide) |
| jq | JQ | JSON command-line tool |
| JSON-RPC | JSON RPC | Message format of MCP and ACP |
| Justin Poehnelt |  | Speaker, "One Rule, One Throwaway Skill" (Code Summit 2026); @jpoehnelt; formerly Google Maps |
| Justin Reock | Justin Rio | Deputy CTO of DX |
| JVector |  | DiskANN-based vector index; OpenSearch k-NN plugin in OpenRAG (slide) |
| jxnl | JXML | Jason Liu's handle; jxnl/personal-monorepo-template |
| k6 | ksix | Grafana's Go load-testing tool (slide) |
| Kaden Hyatt | Cadence, Caden | Conductor teammate shown in the demo sidebar |
| Kamil Potrec | Kamil | Keycard product team; Agent Auth 101 talk (description) |
| Kanish Manuja | Kanesh Manuja | Twilio principal engineer; LLM gateways talk (title) |
| Karan Sampath | Karan Sampath | Anthropic Applied AI forward deployed engineer, MCP gateways talk (slide) |
| kcd-skills | kcd-skills at latest | Kent C. Dodds npm package; `npx kcd-skills@latest autopilot` |
| KDD | KD | ACM SIGKDD data-mining conference (Nubank paper) |
| Keiji Kanazawa | KG Kanazawa | Microsoft product manager (title) |
| Kent C. Dodds |  | Educator; "Closing the Agentic Loop" (Code Summit 2026) |
| kernel optimization | capability less kernel optimization, coronal organizations (inferred) | Phrase: models doing kernel optimization (Olive Song, MiniMax) |
| KernelBench | kernel bench | Benchmark of LLM-written GPU kernels |
| Kevin Gu | Kevin Goo | Author of AutoAgent (slide) |
| Kevin Hou | Kevin How | Leads part of Google Antigravity engineering; ex-Windsurf (title) |
| key vault | key volt | Phrase: customer's key store for CMEK (inferred) |
| Keycard | Key Card | Agent identity and runtime authorization vendor (keycard.ai) |
| Kibana | Cabana | Elastic's UI; Discover, Agent Builder |
| Kieran Klaassen | Kiran | Every; Cora; compound engineering (World's Fair 2026) |
| Kilo Code | Kilocode, Hilo, killer (stack), kilo code | Coding agent (kilo.ai); Brendan O'Leary talk |
| KiloClaw | Kiloclaw | Kilo Code's safe way to run OpenClaw agents (casing inferred) |
| Kimi | Kimmy, Kimmy 2.6, Kimini (inferred) | Moonshot AI open-weight model family (Kimi K2) |
| Kimi K2.6 | Kimmy K2.6, Kimmy 26 | Moonshot AI model in Pamela Fox's model-swap workshop |
| Kimi K2.7 | Kimi | Open-weight model on FriendliAI's stack slide (July 2026) |
| Kimi K3 | Kimik 3, Kimik, Kim K 3, Kim 83, Kim and K3, Kimmy, Kenny (inferred) | Moonshot AI open-weight model; 86.4% on imec's SWE-Bench Pro run (slide, Oct 2026) |
| Kimi K3.1 | Kimi K 3.1 | Moonshot AI model; "might be" Fable class (Simon Willison, Nov 2026) |
| Kimi K3.1 Pro | Kimi K 3.1 Pro | Moonshot AI open-weight model, 2.8T total / 104B active (Osman slide, Nov 2026) |
| Kiro | Kuro, Kira, Curo, Kirro, Kirao, Hero, Cur, Carol, Caro, KO, Cer | AWS agentic coding assistant / IDE |
| KL divergence | KI divergence, KOD, KLD | Distance between BF16 and quantized output logits; Unsloth's preferred quant check |
| Kobie Crawford | Kobe Crawford, Kobie Crawdord | Snorkel AI developer advocate; task fidelity talk (title slide) |
| Kody | Cody, Codi | Kent C. Dodds's product (kody.codes) |
| Kotlin | cotlin | Android language; Dioxus Kotlin and Swift build plugins |
| Kuba Rogut | Kuba | turbopuffer Deployed Engineer; "RAG is dead, right??" talk |
| kubectl | cubecuddle | Kubernetes CLI (Ryan Dahl slide) |
| Kush Agrawal |  | Duolingo staff engineer, iOS platform; test-generation talk (Code Summit 2026) |
| KV cache | KB cache, KV cash | Key-value cache; also in KV cache management (FriendliAI slide) |
| KV-aware routing | KVAware routing | Routing requests to replicas holding their KV cache (Baseten slide) |
| Kyle Mistele | | HumanLayer co-founder; @0xblacklight; control-loop talk |
| Kőnig |  | Zep's own graph database (Chalef slide) |
| Lakshya Agrawal | Lakshia Agraal | GEPA creator, UC Berkeley Sky Computing Lab (title) |
| Lance Martin |  | Anthropic, Claude Platform (Managed Agents); formerly LangChain; @RLanceMartin |
| LangChain | langen, Lang Chain, align chain (in "crewa align chain"), lang chain, Langchen | Agent framework company; Open Deep Research |
| Langflow | LangFlow | Drag-and-drop AI flow editor; OpenRAG orchestration |
| Langfuse | LangFuse, length view, length use, length of, LangChain (in "trace ... into LangChain") | Open-source LLM tracing and evals platform (Doneyli De Jesus, Annabell Schäfer) |
| LangGraph | lang graph, Langraph, link graph | LangChain agent framework |
| Langlands–Tunnell | Lagrange's tunnel (inferred) | Theorem in Wiles's proof of Fermat's Last Theorem (Lance Martin) |
| LangSmith Context Hub | context hub, LangChain's context hub | Remote store of AGENTS.md and SKILL.md files an agent loads each run (not Andrew Ng's Context Hub) |
| LangSmith Engine | LangSwith engine | LangChain product that mines traces for issues and makes evals (Vivek Trivedy slide) |
| late interaction | latent action | Multi-vector retrieval (several embeddings per document and query); Mixedbread (description) |
| Laude Institute | Lot Institute, Loda Institute, Luddite Institute, LOD institute | Research institute behind Harbor, Terminal-Bench, OpenThoughts-Agent (description) |
| LaunchDarkly | launch darkly | Feature-flag service; "LD" on Dex Horthy's slide |
| Lauren | Laura, Lawrence | Lauren Tan (poteto) |
| Laurie Voss | Lori, Lori Voss, Lauri Voss, Lower (inferred, Fuad Ali workshop) | Arize AI developer relations, npm co-founder; product engineer and death of the code review talks |
| Lawrence Jones | Laurence | incident.io founding engineer; "Fighting AI with AI" (AI Engineer Europe 2026) |
| LayerNorm | linear norm, linear norms | Layer normalization in transformer blocks |
| LDD | LDDs | Lightweight design document in PFF's spec → LDD → tickets flow (Mike Spitz) |
| LDX3 | LDX | LeadDev London conference (Lawrence Jones 2025 talk, slide) |
| Lean |  | Proof assistant used to formalize Fermat's Last Theorem |
| leapfrogged | leaprocked | Phrase: overtaken by a competitor (Tuomas Artman) |
| Lease End |  | Auto lease buyout financing company (Bjornn talk) |
| Legora | Lor, Lorra, Lora | Collaborative AI platform for legal work; turbopuffer customer |
| Leibniz Labs | Live Nets Labs | Erik Meijer's employer |
| Leiden | lien, liiden, light in, leading | Community-detection algorithm, successor to Louvain (Neo4j GDS; Microsoft GraphRAG) |
| Leitwort | light vert, light wart | Literary-theory term for a leading word; Matt Pocock (inferred) |
| Leo Platzer |  | Deasy Labs co-founder and former CTO (title) |
| Leonie Monigatti | Leonei | Elastic; agentic search for context engineering workshop (AI Engineer Europe 2026) |
| lethal trifecta | legal trifecta, drive factor (Erik Meijer), lethal tri factor, leaf trajectory factor (Hablich) | Simon Willison's term (Steinberger talk) |
| Levenshtein distance | Levenshtein's distance | Edit distance used to compare predictions with settled edits |
| LFM2 | LFM-2 | Liquid AI model family; LFM2-2.6B (Fiorucci slide) |
| LFM2.5 | LFM 2.5, LFM 2 | Liquid AI's small model family (LFM2.5-350M, LFM2.5-1.2B-Thinking...) |
| Liad Yosef | Liad, Leat | MCP Apps co-creator and maintainer; co-founder of ora (title) |
| LightOn | light on | French AI company; ColGrep (inferred; Monigatti) |
| lineage | leanage, lenage | Data lineage (Chetas Joshi) |
| Linear | linear, linear artic, linearfigmas, Alineir, Liner, line of linear | Issue tracker; "Linear ticket" |
| LINQ | link | Language-Integrated Query (C#), Erik Meijer |
| linters | liners, llinters, llin llin ... linter | Phrase: "linters, types, tests" |
| Liquid AI | Liquid | Edge small-model company (Maxime Labonne) |
| Liquid Glass | liquid glass | Apple design language; skill in Codex Build macOS plugin |
| LiteLLM | flight lm, Light LLM | Python library for calling many LLM providers (notebook slide) |
| LiteParse | light parse, Light Parse, LightParse (video description) | LlamaIndex's open-source model-free Rust document parser (github.com/run-llama/liteparse) |
| LiteRT | lighter T, light RT, lighter t, light or t, lightorty | Google on-device runtime, formerly TensorFlow Lite (slide) |
| LiteRT-LM | lighter TLM, lighter TLN, lighter GLM, lighter or TLM, Light or TLM, lid or TLM | Google open-source on-device LLM runtime (slide) |
| LiteRT-Torch | lighter or T torch, lighter t torch, light or ttor torch | PyTorch-to-LiteRT export tool, `litert-torch export_hf` (slide) |
| LittleSnitch | little snitch, nilux (Linux) | Network monitor; "LittleSnitch for Linux" in Tejas Kumar's demo |
| live poller | live polar, polar | Impeccable live-mode script (`live-poll.mjs`) |
| Llama 2 | Lamatu | Meta open model (2023) |
| Llama 405B | Llama for AB, Llama 45b, llama 4 ("llama 4 was dense") | Meta's dense 405B open model (Llama 3.1) |
| Llama-3.2-1B | llama models | Meta 1B model; FlashNorm benchmark model |
| llama-server | Llama server | llama.cpp's OpenAI-compatible HTTP server |
| llama.cpp | Llama CPP, llama CBB | Local inference engine for GGUF models |
| LlamaIndex | Llama Index | Agent and RAG framework with an OpenInference instrumentor |
| LlamaParse | Lama Parse, Llama Parser, Llama parse | LlamaIndex's commercial document parsing and extraction service |
| LLaVA | Lava | Early open multimodal model (2023) |
| LLM | LM, LMS (for LLMs) | "give an LM tools" (Jess Wang, context) |
| LLM Engineer's Handbook | LM Engineers Handbook | Book by Paul Iusztin and Maxime Labonne |
| LLM gateway | LM gateway | Entry point between apps and model providers (Kanish Manuja slide) |
| LLM inference | LM inference | Phrase (Dominik Kundel slide "LLM INFERENCE") |
| LLM-as-judge | LMS as judge, LLMs judges, LLM's judge, Elements of AI Judge, LM as a judge, elements as a judge, LLM is a judge, L&M judges, LLM judgy valves, LMS judge, LLMs judge, LNN as a judge, LM judge, LM judges | Arize slides write "LLM-as-a-judge" |
| llm-d | LMD, LLM's endpoint picker, LMD router, LLMD | Kubernetes-native distributed inference project (Google, IBM, Red Hat) with vLLM; proxy plus endpoint picker |
| LLMOps | Lenomops, LMOPS | LLM operations tooling (description) |
| LLMs | yellow lamps, LM, LMS | Whisper small |
| llms.txt | lm.txt, lms.txt, nmst txt | Site file describing a site for LLMs; agents rarely read it (ora slide) |
| LMArena | Ella Marina, LM Mariners, LM arena | Arena leaderboard (also Arena AI) |
| LMCache | LM cache | Open-source KV cache offload layer for vLLM (inferred; CoreWeave talk) |
| local models | locomotives | Phrase: "you're never going to use local models again" (context) |
| localhost:6006 | localhost 606 | Default local Arize Phoenix UI address (slide) |
| Locust | locus | Python HTTP load-testing tool (slide) |
| log_span_annotations_dataframe | log span annotations data frame | Phoenix client call that writes eval results back onto spans (frame) |
| logprobs | log props, log prop | Per-token log probabilities returned by an engine; compared against a reference to find engine bugs (AI21 slide) |
| LogRocket | | Session replay vendor; PostHog competitor |
| Loki | low-key | Grafana log database; LogQL query prompt (incident.io slide) |
| LongExtractionBench | | micro1 long-document extraction benchmark (browser tab, Reducto talk) |
| loopmaxxing | loop maxing | Slang for building agent loops (Charlie Guo, inferred spelling) |
| loopsmaxxing | loops maxing, loops maxxing | Dex Horthy's word for piling on agent loops |
| LoRA | Lauras, Lora, Laura | Low-rank adapter fine-tuning |
| Lou Bichard | | Ona field CTO; agent swarms talk (AI Engineer Europe 2026) |
| Louis-François Bouchard | Luis François Bouchard | Towards AI co-founder and CTO; What's AI YouTube channel |
| Louvain | Louane, Luane | Community-detection algorithm |
| Lovable | Labbable, level (inferred), lab.dev (for lovable.dev, inferred) | AI app builder; Lovable Stack Overflow, vent tool; OJ, Drafts (Fabian Hedin) |
| LTX-Video |  | Video generation model in Hugging Face's kernel benchmark (slide) |
| Lucas Atkins | | Arcee AI CTO |
| Lucene | lucine | Full-text search library; Neo4j full-text index |
| Lukas Petersson | Lucas H | Andon Labs co-founder; Vending-Bench talk (World's Fair 2026) |
| Luke Alvoeiro | | Factory, leads core agent harness; started goose at Block |
| Lydia Hallie | | Anthropic, Claude Code developer relations |
| Lyft | lift | Ride-hailing company; Lyft Pool (Tuomas Artman) |
| Lyfter | Lyster | A Lyft employee (inferred, Nick Ung) |
| Madison Faulkner |  | NEA partner (AI Engineer Europe 2026) |
| MadQA | MQA, QA | PDF-based enterprise QA benchmark with OCR versions (Clavié slide; Hugging Face and Snowflake per speaker) |
| Maggie Appleton | | GitHub Next staff research engineer (@Mappletons) |
| Mahmoud Mabrouk | Mahmud | Agenta co-founder and CEO; "Judge the Judge" workshop (title) |
| managed-agents-onboard | managed agents on board, manage agents on board | `/claude-api managed-agents-onboard <template>` sub-command (slide) |
| Manish Kapur | Manish Kapoor | Sonar, VP Product Marketing & DevRel |
| mantissa | menta, mantesses, Messa | Floating-point significand bits (slide) |
| manuallyInstrument | manually instrument | OpenInference TypeScript method for instrumenting ES modules (slide) |
| Manus | manos | General-purpose agent product |
| Margaret-Anne Storey | Margaret Stories | Scholar credited with the term "cognitive debt" (spelling inferred) |
| Margin Labs | margin labs | Daily SWE-bench Pro tracker for Claude Code and Codex (slide) |
| Mario Zechner | Zeckner, Zechner | Creator of Pi; "read every line" end of the L–Z spectrum |
| markdown bloat | markdown plot, plotted | Phrase: harness skill and memory files growing "bloated and useless" (context) |
| Martin Harrysson | Martin Harrison | McKinsey; AI Engineer New York 2026 leadership talk |
| masked importance sampling |  | MIS; token-wise off-policy correction in async RL (Modal slide) |
| Mastra | Master | TypeScript agent framework |
| Math-Verify | math verify | Hugging Face library for math answer extraction (spelling inferred) |
| matplotlib | pipe plot lib | Python plotting library (loss curves) |
| Matrix Synapse | Matrix server | Matrix chat server; WAN-exposed in Stephen Chin's home lab demo (answer card) |
| Matt Carey | Matt | Cloudflare engineer on MCP and agents (description) |
| Matt Dailey | Matt | Ref CEO and founder; velocity sickness talk (World's Fair 2026) |
| Matt Pocock | Matt Percot, Matt Puk | AI Hero, mattpocock/skills |
| mattpocock/skills | macpocockskills, papago skills | Matt Pocock's skills repository on GitHub |
| Max Kanat-Alexander | | Capital One principal software engineer; disposable vs durable software talk |
| max-num-batched-tokens | max number of batch tokens, match the number of batch tokens | vLLM flag: token budget per scheduler step (Runpod demo) |
| Maxime Labonne | Maxim Labonne | Liquid AI; training frontier small models talk (April 2026) |
| Maximilian-David Rumpf |  | SID.ai founder and CEO; RL for search talk (World's Fair 2026) |
| MaxRL | Max RL | RL algorithm supported in prime-rl (Will Brown slide) |
| MBARI | Embari | Monterey Bay Aquarium Research Institute (Roboflow customer) |
| MBPP |  | Mostly Basic Python Problems, a code-generation benchmark |
| McKinsey | | McKinsey & Company, consultancy (Harrysson, Dixit, Khatana talk) |
| MCP | MC, MCQ, FCP, NCP, MCV ("MCV servers"), speak ("speak credentials"), MCB, MCB, NCB, NCP (Lowin), MVP servers | Model Context Protocol (Patrick Debois talk) |
| MCP Pacemaker | MCP Peacemaker, FCP pacemaker, NCP pacemaker | Girish Konda's supervised MCP bridge |
| MCP UI | MCPUI | Earlier name for MCP Apps (server-rendered UI over MCP) |
| mcp-lambda-handler | MCP Lambda handler | Mike Chambers's library for serverless MCP servers on AWS Lambda (slide) |
| megakernel | mega kernel | One GPU kernel for a whole forward pass |
| memory store | memory sort | Phrase: an Oz agent's fact store (Suraj Gupta) |
| mentions_ticker | mention sticker | Code evaluator name in Laurie Voss's Arize workshop |
| Mercor | Remarque, Mercari | AI training-data vendor (inferred; Sean Cai, July 2026) |
| merge queue | merge Q, merge cues | Serializes merges to main |
| merge risk | merge risk two | Qodo term (slides) |
| merge to main | merge domain | |
| Merkle tree | | Hash tree; Cursor compares them to reuse a teammate's codebase index |
| Merve Noyan | Marv, Murvey, Murva | Hugging Face machine learning engineer (llama.cpp, small VLMs) |
| Mesos | msos | Apache cluster manager (Meta talk on orchestration eras) |
| meta loop | metal loop | Dru Knox's third loop of harness engineering (inner, outer, meta) |
| METR | MER, Meter, meter plot, meter tasks, meter scoring (Joel Becker session) | AI evaluation organization; its developer productivity study |
| Michael Davis | David | JPMorgan Chase Global Chief Security Architect; called "Davis" on the panel |
| Michael Hablich | Michael Hablich | Chrome DevTools product manager at Google (description) |
| Michael Hunger |  | Neo4j; co-author of "GraphRAG: The Definitive Guide" |
| Michal Cichra | Mikuel | Safe Intelligence engineer (title) |
| micro-block scaling | microlock scaling | NVFP4: one FP8 scale per block of 16 values |
| micro1 | micro one | AI data company; LongExtractionBench (browser tab) |
| Microsoft Entra | Intra | Microsoft's identity provider (Entra ID); no XAA support in April 2026 |
| Microsoft Foundry | Foundry | Microsoft's model hosting and evaluation platform (formerly Azure AI Foundry) |
| microVM | micro VM | Lightweight VM used as an agent sandbox; one per GitHub Ace session |
| mid-training | pre-training | Training stage between pre-training and SFT; Liquid AI doom-loop slide says "Midtraining" |
| middlewares | middleares | Gateway middleware chain (Uber model gateway slide) |
| midwit meming | mid-whip miming, midwit meme | Phrase: over-tuning your workflow instead of working (Charlie Holtz, inferred) |
| Miguel González Fernández |  | Browserbase tech lead, agent platform; Universal Verifier talk |
| Mike Krieger | Mike Krieger | Instagram co-founder; Anthropic CPO, then Labs IC (title) |
| Mike Spitz |  | PFF CTO (AI Engineer Europe 2026) |
| Mikhail Parakhin | Mikuel Parakin | Led Bing when Sydney emerged (name inferred) |
| Miles |  | Open-source RL framework Modal's recipe is built on |
| Millennium Management | Millennium | Hedge fund (Brian Lewis) |
| Mindmakers | Mind Makers | Adaptive-learning company of Alejandro Vidal (description) |
| mini-sglang | mini SGA | Small reference implementation of SGLang (Frye slide) |
| mini-SWE-agent | Mini Sweep Agent, minisu agent, mini suite agent | Minimal research coding-agent harness; minimal SWE-bench agent (GEPA gskill slide) |
| MiniMax | Miniax, Min Max | Chinese model provider |
| MiniMax M3 | Minimax | Open-weight model on FriendliAI's stack slide (July 2026) |
| MiniMax Sparse Attention | Minimax pass attention, Min Max Fast Attention, this part attention | MSA; MiniMax M3's index-plus-sparse attention for 1M context |
| MiniMax-01 | Minimax 01 | Earlier MiniMax model, 10M-token tasks |
| MiniMax-M1 | Minimax M1 | Earlier MiniMax model, 10M-token tasks |
| Minion |  | Uber's cloud coding agent (singular; unrelated to Stripe Minions) |
| Mistral 7B | ML 7B, Mistl 7B, mist 7B, Mistful 7B | Small open model used in inference workshops (slide) |
| Mistral Large 3 | Mr. Owl ("Mr. Owl got one out of three") | Mistral AI model in Pamela Fox's model-swap workshop |
| MIT NANDA |  | MIT project behind The GenAI Divide report (2025; 95% of pilots without P&L impact) |
| Mitchell Troyanovsky | Mitch | Basis co-founder; behavior specs, forking, simulations (title, slide) |
| Mixedbread | Mix Bread, mixbride, mixbr, Mix bread, Mixbread | Retrieval company; Mixedbread Search (multimodal) and Searcher Agent (slides) |
| Mixpanel | mixpan | Product analytics service (slide logo) |
| ML Drift | ML drift | Google GPU inference library with JIT shader generation, under LiteRT (slide) |
| MLCR |  | Medical Long Context Reasoning benchmark, Wisedocs with Artificial Analysis (slide) |
| MLE-Bench | MLEBench | Machine-learning engineering benchmark |
| MLflow |  | Open-source ML and GenAI lifecycle tool (Databricks); LLM judges over traces |
| MLPerf | MLPF | MLCommons benchmark suite (slide) |
| MMLU | MLOU | Knowledge benchmark (slide) |
| moats | modes | Phrase: "build their moats" (Vincent Weisser) |
| Modal | model ("model has an amazing CLI", inferred), Model (Cline slide), Model (Harithas, sandbox providers) | Serverless GPU cloud; CLI for renting GPUs on the fly |
| model calls | model cores, motor cores | Phrase: LLM calls in an agent task (FriendliAI slide) |
| model routers | model routed models | Phrase: Warp custom model routers (Suraj Gupta) |
| ModernBERT | modern bird, modern BERT | Answer.AI encoder model (8,192-token context) fine-tuned as a guardrail classifier (title) |
| molab | Moab, MOLAB | marimo's hosted notebook service with free GPUs (frame URL molab.marimo.io) |
| Moltbook | Mopbook | Social network for AI agents (m/ subforums) where Kaggle SAE results spread (spelling inferred; Kang/Aaron talk) |
| MonkeyType | Monkey Type | Instagram's runtime type-collection tool (inferred) |
| monorepos | monor repos | Phrase (Uber talk) |
| Monty | a monty | Sandboxed interpreter named as a code-mode execution environment (inferred; Soria Parra) |
| Monzo | Mondzo | UK digital bank; Agent Chip talk (AI Engineer New York 2026) |
| Mooncake | moon cakes | KV-cache-centric disaggregated serving system from Moonshot AI (inferred; CoreWeave talk) |
| Moonshine | moonshine | Small open ASR model family; LiteRT-Torch example (slide) |
| Mosaic AI |  | Databricks AI tooling for building and tuning LLMs |
| Move 37 | move 37 your work | AlphaGo's unexpected move; "We're not paid to Move 37 someone's close" (Troyanovsky slide) |
| Mozhgan Kabiri Chimeh | Moska Gabricima | NVIDIA developer relations manager; DGX Spark benchmarking talk (title slide) |
| MTEB | MTAB | Massive Text Embedding Benchmark (inferred; Yuval Belfer talk) |
| MTP |  | Multi-token prediction; SGLang + MTP vs TensorRT-LLM on B200 (SemiAnalysis slide) |
| multi-agent harness | multimodal harness | Phrase (inferred; Jediah Katz on Cursor's browser run) |
| multi-model | multimodal (when multi-model is meant) | "Build for multi-model", Notion's model-agnostic playbook (slide) |
| multi-part prompt | multi-art prompt | Phrase (DeepSWE finding on Claude) |
| multi-teacher on-policy distillation | multi-teer on policy distillation | Post-training stage (slide "Multi-Teacher OPD") |
| multi-tenant | multi-tenented, multi-tenency | Phrase: multi-tenant isolation in the AgentCore runtime (Mike Chambers) |
| multiagent_20261001 | multi-agent 2026-10-01 | Claude Managed Agents multi-agent config type that enables Flows (slide) |
| MuZero | mu0ero | DeepMind's model-based RL successor to AlphaZero |
| MXFP4 | MX FP4 | Microscaling 4-bit float format (gpt-oss weights) |
| Mythos | mythos, cloud mythos, Metis (inferred), Myth Mythos | Anthropic frontier model or model class ("Mythos class models"; Lance Martin, Robert Brennan) |
| N+1 query | N plus1 query | Database anti-pattern; more common in Cursor background-agent PRs (Greptile data) |
| n8n | NA10 | Workflow automation tool (inferred) |
| naive load balancer | knife load balancer | Phrase (video description, FriendliAI talk) |
| Naman Ahuja | Naman Auja | Meta inference infrastructure engineer (World's Fair 2026) |
| named entity recognition | name entity recognition | NER; PII detection with regex (Sandipan Bhaumik slide "NER + regex") |
| Namespace |  | Build and CI compute infrastructure company |
| nano-vllm | Nano VLM | Small reference implementation of vLLM (Frye slide) |
| nanochat | nano chat | Karpathy's ChatGPT-clone training pipeline |
| nanoGPT | nano GPT, NanoGPT | Karpathy's minimal GPT-2 training repo |
| NarrativeQA | narrative QA | Question answering over novels; retrieval benchmark (Yuval Belfer slide) |
| Nathanael Weill | Nathaniel | Leads an AI agents team at Air Canada; "How to Test AI Agents When No Benchmark Exists" (title) |
| NATS JetStream | NAT, Jetstream NAT | Streaming system (inferred) |
| Navier-Stokes | Nav your Stokes | Fluid-dynamics equations, a millennium problem (Anthropic Flows workshop Q&A) |
| NCCL | nickel | NVIDIA collective communication library, used for KV sharing (inferred) |
| nDCG | NDG | Normalized discounted cumulative gain, ranked-list IR metric (slide `nDCG@10`) |
| NeMo Gym | Nemo Gym | NVIDIA RL environment tooling |
| NeMo RL | Nemo RL | NVIDIA RL training library |
| NemoClaw | Nemo claw, Neimoclaw | NVIDIA sandboxing plugin and security layer for OpenClaw |
| NemoGuard |  | NVIDIA content-safety model (llama-3.1-nemoguard-8b-content-safety) |
| Nemotron | Neimatron, Neatron, Neotron, Neumotron, Nematron, NeMo Triton, Eleutheron (inferred) | NVIDIA open model family with open data and recipes |
| Nemotron 3 Ultra | neatron 3 ultra, Neimatron ultra | NVIDIA 550B open model; 30 tok/s on four DGX Sparks |
| Neo4j | Neo Forj, Neoraj, near forj, Neoforj, NearJ, doj, ne4j | Graph database company; Cypher query language; GraphAcademy |
| neo4j-graphrag | graph rag for Python | Neo4j GraphRAG Python package; SimpleKGPipeline (description) |
| Neocarta | Neoarta, Neo Carter, Neil Carta, NeoAR Carta | Neo4j Labs metadata-graph semantic layer over warehouses (spelling inferred) |
| neocloud | Neo Clouds | GPU cloud provider outside the hyperscalers |
| NeurIPS | Nurips, Nurups | ML conference |
| NFCorpus | NF Corpus | BEIR retrieval benchmark dataset (nutrition and medical) |
| Nicholas Arcolano |  | Jellyfish head of AI and research (AI Engineer NYC 2026) |
| Nicholas Carlini | Nicholas Carini, Carini | Anthropic researcher; agent-built C compiler (Feb 2026) |
| Nick Nisi | | WorkOS DX engineer; Case harness; nicknisi |
| Nico Albanese | Nico Albaneze | Vercel AI SDK team; Give Your Agent a Computer workshop (AI Engineer Europe 2026) |
| Nikhil Benesch | Nick Hill | turbopuffer CTO; permission-aware search talk with Bridgewater (AI Engineer New York 2026) |
| Nikhil Harithas | Nikhil | Factory head of forward deployed engineering (AI Engineer NYC 2026) |
| Nikunj Kothari | Nikunj | Investor whose tweet on lab eval numbers Ara Khan cites (slide) |
| Nils Graef | Niels Graf | FlashNorm co-author and creator |
| Nina Žižakić |  | In The Pocket AI engineer; payment-rulebook RAG talk (2026) |
| Nishant Gupta | Nishan Gupta | Meta training and inference efficiency infrastructure (World's Fair 2026) |
| noisy neighbor | noise enabled, noisy enable | Phrase: shared serverless capacity slowed by other tenants (CoreWeave) |
| NotebookLM | Notebook LM, notebook elements | Google research notebook product |
| Notius Labs | Notius | Chris Lovejoy's company (title) |
| Nouha Dziri |  | Cohere senior research scientist; agent-team cost talk (Nov 2026) |
| Nous Research | news research | Lab behind Hermes; post-trains for its own harness (inferred) |
| npm package | NBN package | Phrase (Steinberger talk) |
| npx skills | MPX skills, impact skills, MPX evals | Installer CLI for skills.sh (vercel-labs/skills); "MPX evals" in the Arize workshop is probably an npx installer of Arize skills |
| Nsight Systems | NSI systems | NVIDIA system-wide profiler (inferred, Frye) |
| Nubank | New Bank, new, Nu | Latin American digital bank; AI support agents (slide logo) |
| NVFP4 | VFP4, NVFB4, NV4 | NVIDIA 4-bit floating-point format for Blackwell (inferred; David Abitbol) |
| NVIDIA OpenShell | Open Shell (inferred) | NVIDIA sandbox project for agents (Arceo) |
| NVMe | NVME | SSD interface; turbopuffer's disk cache tier (slide) |
| Nx | NX | Monorepo build platform by Victor Savkin |
| Nyah Macklin | Ny Mlin, Nia | Neo4j senior developer advocate; GraphRAG workshop (World's Fair 2026) |
| o1 | 01 | OpenAI reasoning model (late 2024) |
| o1-preview | 01 in preview | OpenAI reasoning model (2024) |
| o3 | '03 | OpenAI reasoning model (Diogo Almeida slide) |
| o4-mini | 04 mini, O4Minnie | OpenAI model; WebJudge backbone (Universal Verifier slide) |
| oaiusercontent.com | open AI user content.com | OpenAI's sandbox domain for user and app content (frame) |
| OAMP | Oracle Agent Memory Package | Oracle AI Agent Memory Package (slide); `oracleagentmemory` |
| OAuth | all of (inferred), Olaf, ooth, OAF | Authorization framework; "use of OAuth, kind of dynamic credentialing" (Kamil Potrec, context) |
| object storage | obic storage | Phrase: S3, GCS, Azure Blob (turbopuffer slide) |
| OCI Generative AI | OCI the generative AI service | Oracle Cloud managed inference service |
| Octopus Energy | Octopus | UK energy company named beside Klarna and Shein as fast movers (inferred, Accenture talk) |
| Octoverse |  | GitHub's annual report; 2025 edition put TypeScript first by contributors |
| off-by-one error | one-off error (inferred) | Bug class; Claude models produce more of them (Daksh Gupta) |
| OJ | | Lovable's open-source Rust rewrite of Vite (github.com/lovablelabs/oj; slide) |
| Okta | Octa | Identity provider; first to support Cross-App Access (slides) |
| oligopoly | igopoly | Sachs on the two or three frontier labs |
| Olive Song | Olive, Alif | RL Lead at MiniMax |
| Oliver Kennon | Oliver Cannon | SemiAnalysis research analyst (AI Engineer New York, Oct 2026) |
| Ollama | Volama, Olama, a Lama, Olaf's | Local model runtime (Parth Sareen) |
| OLTP | OOLTP | Online transaction processing; Legora's Postgres workload (slide) |
| Omar Alhait |  | Reducto founding engineer (title) |
| Omni MCP |  | Uber's single MCP that discovers and invokes any MCP behind its gateway |
| Ona | Owner | Dev-environment and background-agent platform |
| Online-Mind2Web | online minor web | Web-agent benchmark with LLM judge (slide OM2W) |
| OOXML | OXML (inferred) | Office Open XML, the Word and PowerPoint file format |
| open-weight models | open rate motors, openw rate motor, openweight motors | Phrase (FriendliAI slide); "motor" for "model" throughout |
| OpenAI | Open AR | Model provider; also OpenAI Agents SDK |
| OpenAPI | OpenAI open API | API description format (formerly Swagger) |
| OpenClaw | Open Claw, open cloud, open claws, open claw craze, open claw (Jason Liu workshop), OpenClow, Open Cloud Foundation, open glove foundation (Steinberger talk), open clock, open clause, open cloud agent | Open-source personal-assistant agent that runs on your own computer |
| OpenCode | open code, open code and co-, Open Code, open code model router, Open Codex (unclear, Revolut talk) | Open-source coding agent harness; WorkOS Horizon runtime |
| OpenCompute | open compute | Factory's compute layer for agents in the customer cloud (to be open-sourced) |
| OpenEnv | Open Ended, Open Env | Environment/taskset format integrated by verifiers (slide) |
| OpenHands | Open Hands | Open-source coding agent and agent platform; Agent Canvas (Robert Brennan) |
| OpenInference | open inference, imprints (inferred) | Arize's tracing/instrumentation package |
| OpenMDW | Open MDW, open MDW | Open model, data, weights license adopted by Nemotron and Trinity |
| OpenProse | Open Pros, OpenPros, Open Process, open prose | Markdown programming language for agents (Dan Barrett) |
| OpenRAG | open rag, OpenRag | IBM's open-source RAG distribution; name confirmed by the README on screen in Tejas Kumar's evals talk |
| OpenRouter |  | Model-routing API used for the judge and reflection models (notebook) |
| OpenSearch | open search | Search engine under OpenRAG (README badge in Tejas Kumar's evals talk) |
| OpenSpec | Open Spec | Spec-driven development framework |
| OpenSpiel | open spiel | Game framework for RL; Kaggle Game Arena harness |
| OpenTelemetry | open telemetry, Otel, Hotel (OTel) | Observability standard, abbreviated OTel; logs for audits (Revolut) |
| OpenThoughts-Agent |  | Laude Institute agent project (description) |
| OPSD | OP SD | On-policy self-distillation (Will Brown slide) |
| optimize_anything | optimize anything | GEPA library API for optimizing any text artifact against an evaluator (slide) |
| Optuna | Optina | Hyperparameter optimization library (GEPA slide) |
| Opus 4.5 | Opus 45, Opus 4 5, Obas 4.5, Cloud Ops (inferred, Mike Spitz) | Claude model (November 2025) |
| Opus 4.6 | Opus 46 | Claude model (Jack Cable's smart-contract example) |
| Opus 4.8 | opus 4.8, Opus 4.08, Opus 48, office 4.8, Opus 48 (Ford Prior) | Claude model in FriendliAI's cost comparison (slide "Anthropic/Opus-4.8") |
| Opus 5.5 | Opus 55, Opus 5 5, O best 5.5, Ovis 5.5, Obis 5.5 | Claude model (September 2026) |
| ora | Aura, or | Agentic-web research lab (ora.ai): readiness benchmark, journey, directory (slide) |
| Orbs | orbs | Amp's cloud agents; Orbs tab in project settings (Quinn Slack slides) |
| OrbStack | orbstack | Docker and Linux VM tool for macOS |
| Orca | orca | FriendliAI's serving research that introduced continuous batching; not the Orca agent IDE |
| orDie | or die | Effect operator that turns a failure into a defect (crash); a migration shortcut (Justin Poehnelt slide) |
| oRPC | RPC | TypeScript RPC framework (Kyle Mistele slide) |
| Osmantic | Osmotic | Ahmad Osman's company; ODS and the Portal harness (slides) |
| OSWorld | OS World | Computer-use benchmark |
| OTel | hotel, open dialogue (inferred, AT&T models), an hotel ("from an hotel perspective", Michael Davis) | OpenTelemetry ("OTel traces"); also AT&T's OTel and OTel 2.0 telco models (Featherless slide) |
| otel-cf-workers | hotel library | OpenTelemetry library for Cloudflare Workers whose OTLP exporter left fetch bodies unconsumed (Ramp Inspect bug, Zach Bruggeman slide) |
| OTLP | OTOP | OpenTelemetry protocol, trace export to Phoenix (Xander Song) |
| OutRival | OutReval, OutRrival | Company running phone, text and email digital workers |
| over-calibration | overc calibration | Guardrails that trigger too often (SonderMind talk) |
| over-fencing | over fencing | Steve Yegge: a factory that rules itself into doing nothing |
| P99 | P9 9 | 99th-percentile latency |
| PACELC | PAC LACK | Consistency/latency trade-off theorem |
| packwerk | packwork | Shopify Ruby boundary checker; listed as a loop sensor (Kyle Mistele slide) |
| PagedAttention | page detention | vLLM's paged KV-cache allocation (slide) |
| Paige Bailey | Paige | Google DeepMind; author of the Kaggle Benchmarks XKCD-to-SVG task (slide) |
| Palak Agarwal | Ple | Reducto developer relations lead (title) |
| Palantir | palunt | Phrase: "a Palantir for my personal life" (inferred) |
| Pamela Fox |  | Microsoft principal cloud advocate (model-swap workshop, World's Fair 2026) |
| paralegals | party goals, parallel (inferred) | Law-firm research assistants; Clavié's model for searcher agents (slide) |
| Parameter golf | parameter golf | OpenAI ML-research benchmark, val_bpb (Lance Martin slide) |
| Pareto | paro, paro curve, parade, parto, perimeter ("perimeter frontier"), paral, PTO | Pareto front or efficiency (cost vs score plots) |
| ParseBench |  | LlamaIndex's enterprise document-parsing benchmark (parsebench.ai) |
| Parth Asawa | Partasawa | UC Berkeley PhD student; Continual Learning Bench (World's Fair 2026) |
| Parth Sareen | Par | Ollama engineer (Compression at the Edge panel) |
| Parv Khatri | Pearl, Perv, perv, pop | SAP senior software developer; admission-control talk with Harshul Jain (description, slide) |
| pass@k | pass at K | Eval metric; Uber uses it for pass rate by retry iteration k |
| pass^k | pass to the K, pass to the power of K | Eval metric: all k trials succeed; falls as k rises |
| PAT | bot token (inferred) | Personal access token (Keycard slide "PAT · .env") |
| path traversal | pass traversal | Attack class |
| Patrick Debois | | Speaker at Tessl; concurrent delivery (concurrent.cd) |
| Paul Bakaus | PBA Aus (handle pbakaus) | Renaissance Geek, Inc.; author of Impeccable |
| Paul Iusztin | Paul Yushin | Founder of Decoding AI; co-author of the LLM Engineer's Handbook; AI research OS workshop |
| Paul Solt | Paul Paul thought | Developer whose Codex Chief of Staff workflow Steinberger showed |
| Paxos | paxas | Consensus protocol turbopuffer writes avoid (inferred) |
| PD disaggregation | PGD zag, PD disagulative | Prefill/decode disaggregation in inference serving (slide) |
| pdfplumber | PDF plumber | PDF library keeping character positions (Soal Labs) |
| Pedro Lopez | Pedro | Airbyte software engineer; CLIs for agents talk (title) |
| Peking University | PKing University | Multi-pass code review study (Laurie Voss talk; inferred) |
| penicillin | penicellin | Chalef's provenance example fact |
| per-layer embeddings | per-embedding table, parlayer embedding table, PL tokens | PLE: Gemma 4 E2B/E4B per-layer 256-dim embedding tables kept in flash |
| Perceiver | perceivable | Learned-query cross-attention bottleneck design, as in Baseten's STILL (inferred) |
| Perfetto | peretto | Trace viewer for profiler traces (inferred, Frye) |
| Perl | Pearl | Programming language |
| Perplexity WANDR | the Perplexity benchmark | Benchmark on the Gemini 4 Carbon launch slide |
| Peter Werry |  | Unblocked founding engineer; relational context engine talk (World's Fair 2026) |
| PFF |  | Pro Football Focus, sports-data company (Mike Spitz) |
| pg_trgm | PG TRGM | Postgres trigram extension (Soal Labs) |
| pgvector | PGVector, PG vector | Postgres vector extension; seed store in the CrabRAG demo (screen) |
| Phabricator | Fabricator | Code review tool Uber is migrating off (uReview talk slide) |
| pharma | farmers, former (domain) | Pharmaceutical industry, in "top pharmas", "pharma domain" (ZS Associates talk) |
| Phil Hetzel |  | Braintrust head of solution engineering; eval maturity levels talk (AI Engineer Europe 2026) |
| Phil Nash | Ash, Tom Nash | IBM developer relations engineer; OpenRAG talk (title, slide) |
| Philipp Schmid | Philip | Google DeepMind Staff Engineer (July 2026), Member of the Technical Staff (Nov 2026); philschmid.de |
| Phoenix | Fenix | Arize Phoenix, open-source observability and evals platform |
| phoenix-otel | Phoenix hotel | `@arizeai/phoenix-otel` tracing setup package (slide) |
| Pi | Py, PyCoding agent, PyAutoResearch, pie, Pyre, PyExtension, by ("Codex by and Cloud Code", Latré), makes by (inferred, mimics Pi) | Earendil's coding agent; "Pi coding agent", "Pi autoresearch" plugin |
| PII | PI (in "PI information") | Personally identifiable information; masked before traces are stored (Langfuse demo) |
| Pinakes | pin case, pakis | Callimachus's catalogue of the Library of Alexandria (Clavié slide) |
| Pinterest | Pentress | Cited as fine-tuning open models in-house (Modal talk) |
| PlanetScale | Planet Scale | Database company; query reports as factory trigger |
| Playwright | playright | Browser-automation library |
| Playwright MCP | Playwright MTP, Playwright and MCP | Browser-automation MCP server |
| pnpm | PMP | JavaScript package manager (inferred) |
| pnpm-lock.yaml | P N P M lock, PM PM Loic | pnpm lockfile |
| PocketOS | Pac-Man ("Pac-Man style incident", inferred), Pocket OS | Company whose founder lost data to an agent (Livingstone) |
| pod | part | GPU pod in cache-aware routing (FriendliAI slide) |
| PoisonedRAG | poison rack | Paper (2025) on poisoning a few chunks of a RAG knowledge base (Diego Carpintero slide) |
| Poisson process | poison process | Arrival pattern for benchmark request scheduling (context) |
| Poke |  | Consumer AI assistant (Interaction Company of California) whose memory Shlok Khemani analyzed |
| PokéAPI | Poké API, Google API | Pokémon REST API (Thariq Shihipar demo) |
| Polygraph | poligraph | Nx's agent-agnostic meta harness for multi-repo sessions (trypolygraph.com) |
| pooled embeddings | pull this together | Gemma 4 vision: 3x3 patches pooled into one soft token (slide) |
| Poolside | pool side, Poolside AI | Coding-model company; uses Harbor for training evals |
| portfolio allocate | portfully allocate | Ara Khan's phrase for bucketing benchmark failures (description) |
| post-condition check | post condition check | Tool-specific check after a step (message delivered? record exists?) (ZoomInfo) |
| post-train | post rate, post string (inferred) | Verb: "post-train on your harness" (Vincent Weisser) |
| post-training | pre-training | Heard as "pre-training" in Maxime Labonne talk where slides say post-training (08:34) |
| Postgres | Postgress, post-race (inferred) | PostgreSQL; Legora's multi-tenant search store before turbopuffer (slide "PG") |
| PostHog | post-hoc, postal, Posthog, Post Hog, postfog, Postto, postto hog, post hoc | Product analytics platform; self-driving (Alex Lebedev) |
| PostHog Wizard | post hog wizard | PostHog's agentic install CLI |
| PostToolUse | post tool use | Hook event after a tool call (Claude Code, Codex) |
| poteto | potato, Potato on X, probably potato | Lauren Tan's handle; also "the poteto pyramid" |
| Prakhar Dixit | Prakhar | McKinsey; agentic PDLC four shifts (AI Engineer New York 2026) |
| Prasenjit Sarkar | Prasanjit Sarkar | Sonar technical product marketing; LLM code-quality leaderboard talk (AI Engineer Europe 2026) |
| PRD | PRDS | Product requirements document; plural PRDs |
| Prefect | Prefix | Orchestration company of Jeremiah Lowin (FastMCP) |
| prefill | preferring, pre-filled ("pre-filled kernels", AI21 talk), prefield | Phrase: "stop prefilling" (inferred; prompt caching) |
| prepareStep | prepare step | AI SDK hook that runs before every step |
| PreToolUse | pre-tool use, pre-tool who use | Hook event before a tool call; can deny it |
| Prime Agent | | Prime Intellect's open-source coding and research agent (slide) |
| Prime Intellect | Primed and Loaded, prim and elect, Prim and Elect, Primer and Elect, Primer AI, Prim Indelec, Primin Electin | AI research infrastructure company; verifiers, prime-rl, Lab |
| prime-rl | Primed RL, Primary L, Primer RL, Primaril, primary RL, Prim Rels, Primerl, Prime RL | Prime Intellect's async RL trainer |
| Priscila Andre de Oliveira | Priscilla | Sentry senior software engineer (title) |
| Prism |  | llm-d UI for sharing benchmark workloads and results (slide) |
| PRODUCT.md | product MD | Impeccable's product-strategy file (audience, goals) |
| ProgramBench | program bench | Benchmark: rebuild a program from a runnable binary and docs (Nouha Dziri) |
| prompt injection | problem injection | Attack class |
| promptfoo | Prompt foo | Open-source eval and red-team tool (JavaScript) |
| PromptQL | promqql, PromQL, founderql | Tanmai Gopal's company; shared-context AI |
| proposition (FlashNorm) | pre-position | FlashNorm's three numbered rewrites |
| prose | pros | poteto's pyramid layer: rules, skills, AGENTS.md |
| prose run | pros run | OpenProse command that executes a program |
| prose write | pros write | OpenProse command that drafts a program from a request |
| provably correct | probably correct | Phrase |
| Prove2Me | to me, prove to me | Domain-specific harness for Claude proofs in Lean (Lance Martin slide) |
| provenance | provenence | Tracing how an artifact was built and from which sources |
| provenance tagging |  | Labeling data with where it came from so it cannot act as instructions (Rybka slides) |
| pstack | P-stack, potato stack, P stack | poteto's agent plugin |
| pull request | poll request, polar request, poll requests | Phrase |
| PXI | Pixie | Arize Phoenix's server-side agent (frames "Ask PXI", "PXI MODEL"; pronounced Pixie) |
| Python plumbing | Python plumping | Phrase (Philipp Schmid slide) |
| PyTorch | pietorch | Deep learning framework |
| Q Developer | QDV, QE | Amazon Q Developer; the AWS org Kiro was funded from (inferred) |
| QAT | qat, Q8 at (inferred) | Quantization-aware training |
| Qdrant | Quadrant | Vector database (slide) |
| Qiagen | Quagen | Company in Exa's acquisition-prediction game (transcript, slide) |
| QLoRA | Q Laura, Qura | Quantized LoRA fine-tuning (Tim Dettmers) |
| QMSum | QM sum | Meeting-transcript summarization/QA benchmark (Yuval Belfer slide) |
| Qodo | Coder, Coto | AI code review company (slides); not the Coder company |
| QuantumBlack | Quantum Black | AI by McKinsey (Imad Touil) |
| queue age | QH | Admission signal: how long the oldest request has waited (slide) |
| Quinn Slack | Quinn | Amp CEO, former Sourcegraph CEO; "Quinn" alone is also a Qwen mishearing |
| Qwen | Quinn, Quen, Gwen, quan ("quan or phi"), coins ("coins 3.5"), Quenes, Quince, Queen, Kuwant ("Kuwant at the moment"), QN, Q1 ("Q1 3.6"), Quentin, Quentyn, quant ("quant 3.8"), Quinn 3.6 | Alibaba open-weight model family (inferred) |
| Qwen 3.5 4B | quen 3.5 the four parameter for billion parameters | Alibaba model compared with GPT-4o on an iPhone |
| Qwen 3.6 27B | coins 3.6 6 27 billion, Quince 3.6 27, 6 27 billion parameter | Alibaba model run on RTX 3090s (Ahmad Osman) |
| Qwen3 8B | quen 38B | Alibaba model in Baseten's DFlash benchmark (inferred) |
| Qwen3-0.6B | quant 0.6, quen 6b, Qwen 3 6B | Alibaba small model in the LiteRT-Torch export example (slide) |
| Qwen3-235B-A22B | 3235 | Qwen MoE model; FinQA baseline (Snorkel slide) |
| Qwen3-8B | Quen 38B | Small Qwen model (GEPA, Snorkel talks) |
| Qwen3-Embedding-0.6B | Queen 3 embedding 0.6B | Qwen embedding model run on Ollama (OpenRAG demo) |
| Qwen3.5 | Gwen 3.5, Gemma 2.5, quen 3.5, quant 3.5 | Alibaba model generation; Qwen3.5-0.8B (Liquid AI slides) |
| Qwen3.6-35B | Qwen 3.6 35B of the MoE, Clean 3.6 | Qwen MoE model trained with RL by Modal |
| Qwen3.8-Flash-Next | Quince 3.8 Flash Next | Alibaba MoE, 125B total / 6B active (Osman slides, Nov 2026) |
| r's in strawberry | hours in strawberry | Phrase: letter-counting test for LLMs (context) |
| r/badUIbattles | bad UI battles | Subreddit of deliberately terrible interfaces (Diogo Almeida slide) |
| r/LocalLLaMA | local lamb subreddit, local lama | Subreddit for running models locally |
| Radiant Shaders | radiant shaders | Paul Bakaus's shader library |
| radix tree | radics tree, red x tree | Compressed prefix tree; SGLang RadixAttention prefix caching (slide) |
| RAG | Rock, rag vector database, rug, Rec, rack, the rug | Retrieval-augmented generation; "RAG applications" (Philipp Schmid talk) |
| RAG pipeline | web pipeline | Phrase (Lyft flywheel slide) |
| Raghav Saboo | Ragav | DoorDash staff ML engineer, search and personalization (title) |
| Raindrop |  | Agent production-monitoring vendor (raindrop.ai); signals, self-diagnostics, trajectories |
| Rajat Shah |  | Netflix staff software engineer, AI platform; performance agents talk (World's Fair 2026) |
| Rajkumar Sakthivel | Raj | Tesco; Code Context Engine co-creator (title) |
| Ralph loop | RALF loop, rough loop, route loop | Geoffrey Huntley's loop technique |
| Ramp Inspect | inspect, an Inspect | Ramp's background coding agent; sold at inspect.com (Zach Bruggeman) |
| rank_constant | rank constant | RRF knob in Elasticsearch, default 60 (slide) |
| Raphael Kalandadze |  | Co-founder and CTO of Wandero AI; operational agents talk (July 2026) |
| Rashin | Rashene, machine | Name in Werry's identity-resolution example (login rasharab) |
| Raymond Weitekamp |  | OpenProse; built run.prose.md |
| RBAC | our back, R back, Rback, air bag, rollback access control | Role-based access control; eval-platform requirement with data masking (Hossein Niazmandi slide) |
| Rc<RefCell<i32>> | RC RefCell i32 | Rust single-thread shared mutable type, not Send (Szoke demo) |
| RDMA | audio mate | Remote direct memory access; over Thunderbolt 5 between Macs in EXO clusters ("RDMA:ON" on screen) |
| re-chunking | rebungging | Phrase: re-chunk and embed changed documents at index export (George He, LlamaIndex; inferred from slide) |
| re-steer | restir | Phrase: steer a running loop again (Kyle Mistele) |
| re:Invent | reinvent | AWS annual conference |
| read tool | retool | Phrase: "a read tool, a write tool, an edit tool" (Philipp Schmid talk) |
| Read.Write.All | read write all | Over-broad default OAuth scope (Lewis slide) |
| readOnlyHint | readonly hint | MCP tool annotation for side-effect-free tools |
| Readwise |  | Highlight and reading-list service; a source connector in the AI research OS |
| REAP | reap quant | Expert-pruning compression of MoE models (inferred, Compression at the Edge panel) |
| rebundling | re-bumbling | Phrase: "roles are rebundling around ownership" (Addy Osmani slide) |
| reciprocal rank fusion | cross-rank merging, RF | RRF; fuses dense and BM25 rankings (description) |
| RecSys | Rexus | Recommender systems (World's Fair track name) |
| Red Hat |  | Open-source software company (IBM) |
| Reducto | Redducto, Reduct, reductto, Redto | Document-processing company; Adit Abraham |
| ref.tools | Ref | Ref, documentation-context and decision-layer tool (Matt Dailey) |
| regex | rejects, reax | Phrase: "NER + regex" PII filters (Sandipan Bhaumik slide) |
| Reiner Pope |  | Lecturer on LLM inference math |
| Remotion | reotion, their motion (inferred) | React video framework; a skill in OpenAI's curated list (inferred) |
| renderers | renders | Prime Intellect's chat-template library |
| REPL | repple | Read-eval-print loop tool for programmatic tool calling |
| Replay Vision | replay vision | PostHog vision encoder over session recordings |
| Resy | Resi | Restaurant booking site; agent got its user banned |
| RetroDex | Retroex, retroex | Custom Codex UI built on the app server (Cooking with Codex); description spells Retrodex |
| Review Buddy | review buddy | Ramp's in-house code review agent built on Inspect's PR triggers (Zach Bruggeman) |
| Revolut | | European digital bank; self-hosted GLM for 2,000 engineers |
| RFC 8693 |  | OAuth 2.0 Token Exchange; task-scoped tokens with identity provenance (Rybka slide) |
| Richard Feynman | Dr. refinement (inferred) | Physicist credited with "explain it plainly" (Tejas Kumar evals talk) |
| rider | writer | Phrase: Uber rider leaving a stadium (slide "steers riders") |
| righttointelligence.org | right to intelligence.org | Open-source AI advocacy site (spelling inferred) |
| ripgrep | rip crap, rip grep, rip gp | `rg` search tool |
| RIVN | rivn, RIBN | Rivian stock ticker (Arize workshop frame) |
| RL training | error training (inferred) | Phrase: "use the traces to even do [RL] training" (Snorkel slide "RL / post-training") |
| RL-pilled | RLP build | Slang: convinced of RL's approach (inferred) |
| RLCD |  | Reinforcement Learning for Calibrated Decisions, TypeSafe AI's training branch (Diogo Almeida slide) |
| RLHF | RLF, ROF, RHF | Reinforcement learning from human feedback |
| rLLM | RLLM, R LLM, R and | Berkeley Sky Computing Lab framework for post-training language agents (slide) |
| RLOO | OOO | REINFORCE leave-one-out RL algorithm (rLLM slide) |
| rm -rf | RM RF, rim raf | Recursive force delete; "Sans Harness" slide |
| Robert Tibshirani | Robert Tipsarani | Statistician, co-author of the Elastic Net and glmnet |
| Robinhood | Robin Hood | Brokerage; data-platform PR reviewer agent (Chetas Joshi) |
| Roboflow | RobFlow | Computer-vision platform; Joseph Nelson |
| Roboto | robboto | Font named in the frontend-design skill's bans |
| Rocq | Rock | Proof assistant, formerly Coq |
| RoFormer | Reformer | Paper that introduced rotary positional encoding (RoPE); not the Reformer model (context) |
| Romain Huet | Homan, Roman | OpenAI Head of Developer Experience |
| ROUGE | Rouge | Text-overlap metric (Arize slide) |
| router replay | router re-place | Storing per-layer MoE routing per rollout for RL (Will Brown) |
| RTX Spark | RTX Park | NVIDIA platform in an ASUS ProArt laptop with 128 GB; Osmantic co-launched an inference engine for it (Osman slide, Nov 2026) |
| Rubin | Ruben, Reuben | NVIDIA Vera Rubin GPUs (Cognition inference tuning) |
| rubric | re-break | Grading criteria for an evaluator or LLM judge |
| rulebook | grammar book, booklet, brochure | Machine-translated captions in the In The Pocket talk |
| run.prose.md | run.pros.md, run.pros | OpenProse hosted app |
| RuneBench | Rune bench | Agent benchmark on RuneScape gameplay tasks, on Harbor (slide) |
| Runlayer | Run Layer | Agent gateway and monitoring vendor (title) |
| Runpod | RunPod | GPU cloud: pods and serverless |
| Rust | Russ | Phrase: "Rust backend" (heard "Russ backend") |
| Rust engineers | rest engineers | Phrase: "cracked Rust engineers", "all Rust projects are alike" (heard "rest") |
| Rustem Feyzkhanov | Rustam | Snorkel AI AI platform lead; agent simulations talk (World's Fair 2026); @ryfeus |
| RWKV | Arabic AI | Open model architecture project under the Linux Foundation (Eugene Cheah bio slide) |
| Ryan Ahern |  | Exa full-stack engineer; Snapshot backtesting workshop (AI Engineer New York 2026) |
| Ryan Carson |  | Untangle founder and CEO; manager-agent talk (AI Engineer New York 2026) |
| Ryan Dahl |  | Deno CEO, creator of Node.js (World's Fair 2026) |
| Ryan Lopopolo | Ryan the Populous, Ryan Leuppolo, Lopa Polo | OpenAI; harness engineering post (2026-02-11) |
| Ryan Marten |  | Laude Institute; builds Harbor, Terminal-Bench, OpenThoughts-Agent (description) |
| Rémi Louf |  | CEO of .txt; Agent Frameworks Considered Harmful talk (World's Fair 2026) |
| SaaS | SAS | Software as a service; "SaaS MCPs" (Uber slide) |
| Sachin Malhotra |  | Anthropic CI engineer; "Give the Agent a Budget, Not a Token" (World's Fair 2026) |
| SallyAnn DeLucia | Sally Ann | Head of product, Arize AI |
| sambal oelek | sambell Ole | Chili paste; query reformulation example (DoorDash slide) |
| SambaNova | sanova | AI chip company (context) |
| Samyok | Samuel | Cognition engineer behind the Devin-maintained Android app |
| Sandipan Bhaumik | Sandy | Databricks technical lead for data and AI; Production AI Playbook talk |
| Sara Hooker | Sarah Hooker | Author of "The Hardware Lottery" (Google Brain, then Cohere) |
| Sarah Guo | Sarah Quo | AI investor; essay on mergeability as a training signal (Laurie Voss talk) |
| Sarah Sachs |  | Leads AI engineering at Notion; Token Town keynote (World's Fair 2026) |
| Sarah Sanders |  | PostHog context engineer; Wizard and Warlock (World's Fair 2026) |
| Satya Nadella | Satcha Nadella | Microsoft CEO; "start with the eval that matters" (Shaw talk) |
| sauce | source | Phrase: "removed sauce, fails completeness" (Uber slide) |
| Saul Howard | Sol | Anterior VP of Engineering (World's Fair 2026) |
| sbx | SBX | Docker Sandboxes CLI: `sbx run claude` starts an agent in a microVM (Rowan Christmas) |
| scaled-down versions | scaled on versions | Phrase: "small models are not just scaled-down versions" (slide) |
| scheduler | auler, theuler | Inference-engine process that batches work onto the GPU (Frye slide) |
| schemaless | schemalist | Database without a fixed schema (document store) |
| SCIM | skim, skim syncing, skim provider | User and group provisioning standard; tailnet groups synced by SCIM (Guercio talk) |
| score centering |  | Drift correction in async RL (Modal slide, arXiv 2609.20807) |
| Scribe v2 | scribe V2 | ElevenLabs speech-to-text model |
| script validators | script evals or data | `script_validators` in Google DeepMind skill-eval YAML (Philipp Schmid slide) |
| script-src | script SRC | CSP directive for allowed scripts (slide) |
| SDLC | DLC iss (inferred) | Software development lifecycle |
| Sean Grove | Shawn Grove | OpenAI; "whoever writes the spec is now the programmer" |
| seccomp | set comp | Linux syscall filter (Abhishek Bhardwaj slide) |
| sed | said | Unix stream editor (slide `cat / sed`) |
| Seed-Coder | seed coder | ByteDance open code model family; base of Zeta2 (inferred) |
| Segment Anything 3 | segmented anything 3 | Meta's SAM 3 open-vocabulary segmentation model |
| Seinfeld | SciFeL, sign for | AI21's in-house trivia dataset over Seinfeld transcripts (Yuval Belfer slide) |
| self-incriminate | increment itself | Models' reluctance to report their own faults (Raindrop workshop) |
| self-preference bias | self-reference | LLM judge favoring text from its own model family (Tejas Kumar; description says "self preference") |
| semantic ID |  | Learned hierarchical item code used as a feature (DoorDash slide) |
| semantic_text | semantic text | Elasticsearch field type with bound inference endpoint and automatic chunking |
| SemiAnalysis | semi-analysis, Semi Analysis, semi analysis, some analysis | Semiconductor and AI-infrastructure research firm |
| semtools | sam tools | LlamaIndex semantic search CLI (inferred; Monigatti) |
| Senior SWE-Bench | Senior Sweet Bench | Snorkel's Harbor-native benchmark for agents under ambiguity (slide) |
| Sentry | century, Century | Error-monitoring service; Sentry triage agent demo (Suraj Gupta) |
| Seoul | soul | FriendliAI's second office (slide); Seoul National University (inferred) |
| SEP-1686 | SEP 1686 | MCP proposal adding asynchronous tasks (Lowin) |
| SERP | SER | Search engine result page; "SERP for agents" (Bergum slide) |
| server-sent events | service-side events, serverside events | SSE; HTTP streaming that Responses API WebSocket mode replaces |
| serverless API | serless API | FriendliAI Model API (inferred) |
| Sev2 | sev twos, self-tours | Severity-2 incident |
| SGLang | SG Lang, st lang, HG lang, SG link, SGLAN, SGA, SUAN, suang, sing, S lang, SD lang, SDG lang, SG Lang ("vLLM, SG Lang") | Inference engine |
| SHA | shard, shine | Git commit hash; "same repos, same SHAs" (Savkin) |
| ShareGPT | shared GPT, shar GPD | Conversation dataset used for serving benchmarks (benchmark PDF) |
| Sharpe ratio | sharp ratio | Return over risk; Shu Fang's framing for agent risk |
| Shilpa Khatana | Shilpa | McKinsey; quality and bottleneck section (AI Engineer New York 2026) |
| ship-it | ship it | Amazon AGI Lab team skill from code done to PR ready (Khandelwal) |
| Shipd | shipped | Datacurve's task-authoring competition platform (inferred spelling) |
| Shlok Khemani | Schllo, sllo | Independent researcher (shloked.com); reverse-engineered ChatGPT, Claude, Gemini and Poke memory |
| show-me | show me skill | Dex Horthy's HumanLayer skill for visual answers |
| Shreya Rajpal | Shrea, Shria, Fria | Snowglobe CEO; SimulationMaxxing talk |
| Shu Fang |  | Two Sigma engineer; "Tethered: Our Agents Are Us" (World's Fair 2026) |
| SID.ai | Citi | Search AI lab; SID-1 RL-trained search model (Rumpf) |
| side thread | site thread, slash site, site chat | Codex /side: ephemeral thread that queries a running thread |
| sidecars | sidecar | Antigravity plugin protocol for long-lived listeners (webhooks, cron) (slide) |
| SIE | site, Sci | Superlinked Inference Engine, open-source self-hosted inference cluster |
| sign in with ChatGPT | signing with ChatGPT | Phrase: Codex subscription sign-in |
| Signal | signal | Arize's managed agent (chapter title) |
| SigV4 | SIG v4 | AWS Signature Version 4 request signing (Claw Patrol credential injection) |
| sim-to-real gap | sim tore gap | RL/robotics transfer from simulation to reality |
| SimHash | sim hash | Locality-sensitive hash for near-duplicate detection (Graphiti dedup) |
| Simon Eskildsen | Simon | turbopuffer CEO and co-founder; handle Sirupsen (description) |
| Simon Willison | Simon Wilson, Simon Ellison, Simon Willis, Simon Woods (inferred) | Blogger, Datasette; AI engineering commentator |
| Simple Jev | simple JAF, simple Jeff | Featherless's open-source replica of the Jev classifier API on open models (slide) |
| SimpleQA Verified |  | Factuality benchmark on Vidal's residuals slide (Epoch AI data) |
| Sitanshu Gupta | Satan Shu | Director of Inference Services, CoreWeave |
| size_t | size t | C/C++ unsigned size type (64-bit on modern hardware); fix for a uint32 index overflow in vLLM Mamba kernels (AI21 slide) |
| skill | scale | Phrase: "put the skill on the internet", "the explain-diff skill" (Geoffrey Litt) |
| SKILL.md | skills.md, skill MD, skills MD, skill.mg | Agent Skills entry file |
| skillbox | skill box | Pattern: skills stored and retrieved from a vector index (Ignacio Martinez slide) |
| skills.sh | skill set.sh | Vercel's skills directory (inferred) |
| SkillsBench | Skill Bench, skills bench | Agent-skills benchmark, version 1.1 (Philipp Schmid slide) |
| Skybridge | Skybridge | Alpic's open-source framework for MCP Apps and ChatGPT apps (slide) |
| SkyRL | Sky RL | RL training framework integrated with verifiers |
| sleep-time compute | sleep time compute | Offline passes over traces or memory between sessions, with "dreaming" (Vivek Trivedy slide) |
| slop | sloth, slot, law (Claude's law) | Phrase: "a little bit of slop" (inferred; Dru Knox); "React slop", "Claude's slop" (Kyle Mistele) |
| slop factory | slot factory | A setup that keeps producing slop (Khandelwal slide) |
| slop grenade | slot grenade | AI-generated change, deck or document handed over unreviewed (Featherless slide) |
| slop ops | swap ops | Agents creating cloud resources directly instead of writing infrastructure as code (Mike Chambers) |
| Slop Tzu | Slop Sue | Gupta's joke slide quote |
| slop-free zone | slot free zone, slot free | Conductor term: code areas under strict human review |
| SlopCodeBench | Slop Code Bench, slop code bench | Benchmark of codebase quality over checkpoints (Orlanski lab) |
| slopsquatting | slot squatting, slop squatting | Attack: registering a package name that models hallucinate (Steve Yegge) |
| SmolVLM | small VLM class | Hugging Face family of tiny VLMs (Soal Labs slide) |
| Snorkel AI |  | Data and benchmark company; agent simulation environments (Rustem Feyzkhanov) |
| Snowglobe | Snow Globe, snow globe | Agent-simulation company whose SDK generates persona-driven eval conversations (description) |
| Snyk | Sneak, sneak | Security scanning vendor (code, dependencies, Snyk Skill Scan) |
| Soal Labs | Sol.Labs, Solabs | Data and AI consultancy for private capital (title) |
| SOC 2 | SOCK 2 | Security compliance framework |
| Sofia Jakovcevic | Sophia Yakoubovitch | Arize AI forward deployed engineer; agent regression loop talk (AI Engineer New York, October 2026) |
| SOFR | sofa | Secured Overnight Financing Rate; curve in the OpenProse bank demo |
| software artifacts | software active X, as of Flo R active base | Fiorucci's framing of environments |
| software-only singularity | software any singularity | Automating AI research without automating chip production (Joel Becker, METR session chapter title) |
| Solomon Hykes | Solomon Heikes | Docker and Dagger founder; "an LLM wrecking its environment in a loop" |
| solopreneur | soloreneur | Solo founder |
| Sonar | Solar | Code quality company (SonarQube); acquired Gitar |
| SonarQube | Sonar cube | Sonar's static analysis product; Agentic Analysis, Remediation Agent |
| SonarSweep | Sonar sweep | Sonar product (private beta, 2026) that cleans model training data |
| Sonder | SER, Sa, sore | SonderMind's clinically grounded AI mental-health coach (slide) |
| SonderMind | Sondermind, Sunderemind, Sandermind, Sandremine, SERM's | US behavioral-health provider network; Sonder coach (slide logo) |
| Sonnet 3.5 | Claude's on it 3.5 | Claude model; Claude Plays Pokémon memory example (Lance Martin slide) |
| Sonnet 3.5 new | 3 sign of 3.5 new | Claude model (October 2024 upgrade; inferred) |
| Sonnet 3.7 | Sonic 3.7, Opus 3.7, Sonic 37, Claude 37 | Claude model (February 2025) |
| Sonnet 4 | Sonic 4 | Claude model (claude-sonnet-4-20250514; Kaggle Benchmarks slide) |
| Sonnet 4.5 | Sonic 4.5, sign at 4.5 | Claude model; AgentCore CLI default (Mike Chambers frame) |
| Sonnet 4.6 | Sauna, Sonic 46, Sonnet 46 | Claude model (February 2026) |
| Sonnet 5 | Sonic 5, Sonic 5 (Mihalik) | Claude model (CL-Bench slide, Lance Martin) |
| SOUL.md | solved at MD | OpenClaw and Hermes persona file injected every session (Chin slide) |
| Soumya Gupta | Sonya, Somya | Uber ML engineer and tech lead; closed-loop evals talk (World's Fair 2026) |
| SourceMark | source mark | Unblocked's SourceMark engine in Werry's demo |
| sous chef | sue chef | Phrase in Cooking with Codex |
| SPACE framework | space framework | Developer-productivity framework (2021) |
| Space Grotesk | space grotesque, graph space grotesque | Font the frontend-design skill bans; where a ban on Inter relocates the model |
| SpaceX AI | SpaceX SI, SpaceX | poteto's and Jediah Katz's employer; "SpaceXAI" in titles, "SpaceX Super Intelligence" on a slide (so "SI" may be correct) |
| SpaceXSI | SpaceX SI | poteto's own spelling of the employer on the title slide and in the video title (see SpaceX AI) |
| sparsity | sadity, sparity | Pruning weights or activations to zero; Rubin dynamic activation sparsity |
| spec-driven development | back driven development, spectrum driven development, Spectrum and Dev, Spectriven development, specri, Spectri driven dev, spectrum and development | SDD |
| Spec27 | Spec 27 | Safe Intelligence agent-testing product (slide) |
| Spectator | spectator | Netflix metrics library; counter object created per hot-path call (Rajat Shah; spelling inferred) |
| Spectre | vector, spectctor, spectre | Harvey's internal cloud agent platform (Joey Wang) |
| speculative decoding | spec decoding, optimize spec decoding, specular decoding | Inference speed-up with a draft model (context) |
| spend tiers | spend years | Model-gateway budget tiers (Uber slide) |
| SPIFFE |  | Workload identity standard (Rybka slide) |
| SPIFFE/SPIRE | Spire | Workload identity standard and runtime; Uber model gateway identity middleware (slide) |
| SQLite | SQL light, SQL life | |
| srcdoc | source doc | iframe attribute with inline HTML; inherits the parent origin (slide) |
| SRE | S SRRES, S sur, SR, S surres | Site reliability engineer(ing); plural SREs |
| staged retrieval | stage retrieval | Narrowing a trillion tokens to the right million (Jeff Dean, via Kuba Rogut slide) |
| Stagehand | stchen | Browserbase's open-source browser-agent framework |
| StampHog | stomp hog | PostHog agent that approves simple PRs (spelling inferred) |
| Statsig | stat sig | Feature-gate service; "Statsig gates" (inferred) |
| staysaasy | Stay Sassy | X account quoted on 2018 code review (Shaw slide) |
| steer the agent | steal the agent | Phrase (Peter Steinberger) |
| Stefano Fiorucci |  | deepset AI engineer, Haystack maintainer; RL environments talk (description) |
| StepFun 5 | step one five | Open model Featherless recommends for finance and agentic work (slide) |
| Stephen Chin |  | Neo4j VP of Developer Relations; @steveonjava; CrabRAG talk |
| Steve Yegge | Steve Yege | Gas Town, Beads and Wheelhouse creator |
| STILL | still | Baseten research's learned KV-cache compaction, amortized via training (slide) |
| stoi | story | string-to-int dict in a character tokenizer (itos is the reverse) |
| Strands Agents | Strand agent, Strand's agents SDK | AWS open-source agent framework (Strands Agents SDK; Mike Chambers) |
| Strata |  | AWS open-source multi-language verification IR in Lean; also Strata, an MIT-licensed local engine for Qwen3.8-Flash-Next on a small GPU plus RAM (Osman slide, Nov 2026) |
| Stuart Kauffman | Steven Kaufman (inferred) | Biologist; the adjacent possible (Kent C. Dodds) |
| subagents | sub aents, sub agents, sub aent |  |
| Subbiah Sethuraman | Sufiyan, Subair | ZS Associates head of AI engineering; "Why We Killed Our Multi-Agent Pipeline" |
| SubmitQueue | summit cube, summit Q | Uber's merge queue (description) |
| subpar | superpar | Phrase: skills "of subpar quality" (context) |
| subsequent turns | subsequent terms | Phrase (context; Dominik Kundel) |
| sudo mode | pseudo mode, pudo mode | Phrase (Steinberger on the Agents of Chaos setup) |
| sunk-cost bias | cost bias | Phrase: creator-verifier "removes sunk-cost bias" (Factory slide) |
| Superlinked | | Company behind SIE |
| supply-chain verification | simulation verification | Rybka governance layer (slide "Supply-Chain Verify") |
| Supriya Subudhi | Supriya | Bumble product manager; A/B testing AI features talk (title) |
| Suraj Gupta | Siraj Gupta | Warp, leads harness development; self-improving factories talk (World's Fair 2026) |
| surcharge | search charge | Sachs: labs sell API tokens at a surcharge |
| Surge AI | Serge | Data lab for frontier labs; GDP.pdf benchmark (Reducto blog text "exactly as Surge did") |
| SWE-Atlas QnA | Sweet Atlas | Coding benchmark in Z.ai's GLM-5.2 agentic average (slide) |
| SWE-bench | Swebench, SWEBench, SweetBench, Sweebench, su bench, Swedebench, Sweet Bench Pro, STB bench, SweepBench, we bench, sweep benches | Coding benchmark; also SWE-bench Pro, SWE-bench Verified |
| SWE-bench Pro | Stable Bench Pro, sweet bench pro, Swebench Pro, SweetBench Pro, sweepbench pro | SWE-bench variant; HARD-51 subset (Modal talk) |
| SWE-bench Verified | as we bench verified, as of the leave edge | OpenAI-curated SWE-bench subset; OpenAI said it no longer measures frontier coding (Ara Khan) |
| SWE-Bench-Lite | SweetBench light | Subset of SWE-bench |
| SWE-Marathon | Sweep Marathon | Abundant AI benchmark of ~400-hour tasks (Dex Horthy) |
| swyx | Swix, Swicks, Swyx, Swiss, Sean Wang (real name Shawn Wang), Swee, Swix | "The Rise of the AI Engineer" (2023); AI Engineer conference |
| sycophancy | six-fency, sick of fancy, sick fancy, sophantic (sycophantic) | Model tendency to tell users what they want to hear |
| symlink | sim link | Phrase: "symlink .claude" heard as "sim link.cloud" |
| Symphony | Symfony | OpenAI orchestration layer (open source) |
| Synthesize agent | up synthesize agent | Sub-agent of Uber's prompt optimizer (Reflect, then Synthesize) |
| T3 Code | Theos T3 code | Theo's client built on the Codex app server (inferred) |
| Taalas | Talos | Company building hardware specific to one model (inferred; Alex Cheema, April 2026) |
| tail-and-watch | tail watch | Harness file-watcher feature (Bakaus slide) |
| Tailscale | tail scale | WireGuard-based network; Claw Patrol as tailnet exit node; Aperture gateway, tsnet |
| Tailwind | Taywin | CSS framework whose purple sample pages Bakaus blames for purple-gradient slop |
| tamper-resistant audit log | tamper resistant auto lock | Phrase (Livingstone, inferred) |
| Tandem | Tandem | UK clinical AI scribe company (slide) |
| Tanmai Gopal | Tan, Tanme | PromptQL CEO and co-founder (World's Fair 2026) |
| Tanmay Sah | Tanisha, Tanme, Tesha, TME, Tmet | Independent AI researcher; co-presenter of the LLM inference workshop (title) |
| TanStack Start | TanStack start | React meta-framework; `start.ts` implicit contract (Nick Nisi) |
| TARS | Tars, Tarsin | WorkOS's factory agent in Slack, Linear and GitHub (Ryan Cooke) |
| TaskTracker | task tracker | Parv Khatri's local-first task board for you and your agents (slide) |
| Tavily | Tavlet | Web search API with an MCP server (inferred) |
| Team pulse | team whole | GitHub Ace dashboard panel of agent-written co-worker summaries |
| Tejas Kumar | Tis, tiskumar | IBM AI R&D; harnesses talk (May 2026), evals talk (World's Fair 2026) and harness workshop (November 2026) |
| telnet | TNET | Protocol agents use to play Steve Yegge's MUD Wyvern |
| Temporal | empodoral, Neporal | Durable workflow execution engine (Duolingo slide) |
| Tencent | Tensent | OpenClaw contributor company (slide) |
| tensor cores | tensores | NVIDIA matrix units (slide: Tensor Cores HMMA) |
| TensorRT-LLM | tensor TLM, tensor RT LLM, tensor RTLM, tenserati, Tensor RT, tensorl, tenslm | NVIDIA LLM inference runtime (inferred) |
| Tereza Tížková | Teresa, Theresa | Factory; software factory World's Fair talk; @tereza_tizkova |
| Terminal-Bench | terminal bench, TerminalBench, terminal benches, Turbo Bench (inferred), Term Bench (inferred), Terminal Bench 211 (2.1) | Agent benchmark |
| Tessl | Tessel, Tessell, Tesselo, Tesla, Tesla registry, Tessle | AI-native development company; Patrick Debois and Dru Knox work there |
| Tessl Agent | Tesla Agent | Tessl's harness-engineering agent |
| Tessl Launch | Tesla Launch | `tessl launch skill`: run a skill as an automated workflow |
| test262 | test 262 | ECMAScript conformance test suite (Jarred Sumner slide) |
| text-to-SQL | test to SQL | Generating SQL from a natural-language question (Weill slide) |
| TextArena |  | Text-based game environments for LLM RL (slide) |
| Thariq Shihipar | Tariq, Tarik, Tarik Shaupar, Tariq's, Tariq formerly Cloud Code | Anthropic, Claude Code and Claude Agent SDK; trq212 |
| The Pragmatic Engineer | Pragmatic Engineers | Gergely Orosz's newsletter; deep dive on Ramp Inspect (Zach Bruggeman slide) |
| the win is | the wind is, the wind isn't moving | Phrase: "the win is not removing people from the loop" (Addy Osmani slide) |
| Thomas Wolf |  | Hugging Face co-founder and Chief Science Officer |
| Thorsten Ball | Thorsten | Amp engineer, author of a compiler book (Quinn Slack talk) |
| thread handoff | tread handoff | Codex feature: hand threads between local and remote hosts |
| Tidal | Title | Block's music-streaming company (inferred) |
| tier your work | tar your work | Phrase: intelligence tiering (Steve Yegge slide) |
| tiktoken | tick token | OpenAI BPE tokenizer library |
| Tim Dettmers | Tim Demer's | Author of QLoRA and bitsandbytes |
| tingsterland | Tinkster Lands, Tinksterlin | Guest (CT104) in Stephen Chin's home-lab demo (screen) |
| Tinker | tinker | Thinking Machines' training API and cookbook |
| Tiny Garden | tiny gardens | FunctionGemma 270M fine-tune for a voice game in AI Edge Gallery (slide "TinyGarden-270M") |
| TinyStories |  | Small curated dataset (476M tokens) and paper on small models |
| TLA+ | TLAPlus, TLA Plus | Leslie Lamport's specification language and model checker |
| tldraw | TLDraw, TL Draw | Whiteboard tool |
| tNPS | TNPS, TPS | Transactional Net Promoter Score; Nubank agent quality metric (slide) |
| to-prd | 2 PRD, 2PRD | Matt Pocock skill, later renamed to-spec |
| Together AI | Together | Inference provider; Dedicated Model Inference (Revolut slides) |
| tokenmaxxing | token maxing, token maxing (Kanazawa), token max (Khandelwal) | Maximizing token use (Factory slide meme) |
| tokenomics | tokconomics | Economics of producing tokens; see Inference Economics |
| Tom Moor | | Linear engineer; context from intake to merge talk (AI Engineer New York 2026) |
| tool call | tool called | "a tool call matches a deny rule" |
| tool calls | tool cores, tour work (tool work), two calls (in "agent two calls") | Phrase (FriendliAI slide) |
| tool routing | two routing | Phrase (Philipp Schmid slide) |
| Tool Runner |  | Anthropic SDK harness helper, grouped with the Agent SDK (Lance Martin slide) |
| ToolLoopAgent | Toolloop agent, tool loop agent | AI SDK v6 agent class |
| top-k | stop K | Phrase: top-k logit distillation (inferred; Maxime Labonne Q&A) |
| top-p mask replay | top P sampling with mask replay | Trainer reuses the sampler's top-p mask (Modal slide) |
| torch.compile | torch compile | PyTorch compiler that generates fused Triton kernels (slide) |
| TorchFix | torch fix | PyTorch anti-pattern linter and rule set (Rajat Shah slide) |
| TorchTitan | Torch Titan | PyTorch training framework prime-rl is built on |
| TPM | TPMS | Technical program manager; plural TPMs |
| TPSO | tokens per successful outcome | Chrome DevTools metric: tokens per task that succeeded (slide) |
| tqdm | take a DM | Python progress-bar library used in training loops |
| tracer bullets | traceable bullets, trace bullets | Vertical slices (Pragmatic Programmer); Matt Pocock |
| Trackio |  | Hugging Face's open-source metrics dashboard on parquet |
| Transformer Tricks | transformer tricks | Nils Graef's repo of algebraic transformer rewrites |
| Transformer++ | transformer plus plus, transformer plus | Dense Llama-style transformer recipe (RMSNorm etc.; Daniel Han) |
| tree-sitter | tree splitter | Incremental parsing library used to chunk code (turbopuffer slide) |
| Tri Dao | tree and jaw | FlashAttention author (inferred, Frye) |
| Trinity | | Arcee AI's open model family |
| tripwire | trip fire | Alert on aggregate agent behaviour after the fact (Sachin Malhotra) |
| Triton | try kernel (inferred) | GPU kernel language torch.compile emits |
| trq212 | TRQ212 | Thariq Shihipar's X handle |
| TRx | TRX | Total prescriptions, a pharma commercial KPI; NRx is new prescriptions |
| tsnet | TS net | Tailscale's open-source Go library for putting a program on a tailnet (Guercio talk) |
| tsvector | TS vector | Postgres full-text type; "tsvector, not BM25" (Legora slide) |
| Tuomas Artman | Thomas | Linear co-founder and CTO; Taste and Craft fireside (AI Engineer Europe 2026) |
| turbogrep | Turbo Grep | turbopuffer search CLI for Claude Code (slide) |
| turbopuffer | Turbo puffer, Turbo Buffer, Turbo, Turopuffer, turbuffer, Turboper, turbo buffer, turboroper, Turbo Puffer, T Puffer | Full-text and vector search database on object storage; Cursor's vendor |
| TurboQuant | Toboquant, toocquant, turboquant | Google Research 4-bit KV-cache quantization with polar coordinates (slide) |
| turn (conversation turn) | churn ("only sending the churn", inferred) | Arceo: stateful APIs send only the marginal turn |
| Turso | Torso | SQLite cloud database (inferred) |
| Two Sigma |  | Quant hedge fund; agents run as employees |
| typed decision model | type decision model | Decision model answering typed questions (yes/no, fixed choices) with probabilities, e.g. Jev (ZoomInfo talk) |
| typed tool calls | type tool calls, the two tool calls | Kernel boundary toward the external world (Rémi Louf slide) |
| TypeSafe AI | type-safe | Company behind Jev (slide logo) |
| TypeScript | HypeScript | |
| TypeScript Go | TypeScript go, Ts-go | Microsoft's open-source repo; dataset of Braintrust's agentic vs vector search eval (slide "Ts-go") |
| Uber | Aruba, Rue Ba | Company (Uber Eats food-enhancement talk) |
| Uday Kiran Medisetty | Udai, Ud, UD | Uber engineer; building blocks of Uber's software factory (World's Fair 2026) |
| UglifyJS | uglify JS | JavaScript minifier; slower under bun compile (Jarred Sumner slide) |
| uint32_t | in 32 unsigned, u in32 | 32-bit unsigned integer; Mamba kernel index type that wrapped past ~4.29 billion (AI21 slide) |
| ultracode | ultra code, Ultra Code | Word that starts a dynamic workflow in Claude Code (spelling inferred; no slide) |
| Umwelt |  | An organism's perceptual world; "the semantic layer is the agent's Umwelt" |
| Unblocked | Unblock, on block, on locked | Context-engine company for coding agents (getunblocked.com) |
| unhobble | on hobble | "Unhobbling Claude" (Thariq Shihipar slide) |
| Unity Catalog |  | Databricks data catalog: permissions, metadata tags, trace tables |
| Unsloth | Anslaf, Unsoft, Enslaf, onslaught, on ("the folks at on") | Fine-tuning, dynamic-GGUF quantization and model bug-fix company (Daniel Han, July 2026) |
| Unsloth Studio | Unsoft Studio | Unsloth's app for running and training models (Daniel Han, July 2026) |
| unsure | on shore | Phrase: "the agent is unsure" |
| Untangle |  | AI paralegal for family law (Ryan Carson) |
| updateModelContext | update model context | MCP Apps method that passes UI interactions to the model (slide) |
| upskill | up skill | Hugging Face tool that generates and evaluates skills across models |
| uReview | U Review, you review | Uber's multi-agent code review, runs as a skill (slide) |
| UserLM | user LLM (in "Microsoft user LLM") | Microsoft's trained user language model (UserLM-8b, "Flipping the Dialogue"; Lyft slide) |
| Utkarsh Shrivastava | Utkarsh Srivastava | Netflix AI platform engineer; enterprise agentic suite talk (title) |
| V8 isolates | V8s | Lightweight JS sandboxes (inferred; Abhishek Bhardwaj) |
| Vaibhav Gupta | Bybop (inferred, Dex Horthy talk) | Boundary co-founder (World's Fair 2026) |
| Vals AI | Val's AI | Private finance and legal benchmark company (inferred; Sean Cai) |
| Varun Pant |  | AWS formal verification AI products lead (World's Fair 2026) |
| Vault | Vaults | WorkOS product; demo project "Vault Internal KEK API" (Ryan Cooke) |
| Vending-Bench | vending bench, bending bench | Andon Labs' long-horizon simulated-business benchmark; Vending-Bench 2 and Arena (slide) |
| vent--send_feedback | event tool | Lovable agent tool for complaints to Slack (slide) |
| Vercel | Versel, worsel, code VLE, cell (inferred), Versel, Verscell, versol |  |
| verifiable | very fiable | Phrase: "concrete and verifiable" goals (Dominik Kundel; video description) |
| verifiers |  | Prime Intellect's environment and eval library (V1: taskset × harness × runtime) |
| Vertex AI | Vertex, Vert.Ex | Google Cloud ML platform; Vertex Model Garden hosts Gemma 4 26B/31B |
| Verus |  | Rust verifier using Z3 |
| vibe check | why check | Phrase: "vibe checks fail in production" (Philipp Schmid; inferred from description) |
| vibe coding | live coding, wide coding (Rajat Shah slide), site five coding (inferred, Erik Meijer), wipe code (Ajay Prakash), five coding (Joel Becker session), live coders (Accenture talk), vip coding (Imad Touil) | Phrase (inferred; Clare Liguori) |
| vibecoder | Vibe coder | Steve Yegge's first orchestrator (Aug 2025); followed by vc |
| Victor Savkin |  | Creator of Nx and Polygraph; "A Genius With Amnesia" (World's Fair 2026) |
| view_media | view media | Image tool in Philipp Schmid's bash + media harness |
| Vincent Weisser | | Prime Intellect CEO and founder |
| virtio-gpu | vert IO GPU | Paravirtualized GPU device for VMs (slide) |
| ViT | VIT | Vision Transformer encoder |
| Vite | Beat (inferred), V8, V2, V | Phrase: "Vite-based slop fork of Next.js" (inferred; Kyle Mistele); Lovable's OJ rewrites it in Rust (Fabian Hedin) |
| Vitest | V test, vest (npx vest), VEST | `npx vitest` |
| Vivek Trivedy |  | LangChain applied research lead; @Vtrivedy10 |
| vLLM | VLM, VLUM (inferred, vLLM V1), ViLM, 3LM, DB LLM, VLMs, BLLM, BLM, VLN, VM ("VM recipe") | Inference engine; also misheard where VLM (vision-language model) is meant, check context |
| vllm-openai | v l m open API | Stock vLLM OpenAI-server Docker image (BenchPod slide) |
| VLM | BLM, BLMs | Vision-language model (Reducto slide "Traditional computer vision vs. VLMs"); not vLLM, the inference engine |
| voyage-code-3 | Voyage code three | Voyage AI code embedding model (Rogut Q&A) |
| VPC | VBC | Virtual private cloud |
| WAN-exposed | WRN exposed | Reachable from the internet through the router; CrabRAG demo question (screen) |
| Wandero AI |  | Agent product for travel and hospitality (wandero.ai); Raphael Kalandadze |
| Warlock | warlock | PostHog's open-source YARA-based content scanner for the Wizard |
| Warp | work (inferred) | Agentic terminal and cloud agent platform (Oz) company |
| Warp Factories | war factories, Warp Factory | Warp's software-factory platform (Ben Holmes talk) |
| Warp's own | Warp Zone (inferred) | Phrase: "Warp's own proprietary harness" (Suraj Gupta) |
| Waterloo | Waterlue | University of Waterloo (inferred) |
| watsonx.ai | what's next AI, What's Next AI | IBM model platform (slide "Watsonx.AI") |
| watsonx.data | Watson X data | IBM data platform; Tejas Kumar's team (inferred) |
| WB Agent | womb agent | W&B's production agent (WBAgent) |
| WBAF | WBF | W&B Agent Factory, W&B's offline agent benchmark |
| Weaveworks | Weave Works | GitOps company (Cornelia Davis bio) |
| Web Grounding for Enterprise | web grounding for enterprise | Google/Gemini Enterprise search and fetch over a cached index inside a VPC perimeter |
| Webflow | web flow | Visual web design tool (direct manipulation) |
| WebMCP | Web MCP | Google's standard for sites exposing JavaScript tools to in-browser agents (slide) |
| WebRTC | web RTC | |
| WebVoyager | web voyager | Web-agent benchmark; its GPT-4o judge passes 45% of failures |
| weight-space programming | innovate programming | Editing a small share of a model's weights directly (Osman slide footnote, Nov 2026) |
| Weights & Biases | weights and devices | W&B; ML platform (Weave, ARIA) |
| WeirdML | weird ML | Benchmark Han prefers as an intelligence indicator (slide) |
| whack-a-mole | whack-a-ole | Phrase: fixing one problem breaks another |
| Wheelhouse | Willhouse | Steve Yegge's cron-driven factory for Wyvern |
| Wholembed |  | Mixedbread embedding model family; v3, V4 pre-release (slide) |
| wide-EP | wide expert YDP (inferred) | Wide expert parallelism across nodes for MoE inference |
| Will Brown |  | Prime Intellect applied research lead; post-training talks (July 2026) |
| Windsurf | winds surf | Code - OSS-based AI IDE |
| Wisedocs | Wisdocs, WiseDocs | Medical claims processing company (title) |
| Wispr Flow | WhisperFlow, Whisper Flow | Voice dictation app; suggested for domain-expert trace comments (inferred, Langfuse workshop) |
| work trial | Burke trial (inferred) | Linear's paid week-long hiring trial |
| workerd | WorkerD | Cloudflare's open-source Workers runtime that spawns dynamic workers (Matt Carey) |
| WorkOS | Work OS | Auth company (AuthKit, WorkOS CLI); Nick Nisi; Ryan Cooke (TARS, Horizon) |
| worktree | work tree, work trees, get work tree (git worktree), word tree | git worktree |
| write amplification | right amplification | Phrase: storage term (context) |
| X-TS-LLM-Agent | XSLm agent | Two Sigma's agent attribution header (slide) |
| xAI | the next AI (inferred) | Frontier lab; Grok models (Netflix talk Venn slide) |
| Xander Song | | Arize AI engineer, Phoenix and OpenInference maintainer; Harbor talk (AI Engineer New York, October 2026) |
| xhigh | X high | Highest reasoning-effort level in Codex (inferred) |
| XLSX | X files | Excel file format (XML inside) |
| XNNPACK | We've X and | CPU kernel library under LiteRT (slide) |
| Xpers |  | Nubank's name for human customer-care specialists (slide) |
| Yann LeCun | Jan LeCun | NYU / Meta researcher (JEPA) |
| YARA | Yara | Pattern-matching rule engine from malware research; Warlock rules |
| yolo mode | yellow mode, yellow it ("don't YOLO it") | Agent mode that skips approvals (Codex demo, Ryan Dahl) |
| You.com | u.com (inferred) | Web search API used by vLLM Agentic API's web search demo |
| Yuval Belfer | Ival, Uval | AI21 Labs senior developer advocate (chunking talk, vLLM debugging talk) |
| Z Code |  | Z.ai's coding harness built for GLM-5.2 (2026) |
| Z.ai | G.A.I., Z (as in "Kimi Z and GLM"), ZIAI, Z.AI, G.AI | GLM model lab, "zai-org" on Hugging Face (inferred; FriendliAI talk) |
| Zach Blumenfeld |  | Neo4j AI research engineer; lakehouse graph-shapes workshop (World's Fair 2026) |
| Zach Bruggeman | Zach | Ramp principal software engineer; Inspect culture talk (Code Summit 2026) |
| ZDR |  | Zero data retention |
| Zed | zed, Z | Code editor; Dioxus ships a Zed extension; co-created ACP |
| Zelle | zel | US bank-to-bank payment service the agent found in browser history (Docker Sandboxes talk, slide) |
| Zendesk | Zenesk, Zenes | Customer-support SaaS; Airbyte connector (description) |
| Zep | Zap | Agent-memory company built on Graphiti (Daniel Chalef) |
| zero-bug policy | zero back policy, zero bucks | Linear's rule that every reported bug is fixed at once |
| Zerobus |  | Databricks ingestion path for OTEL traces into Unity Catalog (slide only) |
| zeta |  | Rémi Louf's background-agent runtime, github.com/rlouf/zeta (slide) |
| Zeta2 | Zed 2 | Zed's edit-prediction model (title) |
| Zhipu |  | Company name behind Z.ai and GLM |
| Zig | Zigg | Programming language; Bun's Zig-to-Rust port |
| Zixuan Li | Zishan, Zishan Lee, Zhicheng | Head of Z.ai (GLM-5.2 keynote, World's Fair 2026) |
| ZombAIs | Subby AI | Johann Rehberger's name for computer-use agents hijacked by a web page (inferred; Diego Carpintero) |
| ZoomInfo | Zoom Info | B2B data and go-to-market company; Agent Teams (slide logo) |
| zsh | Z shell | Unix shell Codex calls in the Doom demo (Dominik Kundel) |
| Zubin Aysola | | Weave engineer at Weights & Biases |
| Zubin Koticha |  | Raindrop CEO and co-founder (description) |
| ZZZQ | ZZQ | Made-up ticker in Laurie Voss's Phoenix workshop test queries (slide) |
| τ-bench | Towbench, TBench, TaBench, tow bench | Sierra's customer-support agent benchmark; airline domain (slide) |
| τ²-Bench | Dow 2 bench, tower bench, Tao Squared Bench, Ta2 bench, TauBench | Tau-squared bench, agent tool-use benchmark (Telecom, Retail) (slide) |
