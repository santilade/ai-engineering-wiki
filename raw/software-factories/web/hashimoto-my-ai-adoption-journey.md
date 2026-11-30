# My AI Adoption Journey

- URL: https://mitchellh.com/writing/my-ai-adoption-journey
- Author / org: Mitchell Hashimoto (personal blog)
- Published: 2026-02-05
- Fetched: 2026-11-29

## Key points
- Adopting any meaningful tool goes through three phases: inefficiency, adequacy, then workflow- and life-altering discovery. The post aims to be a measured, non-hyped account; it was written by hand.
- Step 1, drop the chatbot: chat interfaces have limited utility for coding, especially in brownfield projects (copy-pasting, repeated correction). To find value you must use an agent: an LLM that can chat and invoke external behavior in a loop, at minimum able to read files, execute programs and make HTTP requests.
- Step 2, reproduce your own work: Claude Code initially did not impress him, so he redid his manual commits with an agent. Lessons: split sessions into clear, actionable tasks; separate planning from execution for vague requests; give the agent a way to verify its work so it fixes its own mistakes and prevents regressions. Part of the gain was knowing when not to use an agent.
- Step 3, end-of-day agents: the last 30 minutes of each day kick off agents for deep research, parallel exploration of vague ideas, and issue/PR triage (reports only, no agent responses). Agents usually finished in under half an hour; he did not run agents in loops all night. This gave a "warm start" the next morning.
- Step 4, outsource the slam dunks: delegate tasks the agent will almost certainly solve well, one at a time in the background, while doing deep work. Turn off agent notifications; the human controls when to context-switch. Working manually on other tasks counteracts skill-formation loss on delegated tasks.
- Step 5, engineer the harness: agents are more efficient when they get the right result the first time; the surest way is fast, high-quality tools that automatically tell the agent when it is wrong.
- He calls this "harness engineering": whenever an agent makes a mistake, engineer a solution so it never makes that mistake again. He is not sure the term is industry-accepted.
- Form 1, better implicit prompting: update AGENTS.md (or equivalent) for simple repeated errors such as wrong commands or wrong APIs. In the Ghostty example each line answers a bad agent behavior and almost completely resolved them.
- Form 2, actual programmed tools: scripts to take screenshots, run filtered tests, etc., usually paired with an AGENTS.md change so the agent knows they exist.
- The aim is both to prevent repeated Bad Things and to let agents verify they are doing a Good Thing.
- Step 6, always have an agent running: if none is running, ask whether one could be doing something useful. He likes slower, more thoughtful models (Amp's deep mode, which he says is basically GPT-5.2-Codex) that can take 30+ minutes for small changes but give very good results. He runs one agent, not many, and has a background agent running maybe 10 to 20% of a working day. Only run agents for truly helpful tasks.
- Today: he is having success with AI tooling, does not care whether AI is here to stay, expects to find this post naive later, respects others' choices, and has no financial stake in AI companies. Footnote: skill-formation issues in juniors worry him.

## Quotes
- "An agent is the industry-adopted term for an LLM that can chat and invoke external behavior in a loop"
- "If you give an agent a way to verify its work, it more often than not fixes its own mistakes and prevents regressions."
- "Don't let the agent notify you."
- "The most sure-fire way to achieve this is to give the agent fast, high quality tools to automatically tell it when it is wrong."
- "It is the idea that anytime you find an agent makes a mistake, you take the time to engineer a solution such that the agent never makes that mistake again."
- "Each line in that file is based on a bad agent behavior, and it almost completely resolved them all."
- "I'm making an earnest effort whenever I see an agent do a Bad Thing to prevent it from ever doing that bad thing again."
- "I don't want to run agents for the sake of running agents."
