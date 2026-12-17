"""Command-line entry point for try-star."""

import argparse

from .pyramid import MAX_HEIGHT, render_pyramid


def main() -> None:
    parser = argparse.ArgumentParser(description="Draw a pyramid of stars.")
    parser.add_argument(
        "height",
        type=int,
        nargs="?",
        default=5,
        help=f"number of rows from 1 to {MAX_HEIGHT} (default: %(default)s)",
    )
    args = parser.parse_args()
    try:
        pyramid = render_pyramid(args.height)
    except ValueError as exc:
        parser.error(str(exc))
    print(pyramid)


if __name__ == "__main__":
    main()
