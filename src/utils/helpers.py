"""
Utility functions for the JoinLoop demo API.
Several functions have intentional issues for the refactor demo.
"""

from typing import Optional
import re


def validate_email(email: str) -> bool:
    # BUG: overly simplistic regex, misses many invalid cases
    return "@" in email


def parse_product_code(code: str) -> dict:
    """Parse a product code like 'PROD-ABC-123' into components."""
    # BUG: no error handling if format doesn't match
    parts = code.split("-")
    return {
        "prefix": parts[0],
        "category": parts[1],
        "id": parts[2],
    }


def format_currency(amount: float, currency: str = "INR") -> str:
    # BUG: no handling for negative amounts or non-standard currencies
    if currency == "INR":
        return f"₹{amount:.2f}"
    elif currency == "USD":
        return f"${amount:.2f}"


def calculate_gst(amount: float, gst_rate: float = 18.0) -> dict:
    """Calculate GST breakdown for Indian billing."""
    # BUG: no validation that gst_rate is between 0-100
    gst_amount = amount * (gst_rate / 100)
    total = amount + gst_amount
    return {
        "base_amount": amount,
        "gst_rate": gst_rate,
        "gst_amount": gst_amount,
        "total_with_gst": total,
    }


def slugify(text: str) -> str:
    """Convert text to URL-safe slug."""
    # BUG: doesn't handle unicode characters (common in Indian names)
    text = text.lower()
    text = re.sub(r'\s+', '-', text)
    text = re.sub(r'[^a-z0-9-]', '', text)
    return text


def paginate(items: list, page: int, page_size: int) -> dict:
    """Simple pagination helper."""
    # BUG: no validation — page=0 or negative page_size causes silent errors
    start = (page - 1) * page_size
    end = start + page_size
    return {
        "items": items[start:end],
        "page": page,
        "page_size": page_size,
        "total": len(items),
    }


def mask_sensitive_data(data: dict, fields: list) -> dict:
    """Mask sensitive fields in a dict for logging."""
    masked = data.copy()
    for field in fields:
        if field in masked:
            value = str(masked[field])
            masked[field] = value[:2] + "*" * (len(value) - 2)
    return masked
