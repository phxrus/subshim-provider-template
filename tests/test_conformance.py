"""Conformance tests for the example provider.

Run with::

    pytest --conformance

This uses the subshim testkit plugin (``subshim[testkit]`` extra) which
registers the ``--conformance`` flag. Conformance tests are skipped unless
``--conformance`` is passed.
"""

from __future__ import annotations

import pytest
from subshim.testkit.plugin import (
    check_capabilities,
    check_cover_art,
    check_get_track_idempotent,
    check_manifest,
    check_search,
    check_stream,
)

from example_provider import ExampleProvider


@pytest.mark.conformance
def test_example_provider_conforms_all_checks() -> None:
    """The example provider passes every testkit conformance check."""
    check_capabilities(ExampleProvider)
    check_search(ExampleProvider)
    check_get_track_idempotent(ExampleProvider)
    check_stream(ExampleProvider)
    check_cover_art(ExampleProvider)
    check_manifest(ExampleProvider)
