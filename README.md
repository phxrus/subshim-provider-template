# subshim-provider-example

Template scaffold for a community [subshim](https://github.com/phxrus/subshim)
music provider. Copy this repository, rename the package, and replace the stub
implementations with calls to your music service.

## What's in this template

| File | Purpose |
|------|---------|
| `pyproject.toml` | Package metadata, dependencies, and the `subshim.providers` entry point |
| `manifest.json` | Static provider metadata (id, name, version, requirements) |
| `example_provider.py` | Minimal `MusicProvider` implementation (stub methods) |
| `tests/test_conformance.py` | Conformance suite using the subshim testkit plugin |
| `.github/workflows/ci.yml` | CI: ruff, mypy, pytest, pytest --conformance |

## Install for development

```bash
# Clone this template and rename as needed
git clone https://github.com/phxmus/subshim-provider-template.git my-provider
cd my-provider

# Install in editable mode with the testkit extra
uv pip install -e ".[testkit]"
```

> **Note:** `subshim` is not yet published to PyPI. For local verification,
> install the core subshim repository in editable mode first:
>
> ```bash
> uv pip install -e /path/to/subshim[testkit]
> uv pip install -e ".[testkit]"
> ```
>
> Once `subshim` is released on PyPI, the declared dependency
> (`subshim>=1.0.0,<2.0.0`) will resolve normally.

## Run conformance tests

```bash
pytest --conformance
```

Without `--conformance`, conformance tests are skipped.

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
