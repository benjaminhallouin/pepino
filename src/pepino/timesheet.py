# # SPDX-License-Identifier: MIT
# # Copyright (c) 2025 Benjamin Hallouin

"""Automatic generation of Activity Reports (CRA/Timesheet) in PDF format.

This module provides functionality to generate professional timesheet PDFs with:
- Monthly calendar view with working days tracking
- Public holidays detection (French holidays)
- Absence days marking
- Automatic working days calculation
- Professional styling with company logos
- Digital signature support
"""

from __future__ import annotations

import calendar
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import TYPE_CHECKING

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.lib.utils import ImageReader
from reportlab.platypus import Image, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

if TYPE_CHECKING:
    from collections.abc import Sequence
    from datetime import date

__all__ = [
    "FIXED_HOLIDAYS",
    "calculate_easter",
    "generate_timesheet_pdf",
    "get_public_holidays",
    "parse_date",
]

# Fixed public holidays in France (month, day) -> name
FIXED_HOLIDAYS: dict[tuple[int, int], str] = {
    (1, 1): "New Year's Day",
    (5, 1): "Labour Day",
    (5, 8): "Victory 1945",
    (7, 14): "National Day",
    (8, 15): "Assumption",
    (11, 1): "All Saints' Day",
    (11, 11): "Armistice 1918",
    (12, 25): "Christmas Day",
}


def calculate_easter(year: int) -> datetime:
    """Calculate Easter date for a given year using Computus algorithm.

    Uses the Anonymous Gregorian algorithm to compute the date of Easter
    for any year in the Gregorian calendar.

    Args:
        year: The year for which to calculate Easter.

    Returns:
        The datetime object representing Easter Sunday.

    Examples:
        >>> calculate_easter(2024)
        datetime.datetime(2024, 3, 31, 0, 0)
        >>> calculate_easter(2025)
        datetime.datetime(2025, 4, 20, 0, 0)
    """
    a = year % 19
    b = year // 100
    c = year % 100
    d = b // 4
    e = b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i = c // 4
    k = c % 4
    ell = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * ell) // 451
    month = (h + ell - 7 * m + 114) // 31
    day = ((h + ell - 7 * m + 114) % 31) + 1
    return datetime(year, month, day, tzinfo=timezone.utc)


def get_public_holidays(year: int) -> set[date]:
    """Get all French public holidays for a given year.

    Includes both fixed holidays (e.g., Christmas, National Day) and
    moveable holidays based on Easter (Easter Monday, Ascension, Whit Monday).

    Args:
        year: The year for which to get public holidays.

    Returns:
        A set of date objects representing all public holidays.

    Examples:
        >>> holidays = get_public_holidays(2024)
        >>> datetime.date(2024, 12, 25) in holidays
        True
        >>> datetime.date(2024, 7, 14) in holidays
        True
    """
    holidays: set[date] = set()

    # Add fixed holidays
    for month, day in FIXED_HOLIDAYS:
        holidays.add(datetime(year, month, day, tzinfo=timezone.utc).date())

    # Add moveable holidays based on Easter
    easter = calculate_easter(year)
    holidays.add((easter + timedelta(days=1)).date())  # Easter Monday
    holidays.add((easter + timedelta(days=39)).date())  # Ascension Day
    holidays.add((easter + timedelta(days=50)).date())  # Whit Monday

    return holidays


def parse_date(date_str: str) -> date:
    """Parse a date string in ISO format (YYYY-MM-DD) to a date object.

    Args:
        date_str: Date string in ISO format (YYYY-MM-DD).

    Returns:
        The parsed date object.

    Raises:
        ValueError: If the date string is not in the correct format.

    Examples:
        >>> parse_date("2024-12-25")
        datetime.date(2024, 12, 25)
    """
    return datetime.strptime(date_str, "%Y-%m-%d").replace(tzinfo=timezone.utc).date()


def generate_timesheet_pdf(  # noqa: C901, PLR0912, PLR0915
    month: int,
    year: int,
    absence_days: Sequence[str | date] | None = None,
    consultant_name: str = "Benjamin Hallouin",
    manager_name: str = "Jean-Baptiste Blond",
    output_file: str | Path | None = None,
    assets_dir: str | Path | None = None,
) -> str:
    """Generate a professional timesheet PDF for a given month.

    Creates a landscape-oriented PDF with:
    - Company logos (if available)
    - Monthly calendar with day-by-day tracking
    - Working days vs absence days distinction
    - Public holidays marking
    - Summary statistics
    - Signature section

    Args:
        month: Month number (1-12).
        year: Year (e.g., 2024).
        absence_days: List of absence dates as ISO strings or date objects.
        consultant_name: Name of the consultant/employee.
        manager_name: Name of the manager.
        output_file: Custom output filename. If None, auto-generated.
        assets_dir: Directory containing logo and signature images.
            If None, uses "./assets" relative to current directory.

    Returns:
        The path to the generated PDF file.

    Raises:
        ValueError: If month is not between 1 and 12.
        OSError: If unable to write the output file.

    Examples:
        >>> generate_timesheet_pdf(12, 2024, ["2024-12-24", "2024-12-31"])
        'LittleBIG December 2024 Timesheet.pdf'
    """
    if not 1 <= month <= 12:
        msg = f"Month must be between 1 and 12, got {month}"
        raise ValueError(msg)

    # Parse absence days
    absence_set: set[date] = set()
    if absence_days:
        for absence in absence_days:
            absence_set.add(parse_date(absence) if isinstance(absence, str) else absence)

    # Determine output filename
    if output_file is None:
        month_name = calendar.month_name[month]
        output_file = f"LittleBIG {month_name} {year} Timesheet.pdf"

    output_path = Path(output_file)

    # Determine assets directory
    assets_dir = Path("assets") if assets_dir is None else Path(assets_dir)

    # Create PDF document
    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=landscape(A4),
        rightMargin=0.6 * cm,
        leftMargin=0.6 * cm,
        topMargin=0.6 * cm,
        bottomMargin=0.6 * cm,
    )

    elements: list[object] = []
    styles = getSampleStyleSheet()

    # Define custom styles
    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Heading1"],
        fontSize=22,
        textColor=colors.HexColor("#2E5090"),
        spaceAfter=16,
        alignment=TA_CENTER,
        fontName="Helvetica-Bold",
    )

    day_number_style = ParagraphStyle(
        "DayNumber",
        parent=styles["Normal"],
        fontSize=10,
        fontName="Helvetica-Bold",
        textColor=colors.black,
        alignment=TA_CENTER,
        leading=14,
        spaceBefore=0,
        spaceAfter=0,
    )

    status_style = ParagraphStyle(
        "Status",
        parent=styles["Normal"],
        fontSize=10,
        fontName="Helvetica",
        textColor=colors.black,
        alignment=TA_CENTER,
    )

    # ====== HEADER WITH LOGOS ======
    header_cells: list[object] = []

    # Left: empty cell
    header_cells.append("")

    month_names_en = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December",
    ]
    month_name_en = month_names_en[month - 1]
    header_title = Paragraph(f"{month_name_en} {year}", title_style)
    header_cells.append(header_title)

    # Right: company logos stacked horizontally
    logos: list[object] = []
    logo_height = 1 * cm
    logo_widths: list[float] = []

    logo_paths = [
        assets_dir / "littlebigconnection.png",
        assets_dir / "allianztrade.png",
    ]

    for path in logo_paths:
        if path.exists():
            img_reader = ImageReader(str(path))
            img_width, img_height = img_reader.getSize()
            aspect_ratio = img_width / img_height
            calculated_width = logo_height * aspect_ratio
            logos.append(
                Image(str(path), width=calculated_width, height=logo_height, hAlign="RIGHT")
            )
            logo_widths.append(calculated_width)
        else:
            # Placeholder spacer if logo doesn't exist
            logos.append(Spacer(1, logo_height))
            logo_widths.append(3 * cm)

    logo_table = Table([logos], colWidths=logo_widths, hAlign="RIGHT")
    header_cells.append(logo_table)

    header_table = Table([header_cells], colWidths=[5 * cm, 14 * cm, 8 * cm])
    header_table.setStyle(
        TableStyle(
            [
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ]
        )
    )

    elements.append(header_table)
    elements.append(Spacer(1, 0.4 * cm))

    # ====== MAIN CALENDAR ======
    holidays = get_public_holidays(year)
    cal = calendar.monthcalendar(year, month)
    headers = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    data: list[list[object]] = [list(headers)]

    working_days = 0
    absent_days = 0

    for week in cal:
        row: list[object] = []
        for i, day in enumerate(week):
            if day == 0:
                row.append("")
            else:
                current_date = datetime(year, month, day, tzinfo=timezone.utc).date()
                weekday = i

                # Create mini-table for each cell with day number on blue background
                day_num_para = Paragraph(f"<b>{day}</b>", day_number_style)

                if weekday >= 5 or current_date in holidays:
                    # Weekend or holiday
                    cell_content = Table(
                        [[day_num_para], [""]],
                        colWidths=[3.7 * cm],
                        rowHeights=[0.5 * cm, 1.2 * cm],
                    )
                    cell_style = TableStyle(
                        [
                            ("BACKGROUND", (0, 0), (0, 0), colors.HexColor("#A8C5E8")),
                            ("BACKGROUND", (0, 1), (0, 1), colors.HexColor("#BFBFBF")),
                            ("VALIGN", (0, 0), (0, 0), "MIDDLE"),
                            ("VALIGN", (0, 1), (0, 1), "MIDDLE"),
                            ("GRID", (0, 0), (-1, -1), 1, colors.HexColor("#2E5090")),
                        ]
                    )
                    cell_content.setStyle(cell_style)
                    row.append(cell_content)
                elif current_date in absence_set:
                    # Absence day
                    status_para = Paragraph("0", status_style)
                    cell_content = Table(
                        [[day_num_para], [status_para]],
                        colWidths=[3.7 * cm],
                        rowHeights=[0.5 * cm, 1.2 * cm],
                    )
                    cell_style = TableStyle(
                        [
                            ("BACKGROUND", (0, 0), (0, 0), colors.HexColor("#A8C5E8")),
                            ("BACKGROUND", (0, 1), (0, 1), colors.HexColor("#E6E6E6")),
                            ("VALIGN", (0, 0), (0, 0), "MIDDLE"),
                            ("VALIGN", (0, 1), (0, 1), "MIDDLE"),
                            ("GRID", (0, 0), (-1, -1), 1, colors.HexColor("#2E5090")),
                        ]
                    )
                    cell_content.setStyle(cell_style)
                    row.append(cell_content)
                    absent_days += 1
                else:
                    # Working day
                    status_para = Paragraph("1", status_style)
                    cell_content = Table(
                        [[day_num_para], [status_para]],
                        colWidths=[3.7 * cm],
                        rowHeights=[0.5 * cm, 1.2 * cm],
                    )
                    cell_style = TableStyle(
                        [
                            ("BACKGROUND", (0, 0), (0, 0), colors.HexColor("#A8C5E8")),
                            ("BACKGROUND", (0, 1), (0, 1), colors.HexColor("#FFFFFF")),
                            ("VALIGN", (0, 0), (0, 0), "MIDDLE"),
                            ("VALIGN", (0, 1), (0, 1), "MIDDLE"),
                            ("GRID", (0, 0), (-1, -1), 1, colors.HexColor("#2E5090")),
                        ]
                    )
                    cell_content.setStyle(cell_style)
                    row.append(cell_content)
                    working_days += 1
        data.append(row)

    table = Table(data, colWidths=[3.7 * cm] * 7, rowHeights=[0.8 * cm] + [1.7 * cm] * len(cal))

    table_style = [
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2E5090")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
        ("ALIGN", (0, 0), (-1, 0), "CENTER"),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 10),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 6),
        ("ALIGN", (0, 1), (-1, -1), "CENTER"),
        ("VALIGN", (0, 1), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 1, colors.HexColor("#2E5090")),
        ("TOPPADDING", (0, 1), (-1, -1), 0),
        ("LEFTPADDING", (0, 1), (-1, -1), 0),
        ("RIGHTPADDING", (0, 1), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 1), (-1, -1), 0),
    ]

    table.setStyle(TableStyle(table_style))
    elements.append(table)
    elements.append(Spacer(1, 0.4 * cm))

    # ====== SUMMARY TABLE ======
    summary_data = [["Working days", "Absence days"], [str(working_days), str(absent_days)]]
    summary_table = Table(summary_data, colWidths=[7 * cm, 7 * cm])
    summary_style = TableStyle(
        [
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2E5090")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, 0), 10),
            ("FONTNAME", (0, 1), (-1, 1), "Helvetica"),
            ("FONTSIZE", (0, 1), (-1, 1), 10),
            ("GRID", (0, 0), (-1, -1), 1, colors.HexColor("#2E5090")),
            ("TOPPADDING", (0, 0), (-1, -1), 4),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ]
    )
    summary_table.setStyle(summary_style)
    elements.append(summary_table)
    elements.append(Spacer(1, 0.6 * cm))

    # ====== SIGNATURE SECTION ======
    signature_path = assets_dir / "signature.png"
    if signature_path.exists():
        sig_reader = ImageReader(str(signature_path))
        sig_width, sig_height = sig_reader.getSize()
        max_sig_width = 4 * cm
        sig_aspect_ratio = sig_width / sig_height
        calculated_sig_height = max_sig_width / sig_aspect_ratio
        consultant_signature = Image(
            str(signature_path), width=max_sig_width, height=calculated_sig_height
        )
    else:
        consultant_signature = Spacer(1, 1.5 * cm)

    signature_table = Table(
        [
            ["CONSULTANT", "MANAGER"],
            [f"Name/Surname: {consultant_name}", f"Name/Surname: {manager_name}"],
            ["", ""],
            [consultant_signature, ""],
        ],
        colWidths=[13.5 * cm, 13.5 * cm],
        rowHeights=[0.7 * cm, 0.5 * cm, 0.2 * cm, 1.2 * cm],
    )

    signature_style = TableStyle(
        [
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, 0), 11),
            ("FONTNAME", (0, 1), (-1, 1), "Helvetica"),
            ("FONTSIZE", (0, 1), (-1, 1), 9),
            ("VALIGN", (0, 0), (0, 2), "TOP"),
            ("VALIGN", (1, 0), (1, 2), "TOP"),
            ("VALIGN", (0, 3), (0, 3), "TOP"),
            ("ALIGN", (0, 0), (-1, 1), "LEFT"),
        ]
    )
    signature_table.setStyle(signature_style)
    elements.append(signature_table)

    # Build the PDF
    doc.build(elements)
    return str(output_path)
