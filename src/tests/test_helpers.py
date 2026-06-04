"""
Intentionally sparse test file.
Used to demo /test slash command — Claude will fill in the gaps.
"""

import pytest
from src.utils.helpers import calculate_gst, paginate, validate_email


# Only a few happy-path tests — missing edge cases intentionally

def test_calculate_gst_basic():
    result = calculate_gst(100.0)
    assert result["gst_amount"] == 18.0
    assert result["total_with_gst"] == 118.0


def test_paginate_first_page():
    items = list(range(20))
    result = paginate(items, page=1, page_size=5)
    assert result["items"] == [0, 1, 2, 3, 4]
    assert result["total"] == 20


def test_validate_email_basic():
    assert validate_email("pallav@joinloop.co.in") is True
    assert validate_email("notanemail") is False


# TODO: missing tests for:
# - calculate_gst with 0% rate
# - calculate_gst with rate > 100
# - paginate with page=0
# - paginate with empty list
# - paginate beyond last page
# - validate_email edge cases ("@", "a@", "@b")
# - parse_product_code with malformed input
# - format_currency with negative amounts
# - slugify with unicode
