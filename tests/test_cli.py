# # SPDX-License-Identifier: MIT
# # Copyright (c) 2025 Benjamin Hallouin

"""Tests for the CLI module."""

from __future__ import annotations

from typing import TYPE_CHECKING

from pepino.cli import main

if TYPE_CHECKING:
    from pathlib import Path


class TestMain:
    """Tests for the main CLI function."""

    def test_no_command(self, capsys: object) -> None:
        """Test CLI with no command shows help."""
        result = main([])
        assert result == 0
        captured = capsys.readouterr()  # type: ignore[attr-defined]
        assert "pepino" in captured.out.lower()

    def test_timesheet_command(self, tmp_path: Path, monkeypatch: object) -> None:
        """Test timesheet command execution."""
        monkeypatch.chdir(tmp_path)  # type: ignore[attr-defined]
        output_file = tmp_path / "test.pdf"

        result = main(
            [
                "timesheet",
                "-m",
                "12",
                "-y",
                "2024",
                "-o",
                str(output_file),
            ]
        )

        assert result == 0
        assert output_file.exists()

    def test_timesheet_with_absences(self, tmp_path: Path, monkeypatch: object) -> None:
        """Test timesheet command with absence days."""
        monkeypatch.chdir(tmp_path)  # type: ignore[attr-defined]
        output_file = tmp_path / "test.pdf"

        result = main(
            [
                "timesheet",
                "-m",
                "12",
                "-y",
                "2024",
                "-abs",
                "2024-12-24",
                "2024-12-31",
                "-o",
                str(output_file),
            ]
        )

        assert result == 0
        assert output_file.exists()

    def test_timesheet_custom_names(self, tmp_path: Path, monkeypatch: object) -> None:
        """Test timesheet command with custom names."""
        monkeypatch.chdir(tmp_path)  # type: ignore[attr-defined]
        output_file = tmp_path / "test.pdf"

        result = main(
            [
                "timesheet",
                "-m",
                "12",
                "-y",
                "2024",
                "--consultant",
                "John Doe",
                "--manager",
                "Jane Smith",
                "-o",
                str(output_file),
            ]
        )

        assert result == 0
        assert output_file.exists()

    def test_timesheet_invalid_month(self, capsys: object) -> None:
        """Test timesheet command with invalid month."""
        result = main(
            [
                "timesheet",
                "-m",
                "13",
                "-y",
                "2024",
            ]
        )

        assert result == 1
        captured = capsys.readouterr()  # type: ignore[attr-defined]
        assert "Error" in captured.err
