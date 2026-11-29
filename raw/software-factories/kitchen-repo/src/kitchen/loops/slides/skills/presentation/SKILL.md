---
name: presentation
description: Build a presentation as an editable PowerPoint file on the person's slide template - research the topic, grill the person on audience, purpose and main message, get a slide map approved, then write deck.json and render, check and review it with the slides command. Use whenever the person asks for a presentation, slides, a deck or a talk, or asks to change one made this way.
metadata:
  kitchen:
    trigger: the person asks for a presentation or a change to one
    runtime: persistent-session
    writes: buffer
    buffer: .kitchen/slides/<slug>/
    budget: {turns: 0, minutes: 0}
    exit: slides check passes, you looked at each PNG, and the person accepts the file
    evidence: .kitchen/slides/<slug>/deck.json and <slug>.pptx
---

# Presentation

You build the presentation as data; `slides render` writes the PowerPoint
file on the person's slide template. You never write slide XML by hand and
never edit the .pptx yourself.

The rule of thumb is quality over quantity: few slides, one idea per slide,
little text on each. The `slides validate` limits enforce the floor; aim
lower than them.

Write all slide text and speaker notes by the `writing` skill
(ASD-STE100): short active sentences, approved words, the ontology's words.
ASD-STE100 is how you write. It is never content on a slide. In chat with
the person: short sentences, active voice, no filler, one idea per sentence.

## Before you start

- `kitchen doctor` reports the slide template, the slides extra, Chromium
  and LibreOffice. The Loomis template ships with kitchen; use it unless
  the person gives another .potx, which `slides template <file>` records.
  A .thmx is a theme: the person opens it in PowerPoint once and saves it
  as .potx.
- `slides layouts` lists the template's theme colours and each layout
  with its placeholder keys and prompts. Choose layouts from this list
  only.
- On the Loomis template (layouts `Cover01`, `Black Separator`,
  `Base Clean`), read `references/loomis-layouts.md` before the slide map.
  It says which layout fits which purpose, which keys each one fills, and
  which layouts to avoid.

## Procedure

1. **Research.** When the topic is new to you, research it first (the
   `research` skill for facts outside the working directory). When the
   topic is the person's own system, read its code, docs and diagrams. Each
   fact on a slide must come from a source you read. Never invent a part of
   a system, and never leave out a real one.
2. **Grill.** Ask the person, one question at a time (the `grilling`
   skill), about what research cannot tell you:
   - the audience and what they already know;
   - the purpose: teach, decide or pitch;
   - the one main message the audience must keep;
   - the focus: which topics, and which to leave out;
   - the tone, and how much metaphor (plain terms the audience knows);
   - the time slot.
   Propose an answer with each question. Stop when you share one
   understanding.
3. **Slide map.** `slides init <slug> --title "<title>"`, then fill
   `deck.json` with sections and slides that carry only `id`, `section`,
   `layout`, `title`, `message`, `device` and planned `builds`. Run
   `slides map` and show the person its output: sections with slide
   ranges, and for each slide its one-sentence message, layout, device and
   build steps. Say in one line why each section is there. Change the map
   until the person approves it. Write no slide content before that.
4. **Write.** Fill each slide (fields in `references/deck-json.md`):
   - The title states the slide's message as a short statement. Use one
     grammar for all titles. Use "X, not Y" at most once.
   - One device per slide: text, a native diagram, an image diagram or a
     table. Prefer a diagram to text when the idea is a structure or a flow.
   - Speaker notes carry what you would say, 30 to 120 words. They never
     carry the slide's real argument alone.
   - A build step reveals one part per click, only where order matters (a
     flow, a sequence, an argument that builds). At most 5 steps. Each step
     has a note; the final state must read on its own.
5. **Validate.** `slides validate`. Fix every `fail` line. Read every
   `warn` line and fix it unless you can say why not.
6. **Render and check.** `slides render`, then `slides check`. Fix each
   `fail` line. Then open each PNG under `check/` and look at it: text
   inside its boxes, arrows that land on their targets, nothing on top of
   the title, the slide readable from the back of a room. A slide you did
   not look at is not done.
7. **Review.** Tell the person where the .pptx is, with one line per
   slide you changed. They read it in PowerPoint.

## Changing a presentation

- **Pull first, every time.** The person edits text, notes and order in
  PowerPoint. Run `slides pull` before any change; render refuses until
  you do. Tell the person each `warn` line pull prints: moved shapes and
  added shapes are not kept, so a layout change goes through you.
- **Edit in place.** Change only what the person asked for. Keep the
  slides and designs they accepted. Before you redesign a slide, list the
  information it holds; after, check that each item is still there.
  Simplify the layout, never the information.
- **Ask on two readings.** When a request can mean two things ("make it
  more like a graph"), ask one question before you change anything.
- **Offer versions when a slide stalls.** After two rounds on one slide,
  offer three or four versions of it as separate slides and let the person
  pick parts of each.
- **Use the person's words.** When the person gives exact wording, use it
  as given.
- **Explain each idea once.** Do not repeat a concept on a later slide.

## Diagrams

- **Native** (`kind: native`) for boxes and arrows up to about eight
  nodes: a pipeline, a hub, three systems side by side, a short loop. The
  person can edit them in PowerPoint.
- **Image** (`kind: image`) for anything that needs free layout: graphs
  with many edges, sequence diagrams, git lanes. Write an SVG source in
  `diagrams/` (or Mermaid, `.mmd`), use the role classes of
  `diagrams/theme.css` (`role-model`, `role-gate`, ...), and mark the
  parts of each build step with `data-step="N"`.
- Colours carry meaning: `gate` for a person's decision, `model` for an
  agent or model step, `code` for a script, `future` (dashed) for what does
  not exist yet. Each diagram with more than one role has a legend.
- Draw the real mechanism. Reuse a diagram the audience already knows
  (the project's own architecture map) where one exists.

## Pitfalls

- Writing slides before the person approved the slide map.
- A fact or a system part you did not read in a source.
- Handing the file over without looking at the PNGs.
- Rewriting a whole slide or presentation to change one thing.
- Changing the .pptx without `slides pull` first.
- Putting the writing standard's name, or your instructions, on a slide.
