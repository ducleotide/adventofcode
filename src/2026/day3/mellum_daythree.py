import sys


def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(filename, "r") as f:
        grid = [line.rstrip("\n") for line in f]
    # Filter out any empty lines just in case
    grid = [row for row in grid if row != ""]
    if not grid:
        print(0)
        return
    H = len(grid)
    W = len(grid[0])
    trees = set()
    for r in range(H):
        row = grid[r]
        for c in range(W):
            if c < len(row) and row[c] == '#':
                trees.add((r, c))
    count = 0
    trees_list = list(trees)
    n = len(trees_list)
    for i in range(n):
        r1, c1 = trees_list[i]
        for j in range(i + 1, n):
            r2, c2 = trees_list[j]
            if r2 > r1 and c2 > c1 and r2 - r1 == c2 - c1:
                if (r1, c2) in trees and (r2, c1) in trees:
                    count += 1
    print(count)


if __name__ == "__main__":
    main()
