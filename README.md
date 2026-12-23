# basic-flows

Basic single-loop [hmz](https://github.com/humanfia/humanize) flows, each an independent Python project in one monorepo.

## Install

Install any flow from the official [Flowverse](https://humanfia.ai/flowverse/):

```sh
hmz flow install ralph_loop
hmz flow install stateful_ralph
hmz flow install continue_loop
hmz flow install goal
hmz flow install rlar
```

## Usage

Run an installed flow with `hmz run`:

```sh
hmz run -f ralph_loop -a agent=claude/claude-opus-5:high -p budget.cost=10 "the task"
```

| Flow | Directory | Description |
| --- | --- | --- |
| Ralph Loop | [`ralph_loop/`](ralph_loop/README.md) | The task again and again in a fresh session every round until the budget is spent. |
| Stateful Ralph Loop | [`stateful_ralph/`](stateful_ralph/README.md) | The task again and again in one session that remembers every round. |
| Continue Loop | [`continue_loop/`](continue_loop/README.md) | The task once, then `"continue"` in the same session until the budget is spent. |
| Goal | [`goal/`](goal/README.md) | The harness's own `/goal`, worked until met or the budget is spent. |
| RLAR | [`rlar/`](rlar/README.md) | One actor session reviewed by a fresh reviewer each round until done. |

## Contributing

PRs accepted. Each flow directory is a self-contained [uv](https://docs.astral.sh/uv/) project with its own `pyproject.toml`, `uv.lock`, and `tests/`; run `uv sync && uv run ruff check && uv run ruff format --check && uv run pytest` inside the flow's directory.

## License

[Apache-2.0](LICENSE) © Humanfia
