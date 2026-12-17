import os
import sys


ENTRY = "day 7 without water. i told the succulent you're dead."


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(entry_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
