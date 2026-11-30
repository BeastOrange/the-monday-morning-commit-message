"""Make.fun bounty entry for:
'The Monday Morning Commit Message' (slug: u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
"""

import os
from pathlib import Path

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


def main() -> None:
    validate_entry(ENTRY)

    output_dir_str = os.environ.get("OUTPUT_DIR", "/output")
    output_dir = Path(output_dir_str)
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "entry.txt"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    # Read back and re-verify
    written = output_file.read_text(encoding="utf-8")
    line = written.rstrip("\r\n")
    validate_entry(line)
    assert line == ENTRY, "Written output must match ENTRY"

    # Print exactly that one line to stdout
    print(line)


if __name__ == "__main__":
    main()
