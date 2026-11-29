# Explain the work

```bash
explain init DEMO-7 --ticket DEMO-7 --title "Retry failed webhook deliveries"
explain symbols          # modules, classes, functions that changed, from git
explain impact           # who calls them, from GitNexus
explain validate         # coverage, plan reference, canonical names, stop lines, Mermaid, secrets
explain deck --open      # .kitchen/explain/DEMO-7/out/deck.html
```

The output is a click-through deck in one offline HTML file: claim and
contrast, the change on the project's map, the changed flow, data shapes,
the file tree, code stops with a why per focus, evidence, decisions, scope
and blast radius, and one question for the reviewer.

The map slide is cut from the project's canonical map, the file
named by `architecture_map` in `.kitchen/KITCHEN.md`: a Mermaid flowchart
(`.mmd`) or a draw.io file (the starter `docs/architecture.drawio`). The agent lists the components
it touched, added or removed; the script keeps the familiar picture and
highlights the change. draw.io export needs the draw.io desktop CLI; Mermaid
needs `mmdc` (`npm i -g @mermaid-js/mermaid-cli`), which reuses an existing
Chromium (Playwright's or Hermes') when Puppeteer's download is blocked.
