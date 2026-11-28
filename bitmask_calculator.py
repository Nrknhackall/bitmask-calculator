"""Inspect and combine bounded-width integer bitmasks."""
from __future__ import annotations

import argparse
import json
import sys


def inspect_mask(value: int, width: int) -> dict[str, object]:
    if not 1 <= width <= 128:
        raise ValueError("width must be between 1 and 128 bits")
    if value < 0:
        raise ValueError("mask value must be non-negative")
    limit = (1 << width) - 1
    if value > limit:
        raise ValueError(f"value does not fit in {width} bits")
    return {
        "width": width,
        "decimal": value,
        "hex": f"0x{value:0{(width + 3) // 4}X}",
        "binary": f"{value:0{width}b}",
        "set_bits": [position for position in range(width) if value & (1 << position)],
        "popcount": value.bit_count(),
    }


def combine_or(values: list[int], width: int) -> dict[str, object]:
    combined = 0
    for value in values:
        inspect_mask(value, width)
        combined |= value
    return {"inputs": values, "result": inspect_mask(combined, width)}


def _parse_int(value: str) -> int:
    try:
        return int(value, 0)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("use decimal, 0x hexadecimal, or 0b binary integer") from exc


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Inspect or OR-combine fixed-width integer bitmasks")
    subparsers = parser.add_subparsers(dest="command", required=True)
    inspect_parser = subparsers.add_parser("inspect")
    inspect_parser.add_argument("value", type=_parse_int)
    inspect_parser.add_argument("--width", type=int, required=True)
    or_parser = subparsers.add_parser("or")
    or_parser.add_argument("values", nargs="+", type=_parse_int)
    or_parser.add_argument("--width", type=int, required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "inspect":
            result = inspect_mask(args.value, args.width)
        else:
            result = combine_or(args.values, args.width)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
