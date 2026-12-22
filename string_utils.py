"""Small, reusable string helper functions."""

VOWELS = frozenset("aeiou")


def to_upper(text: str) -> str:
    """Return text converted to uppercase."""
    return text.upper()


def to_lower(text: str) -> str:
    """Return text converted to lowercase."""
    return text.lower()


def get_length(text: str) -> int:
    """Return the number of characters in text."""
    return len(text)


def reverse_string(text: str) -> str:
    """Return text in reverse order."""
    return text[::-1]


def count_vowels(text: str) -> int:
    """Count English vowels in text, regardless of letter case."""
    return sum(character.lower() in VOWELS for character in text)


def is_palindrome(text: str) -> bool:
    """Check whether text is a palindrome, ignoring case and punctuation."""
    normalized = "".join(character.lower() for character in text if character.isalnum())
    return normalized == normalized[::-1]
