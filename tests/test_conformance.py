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
from subshim.testkit.plugin import provider_class

from subshim_provider_example.provider import ExampleProvider


pytestmark = pytest.mark.parametrize("provider_class", [ExampleProvider], indirect=True)


@pytest.mark.conformance
def test_example_provider_conforms_all_checks(provider_class: type) -> None:
    """The example provider passes every testkit conformance check.

    Resolved through the ``subshim.providers`` entry point named ``example``,
    so a missing or broken entry point fails the suite.
    """
    check_capabilities(provider_class)
    check_search(provider_class)
    check_get_track_idempotent(provider_class)
    check_stream(provider_class)
    check_cover_art(provider_class)
    check_manifest(provider_class)
