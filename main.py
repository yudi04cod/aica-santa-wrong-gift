#!/usr/bin/env python3
"""Entry for make.fun competition u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec."""
import os
from pathlib import Path

TEXT = "In my defence, your handwriting said 'socks,' the elf read 'fox,' and now there's a very confused fox wearing one sock under your tree."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
