from pathlib import Path
import subprocess

import click


def run_retrace(mappings_file: Path, input_file: Path) -> str:
    """Run retrace and return deobfuscated output from stdout."""
    try:
        result = subprocess.run(
            ["retrace", str(mappings_file), str(input_file)],
            check=False,
            capture_output=True,
            text=True,
        )
    except FileNotFoundError as exc:
        raise click.ClickException(
            "`retrace` command not found. Install it and ensure it is on PATH."
        ) from exc

    if result.returncode != 0:
        error_text = (result.stderr or "").strip() or "retrace failed without stderr output"
        raise click.ClickException(error_text)

    return result.stdout


def build_output_path(input_file: Path) -> Path:
    return input_file.with_name(f"deob-{input_file.stem}.txt")


@click.command()
@click.argument(
    "mappings_file",
    type=click.Path(exists=True, dir_okay=False, path_type=Path),
)
@click.argument(
    "input_file",
    type=click.Path(exists=True, dir_okay=False, path_type=Path),
)
def cli(mappings_file: Path, input_file: Path) -> None:
    """Deobfuscate INPUT_FILE using MAPPINGS_FILE and write deob-[file].txt."""
    output_text = run_retrace(mappings_file=mappings_file, input_file=input_file)
    output_file = build_output_path(input_file)
    output_file.write_text(output_text, encoding="utf-8")
    click.echo(f"Wrote deobfuscated output to {output_file}")


if __name__ == "__main__":
    cli()

