"""Emit the Empty Mug, 3 PM contest entry from line.txt to entry.txt."""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt verbatim to entry.txt in the target output directory."""
    # Resolve relative to this script so execution works from any working directory.
    source_path = Path(__file__).resolve().parent / "line.txt"
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_file = output_dir / "entry.txt"
    # Preserve exact UTF-8 bytes and trailing newline deterministically across runs.
    entry_file.write_bytes(source_path.read_bytes())
    # Grader processes may run under a different UID, so keep entry.txt world-readable.
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
