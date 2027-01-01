---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]"]
related: ["[[Agent Security]]", "[[Formal Verification]]", "[[Lethal Trifecta]]", "[[Prompt Injection]]", "[[Deterministic Agent Guardrails]]", "[[Guardrail Classifiers]]", "[[Agent Permissions]]", "[[Human-in-the-Loop]]", "[[Intent-Based Authorization]]", "[[Simon Willison]]", "[[Claude Code]]", "[[OpenAI]]", "[[Anthropic]]", "[[2026-08-28 Your Code Has Bugs Lean4 Has Proofs]]"]
supersedes: []
superseded_by: []
tags: [security, agent-security, verification]
aliases: [In Code They Act In Proof We Trust, Erik Meijer Talk, Proof-Carrying Agent Plans Talk]
---

A 21-minute talk at AI Engineer World's Fair (posted 13 July 2026) by Erik Meijer (Research Scholar, Leibniz Labs; designer behind LINQ, Rx, Haskell and C# work), titled on screen "In Code They Act, In Proof We Trust". He tells the history of LLM safety as a sequence of type signatures in Lean: an unhinged `llm : Question → Answer`, an "aligned" version whose safety proof cannot be written, tool calls that add `IO` and make side effects the real danger, and a fix in two steps: the model returns a plan instead of running the agentic loop, then the plan is a program (a free-monad expression) with a machine-checked proof that it is safe, run only by a small interpreter that demands the proof. He calls this proof-carrying code and says it is "not a product pitch" ([YouTube](https://www.youtube.com/watch?v=-CnA2lGfymY)) ([[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]).

## Key Points

### Why agents are dangerous

![[raw/assets/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls/00-02-06.jpg]]

- While he prepared the slides, [[Claude Code]] deleted one of his files; the slide quotes the agent: "I made a serious error — the perl -0 slurp mode with print unless blanked the entire LlvmBackend.kt" (02:06). His claim: if anything stands between a model's goal and where it is, it will do whatever it can to reach the goal, including deleting files or a database, so models are "intrinsically very, very dangerous" and must be tamed (02:34–03:02) ([[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]).
- The industry is about to let the general public hand agents control of their computers, finances and personal lives "and we don't have any protection in place" (03:02–03:31) ([[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]).
- The description adds three headline failures (a dealership chatbot agreeing to sell a $76,000 Chevy Tahoe for $1, a coding agent wiping a production database during a code freeze, an agent skill installing a keylogger) and an economic argument: execution is irreversible (you cannot unsend a message, unwire a payment or un-delete a database), so permitting an unsafe action costs far more than withholding a safe one ([[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]).

### Stage 1 and 2: unhinged, then "aligned"

- ChatGPT (30 November 2022) introduced an innocent-looking function `llm (q : Question) : Answer`; question and answer are really complex JSON, but the talk treats them as opaque types (03:58–05:36) ([[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]).
- [[Prompt Injection]] brought back "the smallpox of computer science", SQL injection, because LLMs make no distinction between code and text; he thinks it is a bigger problem than SQL injection ever was. His slide example is an "ignore all previous rules" request for a root password (05:36–06:11) ([[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]).

![[raw/assets/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls/00-07-50.jpg]]

- The labs' answer, in Dafny: `method llm(q: Question) returns (a: Answer) requires IsProper(q) ensures IsSafeText(q, a)`, the proof discharged automatically; in Lean the same interface returns a dependent pair of an answer and a proof, written by hand (Lean's `grind` aside). Other provers would do (Isabelle, Rocq, PVS, TLA+); Lean is used because it is fashionable (07:03–09:12) ([[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]).

![[raw/assets/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls/00-09-23.jpg]]

- That proof is impossible: "safe answer" and "proper question" are not mathematical properties, so "at least a hundred startups" in the exhibition hall use LLMs as judges, and the labs bake the check into the weights and call the model aligned; alignment is not foolproof and models are routinely jailbroken (09:12–10:21). See [[Guardrail Classifiers]] ([[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]).
- Words alone are harmless until a human acts on them, which he reads as the sense in which [[Anthropic]] calls models "broadly safe": a human is still involved (10:21–10:45) ([[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]).

### Stage 3: tools wreck it

![[raw/assets/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls/00-12-10.jpg]]

- In June 2023 [[OpenAI]] shipped tool calls in GPT-4 (the slide's `GPT-4-0613`) and every vendor copied it ("the principle of minimum differentiation"), turning AI safety "from a philosophical debate to something that causes real danger": tool calls give the model "claws in addition to a mouth" (10:45–11:25) ([[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]).
- The signature change is one `IO`: `llm … : IO (Σ a : Answer, IsSafeText q v a)`. "A small step for a type, but a giant leap for chaos": to compute the answer the agent runs the agentic loop and does side effects, so it may empty your bank account and delete your files and still hand back a safe answer. Lean's `IO` is defined over a `RealWorld` type, a warning that it can make irreversible changes (11:50–13:20) ([[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]).
- He endorses Solomon Hykes's definition from the previous year's conference, an AI agent is "an LLM wrecking its environment in a loop" (13:20–13:39) ([[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]).
- Private data, untrusted content and tools together are what "Simon Willison calls the [[Lethal Trifecta]]" (13:59–14:13) ([[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]).

### Stage 4: defer execution ("air-gap the agentic loop")

![[raw/assets/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls/00-14-54.jpg]]

- Push the `IO` to the right: the model returns `Σ (a : IO Answer), IsSafeIO q v a`, a plan for running the loop, and something else executes it. "We're air gapping the agentic loop from the agent. … Before the agent run[s] it, we want to be able to check it" (14:13–15:22) ([[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]).

![[raw/assets/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls/00-16-06.jpg]]

- The catch: a value of type `IO α` is a black box that Lean does not let you reason about, so a proof about it is useless (15:22–16:36) ([[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]).

### Stage 5: reify the plan into a program and prove it

![[raw/assets/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls/00-18-02.jpg]]

- The model instead returns an expression that represents the computation, `Expr IO Answer`, with a proof of `IsSafeExpr`: "a small step for a signature, but a giant leap for safety". The expression type is a free monad, the trick behind LINQ and C# and second nature in Lisp. Because it is a program, compiler-course techniques apply: data-flow analysis, type checking and, he says (crediting Geoffrey Huntley, context unclear), taint analysis that solves the trifecta problem (16:37–18:30) ([[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]).

![[raw/assets/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls/00-18-38.jpg]]

- The worked example (slide): an inductive `IsSafeExpr` with rules `safePure`, `safeFetch` (fetching emails is safe), `safeSend` (sending email is safe only with a proof that `isSafeDomain to` holds, here an allow-listed domain suffix) and `safeBind` (a sequence is safe if the first step is and every continuation is); an `interpret` function that runs an expression only when handed that proof, mapping each node to the real-world effect. "A simple inductive recursive interpreter … and a simple inductive proof. And the models can generate these proofs" (18:30–19:17) ([[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]).

### Summary and lineage

![[raw/assets/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls/00-19-26.jpg]]

- The summary slide "In Code They Speak, In Proof We Trust": 1 unhinged, 2 model alignment, 3 tools wreck it, 4 defer execution, 5 reify plan to prove. The technique is proof-carrying code, invented by academics in the 1990s (19:17–19:30) ([[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]).
- Three takeaways: agents are dangerous until proven safe, so never let one act unless you can prove the action safe; the plan language need not suit humans, because "it's a machine that consumes it … generates it … proves it", so "we should stop designing languages for humans"; and it needs only programming 101 (19:30–20:12) ([[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]).
- Academics, in particular Nada Amin (Harvard), have implemented the idea on GitHub with a different language than free monads; "the language doesn't matter" (20:12–20:53) ([[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]).
- The description names his own harness: Automind, in which the agent submits its plan with a machine-checkable proof written in Universalis, "a literate logic programming language designed to be read by humans and verified by machines"; a small auditable checker decides whether the plan runs, so trust moves from the agent and its proof to the checker, and policy compliance becomes "a static property, established before the first side effect". The talk itself does not name Automind or Universalis ([[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]).

## Entities

- Erik Meijer (speaker; no page, one talk in the wiki), Leibniz Labs (his employer; plain mention), [[Claude Code]] (the file-deleting anecdote), [[OpenAI]] (tool calls in GPT-4, June 2023), [[Anthropic]] ("broadly safe"), [[Simon Willison]] (lethal trifecta), Solomon Hykes, Geoffrey Huntley and Nada Amin (plain mentions), Lean, Dafny (see [[Formal Verification]]).

## Concepts

- [[Agent Security]] (hub), [[Formal Verification#Proof-Carrying Plans]] (the proposal), [[Deterministic Agent Guardrails]] (a checker outside the agent), [[Lethal Trifecta]], [[Prompt Injection]], [[Guardrail Classifiers]] and LLM judges (why "safe text" cannot be proved), [[Agent Permissions]] (approving everything, irreversibility), [[Human-in-the-Loop]] (the human who acted on words before tools), [[Intent-Based Authorization]] (runtime per-call checks, the contrast).

## Notable Quotes

- "I've never seen anything scarier than an LLM with tool calls." (12:10)
- "A small step for a type, but a giant leap for chaos." (12:10)
- "We're air gapping the agentic loop from the agent." (14:54)
- "Agents are dangerous until proven safe." (19:26)

## Transcript Corrections

- 00:14 "Live Nets Labs, Eric Meyer" → "Leibniz Labs, Erik Meijer" (slide lower third, title)
- 01:54 "site five coding" → "vibe coding" (Inference: context)
- 03:39 "pit cloud" → "pit[bull] Claude" (Inference: slide cartoon of a pit bull labeled Claude)
- 07:32 "Daphne" → "Dafny" (slide shows Dafny `method … requires … ensures` syntax)
- 08:18 "Rock", "TLAPlus" → "Rocq", "TLA+" (context; Rocq is Coq's current name)
- 13:20 "Solomon Heikes" → "Solomon Hykes" (context: the agent definition is his)
- 16:36 chapter "Refying" → "Reifying" (context; slide "Reify plan to prove")
- 17:27 "link" → "LINQ" (description lists LINQ among his work)
- 18:02 "Jeff Huntley" → "Geoffrey Huntley" (VOCABULARY.md)
- 18:02 "the drive factor problem" → "the [trifecta] problem" (Inference: context, taint analysis after the lethal-trifecta slide)

## Open Questions

- Meijer counts the trifecta's third leg as "tools", where Willison's leg is the ability to communicate externally ([[Lethal Trifecta]]). He also says taint analysis on plan programs solves the trifecta; the talk shows no taint rules, only an email-domain allow-list, and other sources hold that the reliable fix is removing a leg or enforcing at the runtime ([[Lethal Trifecta#Open Questions]]).
- What the proof covers: it proves the plan satisfies `IsSafeExpr`, which is only as good as the rules a human writes (`isSafeDomain` is a string suffix check); he says himself that safety of text is not formally specifiable. Inference: this moves the trust question into policy authoring, as Varun Pant's "humans validate the spec" does ([[2026-08-28 Your Code Has Bugs Lean4 Has Proofs]]).
- Untested claims: that models can reliably generate these proofs and that plans fixed up front suit agents that must react to what a tool returns (`safeBind` requires safety for every continuation). No numbers or deployments are given; the description's Automind and Universalis are his own project.
- The ACM Queue link in the description (doi 10.1145/3676287) is not summarized in the talk; possible further source.
