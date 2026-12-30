# Transcript Vocabulary

Terms that speech-to-text (YouTube captions, Whisper) gets wrong in this wiki's domain. Claude checks every transcript against this list during ingest and adds new entries after each transcript ingest (see "Transcripts" in CLAUDE.md). `video2raw` sends the Term column to Whisper as a spelling hint.

Add a term once it was misheard or is likely to be: product and company names, people, acronyms, jargon. Common words go here only as a phrase that gets misheard ("merge to main").

| Term | Heard as | Notes |
|---|---|---|
| abort | onboarding | Phrase: "how often I'm aborting it" (pressing ESC; Armin Ronacher slide "ESC aborts") |
| Adam Wolff | Adam Wolfe | Anthropic engineer on Claude Code's bash tool (spelling inferred) |
| agent | Asian, agency | |
| Agentic AI Foundation | AI agentic AI Foundation | Linux Foundation body (AAIF); goose, MCP, AGENTS.md (Luke Alvoeiro talk) |
| agentic coding | gentle coding | Phrase (inferred; Thariq Shihipar) |
| agentic coding assistant | agent encoding assistant | Phrase (Clare Liguori on Kiro; inferred) |
| agentic search | genetic search | Agent searches with grep, SQL, scripts |
| AGENTS.md | agents.md | Repository instruction file for agents |
| Andrej Karpathy | Andre Karpathy | AI researcher; LLM Wiki, vibe coding (Laurie Voss talk) |
| Andy Matuschak | | Researcher; Quantum Country with Michael Nielsen; "books don't work" (Geoffrey Litt talk) |
| Antithesis | | Deterministic simulation testing company |
| Arize AI | Rise AI, Arise AI, a rise | Laurie Voss's company |
| Armin Ronacher | | Earendil CTO, Pi coding agent; @mitsuhiko |
| AskUserQuestion | ask user questions, ask user question tool, ask you a question tool | Claude Code's question-picker tool |
| AudioContext | audio context | Web Audio API class; Matt Pocock's cannot-fail test example |
| auto mode | automo, automo classifier | Claude Code permission mode with a safety classifier (Lydia Hallie) |
| AutoGPT | autog | Early autonomous agent loop (2023) |
| Autowiki | auto | Factory's auto-generated, always-fresh docs from a codebase |
| BabyAGI | baby agi | Early autonomous agent loop (2023) |
| bash | hash | "bash tools" |
| Beads | BEADS | Steve Yegge's issue/Kanban tool (inferred) |
| Bedrock Mantle | Bedrock mantel | Amazon Bedrock's new inference data plane, built with Kiro |
| Bombadil | | Antithesis UI property-based testing library |
| Case | case | Nick Nisi's coding-agent harness at WorkOS (state machine on Pi) |
| .case-tested | dot case tested | Case harness test-marker file the agent faked with `touch` (Nick Nisi) |
| Cat Wu | Kat Woo | Anthropic, Claude Code (inferred; Thariq Shihipar talk) |
| ChatGPT | CH GPT | Phrase: "ChatGPT launch" (heard "CH GPT lounge") |
| Clare Liguori | Claire La Gory | AWS senior principal engineer, works on Kiro |
| Claude Agent SDK | Cloud Agent SDK, cloud agent SDK | Formerly Claude Code SDK |
| Claude Code | Cloud Code, cloud code, cloud codes, Clojure Code, CloakCode, clawed code | |
| Claude Code projects | CloakCode projects | Claude Code orchestrator feature, beta in November 2026 (name inferred) |
| Claude Plays Pokémon | Cloud Play's Pokémon | Anthropic's Pokémon-playing agent stream |
| Claude Tag | | Anthropic's proactive, multiplayer agent (Thariq Shihipar, July 2026) |
| CLAUDE.md | cloud.md, Claude MD, Cloud MD, cloud dot MD, custom Cloud identity, the Claude that I made | Claude Code instruction file |
| COBOL | cobalt | Mainframe language; Morgan Stanley's DevGen.AI reads legacy COBOL (Justin Reock, DX) |
| Coder | Coda, Coded, Curder | Company selling self-hosted remote development environments (Michael Patterson talk) |
| CodeRabbit | code rabbit | Third-party AI code review service |
| Codex | codeex | OpenAI's coding agent |
| CODING_STANDARDS.md | coding standards.md, a file called coding standards | Matt Pocock's file for reviewer-only standards (inferred) |
| context bloat | context blo | Tool schemas filling the context window (Factory slide) |
| Copilot | co-pilot | GitHub Copilot, named as an AI autocomplete tool |
| CriticGPT | critic GPT | OpenAI model (2024) trained to catch bugs in model-written code |
| Cursor | Curser | AI code editor |
| Cursor Bugbot | cursor bug bot, BugBot | Cursor's AI PR reviewer |
| --dangerously-skip-permissions | dangerously skip permission | Claude Code flag that bypasses permission prompts |
| data moat | data mode | Business advantage from proprietary data |
| DevEx | DevX | Developer-experience framework (2023), part of DX's research lineage |
| DevGen.AI | DevGen AI | Morgan Stanley's internal legacy-code agent (DX talk slide) |
| Devin | Devon | Cognition's coding agent |
| Dex Horthy | Dex Hardy, Dex Hadley, Dexter Horty, Dexter Horthy | HumanLayer founder; smart zone / dumb zone |
| /doctor prompt-audit | doctor prompt audit | Claude Code command that audits CLAUDE.md and skills for a model |
| DORA | Dora | DevOps research metrics (deployment frequency, change failure rate) |
| Droid | droid | Factory's coding agent |
| Droid whispering | droid whispering | Factory's term for choosing a model per role (Luke Alvoeiro) |
| Earendil | Arendelle | Company behind the Pi coding agent (Armin Ronacher) |
| Eliyahu Goldratt | Ellie Goldroat | Author of "The Goal"; theory of constraints |
| .env | end file, our.env | Secrets file; target of deny rules |
| err on the side | air on the side | Phrase (Max Kanat-Alexander) |
| explain-diff | explainedif, Explain Diff scale | Geoffrey Litt's skill that writes a code explainer doc with a quiz |
| Fable | Sable | Anthropic model family (Thariq Shihipar, July 2026) |
| Fable 5.2 | Fable 52 | Anthropic model, launched November 2026 |
| Faire | Fair | Company; its review agent is "Fairey" (DX talk slide) |
| FOMAT | flow mat | "Fear Of Missing Agent Time" (Clare Liguori slide) |
| FrontierCode | frontier code, Frontierbench | Cognition's "would you merge this?" benchmark (June 2026) |
| Geoffrey Litt | Jeffrey Litt | Notion design engineer; "Understanding is the new bottleneck" |
| Gergely Orosz | Gergo Orosz | The Pragmatic Engineer newsletter; product-minded engineer (inferred) |
| git | get | "get diff", "get history" |
| /goal | slash goal | Slash command for long persistent agent work (inferred; Jediah Katz) |
| Greptile | Graptile | AI code reviewer that builds a graph of the repository |
| Grok Bot | Rock Bot, Graphbot, Graphdat, Grokbot, Grockbot, GrokBot | xAI desktop agent (x.ai/bot); poteto works on it |
| Grok Build | Grokbuild, Grock build, Groq build, drop build | Name poteto uses for Cursor after a rename (spelling inferred) |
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
| Linear | linear | Issue tracker; "Linear ticket" |
| linters | liners, llinters | Phrase: "linters, types, tests" |
| LittleSnitch | little snitch, nilux (Linux) | Network monitor; "LittleSnitch for Linux" in Tejas Kumar's demo |
| LLMs | yellow lamps, LM, LMS | Whisper small |
| Luke Alvoeiro | | Factory, leads core agent harness; started goose at Block |
| Lydia Hallie | | Anthropic, Claude Code developer relations |
| Margaret-Anne Storey | Margaret Stories | Scholar credited with the term "cognitive debt" (spelling inferred) |
| mattpocock/skills | macpocockskills | Matt Pocock's skills repository on GitHub |
| Max Kanat-Alexander | | Capital One principal software engineer; disposable vs durable software talk |
| merge to main | merge domain | |
| METR | MER, Meter | AI evaluation organization; its developer productivity study |
| MLE-Bench | MLEBench | Machine-learning engineering benchmark |
| multi-agent harness | multimodal harness | Phrase (inferred; Jediah Katz on Cursor's browser run) |
| Nicholas Carlini | Nicholas Carini, Carini | Anthropic researcher; agent-built C compiler (Feb 2026) |
| Nick Nisi | | WorkOS DX engineer; Case harness; nicknisi |
| OpenClaw | Open Claw | Open-source personal-assistant agent that runs on your own computer |
| OpenRAG | open rag | IBM's open-source RAG distribution (name inferred) |
| OpenSpec | Open Spec | Spec-driven development framework |
| Opus 4.5 | Opus 45, Opus 4 5 | Claude model (November 2025) |
| Opus 5.5 | Opus 55, Opus 5 5 | Claude model (September 2026) |
| Patrick Debois | | Speaker at Tessl; concurrent delivery (concurrent.cd) |
| Peking University | PKing University | Multi-pass code review study (Laurie Voss talk; inferred) |
| Perl | Pearl | Programming language |
| Pi | Py, PyCoding agent, PyAutoResearch | Earendil's coding agent; "Pi coding agent", "Pi autoresearch" plugin |
| PlanetScale | Planet Scale | Database company; query reports as factory trigger |
| PokéAPI | Poké API, Google API | Pokémon REST API (Thariq Shihipar demo) |
| poteto | potato | Lauren Tan's handle; also "the poteto pyramid" |
| PRD | PRDS | Product requirements document; plural PRDs |
| prefill | preferring | Phrase: "stop prefilling" (inferred; prompt caching) |
| prose | pros | poteto's pyramid layer: rules, skills, AGENTS.md |
| pstack | P-stack, potato stack | poteto's agent plugin |
| Qwen | Quinn | Alibaba open-weight model family (inferred) |
| Ryan Lopopolo | Ryan the Populous, Ryan Leuppolo | OpenAI; harness engineering post (2026-02-11) |
| Sarah Guo | Sarah Quo | AI investor; essay on mergeability as a training signal (Laurie Voss talk) |
| Sean Grove | Shawn Grove | OpenAI; "whoever writes the spec is now the programmer" |
| show-me | show me skill | Dex Horthy's HumanLayer skill for visual answers |
| Simon Willison | Simon Wilson, Simon Ellison | Blogger, Datasette; AI engineering commentator |
| skill | scale | Phrase: "put the skill on the internet", "the explain-diff skill" (Geoffrey Litt) |
| Sonnet 3.5 new | 3 sign of 3.5 new | Claude model (October 2024 upgrade; inferred) |
| SPACE framework | space framework | Developer-productivity framework (2021) |
| SpaceX AI | SpaceX SI, SpaceX | poteto's and Jediah Katz's employer; "SpaceXAI" in titles, "SpaceX Super Intelligence" on a slide (so "SI" may be correct) |
| SQLite | SQL light | |
| SRE | S SRRES, S sur, SR | Site reliability engineer(ing); plural SREs |
| sunk-cost bias | cost bias | Phrase: creator-verifier "removes sunk-cost bias" (Factory slide) |
| SWE-bench | Swebench, SWEBench, SweetBench | Coding benchmark; also SWE-bench Pro, SWE-bench Verified |
| SWE-Bench-Lite | SweetBench light | Subset of SWE-bench |
| swyx | Swix, Swicks, Swyx | "The Rise of the AI Engineer" (2023); AI Engineer conference |
| TanStack Start | TanStack start | React meta-framework; `start.ts` implicit contract (Nick Nisi) |
| Tejas Kumar | | IBM AI developer advocate; harnesses talk |
| Tereza Tížková | Teresa, Theresa | Factory; software factory World's Fair talk; @tereza_tizkova |
| Tessl | Tessel | AI-native development company; Patrick Debois works there |
| Thariq Shihipar | Tariq, Tarik, Tarik Shaupar | Anthropic, Claude Code and Claude Agent SDK; trq212 |
| tldraw | TLDraw, TL Draw | Whiteboard tool |
| tokenmaxxing | token maxing | Maximizing token use (Factory slide meme) |
| tool call | tool called | "a tool call matches a deny rule" |
| tracer bullets | traceable bullets, trace bullets | Vertical slices (Pragmatic Programmer); Matt Pocock |
| trq212 | TRQ212 | Thariq Shihipar's X handle |
| unhobble | on hobble | "Unhobbling Claude" (Thariq Shihipar slide) |
| unsure | on shore | Phrase: "the agent is unsure" |
| vibe coding | live coding | Phrase (inferred; Clare Liguori) |
| Vitest | V test | `npx vitest` |
| WorkOS | | Auth company (AuthKit, WorkOS CLI); Nick Nisi |
| worktree | work tree | git worktree |
| XLSX | X files | Excel file format (XML inside) |
| Zig | Zigg | Programming language; Bun's Zig-to-Rust port |
