# Command line and files

```text
sassafras [files or folders …] [options]
```

`python -m sassafras` does the same.

| Option | Meaning |
|---|---|
| `-m`, `--model NAME` | Form factor to start with |
| `-s`, `--sq NAME` | Structure factor to start with |
| `--port N` | Use this port instead of any free one |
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

The browser stores the last model, values, theme and colour separately for each address. The port
changes at every start, so by default a new session begins afresh. Use a fixed port to pick up where
you left off:

```bash
sassafras --port 8765
```

## Files and folders

| What | Where |
|---|---|
| Guess library (macOS) | `~/Library/Application Support/sassafras` |
| Guess library (Linux) | `~/.local/share/sassafras` |
| Guess library (Windows) | `%LOCALAPPDATA%\sassafras` |
| IQuana notebooks | `~/sassafras_notebooks` |
| Compiled models | `~/.sasmodels/compiled_models` |

## Environment variables

| Variable | Effect |
|---|---|
| `SASSAFRAS_DATA` | Folder for the Guess library |
| `SASSAFRAS_NO_FETCH=1` | Same as `--no-fetch` |
| `SAS_OPENCL` | sasmodels GPU setting; sassafras uses `none` unless you set it |

## Privacy

The server listens on `127.0.0.1` only, so other computers cannot reach it. Your data are never
uploaded. The only download is the Guess library.

## Precision

Models run in single precision where sasmodels allows it, which changes the curve by about 1 part in
10⁵. Models that need double precision, including most S(Q), use it automatically.
