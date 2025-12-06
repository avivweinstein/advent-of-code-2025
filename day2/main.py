#!/usr/bin/env python3
import sys
from typing import Tuple, List

def main():
    res = ""
    # Open input.csv and capture each csv value.
    with open("input.csv", "r") as f:
        lines = f.readlines()
    # parse each value into a start and end tuple
    line = lines[0]
    line = line.strip()
    # print(f"{line=}")
    ranges = line.split(",")
    # print(f"{ranges=}")
    for r in ranges:
        # print(f"{r=}")
        start_str, end_str = r.split("-")
        # print(f"{start_str=}, {end_str=}")
        res += calculate_invalid_values(start=start_str, end=end_str)
    print(f"{res=}")
    return 0

def calculate_invalid_values(start:str, end:str) -> str:
    """
    Given a start and end value, calculate all invalid values in the range and return a concatenated string of those values.
    """
    invalid_values = ""

    # split the string into two halves
    n = len(start)
    mid = n // 2
    first_half = start[:mid]
    second_half = start[mid:]
    # print(f"{first_half=}, {second_half=}")

    while int(first_half+second_half) <= int(end):
        print(f"{first_half=}, {second_half=}")
        # print(f"{int(first_half+second_half)} and {int(end)}")
        # Skip all odd length values.
        print(f"{len(first_half+second_half)=}")
        if len(first_half+second_half) % 2 == 1:
            print("Skipping odd length value")
        elif first_half == second_half:
            invalid_values += first_half+second_half
        # add one to the second half
        second_half = str(int(second_half)+1)
        # print(f"Incremented second_half to {second_half}")

    return invalid_values


if __name__ == "__main__":
    sys.exit(main())



