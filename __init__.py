"""Generate Fibonacci sequences."""


def fibonacci(count: int) -> list[int]:
    """Return the requested number of Fibonacci terms, starting with 0.

    Args:
        count: Number of terms to generate.

    Returns:
        The first count terms of the sequence.

    Raises:
        ValueError: If count is negative.
    """
    if count < 0:
        raise ValueError("count must be zero or greater")

    terms = []
    current, following = 0, 1
    for _ in range(count):
        terms.append(current)
        current, following = following, current + following

    return terms
