#!/usr/bin/env python3
"""Write one short excuse for sleeping through an alarm."""

import os
import sys

LINE = "Sorry, dream-me got up, showered and caught the 7:12 bus, so real-me rolled over thinking we were on time."


def output_path():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return os.path.join(configured, "entry.txt")
    primary = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        if os.path.isdir("/output") and os.access("/output", os.W_OK):
            return primary
    except OSError:
        pass
    return os.path.join(".", "output", "entry.txt")


def main():
    if not (1 <= len(LINE) <= 140):
        raise ValueError("LINE must be 1-140 characters")
    if "\n" in LINE or "\r" in LINE or not LINE.strip():
        raise ValueError("LINE must be a single non-empty line")
    LINE.encode("utf-8")

    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)

    with open(path, "r", encoding="utf-8") as f:
        read_back = f.read()
    if read_back != LINE + "\n":
        raise RuntimeError("read-back verification failed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
