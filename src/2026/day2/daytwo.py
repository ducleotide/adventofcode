from enum import Enum
from typing import Any


class Color(Enum):
    r = 0
    o = 1
    y = 2
    g = 3
    b = 4
    v = 5


dist_color = 'roygbv'
dist_map_part1 = [
    #r  o  y  g  b  v
    [6, 1, 2, 3, 4, 5], #r
    [5, 6, 1, 2, 3, 4], #o
    [4, 5, 6, 1, 2, 3], #y
    [3, 4, 5, 6, 1, 2], #g
    [2, 3, 4, 5, 6, 1], #b
    [1, 2, 3, 4, 5, 6], #v
]


def part_one(input_data: Any):
    answer = None
    for line in input_data.splitlines():
        spl = line.split()
        line = spl[0]
        if len(spl) > 1:
            answer = spl[1]
        print(line)
        tot_dist = 0
        tot_dist = calculate_total_distance(line)
        print(tot_dist)
        if answer:
            if tot_dist != int(answer):
                print(f"Error: {tot_dist} != {answer}")
            else:
                print(f"Correct: {tot_dist} == {answer}")


def calculate_total_distance(line:str, start_pos:int=0) -> int:
    cur_pos = start_pos
    tot_dist = 0
    for x in line:
        move_to = Color[x].value
        move_dist = dist_map_part1[cur_pos][move_to]

        tot_dist += move_dist
        print(f"{x}: cur_pos: {cur_pos}, move_to: {move_to}, move_dist: {move_dist}, tot_dist: {tot_dist}")
        cur_pos = move_to
    return tot_dist


def part_two(input_data: Any):
    for line in input_data.splitlines():
        answer = None
        result = None
        print(f"whole line: {line}")
        spl = line.split()
        line = spl[0]
        if len(spl) > 1:
            answer = spl[1]
            print(f"answer: {answer}")
            if len(spl) > 2:
                result = spl[2]
                print(f"result: {result}")
        sorted_line = ''.join(sorted(line, key=lambda c: 6-Color[c].value if c != 'r' else 0))
        tot_dist = calculate_total_distance(sorted_line)
        print(f"tot_dist: {tot_dist}")
        if answer:
            if tot_dist == int(answer):
                print(f"CORRECT: {tot_dist} == {answer}")
            else:
                print(f"WRONG: {tot_dist} != {answer}")
            if result:
                if result == sorted_line:
                    print(f"result: {result} == {sorted_line}")
                else:
                    print(f"result WRONG: {result} != {sorted_line}")
        print("----")


def main():
    import argparse

    print('roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv')

    parser = argparse.ArgumentParser()
    parser.add_argument("input_file", help="Path to the input file")
    parser.add_argument("-2", dest="part_two", default=False, action="store_true")
    args = parser.parse_args()
    with open(args.input_file, "r") as file:
        input_data = file.read()
        print(f"input_data: [[\n{input_data}\n]]")
        print("=====")
        if args.part_two:
            part_two(input_data)
        else:
            part_one(input_data)


if __name__ == "__main__":
    main()