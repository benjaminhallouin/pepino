# # SPDX-License-Identifier: MIT
# # Copyright (c) 2025 Benjamin Hallouin

"""Professional timesheet generator for creating beautiful PDF activity reports."""

from __future__ import annotations

__version__ = "0.1.0"
__author__ = "Benjamin Hallouin"
__email__ = "benjamin.hallouin@gmail.com"

__all__ = [
    "__author__",
    "__email__",
    "__version__",
    "calculate_easter",
    "generate_timesheet_pdf",
    "get_public_holidays",
]

from pepino.timesheet import calculate_easter, generate_timesheet_pdf, get_public_holidays
