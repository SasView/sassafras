# Command line and files

```text
sassafras [files or folders …] [options]
```

`python -m sassafras` does the same.

| Option | Meaning |
|---|---|
| `-m`, `--model NAME` | Form factor to start with |
| `-s`, `--sq NAME` | Structure factor to start with |
| `--port N` | Use this port (default 7277, or any free one if that is taken; `0` picks any free port) |
| `--no-browser` | Print the address without opening a browser |
| `--notebook-dir DIR` | Folder for IQuana notebooks |
| `--no-fetch` | Do not download the Guess library on start-up |
| `--library DIR`, `--library-sq DIR` | Use other Guess library folders |
| `--check` | Load, evaluate once, print a summary and exit |

For example, to load two runs with a core–shell model and hard-sphere interactions:

```bash
sassafras run_1234.xml run_1235.h5 -m core_shell_sphere -s hardsphere
```

## Keeping settings between sessions

The browser remembers the last model, Mix components, values, plot type, log axes, Q grid, Fit and
Multi settings, theme and colour, and restores them at the next start. Use `-m sphere` to start from a
model's defaults instead.

The memory belongs to the address, including the port. A second sassafras running at the same time gets
another port, so it does not share these settings. To keep separate settings, for example for two
instruments, give each its own port:

```bash
sassafras --port 8001
```

## Files and folders

| What | Where |
|---|---|
| Guess library (macOS) | `~/Library/Application Support/sassafras` |
| Guess library (Linux) | `~/.local/share/sassafras` (or `$XDG_DATA_HOME/sassafras`) |
| Guess library (Windows) | `%LOCALAPPDATA%\sassafras` |
| IQuana notebooks | `~/sassafras_notebooks` |
| Compiled models | `~/.sasmodels/compiled_models` |

## Environment variables

| Variable | Effect |
|---|---|
| `SASSAFRAS_DATA` | Folder for the Guess library |
| `SASSAFRAS_LIBRARY` | Override path to the form-factor Guess library (`--library` takes precedence) |
| `SASSAFRAS_LIBRARY_SQ` | Override path to the S(Q) Guess sub-library (`--library-sq` takes precedence) |
| `SASSAFRAS_NO_FETCH` | Set to `1` (or any value other than `0`, `false`, `no`) for the same effect as `--no-fetch` |
| `SAS_OPENCL` | sasmodels GPU setting; sassafras uses `none` unless you set it |

## Privacy

The server listens on `127.0.0.1` only, so other computers cannot reach it. Your data are never
uploaded. The only download is the Guess library.

## Precision

Models run in single precision where sasmodels allows it, which changes the curve by about 1 part in
10⁵. Models that need double precision, including most S(Q), use it automatically.
