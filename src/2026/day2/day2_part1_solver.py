"""
This was generated using opencode.ai pointing to lemonade server running Mellum 2.1 Thinking
"""

import sys
import os

def solve(program: str) -> int:
    waypoints = "roygbv"
    n = len(waypoints)
    pos = 0  # starts at 'r'
    total = 0
    for inst in program.strip():
        if waypoints[pos] == inst:
            dist = n
        else:
            for i in range(1, n):
                if waypoints[(pos + i) % n] == inst:
                    dist = i
                    break
            else:
                raise ValueError(f"Instruction {inst} not found")
        total += dist
        pos = (pos + dist) % n
    return total

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_path = os.path.join(script_dir, "input.txt")
    with open(input_path, "r") as f:
        program = f.read().strip()
    result = solve(program)
    print(result)

if __name__ == "__main__":
    main()