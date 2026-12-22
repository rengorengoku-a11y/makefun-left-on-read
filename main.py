"""Write the one-sentence Left on Read entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "I left Lena on read because I asked our group chat what to reply, "
    "forgetting Lena was in it, until Marco pinned the 8:17 screenshot."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
