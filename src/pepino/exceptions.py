# # SPDX-License-Identifier: MIT
# # Copyright (c) 2025 Benjamin Hallouin

"""Exceptions for pepino."""

from __future__ import annotations


class PepinoError(Exception):
    """Base exception for pepino."""


class ConfigurationError(PepinoError):
    """Raised when there is a configuration error."""


class ValidationError(PepinoError):
    """Raised when validation fails."""
