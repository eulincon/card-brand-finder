"""Simple CLI for card brand detection."""
import argparse
from .detect import detect_brand


def main() -> None:
    parser = argparse.ArgumentParser(description="Detect card brand from number")
    parser.add_argument("number", help="Card number (can include spaces or dashes)")
    parser.add_argument("--luhn", action="store_true", help="Validate Luhn checksum")
    args = parser.parse_args()

    try:
        result = detect_brand(args.number, validate_luhn=args.luhn)
        print(result)
    except ValueError as exc:
        print(f"Error: {exc}")


if __name__ == "__main__":
    main()
