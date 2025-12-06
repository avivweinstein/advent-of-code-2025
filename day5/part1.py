#!/usr/bin/env python3

import sys

def main():
    # Open the input file and read the lines.
    with open("input.txt") as f:
        lines = f.read().strip().splitlines()

    # Split on the blank line
    blank_index = lines.index("")      # find the empty line
    range_lines = lines[:blank_index]
    ingredient_lines = lines[blank_index + 1:]

    ranges = []

    # Parse ranges
    for line in range_lines:
        lo, hi = map(int, line.split("-"))
        ranges.append((lo, hi))

    # print(f"Available ranges: {ranges}")

    count = 0
    for line in ingredient_lines:
        value = int(line)
        if is_fresh(value, ranges):
            count += 1

    print(f"Fresh ingredients: {count}")



def is_fresh(value, ranges) -> bool:

    for lo, hi in ranges:
        if lo <= value <= hi:
            return True
    return False

if __name__ == "__main__":
    sys.exit(main())
