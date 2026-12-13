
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


def part_one(input_file):
    tree_maps = load_maps(input_file)
    for tree_map in tree_maps:
        print(f"tree_map: [\n{"\n".join(tree_map)}\n]")
        size = len(tree_map)
        for row_i in range(len(tree_map)):
            for j in range(len(tree_map[row_i])):
                t = tree_map[row_i][j]
                if t == '#':
                    print("Tree found!")
                    find_tree_square()

        print("====")


def part_two(input_file:str):
    pass


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('input_file', type=str, help='Path to the input file')
    parser.add_argument('--part', type=int, default=1,
                        help='Part of the puzzle to solve (1 or 2)')

    args = parser.parse_args()

    if args.part == 1:
        part_one(args.input_file)
    elif args.part == 2:
        part_two(args.input_file)
    else:
        print("Invalid part number. Please choose 1 or 2.")


if __name__ == "__main__":
    main()