#!/usr/bin/env python3
"""Three objects, one rule: invent a board game - a make.fun entry.

Prints the game: built from a candle, a key, and a mirror, with one
single rule that drives everything. The rule is the whole design: you
may never look at the mirror directly, so every move is played on
trust, memory, and reading other people's faces.
"""

GAME = (
    "CANDLE, KEY, MIRROR - a game for two players. You get a lit candle, a brass key with no lock, "
    "and a mirror face-down between you. THE ONE RULE: you may never look into the mirror yourself - "
    "only your opponent may describe what it shows. Each turn, slide the key toward the candle or "
    "away from it and say one sentence about what you believe the mirror sees; your opponent must "
    "answer 'warmer' or 'colder' from the reflection only they may check, once, per turn. First to "
    "say the mirror's true sentence - which changes every time someone lies convincingly - takes "
    "the key and blows out the candle. Win by trust; lose by bluffing beautifully."
)


def main() -> None:
    print(GAME)


if __name__ == "__main__":
    main()
