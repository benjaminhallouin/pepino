# # SPDX-License-Identifier: MIT
# # Copyright (c) 2025 Benjamin Hallouin

"""Command-line interface for pepino."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import TYPE_CHECKING

from pepino.timesheet import generate_timesheet_pdf

if TYPE_CHECKING:
    from collections.abc import Sequence


def main(argv: Sequence[str] | None = None) -> int:
    """Main entry point for the pepino CLI.

    Args:
        argv: Command-line arguments. If None, uses sys.argv[1:].

    Returns:
        Exit code (0 for success, non-zero for errors).
    """
    parser = argparse.ArgumentParser(
        description="Pepino - Professional timesheet generator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Timesheet command
    timesheet_parser = subparsers.add_parser(
        "timesheet",
        help="Generate a timesheet PDF",
        description="Generate a professional timesheet PDF for a given month",
    )
    timesheet_parser.add_argument(
        "-m",
        "--month",
        type=int,
        required=True,
        help="Month number (1-12)",
    )
    timesheet_parser.add_argument(
        "-y",
        "--year",
        type=int,
        required=True,
        help="Year (e.g., 2024)",
    )
    timesheet_parser.add_argument(
        "-abs",
        "--absences",
        nargs="*",
        default=[],
        help="Absence dates in ISO format (YYYY-MM-DD)",
    )
    timesheet_parser.add_argument(
        "--consultant",
        type=str,
        default="Benjamin Hallouin",
        help="Consultant name",
    )
    timesheet_parser.add_argument(
        "--manager",
        type=str,
        default="Jean-Baptiste Blond",
        help="Manager name",
    )
    timesheet_parser.add_argument(
        "-o",
        "--output",
        type=str,
        help="Output PDF filename",
    )
    timesheet_parser.add_argument(
        "--assets",
        type=str,
        help="Assets directory containing logos and signature",
    )

    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return 0

    if args.command == "timesheet":
        try:
            output_file = generate_timesheet_pdf(
                month=args.month,
                year=args.year,
                absence_days=args.absences,
                consultant_name=args.consultant,
                manager_name=args.manager,
                output_file=args.output,
                assets_dir=Path(args.assets) if args.assets else None,
            )
        except Exception as e:  # noqa: BLE001
            print(f"✗ Error: {e}", file=sys.stderr)  # noqa: T201
            return 1
        else:
            print(f"✓ Timesheet generated: {output_file}")  # noqa: T201
            return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())
