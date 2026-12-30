# Transcript Vocabulary

Terms that speech-to-text (YouTube captions, Whisper) gets wrong in this wiki's domain. Claude checks every transcript against this list during ingest and adds new entries after each transcript ingest (see "Transcripts" in CLAUDE.md). `video2raw` sends the Term column to Whisper as a spelling hint.

Add a term once it was misheard or is likely to be: product and company names, people, acronyms, jargon. Common words go here only as a phrase that gets misheard ("merge to main").

| Term | Heard as | Notes |
|---|---|---|
| Abhishek Bhardwaj | | OpenAI RL and agent infrastructure; sandbox cloud talk; created Arrakis |
| abort | onboarding | Phrase: "how often I'm aborting it" (pressing ESC; Armin Ronacher slide "ESC aborts") |
| Adam Wolff | Adam Wolfe | Anthropic engineer on Claude Code's bash tool (spelling inferred) |
| Addy Osmani | Adi, Addie | Anthropic, Member of Technical Staff (formerly Google) |
| agent | Asian, agency | |
| Agentic AI Foundation | AI agentic AI Foundation | Linux Foundation body (AAIF); goose, MCP, AGENTS.md (Luke Alvoeiro talk) |
| agentic coding | gentle coding | Phrase (inferred; Thariq Shihipar) |
| agentic coding assistant | agent encoding assistant | Phrase (Clare Liguori on Kiro; inferred) |
| agentic engineering | energetic engineering | Phrase: AI Engineer World's Fair track name (Dominik Kundel talk, slide) |
| agentic search | genetic search | Agent searches with grep, SQL, scripts |
| AGENTS.md | agents.md | Repository instruction file for agents |
| AI Engineer World's Fair | Air Engineer World's Fair | Conference in San Francisco (AI Engineer channel) |
| Andrej Karpathy | Andre Karpathy | AI researcher; LLM Wiki, vibe coding (Laurie Voss talk) |
| Andrew Wilson | Andrei | Anthropic Applied AI solution architect (London); co-presenter of the May 2026 long-running agents workshop; "Andrei" heard once (inferred) |
| Andy Matuschak | | Researcher; Quantum Country with Michael Nielsen; "books don't work" (Geoffrey Litt talk) |
| Antigravity | anti-gravity | Coding agent named with Cursor, Claude Code and Codex (Philipp Schmid slide) |
| Antithesis | | Deterministic simulation testing company |
| Arize AI | Rise AI, Arise AI, a rise | Laurie Voss's company |
| Armin Ronacher | | Earendil CTO, Pi coding agent; @mitsuhiko |
| Ash Prabaker | Ashish, Ash | Anthropic Applied AI engineer; generator-evaluator harness |
| AskUserQuestion | ask user questions, ask user question tool, ask you a question tool | Claude Code's question-picker tool |
| AudioContext | audio context | Web Audio API class; Matt Pocock's cannot-fail test example |
| auth service | off service | Phrase: "update-auth-service" demo session (Ben Holmes, Warp) |
| auto mode | automo, automo classifier | Claude Code permission mode with a safety classifier (Lydia Hallie) |
| AutoGPT | autog | Early autonomous agent loop (2023) |
| Autowiki | auto | Factory's auto-generated, always-fresh docs from a codebase |
| BabyAGI | baby agi | Early autonomous agent loop (2023) |
| backprop | back drops | Phrase: "the training loop backprops and changes the weights" (Abhishek Bhardwaj) |
| bash | hash | "bash tools" |
| Beads | BEADS | Steve Yegge's issue/Kanban tool (inferred) |
| Bedrock Mantle | Bedrock mantel | Amazon Bedrock's new inference data plane, built with Kiro |
| Bombadil | | Antithesis UI property-based testing library |
| Boris Cherny | Boris Cherney | Claude Code (Anthropic); @bcherny; five role archetypes tweet (Addy Osmani slide) |
| cacheability | cashability | Context-construction goal: prompts that hit the prompt cache (Dominik Kundel slide) |
| Case | case | Nick Nisi's coding-agent harness at WorkOS (state machine on Pi) |
| .case-tested | dot case tested | Case harness test-marker file the agent faked with `touch` (Nick Nisi) |
| Cat Wu | Kat Woo | Anthropic, Claude Code (inferred; Thariq Shihipar talk) |
| ChatGPT | CH GPT | Phrase: "ChatGPT launch" (heard "CH GPT lounge") |
| Clare Liguori | Claire La Gory | AWS senior principal engineer, works on Kiro |
| Claude Agent SDK | Cloud Agent SDK, cloud agent SDK | Formerly Claude Code SDK |
| Claude Code | Cloud Code, cloud code, cloud codes, Clojure Code, CloakCode, clawed code, cloud cloud run (a Claude run), code code, cool code, tool code, gold code | |
| Claude Code projects | CloakCode projects | Claude Code orchestrator feature, beta in November 2026 (name inferred) |
| Claude for Chrome | code for Chrome, Claude for Chrome MTP | Anthropic browser-use extension and MCP (also called Claude in Chrome) |
| Claude Plays Pokémon | Cloud Play's Pokémon | Anthropic's Pokémon-playing agent stream |
| Claude Tag | | Anthropic's proactive, multiplayer agent (Thariq Shihipar, July 2026) |
| CLAUDE.md | cloud.md, Claude MD, Cloud MD, cloud dot MD, custom Cloud identity, the Claude that I made, Claude.ai MD | Claude Code instruction file |
| COBOL | cobalt | Mainframe language; Morgan Stanley's DevGen.AI reads legacy COBOL (Justin Reock, DX) |
| Coder | Coda, Coded, Curder | Company selling self-hosted remote development environments (Michael Patterson talk) |
| CodeRabbit | code rabbit | Third-party AI code review service |
| Codex | codeex, code ("code sessions"), Code X, code acts (inferred) | OpenAI's coding agent |
| CODING_STANDARDS.md | coding standards.md, a file called coding standards | Matt Pocock's file for reviewer-only standards (inferred) |
| context anxiety | context sense anxiety | Model hurries to finish near the end of its context window |
| context bloat | context blo | Tool schemas filling the context window (Factory slide) |
| Copilot | co-pilot | GitHub Copilot, named as an AI autocomplete tool |
| CriticGPT | critic GPT | OpenAI model (2024) trained to catch bugs in model-written code |
| crosvm | CrosVM, Cross VM | Rust VMM from Google ChromeOS; Firecracker forked it (Abhishek Bhardwaj slide) |
| cruft | craft | Phrase: "QEMU has a lot of cruft" (context) |
| Cursor | Curser | AI code editor |
| Cursor Bugbot | cursor bug bot, BugBot | Cursor's AI PR reviewer |
| --dangerously-skip-permissions | dangerously skip permission, dangerously dangerous to skip permissions, dangerously escape permissions | Claude Code flag that bypasses permission prompts |
| data moat | data mode | Business advantage from proprietary data |
| /dev/kvm | dev KVM | Linux hypervisor API that VMMs call (Abhishek Bhardwaj slide) |
| DevEx | DevX | Developer-experience framework (2023), part of DX's research lineage |
| DevGen.AI | DevGen AI | Morgan Stanley's internal legacy-code agent (DX talk slide) |
| Devin | Devon | Cognition's coding agent |
| Dex Horthy | Dex Hardy, Dex Hadley, Dexter Horty, Dexter Horthy | HumanLayer founder; smart zone / dumb zone |
| directives | directors | Phrase: "directives over passive information" (Philipp Schmid skill tip) |
| /doctor prompt-audit | doctor prompt audit | Claude Code command that audits CLAUDE.md and skills for a model |
| DORA | Dora | DevOps research metrics (deployment frequency, change failure rate) |
| Droid | droid | Factory's coding agent |
| Droid whispering | droid whispering | Factory's term for choosing a model per role (Luke Alvoeiro) |
| Dru Knox | Drew Knox | Tessl, head of product and design; harness engineering World's Fair talk |
| dumb zone | dump zone | Context range where model quality drops; paired with smart zone |
| Earendil | Arendelle | Company behind the Pi coding agent (Armin Ronacher) |
| Eliyahu Goldratt | Ellie Goldroat | Author of "The Goal"; theory of constraints |
| .env | end file, our.env | Secrets file; target of deny rules |
| err on the side | air on the side | Phrase (Max Kanat-Alexander) |
| evals | e-walls | Evaluations (Philipp Schmid talk) |
| exec | exact | Phrase: "fork and exec" (Abhishek Bhardwaj slide) |
| explain-diff | explainedif, Explain Diff scale | Geoffrey Litt's skill that writes a code explainer doc with a quiz |
| Fable | Sable | Anthropic model family (Thariq Shihipar, July 2026) |
| Fable 5.2 | Fable 52 | Anthropic model, launched November 2026 |
| Faire | Fair | Company; its review agent is "Fairey" (DX talk slide) |
| FastAPI | fast API | Python web framework |
| FIEMAP | FIE map | Linux ioctl listing a file's extent mappings; used for block diffs (slide) |
| FOMAT | flow mat | "Fear Of Missing Agent Time" (Clare Liguori slide) |
| FrontierCode | frontier code, Frontierbench | Cognition's "would you merge this?" benchmark (June 2026) |
| Geoffrey Huntley | Jeffrey Huntley | Creator of the Ralph loop |
| Geoffrey Litt | Jeffrey Litt | Notion design engineer; "Understanding is the new bottleneck" |
| Gergely Orosz | Gergo Orosz | The Pragmatic Engineer newsletter; product-minded engineer (inferred) |
| git | get | "get diff", "get history" |
| /goal | slash goal, {slash} goal, gold mode | Slash command for long persistent agent work (Jediah Katz; Codex /goal in Dominik Kundel talk) |
| Gofer | gopher | gVisor's file-access daemon (slide "sentry and gofer") |
| graduate your evals | create your evals | Phrase: move saturated evals into regression evals (Philipp Schmid slide) |
| grep | grap, grapping | Unix text search |
| Greptile | Graptile | AI code reviewer that builds a graph of the repository |
| Grok Bot | Rock Bot, Graphbot, Graphdat, Grokbot, Grockbot, GrokBot | xAI desktop agent (x.ai/bot); poteto works on it |
| Grok Build | Grokbuild, Grock build, Groq build, drop build | Name poteto uses for Cursor after a rename (spelling inferred) |
| guiderails | guide rails | Sonar's word for guardrails that guide agents along a path (slide "Fewer have guiderails") |
| gVisor | Gvisor, G visor | Google's user-space application kernel for containers |
| harness | hardness | Phrase: "the harness is parsing the response" (slide) |
| HumanLayer | Human Layer | Dex Horthy's company |
| in-workflow tooling | inward flow tooling | Max Kanat-Alexander: checks that run without anyone choosing to run them |
| Jason Lemkin | Jason | SaaStr founder; Replit production-database deletion, July 2025 |
| Jediah Katz | Jedidiah | SpaceX AI agent-harness engineer, ex-Cursor; @jediahkatz |
| John Ousterhout | John Osterhout | Author of A Philosophy of Software Design; deep modules |
| jq | JQ | JSON command-line tool |
| Justin Reock | Justin Rio | Deputy CTO of DX |
| Kiro | Kuro | AWS agentic coding assistant / IDE |
| Lauren | Laura, Lawrence | Lauren Tan (poteto) |
| Laurie Voss | Lori | Arize AI developer relations, npm co-founder; product engineer and death of the code review talks |
| Leitwort | light vert | Literary-theory term for a leading word; Matt Pocock (inferred) |
| Linear | linear | Issue tracker; "Linear ticket" |
| linters | liners, llinters | Phrase: "linters, types, tests" |
| LittleSnitch | little snitch, nilux (Linux) | Network monitor; "LittleSnitch for Linux" in Tejas Kumar's demo |
| LLM inference | LM inference | Phrase (Dominik Kundel slide "LLM INFERENCE") |
| LLMs | yellow lamps, LM, LMS | Whisper small |
| Luke Alvoeiro | | Factory, leads core agent harness; started goose at Block |
| Lydia Hallie | | Anthropic, Claude Code developer relations |
| Manish Kapur | Manish Kapoor | Sonar, VP Product Marketing & DevRel |
| Margaret-Anne Storey | Margaret Stories | Scholar credited with the term "cognitive debt" (spelling inferred) |
| Matt Pocock | Matt Percot | AI Hero, mattpocock/skills |
| mattpocock/skills | macpocockskills, papago skills | Matt Pocock's skills repository on GitHub |
| Max Kanat-Alexander | | Capital One principal software engineer; disposable vs durable software talk |
| merge to main | merge domain | |
| meta loop | metal loop | Dru Knox's third loop of harness engineering (inner, outer, meta) |
| METR | MER, Meter | AI evaluation organization; its developer productivity study |
| MLE-Bench | MLEBench | Machine-learning engineering benchmark |
| multi-agent harness | multimodal harness | Phrase (inferred; Jediah Katz on Cursor's browser run) |
| Nicholas Carlini | Nicholas Carini, Carini | Anthropic researcher; agent-built C compiler (Feb 2026) |
| Nick Nisi | | WorkOS DX engineer; Case harness; nicknisi |
| OpenClaw | Open Claw, open cloud, open claws, open claw craze | Open-source personal-assistant agent that runs on your own computer |
| OpenHands | Open Hands | Open-source coding agent and agent platform; Agent Canvas (Robert Brennan) |
| OpenRAG | open rag | IBM's open-source RAG distribution (name inferred) |
| OpenSpec | Open Spec | Spec-driven development framework |
| Opus 4.5 | Opus 45, Opus 4 5 | Claude model (November 2025) |
| Opus 5.5 | Opus 55, Opus 5 5 | Claude model (September 2026) |
| Patrick Debois | | Speaker at Tessl; concurrent delivery (concurrent.cd) |
| Peking University | PKing University | Multi-pass code review study (Laurie Voss talk; inferred) |
| Perl | Pearl | Programming language |
| Philipp Schmid | Philip | Google DeepMind Staff Engineer; philschmid.de |
| Pi | Py, PyCoding agent, PyAutoResearch, pie, Pyre | Earendil's coding agent; "Pi coding agent", "Pi autoresearch" plugin |
| PlanetScale | Planet Scale | Database company; query reports as factory trigger |
| Playwright MCP | Playwright MTP | Browser-automation MCP server |
| PokéAPI | Poké API, Google API | Pokémon REST API (Thariq Shihipar demo) |
| poteto | potato | Lauren Tan's handle; also "the poteto pyramid" |
| PRD | PRDS | Product requirements document; plural PRDs |
| prefill | preferring | Phrase: "stop prefilling" (inferred; prompt caching) |
| prose | pros | poteto's pyramid layer: rules, skills, AGENTS.md |
| pstack | P-stack, potato stack | poteto's agent plugin |
| Qwen | Quinn | Alibaba open-weight model family (inferred) |
| r's in strawberry | hours in strawberry | Phrase: letter-counting test for LLMs (context) |
| Ralph loop | RALF loop, rough loop | Geoffrey Huntley's loop technique |
| rebundling | re-bumbling | Phrase: "roles are rebundling around ownership" (Addy Osmani slide) |
| rubric | re-break | Grading criteria for an evaluator or LLM judge |
| Ryan Lopopolo | Ryan the Populous, Ryan Leuppolo | OpenAI; harness engineering post (2026-02-11) |
| Sarah Guo | Sarah Quo | AI investor; essay on mergeability as a training signal (Laurie Voss talk) |
| script validators | script evals or data | `script_validators` in Google DeepMind skill-eval YAML (Philipp Schmid slide) |
| Sean Grove | Shawn Grove | OpenAI; "whoever writes the spec is now the programmer" |
| seccomp | set comp | Linux syscall filter (Abhishek Bhardwaj slide) |
| server-sent events | service-side events | SSE; HTTP streaming that Responses API WebSocket mode replaces |
| show-me | show me skill | Dex Horthy's HumanLayer skill for visual answers |
| Simon Willison | Simon Wilson, Simon Ellison | Blogger, Datasette; AI engineering commentator |
| skill | scale | Phrase: "put the skill on the internet", "the explain-diff skill" (Geoffrey Litt) |
| SKILL.md | skills.md, skill MD | Agent Skills entry file |
| SkillsBench | Skill Bench, skills bench | Agent-skills benchmark, version 1.1 (Philipp Schmid slide) |
| slop | sloth | Phrase: "a little bit of slop" (inferred; Dru Knox) |
| Sonnet 3.5 new | 3 sign of 3.5 new | Claude model (October 2024 upgrade; inferred) |
| Sonnet 3.7 | Sonic 3.7, Opus 3.7 | Claude model (February 2025) |
| Sonnet 4.6 | Sauna | Claude model (February 2026) |
| SPACE framework | space framework | Developer-productivity framework (2021) |
| SpaceX AI | SpaceX SI, SpaceX | poteto's and Jediah Katz's employer; "SpaceXAI" in titles, "SpaceX Super Intelligence" on a slide (so "SI" may be correct) |
| SQLite | SQL light | |
| SRE | S SRRES, S sur, SR | Site reliability engineer(ing); plural SREs |
| subsequent turns | subsequent terms | Phrase (context; Dominik Kundel) |
| sunk-cost bias | cost bias | Phrase: creator-verifier "removes sunk-cost bias" (Factory slide) |
| SWE-bench | Swebench, SWEBench, SweetBench | Coding benchmark; also SWE-bench Pro, SWE-bench Verified |
| SWE-Bench-Lite | SweetBench light | Subset of SWE-bench |
| swyx | Swix, Swicks, Swyx | "The Rise of the AI Engineer" (2023); AI Engineer conference |
| sycophancy | six-fency | Model tendency to tell users what they want to hear |
| T3 Code | Theos T3 code | Theo's client built on the Codex app server (inferred) |
| TanStack Start | TanStack start | React meta-framework; `start.ts` implicit contract (Nick Nisi) |
| Tejas Kumar | | IBM AI developer advocate; harnesses talk |
| Tereza Tížková | Teresa, Theresa | Factory; software factory World's Fair talk; @tereza_tizkova |
| Tessl | Tessel, Tessell, Tesselo, Tesla | AI-native development company; Patrick Debois and Dru Knox work there |
| Tessl Agent | Tesla Agent | Tessl's harness-engineering agent |
| Tessl Launch | Tesla Launch | `tessl launch skill`: run a skill as an automated workflow |
| Thariq Shihipar | Tariq, Tarik, Tarik Shaupar | Anthropic, Claude Code and Claude Agent SDK; trq212 |
| the win is | the wind is, the wind isn't moving | Phrase: "the win is not removing people from the loop" (Addy Osmani slide) |
| tldraw | TLDraw, TL Draw | Whiteboard tool |
| to-prd | 2 PRD, 2PRD | Matt Pocock skill, later renamed to-spec |
| tokenmaxxing | token maxing | Maximizing token use (Factory slide meme) |
| tool call | tool called | "a tool call matches a deny rule" |
| tracer bullets | traceable bullets, trace bullets | Vertical slices (Pragmatic Programmer); Matt Pocock |
| trq212 | TRQ212 | Thariq Shihipar's X handle |
| unhobble | on hobble | "Unhobbling Claude" (Thariq Shihipar slide) |
| unsure | on shore | Phrase: "the agent is unsure" |
| V8 isolates | V8s | Lightweight JS sandboxes (inferred; Abhishek Bhardwaj) |
| verifiable | very fiable | Phrase: "concrete and verifiable" goals (Dominik Kundel; video description) |
| vibe check | why check | Phrase: "vibe checks fail in production" (Philipp Schmid; inferred from description) |
| vibe coding | live coding | Phrase (inferred; Clare Liguori) |
| virtio-gpu | vert IO GPU | Paravirtualized GPU device for VMs (slide) |
| Vitest | V test | `npx vitest` |
| Warp Factories | war factories | Warp's software-factory platform (Ben Holmes talk) |
| WorkOS | | Auth company (AuthKit, WorkOS CLI); Nick Nisi |
| worktree | work tree | git worktree |
| write amplification | right amplification | Phrase: storage term (context) |
| XLSX | X files | Excel file format (XML inside) |
| Zig | Zigg | Programming language; Bun's Zig-to-Rust port |
