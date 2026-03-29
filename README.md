# retracepy

Small CLI to deobfuscate a text file using a ProGuard/R8 mappings file and the external `retrace` command.

## Requirements

- Python 3.12+
- [`uv`](https://docs.astral.sh/uv/)
- `retrace` available on `PATH`

## Setup (with uv)

```bash
uv venv
source .venv/bin/activate
uv sync --all-groups
```

## Usage

```bash
uv run python main.py mappings.txt stacktrace.txt
```

This writes the output to:

- `deob-stacktrace.txt` (in the same folder as `stacktrace.txt`)

## Tests

```bash
uv run pytest
```


