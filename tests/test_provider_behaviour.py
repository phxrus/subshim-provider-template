"""Behavioural tests for the example provider, on top of the testkit.

Run the regular suite::

    pytest -q

Run the testkit conformance suite::

    pytest --conformance
"""

from __future__ import annotations

import asyncio

import pytest

from subshim_provider_example.provider import ExampleProvider, _DATA_DIR

_TRACK_IDS = ("track-1", "track-2")


def _provider() -> ExampleProvider:
    return ExampleProvider({})


@pytest.mark.asyncio
async def test_get_track_unknown_returns_none() -> None:
    """An unknown track id returns None instead of raising."""
    provider = _provider()
    assert await provider.get_track("unknown") is None
    assert await provider.get_track("example:unknown") is None


@pytest.mark.asyncio
async def test_get_track_known_returns_track() -> None:
    provider = _provider()
    track = await provider.get_track("track-1")
    assert track is not None
    assert track.id == "example:track-1"
    assert track.title == "Example Track"


@pytest.mark.asyncio
async def test_get_album_known_returns_album() -> None:
    provider = _provider()
    album = await provider.get_album("album-1")
    assert album is not None
    assert album.id == "example:album-1"
    assert album.title == "Example Album"


@pytest.mark.asyncio
async def test_get_album_unknown_returns_none() -> None:
    provider = _provider()
    assert await provider.get_album("unknown") is None


@pytest.mark.asyncio
async def test_get_artist_known_returns_artist() -> None:
    provider = _provider()
    artist = await provider.get_artist("artist-1")
    assert artist is not None
    assert artist.id == "example:artist-1"
    assert artist.name == "Example Artist"


@pytest.mark.asyncio
async def test_get_artist_unknown_returns_none() -> None:
    provider = _provider()
    assert await provider.get_artist("unknown") is None


@pytest.mark.asyncio
async def test_search_distinguishes_hit_from_miss() -> None:
    provider = _provider()
    hits = await provider.search("Example Track")
    assert len(hits) == 1
    assert hits[0].title == "Example Track"
    misses = await provider.search("no-such-track-zztop")
    assert misses == []


@pytest.mark.asyncio
async def test_open_stream_honours_track_argument() -> None:
    provider = _provider()
    handle1 = await provider.open_stream("track-1")
    handle2 = await provider.open_stream("track-2")
    first = b"".join([chunk async for chunk in handle1])
    second = b"".join([chunk async for chunk in handle2])
    assert first == (_DATA_DIR / "track-1.wav").read_bytes()
    assert second == (_DATA_DIR / "track-2.wav").read_bytes()
    assert len(first) == 44144
    assert len(second) == 88244
    assert first != second


@pytest.mark.asyncio
async def test_open_stream_unknown_track_returns_empty_stream() -> None:
    provider = _provider()
    handle = await provider.open_stream("unknown")
    assert b"".join([chunk async for chunk in handle]) == b""


@pytest.mark.asyncio
async def test_get_cover_honours_known_album() -> None:
    provider = _provider()
    cover = await provider.get_cover("album-1")
    assert isinstance(cover, bytes)
    assert len(cover) == 72


@pytest.mark.asyncio
async def test_get_cover_unknown_returns_empty_bytes() -> None:
    provider = _provider()
    assert await provider.get_cover("unknown") == b""


def test_no_declared_method_raises_not_implemented_error() -> None:
    """Every declared capability method must be implemented honestly."""
    provider = _provider()
    for name in (
        "search",
        "get_track",
        "get_album",
        "get_artist",
        "open_stream",
        "get_cover",
    ):
        method = getattr(provider, name)
        kwargs: dict[str, object] = {}
        if name == "open_stream":
            kwargs["quality"] = None
        try:
            result = method("unknown", **kwargs)
        except NotImplementedError:  # pragma: no cover - must never happen
            raise AssertionError(f"{name} raised NotImplementedError")
        if asyncio.iscoroutine(result):
            try:
                asyncio.run(result)
            except NotImplementedError:  # pragma: no cover - must never happen
                raise AssertionError(f"{name} raised NotImplementedError")
