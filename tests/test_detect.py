import pytest
from src.detect import detect_brand, luhn_check


@pytest.mark.parametrize(
    "number,expected",
    [
        ("4111111111111111", "Visa"),
        ("378282246310005", "American Express"),
        ("5555555555554444", "MasterCard"),
        ("6011111111111117", "Discover"),
        ("3530111333300000", "JCB"),
        ("30569309025904", "Diners Club"),
        ("6759649826438453", "Maestro"),
    ],
)
def test_detect_known_brands(number, expected):
    assert detect_brand(number) == expected


def test_detect_unknown():
    assert detect_brand("0000000000000000") == "Unknown"


def test_luhn_check_valid_and_invalid():
    assert luhn_check("4111111111111111") is True
    assert luhn_check("4111111111111121") is False


def test_detect_with_luhn_flag():
    assert detect_brand("4111111111111111", validate_luhn=True) == "Visa"
    assert detect_brand("4111111111111121", validate_luhn=True) == "Invalid"


def test_non_digit_input_raises():
    with pytest.raises(ValueError):
        detect_brand("abcd-efgh-ijkl")
