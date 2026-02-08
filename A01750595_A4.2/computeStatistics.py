#!/usr/bin/env python3
# pylint: disable=invalid-name
"""
Compute descriptive statistics from a file of numbers.
Reads numbers from a file, computes mean, median, mode,
variance and standard deviation using basic algorithms.
Output: console and StatisticsResults.txt
"""

import sys
import time


def read_numbers_from_file(filepath):
    """
    Read numbers from file. Invalid lines are reported to console;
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


def compute_mean(numbers):
    """Mean = sum of values / count. Basic algorithm."""
    if not numbers:
        return None
    total = 0
    count = 0
    for num in numbers:
        total = total + num
        count = count + 1
    return total / count


def compute_median(numbers):
    """Median = middle value(s). Sort then take middle. Basic algorithm."""
    if not numbers:
        return None
    length = len(numbers)
    sorted_list = sorted(numbers)
    mid = length // 2
    if length % 2 == 1:
        return sorted_list[mid]
    return (sorted_list[mid - 1] + sorted_list[mid]) / 2


def compute_mode(numbers):
    """Mode = value(s) that appear most often. Basic algorithm."""
    if not numbers:
        return None
    freq = {}
    for num in numbers:
        if num in freq:
            freq[num] = freq[num] + 1
        else:
            freq[num] = 1
    max_count = 0
    for count in freq.values():
        if count > max_count:
            max_count = count
    modes = [val for val, cnt in freq.items() if cnt == max_count]
    modes.sort()
    return modes


def compute_variance(numbers, mean):
    """Variance = average of squared differences from mean. Basic algorithm."""
    if not numbers or mean is None:
        return None
    count = len(numbers)
    sum_sq_diff = 0
    for num in numbers:
        diff = num - mean
        sum_sq_diff = sum_sq_diff + (diff * diff)
    return sum_sq_diff / count


def compute_standard_deviation(variance):
    """Standard deviation = square root of variance. Basic algorithm."""
    if variance is None or variance < 0:
        return None
    if variance == 0:
        return 0.0
    # Use only basic iteration: Newton's method for sqrt
    approx = variance
    for _ in range(50):
        approx = (approx + variance / approx) / 2
    return approx


def format_results(numbers, elapsed_sec):
    """Build result lines for display and file."""
    lines = []
    lines.append("Descriptive Statistics Results")
    lines.append("=" * 40)
    lines.append(f"Count: {len(numbers)}")
    lines.append("")

    if not numbers:
        lines.append("No valid numbers to compute statistics.")
        lines.append(f"Time elapsed: {elapsed_sec:.6f} seconds")
        return lines

    mean = compute_mean(numbers)
    median = compute_median(numbers)
    mode = compute_mode(numbers)
    variance = compute_variance(numbers, mean)
    std_dev = compute_standard_deviation(variance)

    lines.append(f"Mean: {mean:.6f}")
    lines.append(f"Median: {median:.6f}")
    if len(mode) == 1:
        lines.append(f"Mode: {mode[0]:.6f}")
    else:
        modes_str = ", ".join(f"{m:.6f}" for m in mode)
        lines.append(f"Mode: {modes_str}")
    lines.append(f"Variance: {variance:.6f}")
    lines.append(f"Standard Deviation: {std_dev:.6f}")
    lines.append("")
    lines.append(f"Time elapsed: {elapsed_sec:.6f} seconds")

    return lines


def main():
    """Entry point: parse args, read file, compute stats, output results."""
    if len(sys.argv) < 2:
        print("Usage: python computeStatistics.py fileWithData.txt",
              file=sys.stderr)
        sys.exit(1)

    filepath = sys.argv[1]
    start_time = time.perf_counter()

    numbers, errors = read_numbers_from_file(filepath)

    elapsed = time.perf_counter() - start_time
    lines = format_results(numbers, elapsed)

    for line in lines:
        print(line)

    try:
        with open("StatisticsResults.txt", 'w', encoding='utf-8') as out:
            for line in lines:
                out.write(line + "\n")
    except OSError as err:
        print(f"Error writing StatisticsResults.txt: {err}",
              file=sys.stderr)

    if not numbers and not errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
