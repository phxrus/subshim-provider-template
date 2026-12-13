"""Smoke tests: package imports and entry point declared in built metadata."""

from __future__ import annotations

import importlib.metadata

import pytest


def _distribution_available() -> bool:
    """True when ``subshim-provider-example`` is installed as a distribution."""
    try:
        importlib.metadata.distribution("subshim-provider-example")
    except importlib.metadata.PackageNotFoundError:
        return False
    return True


pytestmark = pytest.mark.skipif(
    not _distribution_available(),
    reason=(
        "subshim-provider-example is not installed; run `uv sync --all-extras` "
        "first so package metadata and entry points are available"
    ),
)


def test_package_imports() -> None:
    """The provider package can be imported."""
    import subshim_provider_example  # noqa: F401

    assert subshim_provider_example.__version__ == "0.1.0"


def test_entry_point_declared() -> None:
    """The subshim.providers entry point is declared in package metadata."""
    dist = importlib.metadata.distribution("subshim-provider-example")
    example_eps = [
        ep
        for ep in dist.entry_points
        if ep.group == "subshim.providers" and ep.name == "example"
    ]
    assert example_eps, f"example entry point missing in {dist.metadata['Name']}"
    assert example_eps[0].value == "subshim_provider_example.provider:ExampleProvider"


@pytest.mark.parametrize("attr", ["id", "name", "capabilities"])
def test_provider_class_attributes(attr: str) -> None:
    """The provider class declares the required ClassVar attributes."""
    from subshim_provider_example.provider import ExampleProvider

    assert hasattr(ExampleProvider, attr)
    value = getattr(ExampleProvider, attr)
    assert value is not None
