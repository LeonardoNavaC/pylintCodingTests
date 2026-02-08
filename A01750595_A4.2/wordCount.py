#!/usr/bin/env python3
# pylint: disable=invalid-name
"""
Count distinct words and their frequency in a file.
Words are extracted and counted using basic algorithms only.
Output: console and WordCountResults.txt
"""

import sys
import time


def extract_words_from_line(line):
    """
    Extract words from a line using basic algorithm: scan characters,
    treat space/tab/newline as separators. No split() or library.
    """
    words = []
    current_chars = []
    idx = 0
    while idx < len(line):
        char = line[idx]
        if char in (' ', '\t', '\n', '\r'):
            if current_chars:
                word = ""
                pos = 0
                while pos < len(current_chars):
                    word = word + current_chars[pos]
                    pos = pos + 1
                words.append(word)
                current_chars = []
            idx = idx + 1
            continue
        current_chars.append(char)
        idx = idx + 1
    if current_chars:
        word = ""
        pos = 0
        while pos < len(current_chars):
            word = word + current_chars[pos]
            pos = pos + 1
        words.append(word)
    return words


def read_words_from_file(filepath):
    """
    Read file and collect all words. Invalid lines (e.g. empty after
    strip) are skipped; file errors reported to console. Returns
    list of words and list of error messages.
    """
    all_words = []
    errors = []

    try:
        with open(filepath, 'r', encoding='utf-8') as data_file:
            for line_num, line in enumerate(data_file, start=1):
                line_stripped = line.strip()
                if not line_stripped:
                    continue
                words = extract_words_from_line(line)
                if not words:
                    msg = f"Invalid or empty data at line {line_num}"
                    errors.append(msg)
                    print(msg, file=sys.stderr)
                    continue
                for w in words:
                    if w:
                        all_words.append(w)
    except FileNotFoundError:
        print(f"Error: File not found: {filepath}", file=sys.stderr)
        return [], []
    except PermissionError:
        print(f"Error: Permission denied: {filepath}", file=sys.stderr)
        return [], []
    except OSError as err:
        print(f"Error reading file: {err}", file=sys.stderr)
        return [], []
    except UnicodeDecodeError as err:
        print(f"Error: Invalid encoding at line: {err}", file=sys.stderr)
        return [], []

    return all_words, errors


def count_word_frequency(words):
    """
    Count frequency of each word using basic algorithm: single dict,
    iterate over words, update count. No Counter or library.
    """
    freq = {}
    idx = 0
    while idx < len(words):
        word = words[idx]
        if word in freq:
            freq[word] = freq[word] + 1
        else:
            freq[word] = 1
        idx = idx + 1
    return freq


def sort_keys(keys):
    """Sort list of keys using basic comparison (bubble sort)."""
    result = []
    i = 0
    while i < len(keys):
        result.append(keys[i])
        i = i + 1
    n = len(result)
    i = 0
    while i < n:
        j = 0
        while j < n - 1 - i:
            if result[j] > result[j + 1]:
                temp = result[j]
                result[j] = result[j + 1]
                result[j + 1] = temp
            j = j + 1
        i = i + 1
    return result


def format_results(words, elapsed_sec):
    """Build result lines: distinct words and their frequency."""
    lines = []
    lines.append("Word Count Results (Distinct words and frequency)")
    lines.append("=" * 55)
    lines.append("")

    if not words:
        lines.append("No valid words to count.")
        lines.append(f"Time elapsed: {elapsed_sec:.6f} seconds")
        return lines

    freq = count_word_frequency(words)
    keys = list(freq.keys())
    sorted_keys = sort_keys(keys)

    lines.append(f"Total words: {len(words)}")
    lines.append(f"Distinct words: {len(sorted_keys)}")
    lines.append("")
    lines.append("Word -> Count")
    lines.append("-" * 30)

    idx = 0
    while idx < len(sorted_keys):
        word = sorted_keys[idx]
        count = freq[word]
        lines.append(f"{word} -> {count}")
        idx = idx + 1

    lines.append("")
    lines.append(f"Time elapsed: {elapsed_sec:.6f} seconds")

    return lines


def main():
    """Entry point: parse args, read file, count words, output results."""
    if len(sys.argv) < 2:
        print("Usage: python wordCount.py fileWithData.txt",
              file=sys.stderr)
        sys.exit(1)

    filepath = sys.argv[1]
    start_time = time.perf_counter()

    words, errors = read_words_from_file(filepath)

    elapsed = time.perf_counter() - start_time
    lines = format_results(words, elapsed)

    for line in lines:
        print(line)

    try:
        with open("WordCountResults.txt", 'w', encoding='utf-8') as out:
            for line in lines:
                out.write(line + "\n")
    except OSError as err:
        print(f"Error writing WordCountResults.txt: {err}",
              file=sys.stderr)

    if not words and not errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
