"""Build the text of a star pyramid."""

MAX_HEIGHT = 100


def render_pyramid(height: int) -> str:
    """Return centered rows of stars without trailing spaces or a final newline."""
    if not 1 <= height <= MAX_HEIGHT:
        raise ValueError(f"height must be between 1 and {MAX_HEIGHT}")

    return "\n".join(
        " " * (height - row) + "*" * (2 * row - 1)
        for row in range(1, height + 1)
    )
