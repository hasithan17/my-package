"""Run the Fibonacci generator from the command line."""

import argparse

from my_package import fibonacci


def main() -> None:
    """Read a term count and print the sequence as space-separated numbers."""
    parser = argparse.ArgumentParser(description="Print a Fibonacci sequence.")
    parser.add_argument("count", type=int, help="Number of terms to print.")
    args = parser.parse_args()

    try:
        terms = fibonacci(args.count)
    except ValueError as error:
        parser.error(str(error))

    print(" ".join(str(term) for term in terms))


if __name__ == "__main__":
    main()
