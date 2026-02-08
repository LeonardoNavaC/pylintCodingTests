#!/usr/bin/env python3
# pylint: disable=invalid-name
"""
Convert numbers from a file to binary and hexadecimal.
Uses basic algorithms only (no bin/hex/library). Invalid data is
reported; execution continues. Output: console and ConvertionResults.txt
"""

import sys
import time

HEX_DIGITS = "0123456789ABCDEF"


def read_numbers_from_file(filepath):
    """
    Read numbers from file. Invalid lines reported to console;
    execution continues. Returns list of valid numbers and list of errors.
    """
    numbers = []
    errors = []

    try:
        with open(filepath, 'r', encoding='utf-8') as data_file:
            for line_num, line in enumerate(data_file, start=1):
                line = line.strip()
                if not line:
                    continue
                try:
                    value = float(line)
                    numbers.append(value)
                except ValueError:
                    msg = f"Invalid data at line {line_num}: '{line}'"
                    errors.append(msg)
                    print(msg, file=sys.stderr)
    except FileNotFoundError:
        print(f"Error: File not found: {filepath}", file=sys.stderr)
        return [], []
    except PermissionError:
        print(f"Error: Permission denied: {filepath}", file=sys.stderr)
        return [], []
    except OSError as err:
        print(f"Error reading file: {err}", file=sys.stderr)
        return [], []

    return numbers, errors


def to_binary(value):
    """
    Convert integer to binary string using basic algorithm:
    repeated division by 2, collect remainders (reverse order).
    """
    num = int(value)
    if num == 0:
        return "0"
    negative = num < 0
    num = -num if negative else num
    digits = []
    while num > 0:
        remainder = num % 2
        num = num // 2
        digits.append("1" if remainder == 1 else "0")
    result = ""
    idx = len(digits) - 1
    while idx >= 0:
        result = result + digits[idx]
        idx = idx - 1
    if negative:
        result = "-" + result
    return result


def to_hexadecimal(value):
    """
    Convert integer to hexadecimal string using basic algorithm:
    repeated division by 16, remainders map to 0-9, A-F.
    """
    num = int(value)
    if num == 0:
        return "0"
    negative = num < 0
    num = -num if negative else num
    digits = []
    while num > 0:
        remainder = num % 16
        num = num // 16
        digits.append(HEX_DIGITS[remainder])
    result = ""
    idx = len(digits) - 1
    while idx >= 0:
        result = result + digits[idx]
        idx = idx - 1
    if negative:
        result = "-" + result
    return result


def format_results(numbers, elapsed_sec):
    """Build result lines: each number with its binary and hex."""
    lines = []
    lines.append("Number Conversion Results (Binary and Hexadecimal)")
    lines.append("=" * 55)
    lines.append("")

    if not numbers:
        lines.append("No valid numbers to convert.")
        lines.append(f"Time elapsed: {elapsed_sec:.6f} seconds")
        return lines

    for num in numbers:
        integer_part = int(num)
        binary_str = to_binary(integer_part)
        hex_str = to_hexadecimal(integer_part)
        lines.append(f"Number: {num} -> Binary: {binary_str}, Hex: {hex_str}")

    lines.append("")
    lines.append(f"Time elapsed: {elapsed_sec:.6f} seconds")

    return lines


def main():
    """Entry point: parse args, read file, convert numbers, output results."""
    if len(sys.argv) < 2:
        print("Usage: python convertNumbers.py fileWithData.txt",
              file=sys.stderr)
        sys.exit(1)

    filepath = sys.argv[1]
    start_time = time.perf_counter()

    numbers, _errors = read_numbers_from_file(filepath)

    elapsed = time.perf_counter() - start_time
    lines = format_results(numbers, elapsed)

    for line in lines:
        print(line)

    try:
        with open("ConvertionResults.txt", 'w', encoding='utf-8') as out:
            for line in lines:
                out.write(line + "\n")
    except OSError as err:
        print(f"Error writing ConvertionResults.txt: {err}",
              file=sys.stderr)

    if not numbers and not _errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
