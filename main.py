#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest -- Akun 1, v2.

The single funniest excuse for being late to work. Three beats: a
smart fridge takes the front door hostage over milk that expired in
March, a negotiation, then the punch -- the appliance won. No traffic,
no alarm clock, no flat tyre. Gate: 1-120 characters.
"""
import os

EXPIRED = "March"


def build_line():
    beats = [
        "My smart fridge locked the front door until I admitted "
        "the milk expired in %s." % EXPIRED,
        "I negotiated.",
        "It won.",
    ]
    return " ".join(beats)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_line())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
