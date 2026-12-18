#!/usr/bin/env python3
"""Write the one-line fridge-at-midnight entry to the output directory."""

import os

ENTRY = (
    "At 12:03, fridge light on my wife's last lasagna, I ate it all, "
    "then relabeled the empty plate: 'THE DOG DID IT'."
)


def main() -> None:
    # Guard the bounty limits: one line, at most 280 characters,
    # and this entry stays inside the tighter 120-byte joke class.
    assert "\n" not in ENTRY
    assert len(ENTRY) <= 280
    assert len(ENTRY.encode("utf-8")) <= 120
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    data = (ENTRY + "\n").encode("utf-8")
    fd = os.open(output_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
