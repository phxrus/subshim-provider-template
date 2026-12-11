"""Example music provider scaffold for the subshim ecosystem.

Copy this directory and rename the package to start a new community provider.
This provider is deliberately small but complete: it implements every abstract
method on ``MusicProvider`` and declares capabilities for search, get_track,
open_stream, and get_cover. All methods return empty/stub results — replace
them with real calls to your music service.
"""

from __future__ import annotations

from collections.abc import AsyncIterator
from typing import ClassVar

from subshim.core.models import Album, Artist, Quality, StreamHandle, Track
from subshim.core.provider import MusicProvider, ProviderFeature


class ExampleProvider(MusicProvider):
    """Example provider that returns empty stub results."""

    id: ClassVar[str] = "example"
    name: ClassVar[str] = "Example Provider"

    capabilities: ClassVar[frozenset[ProviderFeature]] = frozenset(
        {
            ProviderFeature.SEARCH,
            ProviderFeature.GET_TRACK,
            ProviderFeature.STREAM,
            ProviderFeature.COVER_ART,
        }
    )

    async def search(self, query: str, *, limit: int = 20) -> list[Track]:
        """Search for tracks — returns an empty list in this scaffold."""
        return []

    async def get_track(self, track_id: str) -> Track | None:
        """Get a single track by external ID — returns None in this scaffold."""
        return None

    async def get_album(self, album_id: str) -> Album | None:
        """Get an album by external ID — returns None in this scaffold."""
        return None

    async def get_artist(self, artist_id: str) -> Artist | None:
        """Get an artist by external ID — returns None in this scaffold."""
        return None

    async def open_stream(self, track_id: str, *, quality: Quality | None = None) -> StreamHandle:
        """Open a stream for a track — returns an empty handle in this scaffold."""

        async def _aiter() -> AsyncIterator[bytes]:
            if False:
                yield b""

        return StreamHandle(_aiter(), "audio/mpeg")

    async def get_cover(self, cover_id: str) -> bytes:
        """Get cover art by ID — returns empty bytes in this scaffold."""
        return b""
