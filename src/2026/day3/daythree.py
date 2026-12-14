
def load_maps(input_file):
    print("Loading map-trees from file:", input_file)
    tree_maps = []
    with open(input_file, 'r') as file:
        tree_map = []
        for line in file.readlines():
            if len(line.strip()) == 0:
                tree_maps.append(tree_map)
                tree_map = []
            else:
                tree_map.append(line.strip())
        if tree_map:
            tree_maps.append(tree_map)
    return tree_maps


def find_tree_squares(i, j, tree_map) -> int:
    num_squares = 0

    # print(f"i ({i},{j}) check: ii {i-1} and jj {j-1}")
    if j - 1 > -1:
        jj = j-1
        for ii in range(i-1, -1, -1):
            # print(f"ii: {ii}, jj: {jj}; {tree_map[ii][jj]}")
            # print(f"i: {i}, jj: {jj}; {tree_map[i][jj]}")
            # print(f"i: {ii}, j: {j}; {tree_map[ii][j]}")
            # print(f"i: {i}, j: {j}; {tree_map[i][j]}")
            if jj>-1 and tree_map[ii][jj] == '#' \
                    and tree_map[i][jj] == '#' \
                    and tree_map[ii][j] == '#' \
                    and tree_map[i][j] == '#':
                # print(f"square found! at ({i},{j})({ii}, {jj})")
                num_squares += 1
            jj -= 1
            # print("--")
    # print(f"num_squares: {num_squares} for tree_map[{i}, {j}]")
    return num_squares


def part_one(input_file, breakpt=None):
    tree_maps = load_maps(input_file)
    if breakpt:
        endpt = breakpt
    else:
        endpt = len(tree_maps)

    idx = 0
    for tree_map in tree_maps:
        if idx == endpt:
            break
        print(f"tree_map: [\n{"\n".join(tree_map)}\n]")
        size = len(tree_map)
        # print(f"size: {size}")
        total_squares = 0
        for i in range(size-1, -1, -1):
            for j in range(size-1, -1, -1):
                t = tree_map[i][j]
                if t == '#':
                    # print(f"Tree found! at ({i}, {j})")
                    num_squares = find_tree_squares_rot(i, j, tree_map)
                    total_squares += num_squares
        print(f"Total squares: {total_squares}")
        print("====")
        idx += 1


def find_tree_squares_rot(i, j, tree_map) -> int:
    num_squares = 0

    size = len(tree_map)
    # print(f"i ({i},{j}) check: ii {i-1} and jj {j-1}")
    if j - 1 > -1:
        jj = j - 1
        for ii in range(i - 1, -1, -1):
            for jj in range(0, j - 1):
                # print(f"ii: {ii}, jj: {jj}; {tree_map[ii][jj]}")
                # print(f"i: {i}, jj: {jj}; {tree_map[i][jj]}")
                # print(f"i: {ii}, j: {j}; {tree_map[ii][j]}")
                # print(f"i: {i}, j: {j}; {tree_map[i][j]}")
                upper_left = tree_map[ii][jj]
                lower_left = tree_map[i][jj]
                upper_right = tree_map[ii][j]
                lower_right = tree_map[i][j]
                if jj > -1 and upper_left == '#' \
                        and lower_left == '#' \
                        and upper_right == '#' \
                        and lower_right == '#':
                    # print(f"square found! at ({i},{j})({ii}, {jj})")
                    num_squares += 1
            # print("--")
    # print(f"num_squares: {num_squares} for tree_map[{i}, {j}]")
    return num_squares


def rotate_one(i: int, ii: int, j: int, jj: int, size: int, tree_map) -> int:
    if ii - 1 > 0 and j + 1 < size - 1:
        if tree_map[ii - 1][jj + 1] == '#' \
                and tree_map[i + 1][jj - 1] == '#' \
                and tree_map[ii + 1][j - 1] == '#' \
                and tree_map[i][j] == '#':
            return 1
    return 0


def part_two(input_file:str):
    tree_maps = load_maps(input_file)
    total_squares = 0
    for tree_map in tree_maps:
        size = len(tree_map)
        for i in range(size - 1, -1, -1):
            for j in range(size - 1, -1, -1):
                t = tree_map[i][j]
                if t == '#':
                    num_squares = find_tree_squares_rot(i, j, tree_map)
                    total_squares += num_squares
    print(f"Total squares: {total_squares}")


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('input_file', type=str, help='Path to the input file')
    parser.add_argument('--part', type=int, default=1, dest="part",
                        help='Part of the puzzle to solve (1 or 2)')
    parser.add_argument('--breakpt', type=int, default=None, dest="breakpt",
                        help='Breakpoint for testing')

    args = parser.parse_args()

    if args.part == 1:
        part_one(args.input_file, args.breakpt)
    elif args.part == 2:
        part_two(args.input_file)
    else:
        print("Invalid part number. Please choose 1 or 2.")


if __name__ == "__main__":
    main()