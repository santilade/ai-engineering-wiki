---
type: concept
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/AI Engineering Disciplines.pptx]]", "[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.25.55.png]]", "[[raw/software-factories/repos/mattpocock-skills/README]]", "[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/warp/transcript.txt]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]"]
related: ["[[Skill Evals]]", "[[Anti-Rationalization Tables]]", "[[Context Engineering]]", "[[Agent Verification]]", "[[Deterministic Agent Guardrails]]", "[[Encode Lessons in Structure]]", "[[Retrospective Loop]]", "[[AI Engineering Disciplines]]", "[[Factory Engineering]]", "[[Matt Pocock Skills]]", "[[pstack]]", "[[Addy Osmani Agent Skills]]", "[[Superpowers]]", "[[Kitchen Project]]", "[[Warp Factories]]", "[[Claude Code]]", "[[Cursor]]", "[[poteto]]", "[[2026-10-08 AI Engineering Disciplines]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-26 pstack Repo]]", "[[2026-11-27 Matt Pocock Skills Repo]]", "[[2026-11-28 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-11-28 Poteto Slop Into Gold Talk]]", "[[2026-11-28 Warp Cloud Software Factories Talk]]", "[[Factory Project]]", "[[Michelin Kitchen]]", "[[OpenCode]]", "[[Spec-Driven Development]]", "[[Skill Libraries Compared]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[Hermes]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, agents, prompting]
aliases: [skills, SKILL.md, skill packs]
---
Portable markdown files (`SKILL.md` with `name` and `description` frontmatter) that describe a process; an agent loads one when the user types it or when its description matches the task. Three public packs (Pocock, pstack, Osmani) and the vault owner's POC designs all use skills, but they rank them differently: Osmani makes skills the main mechanism, while poteto puts prose, skills included, at the bottom of the trust pyramid.

## Explanation

### What a skill is

- A skill is a process in markdown ([[2026-10-13 Michelin Kitchen Not Software Factory#Skills philosophy]]); "steps, not facts" ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]). The comparison video calls skills "a seasoned engineer's brain compressed into markdown" ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Addy Osmani's pack (as the video describes it)]]). The AI Engineering Disciplines deck says skills bundle tools with instructions ([[2026-10-08 AI Engineering Disciplines#The eleven disciplines (slides 3-13)]]).
- Required anatomy: `skills/<name>/SKILL.md` with `name` (matching the directory) and `description` (what it does plus "Use when" triggers, at most 1024 characters) ([[2026-11-23 Addy Osmani Agent Skills Repo#Skill anatomy]]). The agentskills.io spec limits top-level keys to name, description, license, compatibility, metadata and allowed-tools; vendor fields go under metadata ([[2026-11-23 Addy Osmani Agent Skills Repo#Skill anatomy]]). `.agents/skills/` is the cross-client convention ([[2026-10-13 Modern AI Engineering Workbook#Building your own]]).
- Only name and description sit in context at startup. Keep `SKILL.md` under 500 lines, references one level deep, and prefer scripts to inline code ([[2026-11-23 Addy Osmani Agent Skills Repo#Skill anatomy]], [[2026-10-13 Modern AI Engineering Workbook#Building your own]]).

### The description decides whether it fires

- The description is injected into the system prompt and drives discovery. It must not summarise the workflow, or the agent may follow the summary instead of the skill ([[2026-11-23 Addy Osmani Agent Skills Repo#Skill anatomy]], [[2026-10-13 Modern AI Engineering Workbook#Building your own]]).
- One clause ("even when the diff is pasted inline") lifted Osmani's review skill from 7/27 to 21/27 firings ([[2026-11-23 Addy Osmani Agent Skills Repo#Evals]]).
- [[Warp Factories]]' implementation agents skipped repository skills until a self-improvement fix told them to read skills whose descriptions match the code being touched ([[2026-11-28 Warp Cloud Software Factories Talk#Self-Improvement Loop]]).

### User-invoked vs model-invoked

- Pocock splits skills by invocation. User-invoked skills (`disable-model-invocation: true`) have a human-facing description and zero context load; model-invoked skills have a trigger description and a permanent context load. Test: "could the model usefully reach for this autonomously?" ([[2026-11-27 Matt Pocock Skills Repo#Structure and invocation]]).
- pstack sets `disable-model-invocation: true` on most skills, so they run only when typed or routed ([[2026-11-26 pstack Repo#Skills]]).
- Routers: Pocock's `ask-matt` lowers the cognitive load of many user-invoked skills but can only hint ([[2026-11-27 Matt Pocock Skills Repo#Writing for agents]]). pstack's `poteto-mode` indexes principles inline and routes to playbooks; users should not list skills in prompts ([[2026-11-26 pstack Repo#poteto-mode router]], [[2026-11-26 pstack Repo#Philosophy]]). Osmani warns never to run two packs as active routers ([[2026-11-23 Addy Osmani Agent Skills Repo#Comparison with other skill packs]]).

### Size and number

- Skills are shrinking as models improve ([[2026-10-13 Michelin Kitchen Not Software Factory#Skills philosophy]]). Too many or too long skills bloat context and fire by accident; ceremony should match the stakes ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Convergence and the presenter's advice]]).
- Pocock keeps skills short on purpose: `wait-what` is three lines because the model copies a skill's length ([[2026-11-27 Matt Pocock Skills Repo#Writing for agents]]). "If you can compose the behaviour from existing skills, it doesn't get a new skill" ([[2026-11-27 Matt Pocock Skills Repo#Scope and what is out of scope]]).
- pstack splits 59 skills into 35 working skills and 24 principle skills, one principle per skill, so a rule can be referenced by name; principle names become a steering vocabulary mid-task ("apply prove it works") ([[2026-11-26 pstack Repo#Skills]], [[2026-11-26 pstack Repo#poteto-mode router]]).
- "Write the procedure, not the workaround": model-specific workarounds hurt stronger models ([[2026-11-23 Addy Osmani Agent Skills Repo#Philosophy and design choices]]).

### Where skills rank

- poteto puts prose (rules, skills) at the bottom of the inverse pyramid, below code, static checks and verification ([[2026-11-28 Poteto Slop Into Gold Talk#The inverse pyramid of agent environment]]). pstack's `/correct` ranks docs last because nothing fails when an agent skips a doc rule ([[2026-11-26 pstack Repo#Self-improvement]]). The vault owner's factory POC (as of 2026-11-22) uses the same order: check, then tool, then skill or document ([[2026-11-22 Factory Project Docs Snapshot#Improvement and benchmarks]]).
- Osmani's pack makes skills the main mechanism, with anti-rationalization tables and evidence-based exit criteria inside each skill ([[2026-11-23 Addy Osmani Agent Skills Repo#Philosophy and design choices]]).

### Skills in a factory

- [[Warp Factories]] keeps a skills folder in the factory definition; its governance problem is that everyone configures their own skills locally ([[2026-11-28 Warp Cloud Software Factories Talk#From Interactive Prompting to Automated Development]]).
- The vault owner's kitchen POC (as of 2026-10-16) uses plain `SKILL.md` chain and project skills with no harness frontmatter; the workflow contract goes under `metadata.kitchen`; matches with outside packs are "ideas, not imports" ([[2026-10-16 AI Kitchen Operating Model#Chain, restaurant, chef]], [[2026-10-16 AI Kitchen Operating Model#Foundations and vocabulary]]).
- pstack's build-the-lever: when fanning out, write recipe, verification contract and fences as one skill that delegates read and cannot edit ([[2026-11-26 pstack Repo#Skills]]).
- Kitchen POC loop folders (as of 2026-11-28): each loop keeps its CLI, its skills and its templates and widgets in `loops/<loop>/`; a skill goes to the loop whose CLI it calls, other skills go to `shared_skills/`, and shared code sits in `core/` ([[2026-11-28 Kitchen Repo Docs Snapshot#Architecture Layers]]).
- Kitchen POC `next-step` skill (as of 2026-11-28): stateless; it reads the skill manifests and `kitchen status` (which runs each skill's declared `status:` command) and suggests one step with a one-sentence reason; it writes nothing, and the person decides ([[2026-11-28 Kitchen Repo Docs Snapshot#Architecture Layers]]).
- Kitchen POC wrapper skills (as of 2026-11-28): the guard blocks agent writes to kitchen's skills, hooks, guard and package. The agent keeps what it learns in its own wrapper skill (`~/.config/kitchen/local/skills/<skill>-local/`), which records the base skill's hash; `kitchen doctor` warns when the base changed, and a retro can read the wrappers as lessons ([[2026-11-28 Kitchen Repo Docs Snapshot#Loops and Skills]]; [[2026-11-28 Kitchen Repo Docs Snapshot#Guard]]).
- Kitchen POC vendor skills (as of 2026-11-28): third-party skill packs are copied unchanged under `vendor_skills/<publisher>/` beside their license (first: the Grafana skills, Apache-2.0); a vendored skill keeps its publisher's front matter, and `kitchen setup` installs it with kitchen's skills ([[2026-11-28 Kitchen Repo Docs Snapshot#Architecture Layers]]; [[2026-11-28 Kitchen Repo Docs Snapshot#Loops and Skills]]).

## Examples

- Packs converge because engineers converge; build your own from lessons when an agent errs ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Convergence and the presenter's advice]]).
- Osmani's recommended sections: Overview, When to Use, Process, Common Rationalizations, Red Flags, Verification ([[2026-11-23 Addy Osmani Agent Skills Repo#Skill anatomy]]).
- On Cursor, skills go in `.cursor/skills/` and only thin policies in rules ([[2026-11-23 Addy Osmani Agent Skills Repo#Multi-host support]]).
- Pocock's cross-skill calls read "Call the Skill tool with X", one skill per call ([[2026-11-27 Matt Pocock Skills Repo#Structure and invocation]]).
- Anti-patterns from the workbook: descriptions that summarise the workflow, ALL-CAPS mandates, loop limits inside skills ([[2026-10-13 Modern AI Engineering Workbook#Building your own]]).

## Related Ideas

- [[Skill Evals]]: testing that a skill fires and changes behaviour; pstack tests skill edits with a blinded Eval playbook ([[2026-11-26 pstack Repo#The 22 playbooks]]).
- [[Anti-Rationalization Tables]], [[Context Engineering]], [[Agent Verification]] (the verification skill is the first one to build).

## Open Questions

- Rank: poteto ranks skills lowest; Osmani makes them the main mechanism ([[2026-11-28 Poteto Slop Into Gold Talk#The inverse pyramid of agent environment]], [[2026-11-23 Addy Osmani Agent Skills Repo#Philosophy and design choices]]). Inference: the views can coexist if skills carry process and checks carry rules, which is close to the vault owner's POC designs.
