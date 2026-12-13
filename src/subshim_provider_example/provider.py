"""Example music provider: working offline implementation of the subshim provider ABC.

Copy this directory and rename the package to start a new community provider.
All data is bundled offline in ``data/`` — no network calls. Every declared
capability is implemented honestly; unknown ids return ``None``.
"""

from __future__ import annotations

from collections.abc import AsyncIterator
from pathlib import Path
from typing import Any, ClassVar

from subshim.core.models import Album, Artist, Quality, StreamHandle, Track
from subshim.core.provider import MusicProvider, ProviderFeature

_DATA_DIR = Path(__file__).resolve().parent / "data"

_TRACKS: dict[str, Track] = {
    "track-1": Track(
        id="example:track-1",
        provider="example",
        title="Example Track",
        artist="Example Artist",
        album="Example Album",
        album_id="example:album-1",
        artist_id="example:artist-1",
    ),
    "track-2": Track(
        id="example:track-2",
        provider="example",
        title="Second Track",
        artist="Example Artist",
        album="Example Album",
        album_id="example:album-1",
        artist_id="example:artist-1",
    ),
}

_ALBUMS: dict[str, Album] = {
    "album-1": Album(
        id="example:album-1",
        provider="example",
        title="Example Album",
        artist="Example Artist",
        artist_id="example:artist-1",
        year=2024,
        genre="Example",
        track_count=2,
        tracks=list(_TRACKS.values()),
    )
}

_ARTISTS: dict[str, Artist] = {
    "artist-1": Artist(
        id="example:artist-1",
        provider="example",
        name="Example Artist",
        genres=["Example"],
        album_count=1,
        track_count=2,
    )
}

_SEARCHABLE = ("track-1", "track-2")


def _match(query: str, track: Track) -> bool:
    q = query.lower()
    return (
        q in track.title.lower()
        or q in track.artist.lower()
        or q in (track.album or "").lower()
        or q in track.id.lower()
    )


class ExampleProvider(MusicProvider):
    """Example provider that serves the bundled ``data/`` files offline."""

    id: ClassVar[str] = "example"
    name: ClassVar[str] = "Example Provider"
    capabilities: ClassVar[frozenset[ProviderFeature]] = frozenset(
        {
            ProviderFeature.SEARCH,
            ProviderFeature.GET_TRACK,
            ProviderFeature.GET_ALBUM,
            ProviderFeature.GET_ARTIST,
            ProviderFeature.STREAM,
            ProviderFeature.COVER_ART,
        }
    )

    def __init__(self, config: dict[str, Any]) -> None:
        self._config = config

    async def search(self, query: str, *, limit: int = 20) -> list[Track]:
        """Search bundled tracks case-insensitively by title/artist/album/id."""
        results = [track for track in _TRACKS.values() if _match(query, track)]
        return results[:limit]

    async def get_track(self, track_id: str) -> Track | None:
        """Get a single bundled track by external id; unknown id returns None."""
        external_id = track_id.split(":", 1)[1] if ":" in track_id else track_id
        return _TRACKS.get(external_id)

    async def get_album(self, album_id: str) -> Album | None:
        """Get a bundled album by external id; unknown id returns None."""
        external_id = album_id.split(":", 1)[1] if ":" in album_id else album_id
        return _ALBUMS.get(external_id)

    async def get_artist(self, artist_id: str) -> Artist | None:
        """Get a bundled artist by external id; unknown id returns None."""
        external_id = artist_id.split(":", 1)[1] if ":" in artist_id else artist_id
        return _ARTISTS.get(external_id)

    async def open_stream(
        self, track_id: str, *, quality: Quality | None = None
    ) -> StreamHandle:
        """Stream the bundled audio for a track; unknown track streams empty bytes."""
        external_id = track_id.split(":", 1)[1] if ":" in track_id else track_id
        path = _DATA_DIR / f"{external_id}.wav"

        async def _aiter(data: bytes) -> AsyncIterator[bytes]:
            yield data

        return StreamHandle(
            _aiter(path.read_bytes() if path.exists() else b""), "audio/wav"
        )

    async def get_cover(self, cover_id: str) -> bytes:
        """Return cover art bytes for the bundled album; unknown id returns empty bytes."""
        external_id = cover_id.split(":", 1)[1] if ":" in cover_id else cover_id
        if external_id not in _ALBUMS:
            return b""
        return (_DATA_DIR / "cover-1.png").read_bytes()
