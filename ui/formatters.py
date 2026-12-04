"""
Formatting helpers for the Transaction Audit Analytics dashboard.

- Indian currency with rupee prefix and lakh/crore-style grouping (e.g. "₹4,82,310")
- Percentages with one decimal place (e.g. "25.0%")
- Dates as DD MMM YYYY (e.g. "05 Jan 2024")
"""

from __future__ import annotations

from datetime import datetime

MONTHS = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
]


def _indian_group(int_part: int) -> str:
    """Group an integer with Indian numbering system (lakh/crore style)."""
    s = str(int(int_part))
    if len(s) <= 3:
        return s
    groups = [s[-3:]]
    s = s[:-3]
    while len(s) > 2:
        groups.append(s[-2:])
        s = s[:-2]
    groups.append(s)
    return ",".join(reversed(groups))


def format_inr(amount: float, decimals: int = 0) -> str:
    """Format a number as Indian currency, e.g. 482310 -> "₹4,82,310"."""
    value = float(amount)
    sign = "-" if value < 0 else ""
    n = abs(value)
    dec_str = ""
    if decimals > 0:
        n = round(n, decimals)
        int_part = int(n)
        dec_part = int(round((n - int_part) * (10 ** decimals)))
        dec_str = str(dec_part).zfill(decimals) if dec_part else ""
    else:
        int_part = int(n)
    formatted = _indian_group(int_part)
    if dec_str:
        formatted = f"{formatted}.{dec_str}"
    return f"{sign}₹{formatted}"


def format_percent(value: float, decimals: int = 1) -> str:
    """Format a percentage with a fixed number of decimals, e.g. 25.0 -> "25.0%"."""
    return f"{float(value):.{decimals}f}%"


def format_date(value) -> str:
    """Format a date string as DD MMM YYYY, e.g. "2024-01-05" -> "05 Jan 2024"."""
    s = str(value)
    try:
        dt = datetime.strptime(s.strip(), "%Y-%m-%d").date()
    except (ValueError, TypeError):
        return s
    return f"{dt.day:02d} {MONTHS[dt.month - 1]} {dt.year}"


def format_z_score(value) -> str:
    """Format a Z-score to two decimal places."""
    try:
        return f"{float(value):.2f}"
    except (ValueError, TypeError):
        return "0.00"
