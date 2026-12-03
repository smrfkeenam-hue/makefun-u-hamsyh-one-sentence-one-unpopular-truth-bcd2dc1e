"""Write the one-sentence unpopular truth to the output directory."""

import os
from pathlib import Path

ENTRY = "You are not busy; you are avoiding the one task that matters by doing ten that don't."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
