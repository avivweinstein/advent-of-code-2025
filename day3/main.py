#!/usr/bin/env python3
from re import L
import sys
from typing import Tuple, List

def main():
    # Open the input file and read the lines.
    with open("input.txt", "r") as f:
        lines = f.readlines()

    # Process each line and store results.
    res = 0

    for line in lines:
        s = str(line.strip())
        res += find_largest_value(s=s)

    print(f"Result: {res}")
    return 0

def find_largest_value(s: str) -> int:
    # s will be of the form: 987654321111111
    # Convert s to a list
    nums = []
    for c in s:
        nums.append(int(c))

    best = 0
 
    return best

if __name__ == "__main__":
    sys.exit(main())
