"""Example music provider scaffold for the subshim ecosystem.

Copy this directory and rename the package to start a new community provider.
This provider is a worked example against the bundled ``data/`` files:
``search`` and ``get_track`` return ``example:track-1``, ``open_stream``
streams ``data/track-1.wav``, and ``get_cover`` returns ``data/cover-1.png``.
"""

from __future__ import annotations

from collections.abc import AsyncIterator
from pathlib import Path
from typing import ClassVar

from subshim.core.models import Album, Artist, Quality, StreamHandle, Track
from subshim.core.provider import MusicProvider, ProviderFeature

_DATA_DIR = Path(__file__).resolve().parent / "data"


class ExampleProvider(MusicProvider):
    """Example provider that serves the bundled ``data/`` files."""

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

    def _track(self) -> Track:
        return Track(
            id="example:track-1",
            provider="example",
            title="Example Track",
            artist="Example Artist",
        )

    async def search(self, query: str, *, limit: int = 20) -> list[Track]:
        """Search for tracks — returns the bundled track."""
        return [self._track()]

    async def get_track(self, track_id: str) -> Track | None:
        """Get a single track by external ID — returns ``example:track-1``."""
        if track_id != "track-1":
            return None
        return self._track()

    async def get_album(self, album_id: str) -> Album | None:
        """Get an album by external ID — not implemented."""
        return None

    async def get_artist(self, artist_id: str) -> Artist | None:
        """Get an artist by external ID — not implemented."""
        return None

    async def open_stream(self, track_id: str, *, quality: Quality | None = None) -> StreamHandle:
        """Open a stream for a track — yields bytes of ``data/track-1.wav``."""

        async def _aiter() -> AsyncIterator[bytes]:
            data = (_DATA_DIR / "track-1.wav").read_bytes()
            yield data

        return StreamHandle(_aiter(), "audio/wav")

    async def get_cover(self, cover_id: str) -> bytes:
        """Get cover art by ID — returns bytes of ``data/cover-1.png``."""
        return (_DATA_DIR / "cover-1.png").read_bytes()
