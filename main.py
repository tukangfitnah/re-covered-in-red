"""Write the umbrella's excuse line to entry.txt in the output directory.

One line, 126 characters: the umbrella denies vanishing and explains that
being lent out in March quietly became a permanent change of owner, for
make.fun's "The Funniest One-Line Excuse Your Umbrella Gave for Vanishing
in the Rain" bounty. Python standard library only: no network, no clock,
no randomness. Two runs write byte-identical output (the line plus one
trailing newline).
"""

# The joke's engine: a loan, a red re-cover, and a forecast-checking owner
# turn "vanished" into a custody transfer the umbrella chose to keep.
import os
from pathlib import Path

LINE = (
    "I didn't vanish. You lent me to Priya in March; she re-covered me "
    "in red, and now I belong to a woman who checks the forecast."
)


def main() -> None:
    assert LINE.strip(), "entry line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    with target.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
