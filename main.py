#!/usr/bin/env python3
"""Entry for make.fun bounty: Letter to Your Future Self: One Crypto Lesson"""
import os

TEXT = "Dear future me: remember buying two million coins at $0.0001 because '$1 seems inevitable'? You never checked the market cap — two million coins of nothing is still nothing. Cost: $200 and one maths lesson. Now I read the supply before the price."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
