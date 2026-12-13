from enum import Enum


class Color(Enum):
    r = 0
    o = 1
    y = 2
    g = 3
    b = 4
    v = 5


def main():
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("input_file", help="Path to the input file")
    args = parser.parse_args()
    with open(args.input_file, "r") as file:
        input_data = file.read()
        print('roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv')
        print(input_data)
        for line in input_data.splitlines():
            line, answer = line.split()
            print(line)
            tot_dist = 0
            cur_pos = 0
            for x in line:
                move_to = Color[x].value

                if cur_pos < move_to:
                    move_dist = move_to - cur_pos
                    cur_pos = (cur_pos + move_to) % 6
                elif cur_pos == move_to:
                    move_dist = 6
                    print(f"SAME: cur_pos: {cur_pos}; move_to: {move_to}, move_dist: {move_dist}")
                else:  # cur_pos > move_to
                    move_dist = 6 - move_to
                    cur_pos = (cur_pos + move_to) % 6 + 1
                print(f"diff: cur_pos: {cur_pos}; move_to: {move_to}, move_dist: {move_dist}")

                tot_dist += move_dist
                print(f"{x}: move_to: {move_to}, move_dist: {move_dist}, cur_pos: {cur_pos}, tot_dist: {tot_dist}")
            print(tot_dist)
            if tot_dist != int(answer):
                print(f"Error: {tot_dist} != {answer}")
            else:
                print(f"Correct: {tot_dist} == {answer}")


if __name__ == "__main__":
    main()