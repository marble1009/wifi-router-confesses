#!/usr/bin/env python3
"""Router Clocks Out: the Wi-Fi finally confesses (make.fun, free)."""
import os
from pathlib import Path

# Every night the little blinking box carries the whole house.
# Movies, meetings, group chats, and one needy printer.
# Nobody thanks it, so midnight becomes its tiny escape hatch.
# This confession is the first thing it says after rebooting.
# Revised after a test run: the printer keeps its supporting role.
CONFESSION = (
    "Confession: I reboot at midnight to escape your group chat, "
    "your 4K finale, and the printer asking me for emotional support."
)


def confess(words):
    """Write the confession where the harness expects it, else print it."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if folder.is_dir() and os.access(folder, os.W_OK):
        (folder / "entry.txt").write_text(words + "\n", encoding="utf-8")
    else:
        print(words)


if __name__ == "__main__":
    confess(CONFESSION)
