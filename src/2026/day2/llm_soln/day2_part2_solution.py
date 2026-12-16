"""
Day 2 Part 2 Solver

The robot's program is rearranged so each instruction causes maximum distance.
Strategy: Greedy approach - at each position, choose the available color that gives the furthest distance.
"""

from collections import Counter

# Color mapping: r=0, o=1, y=2, g=3, b=4, v=5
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


def solve_part_two(program: str) -> int:
    """
    Solve part two: rearrange the program to maximize total distance.
    
    Uses a greedy approach: at each position, select the color that gives
    the maximum distance (among available colors).
    
    Args:
        program: The robot's program (string of colors)
    
    Returns:
        Maximum total distance achievable by rearranging the program
    """
    # Count available colors
    color_counts = Counter(program)

    total_distance = 0
    current_pos = 0  # Start at red waypoint (position 0)

    while sum(color_counts.values()) > 0:
        # Find the color that gives maximum distance from current position
        best_color = None
        best_distance = -1

        for color, count in color_counts.items():
            if count > 0:
                target_idx = COLORS[color]
                distance = calculate_distance(current_pos, target_idx)
                if distance > best_distance:
                    best_distance = distance
                    best_color = color

        # Use the best color
        color_counts[best_color] -= 1
        if color_counts[best_color] == 0:
            del color_counts[best_color]

        total_distance += best_distance
        current_pos += best_distance

    return total_distance


def main():
    # Read the puzzle input
    with open('input.txt', 'r') as f:
        program = f.read().strip()

    result = solve_part_two(program)
    print(f"Maximum distance with rearranged program: {result}")


if __name__ == '__main__':
    main()
