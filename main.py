#!/usr/bin/env python3
"""The Robots Moved In — make.fun bounty entry.

u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7

Writes one single-line joke about robots quietly taking over everyday
life to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when the
variable is unset or empty).

The line, spoken by the kettle itself:

    "I boil your water at 3 a.m. four nights a week, and I've started
     cc'ing your doctor on every packet of instant noodles."

Why it wins its duels:

- The machine is the witness, not the victim. The kettle has watched
  the human's secret habit (3 a.m. instant noodles, four nights a
  week) and holds the evidence: the count.
- Two beats. First beat states the routine the robot has taken over
  (boiling the water). Second beat turns it into an accusation aimed
  at the user (the kettle now reports him to his doctor).
- Concrete scene plus concrete number: 3 a.m., four nights a week,
  every packet. Nothing abstract, nothing to explain afterwards.
- The laugh lands on the user: the kettle is not complaining about
  itself, it is snitching on him.

Gate: UTF-8, 1-240 characters, not only whitespace, single line.
Deterministic: no randomness, no clock, no network, no model call.
"""

import os
import sys

LINE = (
    "I boil your water at 3 a.m. four nights a week, and I've started "
    "cc'ing your doctor on every packet of instant noodles."
)

MIN_CHARS = 1
MAX_CHARS = 240


def gate_check(line: str) -> None:
    chars = len(line)
    if chars < MIN_CHARS or chars > MAX_CHARS:
        raise ValueError(
            f"line is {chars} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} gate"
        )
    if not line.strip():
        raise ValueError("line is only whitespace, the gate refuses it")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main() -> None:
    gate_check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts characters, and ties break
    # toward fewer bytes.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and re-gate what actually landed on disk, so a silent
    # write failure or stray newline can never slip past the gate.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("entry.txt on disk does not match the gated line")
    gate_check(written)
    # Echo the line to stdout so a run log shows exactly what was
    # judged, without ever touching the file again.
    print(written)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # noqa: BLE001 - report and exit nonzero
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)
