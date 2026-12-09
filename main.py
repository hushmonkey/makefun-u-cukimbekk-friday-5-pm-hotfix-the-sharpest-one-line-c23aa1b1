"""Friday 5 PM Hotfix: sharpest one-line commit message.

Writes exactly one line to entry.txt: a revert subject that names the
hour, what broke, and that it is fixed, in the fewest hard words.
"""
import os

LINE = "revert: Friday 5pm deploy broke payments; restored"


def main() -> None:
    assert LINE == LINE.strip() and "\n" not in LINE
    assert 1 <= len(LINE) <= 100, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read-back verify: what landed on disk is exactly the intended line.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE + "\n"


if __name__ == "__main__":
    main()
