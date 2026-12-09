"""Write the one-line make.fun entry to the selected output directory."""

import os
import sys
from pathlib import Path

ENTRY_TEXT = "An unfolded options ticket is taped to the desk lamp; SOL ETF options go live tomorrow, taking SOL/USD to $229.40 as dealers buy spot to hedge calls."


def main() -> None:
    text = ENTRY_TEXT
    assert 1 <= len(text) <= 280
    output_target = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_target is None:
        output_target = os.environ.get("OUTPUT_DIR", "/output")
    output_dir = Path(output_target)
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
