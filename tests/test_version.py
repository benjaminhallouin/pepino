# # SPDX-License-Identifier: MIT
# # Copyright (c) 2025 Benjamin Hallouin

"""Tests for pepino."""

from __future__ import annotations

import pepino


def test_version() -> None:
    """Test version is defined."""
    assert pepino.__version__
    assert isinstance(pepino.__version__, str)
    assert len(pepino.__version__.split(".")) >= 3


def test_author() -> None:
    """Test author is defined."""
    assert pepino.__author__
    assert isinstance(pepino.__author__, str)


def test_email() -> None:
    """Test email is defined."""
    assert pepino.__email__
    assert isinstance(pepino.__email__, str)
    assert "@" in pepino.__email__
