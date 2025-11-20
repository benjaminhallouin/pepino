# # SPDX-License-Identifier: MIT
# # Copyright (c) 2025 Benjamin Hallouin

"""Tests for pepino exceptions."""

from __future__ import annotations

import pytest

from pepino.exceptions import (
    ConfigurationError,
    PepinoError,
    ValidationError,
)


def test_base_exception() -> None:
    """Test base exception."""
    msg = "test error"
    with pytest.raises(PepinoError):
        raise PepinoError(msg)


def test_configuration_error() -> None:
    """Test configuration error."""
    msg = "config error"
    with pytest.raises(ConfigurationError):
        raise ConfigurationError(msg)


def test_validation_error() -> None:
    """Test validation error."""
    msg = "validation error"
    with pytest.raises(ValidationError):
        raise ValidationError(msg)


def test_exception_inheritance() -> None:
    """Test exception inheritance."""
    assert issubclass(ConfigurationError, PepinoError)
    assert issubclass(ValidationError, PepinoError)
