"""The Monday Morning Commit Message bounty entry.

Writes a single-sentence git commit message explaining why production broke on
Monday morning to /output/entry.txt and prints it to stdout.
"""

import os
from pathlib import Path

# Why this works as a commit message:
# Follows standard git commit syntax ("fix: ...") and grounds the panic in a relatable
# Monday routine (waking an idle cluster with health checks), concluding with a sharp,
# punchy reversal ("successfully DDoS'd it back to sleep") that lands in one glance.
ENTRY: str = (
    "fix: the Monday morning health check sent 50,000 pings to verify the cluster was awake and successfully DDoS'd it back to sleep"
)


def validate_entry(text: str) -> None:
    """Validate entry meets gate requirements: 1-200 characters, no newline, not whitespace-only, valid UTF-8."""
    assert isinstance(text, str), "Entry must be a string"
    assert "\n" not in text, "Entry must not contain newline characters"
    assert "\r" not in text, "Entry must not contain carriage return characters"
    assert not text.isspace(), "Entry must not be only whitespace"
    assert len(text.strip()) > 0, "Entry must not be empty or whitespace"
    assert 1 <= len(text) <= 200, (
        f"Entry length ({len(text)}) must be between 1 and 200 characters"
    )
    # Ensure valid UTF-8
    encoded = text.encode("utf-8")
    assert len(encoded) >= 1, "UTF-8 byte length must be at least 1"


def write_entry(text: str, output_path: Path | None = None) -> Path:
    """Write validated entry to disk, creating destination directories if needed."""
    if output_path is None:
        output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
        output_path = output_dir / "entry.txt"

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")

    # Read back and re-verify persistence
    persisted = output_path.read_text(encoding="utf-8").rstrip("\r\n")
    validate_entry(persisted)
    assert persisted == text, "Persisted file content does not match entry"
    return output_path


def main() -> None:
    validate_entry(ENTRY)
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
