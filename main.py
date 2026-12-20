import os
import sys
from pathlib import Path

TEXT = "At 6:30 the clock glows blue. By 6:31 I've put a sock over it. The sock also has an alarm now."


def output_dir() -> str:
    return os.environ["MAKEFUN_OUTPUT_DIR"] if "MAKEFUN_OUTPUT_DIR" in os.environ else os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = Path(output_dir())
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
