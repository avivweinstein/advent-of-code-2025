#!/usr/bin/env python3

import sys

def main():
    # Open the input file and read the lines.
    with open("input.txt", "r") as f:
        grid = [list(line.strip()) for line in f]   # <-- MUST be list(...)

        rows = len(grid)
        cols = len(grid[0])
        count = 0
        accessible = 0

        while True:
            to_remove = []
            for r in range(rows):
                for c in range(cols):
                    if grid[r][c] == '@':
                        accessible = count_adj_neighbors(r, c, grid)
                        if accessible < 4:
                            # Mark this as a roll to be removed.
                            to_remove.append((r, c))

            if not to_remove:
                break

            # Store the number of locations to remove.
            count += len(to_remove)

            # Remove all the rolls you can at once.
            for r,c in to_remove:
                grid[r][c] = '.'

        print(f"Count of rolls: {count}")


def count_adj_neighbors(r, c, grid) -> int:
    rows = len(grid)
    cols = len(grid[0])
    neighbor_count = 0

    NEIGHBORS = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]

    for dr, dc in NEIGHBORS:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            if grid[nr][nc] == '@':
                neighbor_count += 1

    return neighbor_count

if __name__ == "__main__":
    sys.exit(main())
