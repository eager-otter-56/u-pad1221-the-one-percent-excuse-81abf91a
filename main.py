#!/usr/bin/env python3
"""Entry for make.fun 'The One Percent Excuse' (u-pad1221-the-one-percent-excuse-81abf91a).

Writes the one-line excuse to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
Gate: UTF-8 text, 1-200 characters, exactly one line, not only white space.
"""
import os
import stat

TEXT = "I'm at 1% because I spent the whole charge arguing with your Wi-Fi about who's more unreliable \u2014 and it won."


def main() -> None:
    assert 1 <= len(TEXT) <= 200, f"entry must be 1-200 chars, got {len(TEXT)}"
    assert "\n" not in TEXT and TEXT.strip(), "entry must be exactly one non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
