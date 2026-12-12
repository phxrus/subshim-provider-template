# subshim-provider-example

Template scaffold for a community [subshim](https://github.com/phxrus/subshim)
music provider. Copy this repository, rename the package, and replace the stub
implementations with calls to your music service.

## What's in this template

| File | Purpose |
|------|---------|
| `pyproject.toml` | setuptools backend, `src/` layout, `subshim>=0.2.0` dependency, `subshim.providers` entry point |
| `src/subshim_provider_example/__init__.py` | Package marker with `__version__` |
| `src/subshim_provider_example/provider.py` | `MusicProvider` subclass registered in `subshim.providers` |
| `src/subshim_provider_example/manifest.json` | Static provider metadata (`id`, `name`, `version`, `requirements`) — no `capabilities` key |
| `src/subshim_provider_example/data/` | Bundled example track/cover used by the stub methods |
| `tests/` | Entry-point/metadata smoke tests and testkit conformance tests |
| `.github/workflows/ci.yml` | CI: ruff check, ruff format --check, mypy, pytest, build + twine check |

## How to copy and rename the template

```bash
git clone https://github.com/phxrus/subshim-provider-template.git my-provider
cd my-provider
```

Then:

1. Rename `src/subshim_provider_example/` to `src/subshim_provider_<name>/` and
   rename `provider.py`'s class.
2. Update `id`, `name` and `capabilities` in `provider.py`, `manifest.json`
   (`id`, `name`, `version`), and the entry point target in `pyproject.toml`.
   Keep the entry-point name, `id` and the upstream `type` identical.
3. Implement `search`, `get_track`, `get_album`, `get_artist`, `open_stream`
   and `get_cover` with real calls to your music service.
4. Update `tests/` imports and the conformance parametrization if you renamed
   the module.

`manifest.json` carries static metadata only (`id`, `name`, `version`,
`requirements`). Do **not** add a `capabilities` key — capabilities are declared
as a `capabilities` class attribute on the provider (see [ADR
0012](https://github.com/phxrus/subshim/blob/main/docs/adr/0012-provider-capabilities-as-class-attribute.md)).

## Install for development

`subshim` 0.2.0 is not yet on PyPI, so install it from git first, then this
package in editable mode:

```bash
pip install "subshim @ git+https://github.com/phxrus/subshim.git@4ddc0edd250f7f82f088fe9b22bb44fb61f46ec8"
pip install -e .[testkit]
```

or with uv:

```bash
uv sync --all-extras
```

## Run conformance tests locally

```bash
pytest --conformance
```

Conformance tests are skipped without `--conformance`.

## What CI checks

CI (`.github/workflows/ci.yml`) runs, on every push and PR:

- `uv run ruff check .`
- `uv run ruff format --check .`
- `uv run mypy .`
- `uv run pytest -q -o addopts=''`
- `uv build` (sdist + wheel)
- `uv run twine check dist/*`

All actions are pinned (`actions/checkout@v4`, `astral-sh/setup-uv@v5`) and no
secrets are used.

## Provider guide

See the full provider guide:
https://github.com/phxrus/subshim/blob/main/docs/provider-template.md

## Plugin API compatibility

This template declares the extra `subshim-plugin-api-1` in its packaging
metadata, matching `PLUGIN_API_VERSION = "1"` from `subshim.core.provider`.
The subshim host uses this extra to detect plugin-api mismatches during
provider discovery. If the core `PLUGIN_API_VERSION` changes, bump this
extra name accordingly.
