"""One Line: The Fridge at Midnight (make.fun entry).

Writes one sentence (<=280 chars) to /output/entry.txt.
Python 3.13, standard library only.
"""

# The joke: midnight fridge-browsing as speed-dating leftovers. The
# setup promises romance; the payoff is remembering every item was
# already rejected once, at dinner, by everyone including you.
LINE = (
    "Opening the fridge at midnight is speed-dating leftovers: "
    "everything looks promising for three seconds, then you remember "
    "why nobody picked it at dinner."
)


def main() -> None:
    import os

    text = LINE.strip()
    assert 1 <= len(text) <= 280
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
