# Timesheet Generator

The `timesheet` module provides functionality to generate professional PDF timesheets with automatic holiday detection and customizable styling.

## Overview

The timesheet generator creates landscape-oriented PDFs suitable for monthly activity reports (CRA). It includes:

- Monthly calendar view with day-by-day tracking
- Automatic French public holidays detection
- Working days vs. absence days distinction
- Professional corporate styling
- Support for company logos and digital signatures

## Usage

### Basic Usage

```python
from pepino import generate_timesheet_pdf

# Generate a timesheet for December 2024
generate_timesheet_pdf(
    month=12,
    year=2024,
)
```

This will create a file named `LittleBIG December 2024 Timesheet.pdf` in the current directory.

### With Absence Days

```python
from pepino import generate_timesheet_pdf

# Mark specific days as absences
generate_timesheet_pdf(
    month=12,
    year=2024,
    absence_days=["2024-12-24", "2024-12-31"],
)
```

### Custom Parameters

```python
from pepino import generate_timesheet_pdf
from pathlib import Path

generate_timesheet_pdf(
    month=12,
    year=2024,
    absence_days=["2024-12-24", "2024-12-31"],
    consultant_name="John Doe",
    manager_name="Jane Smith",
    output_file="December_2024.pdf",
    assets_dir=Path("./my-assets"),
)
```

## Assets Directory

The generator looks for logo and signature images in an assets directory:

```
assets/
├── littlebigconnection.png  # Company logo 1
├── allianztrade.png          # Company logo 2
└── signature.png             # Consultant's digital signature
```

All assets are optional. If not found, the PDF will be generated without them.

## Public Holidays

The module automatically detects French public holidays:

### Fixed Holidays

- New Year's Day (January 1)
- Labour Day (May 1)
- Victory 1945 (May 8)
- National Day (July 14)
- Assumption (August 15)
- All Saints' Day (November 1)
- Armistice 1918 (November 11)
- Christmas Day (December 25)

### Moveable Holidays (Based on Easter)

- Easter Monday
- Ascension Day (39 days after Easter)
- Whit Monday (50 days after Easter)

### Working with Holidays

```python
from pepino import get_public_holidays

# Get all holidays for a year
holidays_2024 = get_public_holidays(2024)

# Check if a date is a holiday
from datetime import date
christmas = date(2024, 12, 25)
is_holiday = christmas in holidays_2024
```

## API Reference

### generate_timesheet_pdf

::: pepino.timesheet.generate_timesheet_pdf

### calculate_easter

::: pepino.timesheet.calculate_easter

### get_public_holidays

::: pepino.timesheet.get_public_holidays

### parse_date

::: pepino.timesheet.parse_date

## Examples

### Generate Multiple Months

```python
from pepino import generate_timesheet_pdf

# Generate timesheets for the entire year
for month in range(1, 13):
    generate_timesheet_pdf(
        month=month,
        year=2024,
        consultant_name="John Doe",
        manager_name="Jane Smith",
    )
```

### Use Date Objects for Absences

```python
from datetime import date
from pepino import generate_timesheet_pdf

absence_dates = [
    date(2024, 12, 24),
    date(2024, 12, 31),
]

generate_timesheet_pdf(
    month=12,
    year=2024,
    absence_days=absence_dates,
)
```

### Custom Output Directory

```python
from pathlib import Path
from pepino import generate_timesheet_pdf

output_dir = Path("./timesheets")
output_dir.mkdir(exist_ok=True)

generate_timesheet_pdf(
    month=12,
    year=2024,
    output_file=str(output_dir / "December_2024.pdf"),
)
```

## PDF Layout

The generated PDF includes:

1. **Header Section**
   - Company logos (left and right)
   - Month and year (center)

2. **Calendar Grid**
   - 7 columns (Monday to Sunday)
   - Each cell shows:
     - Day number (on blue background)
     - Status indicator (0 = absent, 1 = working, blank = weekend/holiday)

3. **Summary Table**
   - Total working days
   - Total absence days

4. **Signature Section**
   - Consultant name and signature
   - Manager name

## Color Coding

- **Blue header** (`#2E5090`): Day numbers and table headers
- **White background** (`#FFFFFF`): Working days
- **Light gray** (`#E6E6E6`): Absence days
- **Medium gray** (`#BFBFBF`): Weekends and public holidays
