"""Tomorrow's BTC close, called in a single line.

Limit: 160 characters. Price, day, and reasoning all have to fit,
so the line names the close, then blames thin weekend books for
one last sweep below Friday's low before the weekly candle shuts.
"""

from pathlib import Path

# A specific number beats a vague direction: $46,720 by Sunday's
# close, with the weekend liquidity sweep as the stated mechanism.
PREDICTION = "BTC closes Sunday, Dec 13 at $46,720: thin weekend books invite one more sweep of Friday's $45,649 low before the weekly candle shuts."

OUT = Path("/output/entry.txt")


def main() -> None:
    """Print the prediction and save it as one entry line."""
    print(PREDICTION)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(PREDICTION + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
