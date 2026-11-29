# deck.json, field by field

`slides init` writes the skeleton under `.kitchen/slides/<slug>/`. Positions
are on a 1920 x 1080 canvas; render scales them to the template's slide
size.

| Field | Type | Meaning |
| --- | --- | --- |
| `version` | 1 | Required. |
| `title` | string | The presentation's title. |
| `template` | path | Optional. A slide template for this presentation only; else the one `slides template` recorded. |
| `divider_layout` | layout | The layout of each section's divider slide, such as `Black Separator`. |
| `title_at` | key | Where a slide's title goes when the layout has no title placeholder: a placeholder idx, such as `"10"`. |
| `roles` | `{role: [fill slot, text slot]}` | Optional. Overrides the theme slots of a diagram role. |
| `role_names` | `{role: text}` | Optional. The legend's words for each role. |
| `sections[]` | `{id, title, subtitle?, divider?}` | In show order. `divider: false` only on the first section (the cover's). |
| `slides[]` | slide | In show order within their sections. |

A slide is:

| Field | Meaning |
| --- | --- |
| `id` | Lower-case letters, digits and hyphens; unique. Shapes and slides in the .pptx carry it. |
| `section` | A section id. |
| `layout` | A layout name from `slides layouts`, or `master:name` when two masters share a name. |
| `title` | The slide's message as a short statement. |
| `message` | The one statement the slide makes, in one sentence. The slide map shows it. |
| `device` | `text`, `native`, `image` or `table`. |
| `text` | `{placeholder key: text or [lines]}`. Keys from `slides layouts`: `title` or an idx. |
| `title_at` | Optional. Overrides the presentation's `title_at` for this slide. |
| `diagram` | For `native`: `{kind: "native", nodes, edges, legend?, legend_at?, font_size?}`. For `image`: `{kind: "image", source: "diagrams/<id>.svg", area: [x, y, w, h]}`. |
| `table` | For `table`: `{rows: [[cell, ...], ...], area?, columns?, style?}`. `columns` is each column's width on the canvas. `style` is `header` (the default: a coloured first row and stripes) or `plain` (no header, a thin line under each row). |
| `builds[]` | `{step, targets, effect, note}`: one click each, in order. `effect` is `appear` or `fade`. |
| `notes` | Speaker notes, 30 to 120 words with the build notes. |

A native node is `{id, label, role, box: [x, y, w, h]}`; `role` is one of
`code`, `model`, `gate`, `person`, `data`, `future`, `plain`. An edge is
`{id, from, to, label?, role?, dashed?}`; `role: gate` draws it in the gate
colour.

A build target is `title`, `text:<key>`, `node:<id>`, `edge:<id>` (the
arrow and its label), `table`, or `layer:<n>` for the elements of an image
diagram marked `data-step="n"`. Elements without `data-step` show from the
start.

render adds each build step's note to the speaker notes as `Click n: ...`;
pull reads those lines back into the steps.

## Example

```json
{
  "id": "pipeline",
  "section": "flow",
  "layout": "Base Clean",
  "title": "Each push goes through four checks",
  "message": "A push goes through four checks before a person sees it.",
  "device": "native",
  "text": {"11": "From push to review comment"},
  "diagram": {
    "kind": "native",
    "legend": true,
    "nodes": [
      {"id": "push", "label": "Push", "role": "person", "box": [128, 420, 300, 140]},
      {"id": "bot", "label": "Review bot", "role": "model", "box": [700, 420, 300, 140]},
      {"id": "merge", "label": "Merge", "role": "gate", "box": [1300, 420, 300, 140]}
    ],
    "edges": [
      {"id": "e1", "from": "push", "to": "bot", "label": "diff"},
      {"id": "e2", "from": "bot", "to": "merge", "role": "gate"}
    ]
  },
  "builds": [
    {"step": 1, "targets": ["node:bot", "edge:e1"], "effect": "appear", "note": "The bot reads the diff."},
    {"step": 2, "targets": ["node:merge", "edge:e2"], "effect": "fade", "note": "Only a person merges."}
  ],
  "notes": "..."
}
```
