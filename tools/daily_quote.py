"""Render the deterministic quote of the day for the profile output branch."""

from __future__ import annotations

import argparse
import html
import textwrap
from collections.abc import Sequence
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from tools.profile_assets import (
    DARK_THEME,
    LIGHT_THEME,
    Theme,
    card_frame,
    card_header,
    card_styles,
)


@dataclass(frozen=True, slots=True)
class Quote:
    text: str
    author: str


QUOTES = (
    Quote("Simplicity is prerequisite for reliability.", "Edsger W. Dijkstra"),
    Quote("The purpose of computing is insight, not numbers.", "Richard Hamming"),
    Quote(
        "The competent programmer is fully aware of the limited size of his own skull.",
        "Edsger W. Dijkstra",
    ),
    Quote("Premature optimization is the root of all evil.", "Donald Knuth"),
    Quote(
        "Walking on water and developing software from a specification are easy "
        "if both are frozen.",
        "Edward V. Berard",
    ),
    Quote(
        "It is practically impossible to teach good programming to students that "
        "have had a prior exposure to BASIC.",
        "Edsger W. Dijkstra",
    ),
    Quote(
        "Controlling complexity is the essence of computer programming.",
        "Brian Kernighan",
    ),
    Quote("Make it work, make it right, make it fast.", "Kent Beck"),
    Quote(
        "Programs must be written for people to read, and only incidentally for "
        "machines to execute.",
        "Harold Abelson",
    ),
    Quote(
        "Any fool can write code that a computer can understand. Good programmers "
        "write code that humans can understand.",
        "Martin Fowler",
    ),
    Quote(
        "A ship in port is safe, but that's not what ships are built for.",
        "Grace Hopper",
    ),
    Quote("The database is not the enemy. Ignoring it is.", "Astoris"),
)


def quote_for_date(day: date) -> Quote:
    """Select a stable quote by calendar day, including leap years."""

    return QUOTES[(day.timetuple().tm_yday - 1) % len(QUOTES)]


def render_quote_svg(quote: Quote, theme: Theme) -> str:
    """Render an accessible quote card that matches the other profile cards."""

    width, height, padding = 760, 220, 28
    lines = textwrap.wrap(quote.text, width=62) or [quote.text]
    lines = lines[:3]
    line_height = 30
    block_height = len(lines) * line_height
    first_y = 66 + (102 - block_height) // 2 + 22
    quote_lines = [
        f'<text x="{padding + 40}" y="{first_y + index * line_height}" '
        f'class="sans quote" fill="{theme.foreground}">'
        f"{html.escape(line, quote=True)}</text>"
        for index, line in enumerate(lines)
    ]
    author_y = height - 30
    description = html.escape(f"{quote.text} - {quote.author}", quote=True)
    return "\n".join(
        [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
            f'height="{height}" viewBox="0 0 {width} {height}" role="img" '
            'aria-labelledby="quote-title quote-description">',
            '<title id="quote-title">Quote of the day</title>',
            f'<desc id="quote-description">{description}</desc>',
            *card_styles(),
            "<style>.quote{font-size:21px;font-weight:500;letter-spacing:-.015em}"
            ".mark{font-family:Georgia,serif;font-size:64px}</style>",
            card_frame(width, height, theme),
            *card_header(width, padding, "Quote of the day", "rotates 00:00 UK", theme),
            f'<text x="{padding - 2}" y="{first_y + 30}" class="mark" '
            f'fill="{theme.accent}" fill-opacity=".35">&#8220;</text>',
            *quote_lines,
            f'<rect x="{padding + 40}" y="{author_y - 5}" width="16" height="2" '
            f'rx="1" fill="{theme.accent}"/>',
            f'<text x="{padding + 64}" y="{author_y}" class="mono value" '
            f'fill="{theme.muted}">{html.escape(quote.author, quote=True)}</text>',
            "</svg>",
            "",
        ]
    )


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--date", type=date.fromisoformat)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    day = args.date or datetime.now(ZoneInfo("Europe/London")).date()
    quote = quote_for_date(day)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for filename, theme in (
        ("quote.svg", LIGHT_THEME),
        ("quote-dark.svg", DARK_THEME),
    ):
        destination = args.output_dir / filename
        destination.write_text(
            render_quote_svg(quote, theme), encoding="utf-8", newline="\n"
        )
        print(f"wrote {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
