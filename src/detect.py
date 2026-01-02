"""Card brand detection utilities.

Functions:
- luhn_check(number) -> bool
- detect_brand(number, validate_luhn=False) -> str

"""
from typing import Dict
import re

# Common brand regex patterns (order matters for some overlaps)
BRAND_PATTERNS: Dict[str, str] = {
    "American Express": r"^3[47][0-9]{13}$",
    "Visa": r"^4[0-9]{12}(?:[0-9]{3})?$",
    "MasterCard": r"^(5[1-5][0-9]{14}|2(?:2[2-9][0-9]{12}|[3-6][0-9]{13}|7[01][0-9]{12}|720[0-9]{12}))$",
    "Discover": r"^6(?:011|5[0-9]{2})[0-9]{12}$",
    "JCB": r"^(?:2131|1800|35\d{3})\d{11}$",
    "Diners Club": r"^3(?:0[0-5]|[68][0-9])\d{11}$",
    "Maestro": r"^(?:5[06789]|6)\d{10,17}$",
}


def luhn_check(number: str) -> bool:
    """Return True if `number` passes the Luhn checksum."""
    n = re.sub(r"\D", "", number)
    if not n:
        return False
    total = 0
    reverse_digits = n[::-1]
    for i, digit in enumerate(reverse_digits):
        d = int(digit)
        if i % 2 == 1:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return total % 10 == 0


def detect_brand(number: str, validate_luhn: bool = False) -> str:
    """Detect card brand from `number`.

    Args:
        number: Card number as string (may include spaces or dashes).
        validate_luhn: If True, return 'Invalid' when Luhn fails.

    Returns:
        Brand name (e.g., 'Visa', 'MasterCard') or 'Unknown' or 'Invalid'.
    """
    if number is None:
        raise ValueError("`number` must be provided")

    n = re.sub(r"[\s-]", "", number)
    if not n.isdigit():
        raise ValueError("card number must contain digits only (spaces and dashes allowed)")

    if validate_luhn and not luhn_check(n):
        return "Invalid"

    for brand, pattern in BRAND_PATTERNS.items():
        if re.match(pattern, n):
            return brand

    return "Unknown"


if __name__ == "__main__":
    # Quick manual test
    samples = ["4111111111111111", "378282246310005", "6011111111111117"]
    for s in samples:
        print(s, "->", detect_brand(s))
