"""Quote data and lookup helpers."""

from __future__ import annotations

import random
from dataclasses import dataclass


@dataclass(frozen=True)
class Quote:
    """A single quote and who it is attributed to."""

    text: str
    author: str

    def __str__(self) -> str:
        return f'"{self.text}" - {self.author}'


# Attributions are the commonly cited ones; some are of uncertain provenance.
QUOTES: tuple[Quote, ...] = (
    Quote("THINK.", "Thomas J. Watson Sr."),
    Quote("IBM means service.", "Thomas J. Watson Sr."),
    Quote(
        "The way to succeed is to double your error rate.",
        "Thomas J. Watson Sr.",
    ),
    Quote(
        "Whenever an individual or a business decides that success has been "
        "attained, progress stops.",
        "Thomas J. Watson Sr.",
    ),
    Quote(
        "Business is a game, the greatest game in the world if you know how to "
        "play it.",
        "Thomas J. Watson Sr.",
    ),
    Quote("Good design is good business.", "Thomas J. Watson Jr."),
    Quote(
        "I believe the real difference between success and failure in a "
        "corporation can very often be traced to the question of how well the "
        "organization brings out the great energies and talents of its people.",
        "Thomas J. Watson Jr.",
    ),
    Quote(
        "Culture isn't just one aspect of the game - it is the game.",
        "Lou Gerstner",
    ),
    Quote("Growth and comfort do not coexist.", "Ginni Rometty"),
)


def all_quotes() -> list[Quote]:
    """Return every quote."""
    return list(QUOTES)


def by_author(name: str) -> list[Quote]:
    """Return quotes whose author contains ``name`` (case-insensitive)."""
    needle = name.casefold()
    return [q for q in QUOTES if needle in q.author.casefold()]


def random_quote(rng: random.Random | None = None) -> Quote:
    """Return a random quote. Pass ``rng`` for deterministic results."""
    return (rng or random).choice(QUOTES)
