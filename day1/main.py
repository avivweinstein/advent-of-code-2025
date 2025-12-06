#!/usr/bin/env python3
import sys
from typing import Tuple, List

def main():
    # Open the input file and read the lines.
    with open("input.txt", "r") as f:
        lines = f.readlines()

    cur_pos = 50  # Current position on the dial.
    count_of_0s = 0 # Count of the times the dial lands on 0

    for line in lines:
        line = line.strip()
        distance = extract_distance(line)
        print(f"Distance moving: {distance}")

        for _ in range(abs(distance)):
            if distance > 0:
                cur_pos += 1
            else:
                cur_pos -= 1

            # Wrap around the dial if necessary.
            if cur_pos > 99:
                cur_pos = 0
            elif cur_pos < 0:
                cur_pos = 99

            if cur_pos == 0:
                count_of_0s += 1



    print(f"{count_of_0s=}")

    return 0

def extract_distance(code: str) -> int:
    """
    Take input values, ex: L43, L14, etc. and convert them to a number of right rotations.
    """

    # The first letter is always the direction.
    direction = code[0]

    # The remainder of the string is the distance in an int.
    distance = int(code[1:])

    if direction == "L":
        return -distance
    return distance

if __name__ == "__main__":
    sys.exit(main())
