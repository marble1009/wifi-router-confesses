#!/usr/bin/env python3
"""Router Clocks Out (make.fun, free entry)."""
import os

# The router is not broken; it is unappreciated and unionizing.
LINE = "I don't die every night — I clock out at 11, because nobody thanks the box that carried your 4K movie, three meetings, and 'just one more episode.'"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(out_dir) and os.access(out_dir, os.W_OK):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
