#!/usr/bin/env python3
"""Write one funny line about working with an AI coworker."""

from pathlib import Path

LINE = (
    "My AI coworker joined standup, summarized yesterday, "
    "predicted tomorrow, and invented a blocker named Greg."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    # Read back and verify the exact bytes the judge will see.
    written = output.read_text(encoding="utf-8")
    assert written == LINE, repr(written)
    assert len(written.encode("utf-8")) == len(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
