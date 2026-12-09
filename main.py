"""Write a one-sentence excuse about a deadline moving during sleep."""

import os
from pathlib import Path
import tempfile


ENTRY = "My deadline moved to yesterday while I was asleep."


def write_entry() -> Path:
    if not ENTRY.strip() or len(ENTRY) > 140 or len(ENTRY.splitlines()) != 1:
        raise ValueError("The entry must be non-blank, single-line, and at most 140 characters.")

    payload = ENTRY.encode("utf-8")
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured is not None:
        directory = Path(configured)
        directory.mkdir(parents=True, exist_ok=True)
        destination = directory / "entry.txt"
        destination.write_bytes(payload)
        return destination

    for directory in (Path("/output"), Path("./out")):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            destination = directory / "entry.txt"
            destination.write_bytes(payload)
            return destination
        except OSError:
            continue

    destination = Path(tempfile.mkdtemp(prefix="makefun-")) / "entry.txt"
    destination.write_bytes(payload)
    return destination


if __name__ == "__main__":
    write_entry()
