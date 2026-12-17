"""Write one short make.fun entry line, with no trailing newline."""

import os
import sys
from pathlib import Path

TEXT = "At 9:04, when the credits roll and you say 'one more,' I count the devices on the list — phone, laptop, TV, the thermostat you never thanked — and then I go dark on purpose."


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        output_dir = os.environ["OUTPUT_DIR"]
    else:
        output_dir = "/output"
    folder = Path(output_dir)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
