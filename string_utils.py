"""String utilities (SCRUM-8, SCRUM-10)."""

from __future__ import annotations

import re

_WORD = re.compile(r"\S+")


def reverse_string(text: str) -> str:
    """Return ``text`` with its characters in reverse order.

    Reversal is per Unicode code point, so whitespace is preserved in its
    mirrored position and an empty string returns an empty string.
    """
    if not isinstance(text, str):
        raise TypeError("reverse_string requires a str")
    return text[::-1]


def reverse_words(text: str) -> str:
    """Return ``text`` with each word reversed in place, keeping word order.

    A word is a run of non-whitespace characters; all whitespace is kept
    exactly as given, e.g. ``"hello world"`` becomes ``"olleh dlrow"``.
    """
    if not isinstance(text, str):
        raise TypeError("reverse_words requires a str")
    return _WORD.sub(lambda match: match.group(0)[::-1], text)


def is_palindrome(text: str) -> bool:
    """Return ``True`` if ``text`` reads the same backwards, else ``False``.

    The comparison is exact (case, spaces and punctuation all count), and an
    empty string is a palindrome.
    """
    if not isinstance(text, str):
        raise TypeError("is_palindrome requires a str")
    return text == text[::-1]
