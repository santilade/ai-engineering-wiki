# Effective harnesses for long-running agents

- URL: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
- Author / org: Justin Young, Anthropic (Engineering)
- Published: 2025-11-26
- Fetched: 2026-11-29

## Key points
- Agents are asked to do work spanning hours or days, but making consistent progress across multiple context windows is still an open problem: each session starts with no memory of the previous one, like engineers working shifts.
- Proposed two-part solution for the Claude Agent SDK: an initializer agent that sets up the environment on the first run, and a coding agent that makes incremental progress each session and leaves clear artifacts for the next.
- The Claude Agent SDK is a general-purpose agent harness with context management such as compaction, but compaction alone is not sufficient: Opus 4.5 in a loop across context windows, given only a high-level prompt ("build a clone of claude.ai"), falls short of a production-quality web app.
- Failure mode 1: the agent tries to do too much at once (one-shot the app), runs out of context mid-implementation, and leaves the next session a half-implemented, undocumented feature.
- Failure mode 2: later in a project an agent sees progress and declares the job done.
- Fix: set up an initial environment that lays out all features, and prompt each session to make incremental progress and end in a "clean state" (code fit to merge to main: no major bugs, orderly, documented).
- The initializer creates an `init.sh` script, a `claude-progress.txt` log of what agents have done, and an initial git commit. The key insight is letting a fresh-context agent quickly understand the state of work via the progress file plus git history.
- Feature list: the initializer writes a comprehensive JSON file of feature requirements (over 200 for the claude.ai clone), all initially marked failing. Coding agents may only change the `passes` field, with strongly worded instructions not to remove or edit tests. JSON was chosen because the model is less likely to inappropriately change it than Markdown.
- Incremental progress: the coding agent works on one feature at a time, commits to git with descriptive messages and writes progress summaries; git lets it revert bad changes and recover working states.
- Testing: without explicit prompting Claude marked features complete after unit tests or curl checks without verifying end-to-end. Prompting it to use browser automation (Puppeteer MCP) and test as a human user would dramatically improved performance. Limits remain, for example it cannot see browser-native alert modals.
- Getting up to speed: each coding session runs `pwd`, reads git logs and progress files, reads the feature list and picks the highest-priority unfinished feature, starts the dev server via `init.sh`, and runs a basic end-to-end test before new work so a broken state is fixed first.
- A table maps four failure modes to fixes: premature victory (feature list, one feature per session); buggy/undocumented state (git repo, progress notes, start-of-session test, end-of-session commit); premature "done" marks (self-verify, mark passing only after careful testing); time lost figuring out how to run the app (`init.sh`).
- Open questions: whether one general-purpose coding agent or a multi-agent architecture (testing, QA, cleanup agents) performs better, and how to generalize beyond full-stack web apps (for example scientific research, financial modeling).
- Footnote: the initializer and coding agents differ only in their initial user prompt; system prompt, tools and harness are otherwise identical.

## Quotes
- "getting agents to make consistent progress across multiple context windows remains an open problem."
- "Imagine a software project staffed by engineers working in shifts, where each new engineer arrives with no memory of what happened on the previous shift."
- "However, compaction isn’t sufficient."
- "After some features had already been built, a later agent instance would look around, see that progress had been made, and declare the job done."
- "It is unacceptable to remove or edit tests because this could lead to missing or buggy functionality."
- "the model is less likely to inappropriately change or overwrite JSON files compared to Markdown files."
- "Providing Claude with these kinds of testing tools dramatically improved performance"
