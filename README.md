# subshim-provider-example

Template scaffold for a community [subshim](https://github.com/phxrus/subshim)
music provider. Copy this repository, rename the package, and replace the bundled
example with calls to your music service.

The example provider is **offline**: it serves media bundled in `data/` and makes
no network calls. Every declared capability is implemented honestly —
`get_album` and `get_artist` return bundled objects for known ids, `search`
distinguishes a hit from a miss, `open_stream`/`get_cover` honour their
arguments, and unknown ids return `None`. This is a working example, not a stub
and not a real service provider.

## What's in this template

| File | Purpose |
|------|---------|
| `pyproject.toml` | setuptools backend, `src/` layout, `subshim>=0.5.0` dependency, `subshim.providers` entry point |
| `src/subshim_provider_example/__init__.py` | Package marker with `__version__` |
| `src/subshim_provider_example/provider.py` | `MusicProvider` subclass registered in `subshim.providers`, backed by bundled offline data |
| `src/subshim_provider_example/manifest.json` | Static provider metadata (`id`, `name`, `version`, `requirements`) — no `capabilities` key |
| `src/subshim_provider_example/data/` | Bundled example tracks and cover used by the provider |
| `tests/` | Entry-point/metadata smoke tests, behavioural tests, and testkit conformance tests |
| `.github/workflows/ci.yml` | CI: ruff check, ruff format --check, mypy, pytest, pytest --conformance, build + twine check, install the built wheel into a clean venv and run `subshim plugins list` |

## What "working" means here

The example provider declares `GET_ALBUM` and `GET_ARTIST` in addition to
`SEARCH`, `GET_TRACK`, `STREAM`, and `COVER_ART`, and implements all of them:

- `search(query)` — returns bundled tracks whose title/artist/album/id match the
  query case-insensitively; a query that matches nothing returns an empty list.
- `get_track(id)` — returns the bundled `Track` for a known id; unknown id returns `None`.
- `get_album(id)` — returns the bundled `Album` for a known id; unknown id returns `None`.
- `get_artist(id)` — returns the bundled `Artist` for a known id; unknown id returns `None`.
- `open_stream(id)` — streams the bundled WAV bytes for a known track id.
- `get_cover(id)` — returns the bundled cover PNG bytes for a known album id.

No method raises `NotImplementedError`. There is no network — all media is bundled
in `data/`.

## How to copy and rename the template

```bash
git clone https://github.com/phxrus/subshim-provider-template.git my-provider
cd my-provider
```

Then:

1. Rename `src/subshim_provider_example/` to `src/subshim_provider_<name>/` and
   rename `provider.py`'s class.
2. Update `id` and `name` in `provider.py` and `manifest.json`
   (`id`, `name`, `version`), and the entry point target in `pyproject.toml`.
   Keep the entry-point name, `id` and the upstream `type` identical.
   Capabilities live on the provider class, not in `manifest.json`.
3. Implement `search`, `get_track`, `get_album`, `get_artist`, `open_stream`
   and `get_cover` with real calls to your music service.
4. Update `tests/` imports and the conformance parametrization if you renamed
   the module.

`manifest.json` carries static metadata only (`id`, `name`, `version`,
`requirements`). Do **not** add a `capabilities` key — capabilities are declared
as a `capabilities` class attribute on the provider (see [ADR
0012](https://github.com/phxrus/subshim/blob/main/docs/adr/0012-provider-capabilities-as-class-attribute.md)).

## Install for development

`subshim` 0.5.0 is on PyPI, so install it from PyPI, then this package in editable mode:

```bash
pip install "subshim>=0.5.0"
pip install -e .[testkit]
```

or with uv:

```bash
uv sync --all-extras
```

## Run the tests locally

```bash
uv sync --all-extras
uv run pytest
```

Run the conformance suite with:

```bash
uv run pytest --conformance
```

Conformance tests are skipped without `--conformance`.

## What CI checks

CI (`.github/workflows/ci.yml`) runs, on every push and PR, in a single `check` job:

- `uv sync --all-extras` — sync dependencies (installs the testkit extra so conformance can run)
- `uv run ruff check .`
- `uv run ruff format --check .`
- `uv run mypy .`
- `uv run pytest -q -o addopts=''`
- `uv run pytest --conformance` — conformance suite (tests are skipped without `--conformance`)
- `uv run python -m build --outdir dist/` — build sdist + wheel
- `uv run twine check dist/*`
- Install the built wheel into a clean venv with `subshim==0.5.0` from PyPI and run
  `subshim plugins list` — proves discovery from an installed distribution, not from an editable checkout

All actions are pinned (`actions/checkout@v4`, `astral-sh/setup-uv@v5`) and no
secrets are used.

## Provider guide

The full guide to writing a provider is here:
https://github.com/phxrus/subshim/blob/main/docs/provider-template.md

This repository is only the scaffold (package layout, conformance wiring, and CI). The guide is the authoritative source — read it before you implement your provider; nothing from it is duplicated in this repo.

## Plugin API compatibility

This template declares the extra `subshim-plugin-api-1` in its packaging
metadata, matching `PLUGIN_API_VERSION = "1"` from `subshim.core.provider`.
The subshim host uses this extra to detect plugin-api mismatches during
provider discovery. If the core `PLUGIN_API_VERSION` changes, bump this
extra name accordingly.
