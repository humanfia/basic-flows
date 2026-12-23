# Goal

Goal, `goal`, the harness's own /goal as an hmz flow: the task set once as the agent's goal, worked until it is met or the budget is spent.

One turn, `/goal <task>`, in one session: the model keeps working until it says the goal is met.
It is the `goal` that FlowBench scores.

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
**Flowverses → official → Goal** and **Install** it.

To run a release without installing it, name it by its git ref:

```sh
hmz exec -f git+https://github.com/humanfia/basic-flows@goal-v0.2.0#goal ...
```

## Usage

```text
❯ $goal the task
```

```sh
hmz exec -f goal -a worker=claude/claude-opus-5:high \
    -p budget.cost=5 "the task"
```

| Role | Needs | |
| --- | --- | --- |
| `worker` | `GoalCommandAgentMixin` | Pursues the goal. Only a harness with a goal command of its own can take the role. |

The flow takes no params of its own.

### What ends it

The model saying the goal is met, or the budget being spent. A turn that fails ends the run with
that failure.

### Picking it up

There is nothing to pick up: a new run sets the goal again in a new session.

Another flow can call it by ref, `load("goal")`; see
[A flow that calls a flow](https://humanfia.ai/humanize/weaver/calling-flows).

## Maintainers

[@futrime](https://github.com/futrime), as listed in [`.github/CODEOWNERS`](.github/CODEOWNERS).

## Contributing

Issues and pull requests are welcome. The flow is the `goal/` directory; its tests are in
`tests/`. With [uv](https://docs.astral.sh/uv/):

```sh
uv sync
uv run ruff check
uv run ruff format --check
uv run pytest
```

CI runs the same on every pull request. A release is a `goal-vX.Y.Z` tag on `main`: hmz
users see it once they fetch the official flowverse, whose flow-ref in
[humanfia/flowverse](https://github.com/humanfia/flowverse) takes this repository's tags
for versions.

## License

[Apache-2.0](../LICENSE) © Humanfia
