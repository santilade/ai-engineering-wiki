# Logic prototype

Adapted from Matt Pocock's `prototype/LOGIC.md` (github.com/mattpocock/skills, MIT).

One self-contained HTML file that lets anyone drive a state model by
clicking. Use it when the question is about business logic, state
transitions or data shape: what looks fine on paper but feels wrong once
pushed through real cases.

## Build it

1. **State the question** in a visible intro at the top of the page.
2. **Keep the logic in one pure module** inside a single `<script>` block:
   a reducer `(state, action) => state`, an explicit state machine, or a few
   pure functions over plain data, whichever fits the question. No DOM in
   it; the page calls into it, never the other way. This module is the part
   worth reading later.
3. **Build the page** in plain HTML, CSS and JS, everything inline, no
   framework, no server. Labels use the ontology's words, not code names.
   Top to bottom:
   - the title and the question;
   - the current state as a readable panel, re-rendered after every click,
     with what just changed called out;
   - free-play buttons, one per action;
   - guided walkthroughs, one tab per scenario: a short description, then
     the buttons to press in order. Each walkthrough starts from a known
     state. Pick scenarios for the awkward cases: the happy path, an edge
     case, something that should be illegal.
4. **Hand it over.** Give the person the file path. The useful moments are
   "that should not be possible" and "I assumed X": those are the bugs in
   the idea.

## Anti-patterns

- Tests, a real database, generalising for later.
- Logic that touches the DOM.
- A framework, bundler or dev server.
