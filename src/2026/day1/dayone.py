"""
Generated using Laguna-XS-2.1 and opencode.ai
"""
from collections import Counter

partone = """
There are only six more types of things that the Elves need to find and load on the train before it can depart. All of the crates, tanks, boxes, and bins are labeled with the ID number of the type of thing they contain; the Elves have even found a list of each container's ID number (your puzzle input) for you to reference.

Unfortunately, although there was clearly a careful inventory management system at work here once, those records seem to have been lost, and so nobody remembers what each ID actually means.

You approach a group of Elves searching for the contraptions, gizmos, and apparatuses. They have had no luck searching through the hundreds of crates, but one of the Elves seems to recall that they used to have a lot of apparatuses and gizmos and contraptions.

Maybe there's a faster way to find what they're looking for: identify the three most common IDs in the list. For example:

57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76

In this list, the three most common IDs are 76, 57, and 43. Surely, these are the IDs for the gizmos, contraptions, and apparatuses! (Multiplying these IDs together gives 186276.)

Analyze your list of IDs. What do you get if you multiply together the three IDs which appear most often?
"""

def solve_partone(filepath):
    """
    Find the three most common IDs in a list and multiply them together.
    
    Args:
        filepath: Path to the file containing IDs (one per line)
    
    Returns:
        Product of the three most common IDs
    """
    with open(filepath, 'r') as f:
        ids = [int(line.strip()) for line in f if line.strip()]
    
    counter = Counter(ids)
    three_most_common = counter.most_common(3)
    
    result = 1
    for id_value, count in three_most_common:
        result *= id_value
    
    return result

parttwo = """
While they're loaded onto the train, you go to help the Elves looking for the remaining three types of things they need: thingamabobs, thingamajigs, and screws. One of the Elves vaguely recalls her grandfather complaining about how he had to walk all the way across the shed every time he needed a thingamajig, thingamabob, or a screw, since there were always so few containers of each.

This time, you'll need to identify the three least common IDs in the list. In the example list above, the three least common IDs are 45, 78, and 55; these multiply together to produce 193050.

Analyze your list of IDs again. What do you get if you multiply together the three IDs which appear least often?

"""


def solve_parttwo(filepath):
    """
    Find the three least common IDs in a list and multiply them together.
    
    Args:
        filepath: Path to the file containing IDs (one per line)
    
    Returns:
        Product of the three least common IDs
    """
    with open(filepath, 'r') as f:
        ids = [int(line.strip()) for line in f if line.strip()]
    
    counter = Counter(ids)
    three_least_common = counter.most_common()[:-4:-1]  # Get last 3 in reverse order
    
    result = 1
    for id_value, count in three_least_common:
        result *= id_value
    
    return result


if __name__ == "__main__":
    # Test part one with sample input
    sample_result = solve_partone("src/2026/day1/sampleinput.txt")
    print(f"Part one sample result: {sample_result}")  # Should print 186276
    
    # Solve part one with actual input
    input_result = solve_partone("src/2026/day1/input.txt")
    print(f"Part one input result: {input_result}")
    
    # Test part two with sample input
    sample_result_two = solve_parttwo("src/2026/day1/sampleinput.txt")
    print(f"Part two sample result: {sample_result_two}")  # Should print 193050
    
    # Solve part two with actual input
    input_result_two = solve_parttwo("src/2026/day1/input.txt")
    print(f"Part two input result: {input_result_two}")

