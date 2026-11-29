---
type: research
status: closed
blocked_by: []
claimed_by: ""
gist: "codebase-design is vocabulary; the survey writes a throwaway report and only accepted\
  \ ADRs and glossary terms; retro routes one session's lessons to checks, CODING_STANDARDS.md\
  \ or steering files; deep modules via import rules; no lasting record or baseline"
---
# What Pocock's quality skills do

## Question

What do Matt Pocock's codebase-design, improve-codebase-architecture, retro and setup-ts-deep-modules skills do step by step (inputs, outputs, cadence, where their records live, what the person approves), and what of them fits a Python project and kitchen's loops?

## Answer

`codebase-design` is a vocabulary only (module, interface, depth, seam, adapter, leverage, locality, the deletion test, "two adapters make a real seam"). `improve-codebase-architecture` is a survey the person starts every few days or before a big build: a throwaway HTML report of candidates, then grilling on the one picked; it writes only glossary terms and ADRs the person accepts. `retro` reviews one session and proposes lessons into four places: a navigation pointer, an automated check for mechanical mistakes, `CODING_STANDARDS.md` read by the reviewer for judgement calls, or a trim of steering files; it never prunes old checks. `setup-ts-deep-modules` installs dependency-cruiser rules making a package's root its only entry point, proven to fail on a deep import. Nearly all carries to Python (import-linter `protected`/`forbidden`/`layers` with fix messages; `ignore_imports` fails when an entry no longer matches, which suits a shrinking baseline), but none keeps a lasting record of patterns, survey results, lessons or a baseline; "seen twice" comes from pstack, not Pocock. Findings: [research/01-what-pocock-s-quality-skills-do.md](../research/01-what-pocock-s-quality-skills-do.md)
