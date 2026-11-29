# Web UI prototype

Adapted from Matt Pocock's `prototype/UI.md` (github.com/mattpocock/skills, MIT).

Several structurally different variants of one page, switched from a
floating bar. The person flips between them, picks one or takes parts of
each, and the rest is thrown away.

## Where the variants go

- **Preferred: on the existing page.** Render the variants on the route that
  already exists, gated by a `?variant=` URL parameter. Data fetching, params
  and auth stay; only the rendering changes. A new section of an existing
  page still goes here.
- **Last resort: a throwaway route**, following the project's routing
  convention, with `prototype` in its path. An empty page hides problems a
  populated one exposes.

## Build it

1. **State the question and the count** in one line at the top of the
   switcher: "Three variants of the settings page on `/settings`". Default
   three, never more than five.
2. **Make the variants structurally different:** layout, information
   hierarchy, primary action. Different colours are not a variant. Use the
   project's component library.
3. **One switcher** renders the chosen variant and a fixed bar at the
   bottom centre: previous, the current key and name, next. Arrow keys cycle
   unless an input has focus. The bar updates the URL so a variant can be
   shared and survives a reload, and it never renders in a production build.
4. **Hand it over:** the URL and the variant keys. The usual answer is "the
   header from B with the sidebar from C", which is the design.

## Anti-patterns

- Variants sharing a layout component.
- Variants calling real mutations; point them at stubs.
- Promoting a variant's code as it is: it was written without tests.
