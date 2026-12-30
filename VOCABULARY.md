# Transcript Vocabulary

Terms that speech-to-text (YouTube captions, Whisper) gets wrong in this wiki's domain. Claude checks every transcript against this list during ingest and adds new entries after each transcript ingest (see "Transcripts" in CLAUDE.md). `video2raw` sends the Term column to Whisper as a spelling hint.

Add a term once it was misheard or is likely to be: product and company names, people, acronyms, jargon. Common words go here only as a phrase that gets misheard ("merge to main").

| Term | Heard as | Notes |
|---|---|---|
| Adam Wolff | Adam Wolfe | Anthropic engineer on Claude Code's bash tool (spelling inferred) |
| agent | Asian, agency | |
| agentic search | genetic search | Agent searches with grep, SQL, scripts |
| Antithesis | | Deterministic simulation testing company |
| Arize AI | Rise AI | Laurie Voss's company |
| AskUserQuestion | ask user questions, ask user question tool | Claude Code's question-picker tool |
| AudioContext | audio context | Web Audio API class; Matt Pocock's cannot-fail test example |
| auto mode | automo, automo classifier | Claude Code permission mode with a safety classifier (Lydia Hallie) |
| bash | hash | "bash tools" |
| Beads | BEADS | Steve Yegge's issue/Kanban tool (inferred) |
| Bombadil | | Antithesis UI property-based testing library |
| Claude Agent SDK | Cloud Agent SDK, cloud agent SDK | Formerly Claude Code SDK |
| Claude Code | Cloud Code, cloud code, cloud codes, Clojure Code, CloakCode | |
| Claude Code projects | CloakCode projects | Claude Code orchestrator feature, beta in November 2026 (name inferred) |
| Claude Plays Pokémon | Cloud Play's Pokémon | Anthropic's Pokémon-playing agent stream |
| CLAUDE.md | cloud.md, Claude MD, Cloud MD, cloud dot MD, custom Cloud identity, the Claude that I made | Claude Code instruction file |
| CodeRabbit | code rabbit | Third-party AI code review service |
| CODING_STANDARDS.md | coding standards.md, a file called coding standards | Matt Pocock's file for reviewer-only standards (inferred) |
| Copilot | co-pilot | GitHub Copilot, named as an AI autocomplete tool |
| Cursor Bugbot | cursor bug bot, BugBot | Cursor's AI PR reviewer |
| --dangerously-skip-permissions | dangerously skip permission | Claude Code flag that bypasses permission prompts |
| data moat | data mode | Business advantage from proprietary data |
| Dex Horthy | Dex Hardy, Dex Hadley, Dexter Horty | HumanLayer founder; smart zone / dumb zone |
| /doctor prompt-audit | doctor prompt audit | Claude Code command that audits CLAUDE.md and skills for a model |
| .env | end file, our.env | Secrets file; target of deny rules |
| err on the side | air on the side | Phrase (Max Kanat-Alexander) |
| Fable 5.2 | Fable 52 | Anthropic model, launched November 2026 |
| Gergely Orosz | Gergo Orosz | The Pragmatic Engineer newsletter; product-minded engineer (inferred) |
| git | get | "get diff", "get history" |
| /goal | slash goal | Slash command for long persistent agent work (inferred; Jediah Katz) |
| Grok Bot | Rock Bot, Graphbot, Graphdat, Grokbot, Grockbot, GrokBot | xAI desktop agent (x.ai/bot); poteto works on it |
| Grok Build | Grokbuild, Grock build, Groq build, drop build | Name poteto uses for Cursor after a rename (spelling inferred) |
| HumanLayer | Human Layer | Dex Horthy's company |
| in-workflow tooling | inward flow tooling | Max Kanat-Alexander: checks that run without anyone choosing to run them |
| Jediah Katz | Jedidiah | SpaceX AI agent-harness engineer, ex-Cursor; @jediahkatz |
| John Ousterhout | John Osterhout | Author of A Philosophy of Software Design; deep modules |
| jq | JQ | JSON command-line tool |
| Lauren | Laura, Lawrence | Lauren Tan (poteto) |
| Laurie Voss | | Arize AI developer relations, npm co-founder; product engineer talk |
| LittleSnitch | little snitch, nilux (Linux) | Network monitor; "LittleSnitch for Linux" in Tejas Kumar's demo |
| LLMs | yellow lamps, LM | Whisper small |
| Lydia Hallie | | Anthropic, Claude Code developer relations |
| mattpocock/skills | macpocockskills | Matt Pocock's skills repository on GitHub |
| Max Kanat-Alexander | | Capital One principal software engineer; disposable vs durable software talk |
| merge to main | merge domain | |
| MLE-Bench | MLEBench | Machine-learning engineering benchmark |
| multi-agent harness | multimodal harness | Phrase (inferred; Jediah Katz on Cursor's browser run) |
| OpenRAG | open rag | IBM's open-source RAG distribution (name inferred) |
| OpenSpec | Open Spec | Spec-driven development framework |
| Opus 4.5 | Opus 45, Opus 4 5 | Claude model (November 2025) |
| Opus 5.5 | Opus 55, Opus 5 5 | Claude model (September 2026) |
| Patrick Debois | | Speaker at Tessl; concurrent delivery (concurrent.cd) |
| PlanetScale | Planet Scale | Database company; query reports as factory trigger |
| PokéAPI | Poké API, Google API | Pokémon REST API (Thariq Shihipar demo) |
| poteto | potato | Lauren Tan's handle; also "the poteto pyramid" |
| prose | pros | poteto's pyramid layer: rules, skills, AGENTS.md |
| pstack | P-stack, potato stack | poteto's agent plugin |
| Qwen | Quinn | Alibaba open-weight model family (inferred) |
| Sean Grove | Shawn Grove | OpenAI; "whoever writes the spec is now the programmer" |
| show-me | show me skill | Dex Horthy's HumanLayer skill for visual answers |
| SpaceX AI | SpaceX SI, SpaceX | poteto's and Jediah Katz's employer; "SpaceXAI" in titles, "SpaceX Super Intelligence" on a slide (so "SI" may be correct) |
| SQLite | SQL light | |
| SWE-Bench-Lite | SweetBench light | Subset of SWE-bench |
| swyx | Swix, Swicks, Swyx | "The Rise of the AI Engineer" (2023); AI Engineer conference |
| Tejas Kumar | | IBM AI developer advocate; harnesses talk |
| Tessl | Tessel | AI-native development company; Patrick Debois works there |
| Thariq Shihipar | Tariq | Anthropic, Claude Agent SDK; trq212 |
| tldraw | TLDraw, TL Draw | Whiteboard tool |
| tool call | tool called | "a tool call matches a deny rule" |
| tracer bullets | traceable bullets, trace bullets | Vertical slices (Pragmatic Programmer); Matt Pocock |
| trq212 | TRQ212 | Thariq Shihipar's X handle |
| unsure | on shore | Phrase: "the agent is unsure" |
| Vitest | V test | `npx vitest` |
| worktree | work tree | git worktree |
| XLSX | X files | Excel file format (XML inside) |
