# subshim-provider-example

Template scaffold for a community [subshim](https://github.com/phxrus/subshim)
music provider. Copy this repository, rename the package, and replace the stub
implementations with calls to your music service.

## What's in this template

| File | Purpose |
|------|---------|
| `pyproject.toml` | Package metadata, dependencies, and the `subshim.providers` entry point |
| `manifest.json` | Static provider metadata (id, name, version, requirements) |
| `example_provider.py` | Minimal `MusicProvider` implementation (worked example against `data/`) |
| `tests/test_conformance.py` | Conformance suite using the subshim testkit plugin |
| `.github/workflows/ci.yml` | CI: `pytest --conformance` |

## How to copy and rename the template

```bash
# Clone this template and rename as needed
git clone https://github.com/phxrus/subshim-provider-template.git my-provider
cd my-provider
# rename `example_provider.py` and its class, update `id`/`name` in
# example_provider.py and manifest.json, and the entry point in pyproject.toml
```

## Install for development

`subshim` is not yet published to PyPI, so install it from git first, then
this package in editable mode:

```bash
pip install "subshim @ git+https://github.com/phxrus/subshim@main"
pip install pytest
pip install "subshim[testkit] @ git+https://github.com/phxrus/subshim@main"
pip install -e .
```

This package declares only one extra, `subshim-plugin-api-1` (there is no
`.[testkit]` extra here). The testkit comes from `subshim[testkit]`, and
`pytest` is installed separately as a dev dependency declared in this package.

## Where the provider id and `manifest.json` go

- The provider `id` is a class attribute on your `MusicProvider` subclass
  (e.g. `id = "example"`). Track IDs use the form `<provider>:<external_id>`,
  e.g. `example:track-1`.
- `manifest.json` lives next to your provider module and carries static
  metadata only (`id`, `name`, `version`, `requirements`). Do **not** add a
  `capabilities` key there — capabilities are declared as a `capabilities`
  class attribute on the provider (see ADR 0012).

## Which capabilities to declare

Declare `capabilities` as a `frozenset[ProviderFeature]` matching the methods
you implement:

- `ProviderFeature.SEARCH` → `search`
- `ProviderFeature.GET_TRACK` → `get_track`
- `ProviderFeature.GET_ALBUM` → `get_album`
- `ProviderFeature.GET_ARTIST` → `get_artist`
- `ProviderFeature.STREAM` → `open_stream`
- `ProviderFeature.COVER_ART` → `get_cover`
- `ProviderFeature.STARRED` / `ProviderFeature.RATINGS` have no mapped method
  yet; do not declare them unless you implement the corresponding method.

Every declared capability must have its method present on the class
(checked by `check_capabilities`).

## Run conformance tests locally

```bash
pytest --conformance
```

Conformance tests are skipped without `--conformance`.

## What CI checks

CI (`.github/workflows/ci.yml`) installs subshim from git, installs this
package with `subshim[testkit]`, and runs `pytest --conformance`. It does not
run ruff or mypy.

## Provider guide

See the full provider guide:
https://github.com/phxrus/subshim/blob/main/docs/provider-template.md

## What to edit to make a real provider

1. **`pyproject.toml`** — change `name`, `version`, `description`, and the
   `subshim.providers` entry point target to your module and class.
2. **`manifest.json`** — set `id`, `name`, `version`, and `requirements`.
   Do **not** add a `capabilities` key (see ADR 0012).
3. **`example_provider.py`** — rename the file and class, implement
   `search`, `get_track`, `get_album`, `get_artist`, `open_stream`, and
   `get_cover` with real calls to your service. Update `capabilities` to
   match the features you implement.
4. **`tests/test_conformance.py`** — update imports if you renamed the module.

## Plugin API compatibility

This template declares the extra `subshim-plugin-api-1` in its packaging
metadata, matching `PLUGIN_API_VERSION = "1"` from `subshim.core.provider`.
The subshim host uses this extra to detect plugin-api mismatches during
provider discovery. If the core `PLUGIN_API_VERSION` changes, bump this
extra name accordingly.
