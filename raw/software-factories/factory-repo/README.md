# factory

A software factory. Agent loops run in Kubernetes: a fixed group of worker pods takes the runs from a queue. Each run has a full record: config, input, trace and outcome. The factory scores the runs, runs benchmarks, and proposes improvements.

The first version has four loops in a chain: `plan`, `to-spec`, `create-tickets` and `to-mr`. A fifth loop, `assess-project`, scores how ready a project is for the factory; a person starts it. It uses fakes for Jira, GitLab and the models.

## Start

```sh
uv sync
make db-test-up
make check
```

`make check` needs Node 26 and npm for the dashboard.

## Documents

- `docs/build-spec.md`: what the first version builds.
- `docs/design.md`: the design.
- `docs/interfaces.md`: the interfaces and the HTTP surface between the parts.
- `docs/todo.md`: what is out of scope now.
- `docs/demo.md`: bring the factory up on kind and drive the chain by hand.
- `AGENTS.md`: commands, layout and rules.
