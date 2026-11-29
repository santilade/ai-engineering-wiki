# Loomis slide template: which layout for which slide

Read this file when `slides layouts` lists `Cover01`, `Black Separator` and
`Base Clean`: that is the Loomis template. The template's own example
slides show each layout in use; this file says what each layout is for,
which placeholder keys to fill, and which layouts to avoid.

## Masters

The template has five masters. Layout names repeat across masters 2 to 5,
so name a content layout with its master: `2:Process`, not `Process`.

| Master | Use | Accent |
| --- | --- | --- |
| 1 | Covers, section dividers, index, Q&A, back covers | - |
| 2 | Content slides | Red (default) |
| 3 | Content slides | Grey |
| 4 | Content slides | Dark petrol |
| 5 | Content slides | Light petrol |

Use one content master for all content slides of a presentation. Use master
2 unless the person asks for another colour.

## Presentation settings

- `title_at: "10"`. No layout has a title placeholder; key 10 is the slide
  title on all content layouts and covers.
- Key 11 is the subtitle (red on master 2). Use it for one short line or
  leave it empty.
- `divider_layout`: one of `Black Separator`, `Grey Separator`,
  `Red Separator`, `Petrol Separator`, `Light Petrol Separator`. Use one
  for all sections. The `Original ...` separators are older textures of the
  same colours.
- Layouts with `2T` in the name have a title box for two lines. Prefer a
  shorter title on the one-line layout.
- Layouts with `triangle` in the name add a large grey triangle to the
  background. Use them for a slide with few elements; the triangle
  conflicts with a diagram.

## Layouts by purpose

Box sizes are on the 1920 x 1080 canvas.

### Open and close

| Layout | Purpose | Keys |
| --- | --- | --- |
| `Cover01` to `Cover07`, `1_Cover01` | First slide: a city photo, or red light lines (`1_Cover01`). | title (10), date or subtitle (11) |
| `1:1_Index` | Agenda. Device `table` with two columns (`01`, section name): `style: "plain"`, `columns: [120, 791]`, area `[96, 306, 911, 584]`. | Set the slide's `title_at: "11"`; key 10 is a photo frame. |
| `Q&A v2` | Questions at the end: red slide, large question mark. | title (10, such as "Q&A"), 14 (one line) |
| `Q&A` | Questions at the end: grey slide, speech bubble. | 10 (one line) |
| `BackCover01`, `BackCover03`, `1_BackCover03` | Last slide: logo and web address. | none; leave `title` empty |

The first section holds the cover and the index with `divider: false`.

### Content

| Layout | Purpose | Keys | Text room |
| --- | --- | --- | --- |
| `Base Clean` | A native or image diagram, or a table. Free area `[96, 300, 1728, 660]`. | 10, 11 | - |
| `Base clean + text` | One idea with a few points. | 14 paragraph title, 13 points | 1728 wide, 203 high: up to 5 short points |
| `2 Columns` | Two things side by side: before and after, two options, two teams. | 14/13 left, 16/15 right | 770 wide each: up to 4 short points each |
| `Process` | A sequence of 3 to 5 steps on a timeline. | in order: 14/13, 25/24, 17/16, 27/26, 20/19 (step title / one sentence) | 314 wide: title 1 to 3 words, sentence up to 12 words |
| `List 4 elements` | Four parallel items, numbered. | badges 24, 25, 26, 27 (`"1"` to `"4"`); items 14/13, 17/16, 20/19, 23/22 | 351 wide: title up to 4 words, sentence up to 15 words |
| `List 5 elements` | Five parallel items, numbered. | badges 24, 27, 28, 29, 30 (`"1"` to `"5"`); items 14/13, 17/16, 20/19, 23/22, 26/25 | 314 wide: title up to 3 words, sentence up to 12 words |

`Process` steps alternate above and below the timeline. With 3 steps, fill
14/13, 25/24 and 17/16 and leave the others empty. A `Process` or `List`
slide is a good place for build steps: one target pair per click, such as
`["text:14", "text:13"]`.

On `List` layouts the badges are text placeholders; fill each badge in
use with its number, or it shows empty. Do not fill badges for items you
leave out.

### Avoid

- Layouts with a picture placeholder: `Cover00`, `Image Separator`,
  `Photo & Box`, `Text + Image`, `4 elements`, `Organigram`. render puts
  no photo in them, so they show an empty frame or a gap.
- `1_List 4 elements` and `1_List 5 elements`: variants with extra
  markers that the plain `List` layouts do not need.
- A hierarchy on `Organigram`: draw it as a native diagram on
  `Base Clean` instead.

## Look of the template

- Lato, black titles, grey body text.
- Red `#CC3333` (`lt2`) marks what needs attention; petrol `#004349` and
  `#4D7B80` (`accent3`, `accent4`) are calm accents. The diagram roles use
  these slots already.
- Footer, slide number and logo come from the master. Keep diagrams above
  y = 980 so they do not cover the footer.
