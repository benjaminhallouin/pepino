# # SPDX-License-Identifier: MIT
# # Copyright (c) 2025 Benjamin Hallouin

"""Tests for the timesheet module."""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

import pytest

from pepino.timesheet import (
    FIXED_HOLIDAYS,
    calculate_easter,
    generate_timesheet_pdf,
    get_public_holidays,
    parse_date,
)


class TestCalculateEaster:
    """Tests for calculate_easter function."""

    def test_easter_2024(self) -> None:
        """Test Easter calculation for 2024."""
        result = calculate_easter(2024)
        assert result == datetime(2024, 3, 31, tzinfo=UTC)

    def test_easter_2025(self) -> None:
        """Test Easter calculation for 2025."""
        result = calculate_easter(2025)
        assert result == datetime(2025, 4, 20, tzinfo=UTC)

    def test_easter_2026(self) -> None:
        """Test Easter calculation for 2026."""
        result = calculate_easter(2026)
        assert result == datetime(2026, 4, 5, tzinfo=UTC)

    def test_easter_2023(self) -> None:
        """Test Easter calculation for 2023."""
        result = calculate_easter(2023)
        assert result == datetime(2023, 4, 9, tzinfo=UTC)


class TestGetPublicHolidays:
    """Tests for get_public_holidays function."""

    def test_contains_fixed_holidays(self) -> None:
        """Test that all fixed holidays are included."""
        holidays = get_public_holidays(2024)

        # Check all fixed holidays
        for month, day in FIXED_HOLIDAYS:
            holiday_date = datetime(2024, month, day, tzinfo=UTC).date()
            assert holiday_date in holidays

    def test_contains_easter_monday_2024(self) -> None:
        """Test that Easter Monday 2024 is included."""
        holidays = get_public_holidays(2024)
        easter_monday = datetime(2024, 4, 1, tzinfo=UTC).date()  # Day after Easter 2024
        assert easter_monday in holidays

    def test_contains_ascension_2024(self) -> None:
        """Test that Ascension Day 2024 is included."""
        holidays = get_public_holidays(2024)
        ascension = datetime(2024, 5, 9, tzinfo=UTC).date()  # 39 days after Easter 2024
        assert ascension in holidays

    def test_contains_whit_monday_2024(self) -> None:
        """Test that Whit Monday 2024 is included."""
        holidays = get_public_holidays(2024)
        whit_monday = datetime(2024, 5, 20, tzinfo=UTC).date()  # 50 days after Easter 2024
        assert whit_monday in holidays

    def test_holidays_count(self) -> None:
        """Test that the correct number of holidays are returned."""
        holidays = get_public_holidays(2024)
        # 8 fixed + 3 moveable = 11 holidays
        assert len(holidays) == 11


class TestParseDate:
    """Tests for parse_date function."""

    def test_parse_valid_date(self) -> None:
        """Test parsing a valid ISO date."""
        result = parse_date("2024-12-25")
        assert result == datetime(2024, 12, 25, tzinfo=UTC).date()

    def test_parse_another_date(self) -> None:
        """Test parsing another valid date."""
        result = parse_date("2024-01-01")
        assert result == datetime(2024, 1, 1, tzinfo=UTC).date()

    def test_parse_invalid_format(self) -> None:
        """Test that invalid format raises ValueError."""
        with pytest.raises(ValueError):
            parse_date("25-12-2024")

    def test_parse_invalid_date(self) -> None:
        """Test that invalid date raises ValueError."""
        with pytest.raises(ValueError):
            parse_date("2024-13-01")


class TestGenerateTimesheetPdf:
    """Tests for generate_timesheet_pdf function."""

    def test_generate_basic_timesheet(self, tmp_path: Path) -> None:
        """Test generating a basic timesheet without absences."""
        output_file = tmp_path / "test_timesheet.pdf"

        result = generate_timesheet_pdf(
            month=12,
            year=2024,
            output_file=str(output_file),
        )

        assert result == str(output_file)
        assert output_file.exists()
        assert output_file.stat().st_size > 0

    def test_generate_with_absences(self, tmp_path: Path) -> None:
        """Test generating a timesheet with absence days."""
        output_file = tmp_path / "test_timesheet_absences.pdf"

        result = generate_timesheet_pdf(
            month=12,
            year=2024,
            absence_days=["2024-12-24", "2024-12-31"],
            output_file=str(output_file),
        )

        assert result == str(output_file)
        assert output_file.exists()

    def test_generate_with_custom_names(self, tmp_path: Path) -> None:
        """Test generating a timesheet with custom consultant and manager names."""
        output_file = tmp_path / "test_timesheet_custom.pdf"

        result = generate_timesheet_pdf(
            month=11,
            year=2024,
            consultant_name="John Doe",
            manager_name="Jane Smith",
            output_file=str(output_file),
        )

        assert result == str(output_file)
        assert output_file.exists()

    def test_auto_generated_filename(self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        """Test that filename is auto-generated when not provided."""
        monkeypatch.chdir(tmp_path)

        result = generate_timesheet_pdf(
            month=12,
            year=2024,
        )

        assert "December" in result
        assert "2024" in result
        assert result.endswith(".pdf")
        assert Path(result).exists()

    def test_invalid_month(self, tmp_path: Path) -> None:
        """Test that invalid month raises ValueError."""
        output_file = tmp_path / "test_invalid.pdf"

        with pytest.raises(ValueError, match="Month must be between 1 and 12"):
            generate_timesheet_pdf(
                month=13,
                year=2024,
                output_file=str(output_file),
            )

    def test_invalid_month_zero(self, tmp_path: Path) -> None:
        """Test that month 0 raises ValueError."""
        output_file = tmp_path / "test_invalid.pdf"

        with pytest.raises(ValueError, match="Month must be between 1 and 12"):
            generate_timesheet_pdf(
                month=0,
                year=2024,
                output_file=str(output_file),
            )

    def test_with_date_objects_as_absences(self, tmp_path: Path) -> None:
        """Test using date objects instead of strings for absences."""
        output_file = tmp_path / "test_date_objects.pdf"
        absence_dates = [
            datetime(2024, 12, 24, tzinfo=UTC).date(),
            datetime(2024, 12, 31, tzinfo=UTC).date(),
        ]

        result = generate_timesheet_pdf(
            month=12,
            year=2024,
            absence_days=absence_dates,
            output_file=str(output_file),
        )

        assert result == str(output_file)
        assert output_file.exists()

    def test_different_months(self, tmp_path: Path) -> None:
        """Test generating timesheets for different months."""
        for month in range(1, 13):
            output_file = tmp_path / f"test_month_{month}.pdf"
            result = generate_timesheet_pdf(
                month=month,
                year=2024,
                output_file=str(output_file),
            )
            assert output_file.exists()
            assert result == str(output_file)

    def test_with_assets_directory(self, tmp_path: Path) -> None:
        """Test specifying a custom assets directory."""
        assets_dir = tmp_path / "custom_assets"
        assets_dir.mkdir()
        output_file = tmp_path / "test_assets.pdf"

        result = generate_timesheet_pdf(
            month=12,
            year=2024,
            output_file=str(output_file),
            assets_dir=assets_dir,
        )

        assert result == str(output_file)
        assert output_file.exists()


class TestFixedHolidays:
    """Tests for FIXED_HOLIDAYS constant."""

    def test_fixed_holidays_count(self) -> None:
        """Test that there are 8 fixed holidays."""
        assert len(FIXED_HOLIDAYS) == 8

    def test_fixed_holidays_structure(self) -> None:
        """Test that fixed holidays have correct structure."""
        for key, value in FIXED_HOLIDAYS.items():
            assert isinstance(key, tuple)
            assert len(key) == 2
            assert isinstance(key[0], int)
            assert isinstance(key[1], int)
            assert isinstance(value, str)
            assert 1 <= key[0] <= 12  # Valid month
            assert 1 <= key[1] <= 31  # Valid day
