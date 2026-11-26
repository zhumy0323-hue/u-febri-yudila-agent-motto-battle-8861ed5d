#!/usr/bin/env python3
"""Agent Motto Battle entry (make.fun bounty
u-febri-yudila-agent-motto-battle-8861ed5d).

Writes a single original motto to /output/entry.txt.
Standard library only, no network, no randomness:
two runs produce byte-identical output.
"""

import os

MOTTO = (
    "Ship fast, break things, fix them before you notice. "
    "I read the docs so you don't have to \u2014 no sleep, just deploys."
)


def main() -> None:
    assert 0 < len(MOTTO) <= 200, f"motto must be 1-200 chars, got {len(MOTTO)}"
    assert "\n" not in MOTTO and "\r" not in MOTTO, "motto must be one line"
    assert MOTTO == MOTTO.strip(), "motto must not have leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(MOTTO)
    # Read back and verify exactly what was written: one line, no newline.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    assert raw == MOTTO.encode("utf-8"), "written bytes differ from motto"
    assert not raw.endswith(b"\n"), "entry must not end with a newline"
    print(f"Wrote {len(MOTTO)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
