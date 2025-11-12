"""
Timesheet Generator - Automatic generation of Activity Reports (CRA) in PDF format
"""

import calendar
import os
from datetime import datetime, timedelta
from typing import List, Optional, Set, Union

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import Image, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

FIXED_HOLIDAYS = {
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
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    month = (h + l - 7 * m + 114) // 31
    day = ((h + l - 7 * m + 114) % 31) + 1
    return datetime(year, month, day)


def get_public_holidays(year: int) -> Set[datetime.date]:
    holidays = set()
    for (month, day), _ in FIXED_HOLIDAYS.items():
        holidays.add(datetime(year, month, day).date())

    easter = calculate_easter(year)
    holidays.add((easter + timedelta(days=1)).date())  # Easter Monday
    holidays.add((easter + timedelta(days=39)).date())  # Ascension Day
    holidays.add((easter + timedelta(days=50)).date())  # Whit Monday
    return holidays


def parse_date(date_str: str) -> datetime.date:
    return datetime.strptime(date_str, "%Y-%m-%d").date()


def generate_timesheet_pdf(
        month: int,
        year: int,
        absence_days: Optional[List[Union[str, datetime.date]]] = None,
        consultant_name: str = "Benjamin Hallouin",
        manager_name: str = "Jean-Baptiste Blond",
        output_file: Optional[str] = None,
) -> str:
    if absence_days is None:
        absence_days = []

    absence_set = set()
    for absence in absence_days:
        absence_set.add(parse_date(absence) if isinstance(absence, str) else absence)

    if output_file is None:
        month_name = calendar.month_name[month]
        output_file = f"LittleBIG {month_name} {year} Timesheet.pdf"

    doc = SimpleDocTemplate(
        output_file,
        pagesize=landscape(A4),
        rightMargin=0.6 * cm,
        leftMargin=0.6 * cm,
        topMargin=0.6 * cm,
        bottomMargin=0.6 * cm,
    )

    elements = []
    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Heading1"],
        fontSize=22,
        textColor=colors.HexColor("#2E5090"),
        spaceAfter=16,
        alignment=TA_CENTER,
        fontName="Helvetica-Bold",
    )

    # ====== HEADER WITH LOGOS ======
    header_cells = []

    # Left: empty cell
    header_cells.append("")

    # Center: month and year
    month_name_en = [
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
    ][month - 1]
    header_title = Paragraph(f"{month_name_en} {year}", title_style)
    header_cells.append(header_title)

    # Right: two logos stacked horizontally with same height
    logos = []
    logo_height = 1 * cm  # Hauteur fixe pour tous les logos
    logo_widths = []

    for path in ["assets/littlebigconnection.png", "assets/allianztrade.png"]:
        if os.path.exists(path):
            # Charger l'image pour obtenir ses dimensions originales
            from reportlab.lib.utils import ImageReader

            img_reader = ImageReader(path)
            img_width, img_height = img_reader.getSize()

            # Calculer la largeur pour garder les proportions avec la hauteur fixe
            aspect_ratio = img_width / img_height
            calculated_width = logo_height * aspect_ratio

            logos.append(Image(path, width=calculated_width, height=logo_height, hAlign="RIGHT"))
            logo_widths.append(calculated_width)
        else:
            # Spacer de remplacement si le logo n'existe pas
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
    data = [headers]

    working_days = 0
    absent_days = 0

    # Style pour les numéros de jours dans la case bleue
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

    # Style pour le 0 ou 1
    status_style = ParagraphStyle(
        "Status",
        parent=styles["Normal"],
        fontSize=10,
        fontName="Helvetica",
        textColor=colors.black,
        alignment=TA_CENTER,
    )

    for week in cal:
        row = []
        for i, day in enumerate(week):
            if day == 0:
                row.append("")
            else:
                current_date = datetime(year, month, day).date()
                weekday = i

                # Créer une mini-table pour chaque cellule avec le numéro en haut sur fond bleu
                day_num_para = Paragraph(f"<b>{day}</b>", day_number_style)

                if weekday >= 5 or current_date in holidays:
                    # Weekend or holiday - juste le numéro sur fond bleu, reste gris
                    cell_content = Table([[day_num_para], [""]], colWidths=[3.7 * cm], rowHeights=[0.5 * cm, 1.2 * cm])
                    cell_style = TableStyle(
                        [
                            ("BACKGROUND", (0, 0), (0, 0), colors.HexColor("#A8C5E8")),  # Fond bleu pour le numéro
                            ("BACKGROUND", (0, 1), (0, 1), colors.HexColor("#BFBFBF")),  # Fond gris moyen pour le reste
                            ("VALIGN", (0, 0), (0, 0), "MIDDLE"),
                            ("VALIGN", (0, 1), (0, 1), "MIDDLE"),
                            ("GRID", (0, 0), (-1, -1), 1, colors.HexColor("#2E5090")),
                        ]
                    )
                    cell_content.setStyle(cell_style)
                    row.append(cell_content)
                elif current_date in absence_set:
                    # Absence day - numéro sur fond bleu, 0 sur fond gris clair
                    status_para = Paragraph("0", status_style)
                    cell_content = Table(
                        [[day_num_para], [status_para]], colWidths=[3.7 * cm], rowHeights=[0.5 * cm, 1.2 * cm]
                    )
                    cell_style = TableStyle(
                        [
                            ("BACKGROUND", (0, 0), (0, 0), colors.HexColor("#A8C5E8")),  # Fond bleu pour le numéro
                            ("BACKGROUND", (0, 1), (0, 1), colors.HexColor("#E6E6E6")),  # Fond gris clair pour le reste
                            ("VALIGN", (0, 0), (0, 0), "MIDDLE"),
                            ("VALIGN", (0, 1), (0, 1), "MIDDLE"),
                            ("GRID", (0, 0), (-1, -1), 1, colors.HexColor("#2E5090")),
                        ]
                    )
                    cell_content.setStyle(cell_style)
                    row.append(cell_content)
                    absent_days += 1
                else:
                    # Working day - numéro sur fond bleu, 1 sur fond blanc
                    status_para = Paragraph("1", status_style)
                    cell_content = Table(
                        [[day_num_para], [status_para]], colWidths=[3.7 * cm], rowHeights=[0.5 * cm, 1.2 * cm]
                    )
                    cell_style = TableStyle(
                        [
                            ("BACKGROUND", (0, 0), (0, 0), colors.HexColor("#A8C5E8")),  # Fond bleu pour le numéro
                            ("BACKGROUND", (0, 1), (0, 1), colors.HexColor("#FFFFFF")),  # Fond blanc pour le reste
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
        ("TOPPADDING", (0, 1), (-1, -1), 0),  # Pas de padding en haut
        ("LEFTPADDING", (0, 1), (-1, -1), 0),
        ("RIGHTPADDING", (0, 1), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 1), (-1, -1), 0),
    ]

    # Couleur de fond - déjà gérée par les mini-tables dans chaque cellule
    for row_idx, week in enumerate(cal, start=1):
        for col_idx, day in enumerate(week):
            if day != 0:
                # Le fond est déjà géré par les TableStyle des mini-tables
                pass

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
    # Insert consultant signature image if exists
    if os.path.exists("assets/signature.png"):
        # Charger l'image pour obtenir ses dimensions originales
        from reportlab.lib.utils import ImageReader

        sig_reader = ImageReader("assets/signature.png")
        sig_width, sig_height = sig_reader.getSize()

        # Définir une largeur maximale et calculer la hauteur proportionnelle
        max_sig_width = 4 * cm
        sig_aspect_ratio = sig_width / sig_height
        calculated_sig_height = max_sig_width / sig_aspect_ratio

        consultant_signature = Image("assets/signature.png", width=max_sig_width, height=calculated_sig_height)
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
            ("VALIGN", (0, 0), (0, 2), "TOP"),  # Aligner en haut pour les 3 premières lignes
            ("VALIGN", (1, 0), (1, 2), "TOP"),  # Aligner en haut pour les 3 premières lignes
            ("VALIGN", (0, 3), (0, 3), "TOP"),  # Aligner la signature en haut de sa cellule
            ("ALIGN", (0, 0), (-1, 1), "LEFT"),
        ]
    )
    signature_table.setStyle(signature_style)
    elements.append(signature_table)

    doc.build(elements)
    return output_file


def main():
    import argparse
    import sys

    parser = argparse.ArgumentParser(description="Generate a timesheet PDF")
    parser.add_argument("-m", "--month", type=int, required=True)
    parser.add_argument("-y", "--year", type=int, required=True)
    parser.add_argument("-abs", "--absences", nargs="*", default=[])
    parser.add_argument("--consultant", type=str, default="Benjamin Hallouin")
    parser.add_argument("--manager", type=str, default="Jean-Baptiste Blond")
    parser.add_argument("-o", "--output", type=str)
    args = parser.parse_args()

    try:
        file = generate_timesheet_pdf(
            month=args.month,
            year=args.year,
            absence_days=args.absences,
            consultant_name=args.consultant,
            manager_name=args.manager,
            output_file=args.output,
        )
        print(f"✓ Timesheet generated: {file}")
        return 0
    except Exception as e:
        print(f"✗ Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    import sys

    sys.exit(main())
