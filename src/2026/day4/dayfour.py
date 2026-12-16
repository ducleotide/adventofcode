def find_min_instructions(barcode):
    return 0


def part_one(filename):
    with open(filename) as file:
        barcodes = file.read().splitlines()
        tot_instructions = 0
        for barcode in barcodes:
            tot_instructions += find_min_instructions(barcode)
        return tot_instructions


def part_two(filename):
    with open(filename) as file:
        barcode = file.read().replace('\n', '')
        tot_instructions = find_min_instructions(barcode)
        return tot_instructions


if __name__ == '__main__':
    print("part one sampleinput")
    part_one("sampleinput.txt")

    print()
    print("part two sampleinput")
    part_two("sampleinput_p2.txt")
