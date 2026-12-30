---
type: concept
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-12-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-13-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-14-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-18-20.jpg]]"]
related: ["[[2026-07-10 Understanding Is the New Bottleneck]]", "[[Geoffrey Litt]]", "[[Code Explainers]]", "[[Cognitive Debt]]", "[[Disposable vs Durable Software]]", "[[Prototyping]]"]
supersedes: []
superseded_by: []
tags: [software-factories, cognitive-debt, visual-communication]
aliases: [Microworld, Micro-worlds, Micro-world, Mathland, Ephemeral UI]
---

A microworld is a small, throwaway interactive environment that an agent builds so a person can understand one piece of code by living in it: a debugger, a simulation, a step-through control panel. "Agents can write code to help us understand code"; the point "isn't building software to ship" ([[2026-07-10 Understanding Is the New Bottleneck]]).

## Explanation

- Origin: Seymour Papert's "Mathland" (*Mindstorms*): a context "which is to learning mathematics what living in France is to learning French"; children programming the Logo turtle learn math. "The point isn't the robot, it's the kids that are changed" (12:04, slide) ([[2026-07-10 Understanding Is the New Bottleneck]]).
- [[Geoffrey Litt]] uses microworlds when reading prose or code does not give him "a feel" for what is going on. Fixing a bug inside one also gives "peripheral vision" on the system, which you lose if an agent just fixes the bug (13:36) ([[2026-07-10 Understanding Is the New Bottleneck]]).
- He links it to Alan Kay's vision of computers as dynamic simulations for understanding: people discovering that "code is free" and that they can make ephemeral UIs, debuggers and playgrounds are rediscovering "the goal all along" (18:20) ([[2026-07-10 Understanding Is the New Bottleneck]]).

![[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-13-04.jpg]]

## Examples

- **Prolog interpreter debugger**: an "ephemeral UI" Claude built only to visualize Litt's interpreter; scrub a step-by-step timeline, see all state at each step, leave comments on the timeline (13:04) ([[2026-07-10 Understanding Is the New Bottleneck]]).
- **Website port as a video game**: instead of trusting a migration script, a control panel ("Astro Port Generator") shows the old site and the new one side by side, the commands of each stage and the file trees; he clicks "next" through the stages, getting the benefit of porting by hand "without the pain" (14:10–14:18) ([[2026-07-10 Understanding Is the New Bottleneck]]).

![[raw/assets/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion/00-14-18.jpg]]

## Related Ideas

- [[Code Explainers]]: the document form; Litt says microworlds give an intuitive sense "deeper and richer than just a written document" (01:32) ([[2026-07-10 Understanding Is the New Bottleneck]]).
- [[Disposable vs Durable Software]]: Inference: a microworld is disposable software by design, built for one person and one question.
- [[Prototyping]]: Inference: both are cheap agent-built code not meant to ship; a prototype tests an idea for the product, a microworld helps understand existing code.
- [[Cognitive Debt]]: microworlds are one of Litt's ways to keep understanding up ([[2026-07-10 Understanding Is the New Bottleneck]]).
