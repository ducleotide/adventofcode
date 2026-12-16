"""
Day 2 Part 1 Solver

The robot follows a repeating pattern of colors: roygbv (red, orange, yellow, green, blue, violet)
The robot starts at a red waypoint (position 0).
For each instruction, the robot moves to the next waypoint of the indicated color.
The distance is the number of steps moved.
"""

# Color mapping
COLORS = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}


def calculate_distance(current_pos: int, target_color: int) -> int:
    """
    Calculate the distance to move from current position to the next occurrence of target color.
    
    Args:
        current_pos: Current position in the infinite pattern (0-indexed)
        target_color: Index of the target color (0-5)
    
    Returns:
        Distance to move
    """
    current_mod = current_pos % 6

    if target_color > current_mod:
        return target_color - current_mod
    else:
        return target_color - current_mod + 6


def solve_part_one(program: str) -> int:
    """
    Solve part one: calculate total distance traveled by the robot.
    
    Args:
        program: The robot's program (string of colors)
    
    Returns:
        Total distance traveled
    """
    total_distance = 0
    current_pos = 0  # Start at red waypoint (position 0)

    for color_char in program:
        target_color = COLORS[color_char]
        distance = calculate_distance(current_pos, target_color)
        total_distance += distance
        current_pos += distance

    return total_distance


def main():
    # Read the puzzle input
    with open('src/2026/day2/input.txt', 'r') as f:
        program = f.read().strip()

    result = solve_part_one(program)
    print(f"Total distance traveled: {result}")


if __name__ == '__main__':
    main()
