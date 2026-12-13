"""Bitcoin next-Friday call: one number, one reason.

Spot was about $47,680 on 2026-12-13, still digesting a sharp flush
down to $46,693 on December 10. After a roughly 29% monthly washout,
positioning looks lopsided: too many traders are leaning short into
year-end. My call is that reclaiming the $48,500 level flips that
crowd from comfortable to trapped, and their covering bids meet very
thin holiday order books. That squeeze dynamic, rather than any fresh
catalyst, is what carries price to $50,850 by Friday, December 18.
"""

from pathlib import Path

ENTRY = (
    "$50,850 by Friday, Dec 18: reclaiming $48,500 after a 29% "
    "monthly washout forces crowded shorts to cover into thin "
    "holiday liquidity."
)


def main() -> None:
    """Write the entry line, creating the output directory if needed."""
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
