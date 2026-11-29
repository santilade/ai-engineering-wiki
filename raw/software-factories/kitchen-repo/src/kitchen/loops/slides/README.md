# Presentations

The `presentation` skill builds a talk as an editable PowerPoint file on
your company slide template. It researches the topic, asks you about
audience, purpose, main message, focus, tone and time slot, and shows you a
slide map before it writes any slide: sections with slide ranges, and each
slide's one-sentence message, layout, device and build steps.

`slides` keeps the mechanical steps. The presentation lives in
`.kitchen/slides/<slug>/deck.json`, the source of truth; render always
writes `<slug>.pptx` again from it.

- The Loomis slide template ships with kitchen
  (`src/kitchen/loops/slides/templates/loomis.potx`); you install nothing. When
  the company template changes, replace that file in this repository.
- `slides template <file.potx>` records a different template for you (in
  `~/.config/kitchen/slides.json`); it wins over the bundled one. A `.thmx`
  theme is refused: open it in PowerPoint once and save it as PowerPoint
  Template (.potx).
- `slides layouts` lists the template's theme colours and each layout with
  its placeholders.
- `slides init <slug>`, `slides map` and `slides validate`: the record,
  the slide map, and the hard limits (at most 70 words and one device per
  slide, at most 5 build steps, a divider per section, no text under
  12 pt). Writing advice prints as `warn` lines.
- `slides render` writes the .pptx: each slide on its named layout, text in
  the layout's placeholders, speaker notes in the notes pane, section
  dividers, native diagrams as PowerPoint shapes, image diagrams as SVG
  pictures with a PNG fallback, and build steps as on-click animations.
- `slides pull` reads your edits in PowerPoint back: text, speaker notes,
  slide order and deleted slides. Render refuses until it has run. Moved
  or added shapes are not kept; ask the agent for layout changes.
- `slides check` renders each slide to a PNG with LibreOffice for the
  agent to look at, and fails on likely overflow, small text and colours
  outside the theme.

python-pptx is the `slides` extra:
`uv tool install 'kitchen[slides] @ git+ssh://git@git.loomis.com/ai-hub/kitchen.git'`.
LibreOffice and poppler (for `slides check`) are in the tools catalog:
`kitchen setup` prints their install command when they are missing.
`kitchen doctor` reports the template, the extra, a headless Chromium (for
the image diagrams' PNG fallbacks), LibreOffice and poppler.
