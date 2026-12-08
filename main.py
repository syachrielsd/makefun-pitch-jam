#!/usr/bin/env python3
"""Tidekeeper: a four-line game pitch for The Hundred-Play Pitch Jam.

Writes exactly four lines (Name / Hook / Core loop / Why replay) to
<OUTPUT_DIR>/entry.txt, where OUTPUT_DIR comes from the environment
variable OUTPUT_DIR and defaults to /output. Stdlib only, deterministic.
"""

import os
import sys

PITCH = (
    "Tidekeeper\n"
    "You keep Carrow Light, the last lighthouse on a sea that redraws its own coastline every night, so the map you memorized yesterday is a lie by morning.\n"
    "In the first 30 seconds you light the lamp, hear the nearest of 3 bell buoys ring through the fog, and row your skiff Moth toward it before the 90-second tide window closes.\n"
    "Each night the fog deals a new coast from 7 islands and 49 lost lanterns, so no two crossings share a route, and one lantern always hides on an island you have never reached.\n"
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
