# Terminal UI prototype

Several structurally different variants of one terminal screen, switched by
a flag and a key, so the person can feel each at real terminal size.

## Build it

1. **State the question and the count** in the screen's title line or the
   first lines of output: "Three layouts for the map view". Default three,
   never more than five.
2. **Use the project's TUI toolkit** (Textual, Ink, Bubble Tea, plain
   curses) in one entry point started by one command, for example
   `python prototype_map.py --variant b`.
3. **Make the variants structurally different:** panes against one list,
   a tree against a table, what is always visible against what is behind a
   key. Different colours are not a variant.
4. **Switch inside the running app** with a key (`[` and `]`, or `tab`) and
   show the current variant's key and name in a status line, so the person
   compares without restarting.
5. **Fake data, real density.** Fill the screen with as much data as the
   real one will carry, including long names and empty states. Check it at
   80 columns and at full width.
6. **Hand it over:** the command, the keys and the variant names.

## Anti-patterns

- Variants that only change borders or colours.
- Reading live services; use fixed sample data.
- Building reusable widgets for the real app from here.
