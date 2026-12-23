"""Doubles standing in for the runtime, and for what the flow is handed."""

from __future__ import annotations

import importlib.util
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING, Any
from unittest import mock

if TYPE_CHECKING:
    import pytest

ROOT = Path(__file__).resolve().parent.parent
ENGINE = "hmz.runtime.flowing.engine"
WORKSPACE = mock.sentinel.workspace


@dataclass
class Defined:
    """What the stand-in `define_flow` answers: the function, and what it was declared with."""

    fn: Any
    declared: dict[str, Any]


def engine(monkeypatch: pytest.MonkeyPatch) -> mock.Mock:
    """Puts a mock engine in the runtime's place; its `define_flow` answers a `Defined`."""
    double = mock.Mock(spec=["define_flow", "load_flow", "new_outworlder"])

    def define_flow(fn: Any, **declared: Any) -> Defined:
        return Defined(fn, declared)

    double.define_flow.side_effect = define_flow
    monkeypatch.setitem(sys.modules, ENGINE, double)
    return double


def load(monkeypatch: pytest.MonkeyPatch, name: str) -> Any:
    """Imports this flow's root `__init__.py` afresh against the engine in place."""
    monkeypatch.setitem(sys.modules, name, None)
    del sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, ROOT / "__init__.py")
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, name, module)
    spec.loader.exec_module(module)
    return module


def agent(*turns: str | BaseException) -> mock.Mock:
    """An agent whose turns answer with `turns` in order: a string is said, an error raised."""
    double = mock.Mock(name="agent")
    double.spawn = mock.AsyncMock(side_effect=object)
    double.run = mock.AsyncMock(side_effect=list(turns))
    return double


def context(state: dict[str, Any] | None = None, *, resumed: bool = False) -> mock.Mock:
    """A flow context holding `state`: a dict reads and writes as a `FlowState` does."""
    return mock.Mock(name="ctx", state=state, resumed=resumed)


async def call(
    defined: Defined,
    task: str,
    *,
    ctx: Any,
    params: dict[str, Any] | None = None,
    **agents: Any,
) -> Any:
    """Runs the flow's own function with `agents`, the workspace, and `params`."""
    return await defined.fn(
        task,
        agents=agents,
        envs={"workspace": WORKSPACE},
        params=defined.declared["params"].model_validate(params or {}),
        ctx=ctx,
    )


def sessions(double: mock.Mock) -> list[Any]:
    """The session each of an agent's turns was taken in, in order."""
    return [one.kwargs["session"] for one in double.run.await_args_list]


def prompts(double: mock.Mock) -> list[str]:
    """The prompt each of an agent's turns was given, in order."""
    return [one.args[0] for one in double.run.await_args_list]
