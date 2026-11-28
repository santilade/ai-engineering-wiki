# The React dashboard and the chat: main decisions

This page records the decisions behind the React dashboard and the chat. The paths, the records and the events are in `docs/interfaces.md`, section 5, "The chat". `dashboard/README.md` says how the frontend code is laid out.

## The dashboard

| Decision | Choice | Reason |
| --- | --- | --- |
| Build tool | Vite, React, TypeScript | The expected choice. One config file. A fast test runner (vitest) comes with it. |
| Router | `react-router-dom` with a hash router | A page address is a hash address, for example `#/runs?state=failed`. The server needs no route for a page. |
| Data | `@tanstack/react-query` | One place for loading, errors, refresh on an interval and refresh after an action. |
| Charts | Own SVG components | The charts are small. No chart library is needed. |
| Styles | Plain CSS | The look comes from `docs/reference/dashboard_design.html`. No CSS library. |
| API types | Generated from `contracts/schemas/*.json` into `dashboard/src/api/contracts.gen.ts` | The UI and the contracts cannot drift. `make schemas` writes the file. A test fails when it is old. |
| Models with no schema | Hand-written in `dashboard/src/api/models.ts` | These models are only in `platform/api/models.py`. |
| Tests | vitest, Testing Library, jsdom, a mock `fetch` | A test checks what a person sees, the address and the API calls. |
| Served files | The platform serves `dashboard/dist/` | `index.html` is checked on each load. The files in `assets/` have a hash in the name and are cached. |
| Image | A Node stage in `deploy/Dockerfile` builds the dashboard | The platform image holds only `dashboard/dist/`. |
| Corporate CA | The Makefile and the Node stage give npm and Node the CA files of `deploy/certs` | The build works behind a proxy that inspects TLS. |
| Outside URLs | None at run time | No CDN. The fonts are local. A test checks the build. |

`make check` runs the frontend lint, the type check, the tests, the type freshness check and the build before the Python checks.

## The chat

### Where it runs

- The chat agent runs in the platform process, with Pydantic AI, through the model proxy. It has its own model setting, `chat.model` in `factory.yaml`. `FACTORY_MODELS=chat=<model>` sets it from the environment.
- A turn is a background task of the platform. It does not depend on the HTTP connection. A browser can disconnect and connect again.
- The platform has one replica. So an in-process broadcaster and a replay from the database are enough for the stream.

### The stream

- Server-Sent Events. Each event has a sequence number for its thread.
- Each event is stored before it is sent. A client that connects again names the last number it has (`after_seq`) and gets the rest.
- The dashboard reads the stream with `fetch`, because `EventSource` cannot send the header `X-Factory-Person`.

### The store

- Tables of the chat hold the threads, the messages, the turns, the stream events, the trace events, the artifacts, the confirmations and the preferences.
- The messages are a tree. An edit or a regenerate adds a new branch. The old messages stay, and a person can go back to an older branch.
- A thread belongs to the person of `X-Factory-Person`. A different person gets `404`.
- Each turn records a trace: the system prompt, each model call, each tool call and the final output. So a turn can be scored later, like a run.

### What the chat can do

- **Reads of the factory.** The tools call the same store and query functions as the person API. They never call the API over HTTP. Each result has a size limit.
- **Reads of Jira, GitLab, Confluence and Grafana.** These go through the gateway, in process, as a `chat` caller. The guard allows each read. The gateway records each call.
- **Writes to factory state.** The agent never makes one. It returns an `action` widget. The dashboard shows it as the normal button, and the person clicks it.
- **Writes to an outside system.** None for now: the chat only reads Jira, GitLab, Confluence and Grafana. The confirmation path stays in place and tested. For a write, the guard answers `ask`, the chat shows a confirm button, and on approve the gateway runs the stored call one time, with the name of the person. To add a write tool is one line: its name in `CHAT_WRITES` (`platform/chat/external.py`).
- **Heavy work.** The agent proposes a run with the `action` widget. After the person starts it, the chat shows the run widget.
- **Secrets.** The chat can see only if a secret exists. It has no way to read a value.

### Widgets, skills and evidence

- A widget has a name, a version, a schema for its props and a plain-text fallback. The server checks the props. The dashboard has a registry from the name to a component. An unknown widget shows the fallback.
- A chat skill is a `SKILL.md` file under `src/factory/platform/chat/skills/`, in the same format as the skills of the loops. It names its tools and its widgets. A contract test fails when a name does not exist.
- Each tool result carries evidence: the run, the trace step, the score, the file or the URL. The dashboard shows it as links.
- A report and a diagram are stored as artifacts of the thread. A person can download them.

### The dashboard side

- The chat library is `assistant-ui`, with its external store runtime. The platform is the source of truth for the messages.
- One chat store sits above the router. The chat surface is rendered one time. Its element moves between the Chat page, the floating window and a hidden place. So a change of mode or of page does not stop a stream.
- The mode, the active thread and the window position are stored for each person, on the platform.
- The sidebar has a group "Chat" with two entries: "New chat" and "Chat history". A thread has its own address, `#/chat/t/<id>`. The page has no tabs of its own.
- The look follows the composition of Open WebUI: one centered column, one large rounded box for the text with the send button in it, the message of the person as a bubble on the right, the answer with no bubble. The colours and the fonts are those of the dashboard.
- The button of an `action` widget has a fixed text for its kind. The text of the model shows beside it, never on it. A dialog names the target before a change.
- A new chat takes the page context as a chip. On a new page the chat offers to add that page. It never adds it without a click.

### New connectors

- The Confluence connector and the Grafana connector are read-only. Each has a fake for the tests.
- Grafana has no datasource query tool. The answer format is different for each datasource.

## Limits

- The chat reads Jira, GitLab, Confluence and Grafana with the token of the project or of the team, not with the rights of the person.
- Mermaid draws the diagrams. Its files are large, and they load only when a diagram shows.
