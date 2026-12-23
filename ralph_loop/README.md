# Ralph Loop

Ralph Loop, `ralph_loop`, as an hmz flow: the task again and again, a fresh session every round, until the budget is spent.

One agent is given the task again and again, each round in a session of its own, so what one
round leaves the next is the repository and nothing else. It is the `ralph_loop` that
FlowBench scores.

## Table of Contents

- [Install](#install)
- [Usage](#usage)
  - [What ends it](#what-ends-it)
  - [Picking it up](#picking-it-up)
- [Maintainers](#maintainers)
- [Contributing](#contributing)
- [License](#license)

## Install

You need [hmz](https://github.com/humanfia/humanize). In hmz, open `/flow`, go to
**Flowverses → official → Ralph Loop** and **Install** it.

To run a release without installing it, name it by its git ref:

```sh
hmz exec -f git+https://github.com/humanfia/basic-flows@ralph_loop-v0.2.0#ralph_loop ...
```

## Usage

```text
❯ $ralph_loop the task
```

```sh
hmz exec -f ralph_loop -a agent=claude/claude-opus-5:high \
    -p budget.cost=5 "the task"
```

| Role | Needs | |
| --- | --- | --- |
| `agent` | nothing | Takes every round. |

The flow takes no params of its own.

### What ends it

The budget: the turn that finds it spent ends the run. A turn that fails ends the run with that
failure, once hmz has retried what could be retried.

### Picking it up

There is nothing to pick up. The repository is all a Ralph loop keeps, so running it again is
carrying it on.

Another flow can call it by ref, `load("ralph_loop")`; see
[A flow that calls a flow](https://humanfia.ai/humanize/weaver/calling-flows).

## Maintainers

[@futrime](https://github.com/futrime), as listed in [`.github/CODEOWNERS`](.github/CODEOWNERS).

## Contributing

Issues and pull requests are welcome. The flow is the `ralph_loop/` directory; its tests are in
`tests/`. With [uv](https://docs.astral.sh/uv/):

```sh
uv sync
uv run ruff check
uv run ruff format --check
uv run pytest
```

CI runs the same on every pull request. A release is a `ralph_loop-vX.Y.Z` tag on `main`: hmz
users see it once they fetch the official flowverse, whose flow-ref in
[humanfia/flowverse](https://github.com/humanfia/flowverse) takes this repository's tags
for versions.

## License

[Apache-2.0](../LICENSE) © Humanfia
