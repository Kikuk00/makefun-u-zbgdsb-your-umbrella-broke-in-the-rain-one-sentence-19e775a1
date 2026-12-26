"""Never Agreed to Be a Sail.

A one-sentence entry for the broken-umbrella bounty: the shameless
excuse the umbrella itself gives for flipping inside out in a gust.
Standard library only; writes the sentence to /output/entry.txt.
"""

from pathlib import Path

# First-person umbrella voice: one concrete scene (one hand on the
# handle, coffee in the other, running for the train through a gust)
# and a near-reasonable contract defence as the closing punchline.
LINE = (
    "I flipped inside out because you held me one-handed into the "
    "gust while running for the train, coffee in the other hand, "
    "and a five-dollar petrol-station umbrella never agreed to be "
    "a sail."
)


def main() -> None:
    """Write the single sentence where the grader expects to find it."""
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        # Local runs without a writable /output land beside the script.
        Path(__file__).with_name("entry.txt").write_text(
            LINE + "\n", encoding="utf-8"
        )
    print(LINE)


if __name__ == "__main__":
    main()
