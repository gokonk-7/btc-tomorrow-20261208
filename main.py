"""Entry for the make.fun bounty "BTC Tomorrow: Sharpest Price Call Wins".

Writes tomorrow's BTC call — one committed price call for 9 December 2026,
naming the expected move, the single key catalyst, and the exact
invalidation level — to /output/entry.txt.
Python 3.13, stdlib only, no network, no secrets, deterministic.
"""

import os

CALL = (
    "Bitcoin closes 9 December above $49,000: with the 25bp FOMC hike 95% "
    "priced in, Chair Warsh's dot plot confirming the hiking cycle is done "
    "squeezes shorts through $48,800 resistance. "
    "The call is dead if BTC closes below $46,500."
)

OUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(CALL + "\n")


if __name__ == "__main__":
    main()
