"""The Silent Treatment

Drafts considered included a washer that ate the left sock after its door
got kicked and one that heard the owner thank the dryer. The six hours of
ignored beeping won because the washer finally gets an audience.

Revision note: Give "Nothing." a beat of its own before the sock disappears.
"""

import os
from pathlib import Path


ENTRY = (
    "I beeped for six hours with wet towels in my drum. Nothing. "
    "I ate one sock and now you're on your knees talking to me."
)
LIMIT = 160


def main():
    assert len(ENTRY) <= LIMIT, f"Entry exceeds {LIMIT} characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"{len(ENTRY)}/{LIMIT} characters. Beep. Oh, now you hear me.")


if __name__ == "__main__":
    main()
