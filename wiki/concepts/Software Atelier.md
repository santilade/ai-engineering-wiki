---
type: concept
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]", "[[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-00-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-07-58.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-15-00.jpg]]", "[[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]", "[[raw/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor]]"]
related: ["[[2026-11-22 Build the Workshop Before the Software Factory]]", "[[Armin Ronacher]]", "[[Software Factory]]", "[[Michelin Kitchen]]", "[[AI Slop]]", "[[Human-in-the-Loop]]", "[[Theory of Constraints]]", "[[Disposable vs Durable Software]]", "[[Reward Hacking]]", "[[Formal Verification]]", "[[Inner Loop and Outer Loop]]", "[[2026-09-27 Orchestras Not Factories]]", "[[Software Orchestra]]", "[[2026-04-18 The Friction Is Your Judgment]]", "[[2026-07-12 The AI Bugpocalypse Is Here Now What]]", "[[Secure by Design]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-quality, coding-agents, security]
aliases: [Workshop Before the Factory, Atelier, The Software Atelier, Software Workshop]
---

[[Armin Ronacher]]'s metaphor for agent-assisted engineering: an atelier or workshop where a skilled maker uses powerful machines to build more ambitious, higher-quality software, as opposed to a [[Software Factory]] that mass-produces more of it. His argument is to learn to work well in the workshop before building the factory ([[2026-11-22 Build the Workshop Before the Software Factory]]).

## Explanation

- The thesis slide: "Everyone is trying to build software factories"; "Most of us, me included, have not learned to use these tools well in the workshop"; "I care about excellent software that aims higher, not mass-produced slop" ([[2026-11-22 Build the Workshop Before the Software Factory]]).
- The analogy: an artist with CNC machines, 3D printers and power tools raises the ambition of the art, not the number of pieces ([[2026-11-22 Build the Workshop Before the Software Factory]]).
- Why: the models improved but "the human did not". Human attention is limited and "we do not have more humans"; "starting got fast, finishing and maintaining did not". His own data: 141 repositories started in a year, 10 to 15 kept alive ([[2026-11-22 Build the Workshop Before the Software Factory]]). See [[Theory of Constraints]], [[Disposable vs Durable Software]].

![[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-00-30.jpg]]

### What the workshop needs

- Being able to say "not like this": push back on an agent that is "rewarded in just completing a goal", before features pile up into "the Simpsons car" and internal complexity explodes ([[2026-11-22 Build the Workshop Before the Software Factory]]). See [[Reward Hacking]].
- True skill vs. agent skill: an experienced engineer gets clearly better results from the same agent than a non-engineer ([[2026-11-22 Build the Workshop Before the Software Factory]]).
- Moderating speed by one's understanding: work only as fast as you still understand the system; Ronacher has the agent write an executive summary and an HTML explainer before verification instead of reading all the code ([[2026-11-22 Build the Workshop Before the Software Factory]]). See [[Human-in-the-Loop]].

![[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-07-58.jpg]]

### Where to spend the power

- "Spend the power on excellence": more software that is verified, faster, and in memory-safe languages ([[2026-11-22 Build the Workshop Before the Software Factory]]). See [[Formal Verification]].
- Avoid uncontrolled growth: few dependencies are fine, but shared file formats and standards need human agreement, and forking is now easier than upstreaming ([[2026-11-22 Build the Workshop Before the Software Factory]]).
- Closing slide: "We can build anything, but should we?" ([[2026-11-22 Build the Workshop Before the Software Factory]]).

![[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-15-00.jpg]]

- The security case for the same choice: Jack Cable (Corridor, formerly CISA) argues that one-time rewrites into memory-safe languages beat patching the bugs frontier models find, since 60–70% of vulnerabilities in memory-unsafe code are memory-safety bugs ([[2026-07-12 The AI Bugpocalypse Is Here Now What]]). See [[Secure by Design]].

## Related Ideas

- [[Michelin Kitchen]]: [[poteto]]'s counter-metaphor to the factory also keeps craft and a responsible maker, and the head chef designs the kitchen before adding cooks ([[2026-10-13 Michelin Kitchen Not Software Factory]]). Inference: the atelier is the one-person version of the same argument; the kitchen is about scaling a team of agents while keeping quality, the atelier about raising ambition rather than volume.
- [[Software Factory]]: the "buy-hard" critique (a factory before a product is a distraction) makes a similar sequencing point ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- [[Inner Loop and Outer Loop]]: Inference: "workshop before factory" matches the advice to fix the inner loop before automating the outer one.
- [[AI Slop]]: the atelier defines itself against "mass-produced slop" ([[2026-11-22 Build the Workshop Before the Software Factory]]).
- [[Software Orchestra]]: [[Charlie Holtz]] (June 2026) likewise wants software that feels "human and crafted", but pictures a conductor of a team of humans and agents rather than one maker in a workshop ([[2026-09-27 Orchestras Not Factories]]).

## Open Questions

- One source so far. Ronacher's evidence is his own session data; he does not say when a workshop is ready to become a factory.
